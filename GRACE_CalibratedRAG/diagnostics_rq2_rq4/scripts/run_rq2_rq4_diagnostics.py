#!/usr/bin/env python3
"""Extended RQ2/RQ4 diagnostics on validation split only (0 GPU hours, 0 test touch).

Quantifies:
1. Copying vs. anti-copying logit shifts across B2, B2-flip, B2-labelonly, B2-nolabel, B2-nocpg, B2-rand.
2. Pure k-NN retriever baselines (k=1,3,5,10,20) using train-fitted whitened CodeT5 embeddings.
3. Linear post-hoc debiasing baselines on B2 (SymAvg with B2-flip, group-mean centering by shown label).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any, Dict, List, Tuple

import numpy as np
import pandas as pd
from sklearn.metrics import average_precision_score, matthews_corrcoef, roc_auc_score

REPO = Path(__file__).resolve().parents[3]
GRACE = REPO / "GRACE"
DIAG_DIR = Path(__file__).resolve().parents[1]
OUT_DIR = DIAG_DIR / "output"
sys.path.insert(0, str(GRACE / "benchmarking"))
import compute_arm_deltas as cad  # noqa: E402

DATASETS = ("devign", "reveal")


def sigmoid(z: np.ndarray) -> np.ndarray:
    return 1.0 / (1.0 + np.exp(-np.clip(z, -40.0, 40.0)))


def best_val_mcc(y: np.ndarray, s: np.ndarray) -> Tuple[float, float]:
    best_mcc, best_tau = -1.0, 0.5
    for k in range(1, 100):
        tau = k / 100.0
        m = float(matthews_corrcoef(y, (s >= tau).astype(np.int8)))
        if m > best_mcc:
            best_mcc, best_tau = m, tau
    return best_mcc, best_tau


def compute_whitening(X: np.ndarray, dim: int = 256) -> Tuple[np.ndarray, np.ndarray]:
    mu = X.mean(axis=0, keepdims=True)
    Xc = X - mu
    cov = np.cov(Xc, rowvar=False)
    eigvals, eigvecs = np.linalg.eigh(cov)
    idx = np.argsort(eigvals)[::-1][:dim]
    vals = np.maximum(eigvals[idx], 1e-8)
    W = eigvecs[:, idx] / np.sqrt(vals)
    return mu, W


def l2_norm(X: np.ndarray) -> np.ndarray:
    norms = np.linalg.norm(X, axis=1, keepdims=True)
    return X / np.maximum(norms, 1e-12)


def load_records(path: Path) -> Dict[str, Dict[str, Any]]:
    recs = {}
    with path.open(encoding="utf-8") as f:
        for line in f:
            if line.strip():
                r = json.loads(line)
                recs[str(r["id"])] = r
    return recs


def group_bootstrap_ci(
    y: np.ndarray, groups: np.ndarray, values_a: np.ndarray, values_b: np.ndarray | None = None,
    draws: int = 2000, seed: int = 20261117, metric: str = "mean_diff"
) -> Dict[str, float]:
    if values_b is None:
        pt = float(values_a.mean())
    elif metric == "mean_diff":
        pt = float(values_a.mean() - values_b.mean())
    else:
        pt = float(roc_auc_score(y, values_a) - roc_auc_score(y, values_b))

    boot = []
    for w in cad.group_draws(groups, draws, seed):
        ix = np.repeat(np.arange(len(w)), w)
        if len(ix) == 0 or np.unique(y[ix]).size < 2:
            continue
        if values_b is None:
            boot.append(float(values_a[ix].mean()))
        elif metric == "mean_diff":
            boot.append(float(values_a[ix].mean() - values_b[ix].mean()))
        else:
            boot.append(float(roc_auc_score(y[ix], values_a[ix]) - roc_auc_score(y[ix], values_b[ix])))
    arr = np.asarray(boot)
    return {
        "point": pt,
        "ci95_low": float(np.percentile(arr, 2.5)),
        "ci95_high": float(np.percentile(arr, 97.5)),
    }


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    labels_df = pd.read_parquet(GRACE / "output/frozen_inputs/inputs.parquet")
    results: Dict[str, Any] = {"datasets": {}}

    for ds in DATASETS:
        val_df = labels_df[(labels_df["dataset"] == ds) & (labels_df["split"] == "validation")].sort_values("id")
        ids = list(val_df["id"].astype(str))
        y = val_df["target_label"].to_numpy(np.int8)
        groups = val_df["group_id"].astype(str).to_numpy()

        bank = {
            str(r["id"]): int(r["target"])
            for r in map(json.loads, (GRACE / f"output/local_full/donor_bank/{ds}_new_bank.jsonl").open(encoding="utf-8"))
        }

        arm_metrics: Dict[str, Any] = {}
        arm_logits: Dict[str, np.ndarray] = {}
        b2_demo_labels = None

        for arm in ("B0", "B1", "B2", "B2-labelonly", "B2-nolabel", "B2-flip", "B2-rand", "B3"):
            recs = load_records(GRACE / f"history/{ds}/validation/{arm}/42/records.jsonl")
            s = np.array([float(recs[i]["s"]) for i in ids])
            z = np.array([float(recs[i]["logprob_1"] - recs[i]["logprob_0"]) for i in ids])
            arm_logits[arm] = z
            mcc, tau = best_val_mcc(y, s)
            entry: Dict[str, Any] = {
                "auroc": float(roc_auc_score(y, s)),
                "ap": float(average_precision_score(y, s)),
                "val_max_mcc": mcc,
                "val_tau": tau,
            }
            if arm in ("B2", "B2-labelonly", "B2-flip", "B2-rand"):
                dl = np.array([bank[str(recs[i]["demo_ids"][0])] for i in ids], dtype=np.int8)
                if arm == "B2":
                    b2_demo_labels = dl
                shown = (1 - dl) if arm == "B2-flip" else dl
                z1 = z[shown == 1]
                z0 = z[shown == 0]
                g1 = groups[shown == 1]
                g0 = groups[shown == 0]
                # Group-bootstrap CI on delta_z = mean(z|shown=1) - mean(z|shown=0)
                rng = np.random.default_rng(20261117)
                uniq_g = np.unique(groups)
                boot_gap = []
                for _ in range(1500):
                    sampled = rng.choice(uniq_g, size=len(uniq_g), replace=True)
                    w_map = pd.Series(sampled).value_counts().to_dict()
                    w = np.array([w_map.get(g, 0) for g in groups])
                    m1 = w * (shown == 1)
                    m0 = w * (shown == 0)
                    if m1.sum() > 0 and m0.sum() > 0:
                        boot_gap.append(float((z * m1).sum() / m1.sum() - (z * m0).sum() / m0.sum()))
                entry["copying_shift"] = {
                    "mean_z_shown_1": float(z1.mean()),
                    "mean_z_shown_0": float(z0.mean()),
                    "delta_z": float(z1.mean() - z0.mean()),
                    "ci95_low": float(np.percentile(boot_gap, 2.5)),
                    "ci95_high": float(np.percentile(boot_gap, 97.5)),
                    "n_shown_1": int((shown == 1).sum()),
                    "n_shown_0": int((shown == 0).sum()),
                }
            arm_metrics[arm] = entry

        # B2-nocpg
        nc_recs = load_records(GRACE / f"B2s/B2-nocpg/validation_outputs/{ds}/b2_nocpg_{ds}_validation/{ds}/validation/records.jsonl")
        s_nc = np.array([float(nc_recs[i]["s"]) for i in ids])
        z_nc = np.array([float(nc_recs[i]["logprob_1"] - nc_recs[i]["logprob_0"]) for i in ids])
        mcc_nc, tau_nc = best_val_mcc(y, s_nc)
        dl_nc = np.array([bank[str(nc_recs[i]["demo_ids"][0])] for i in ids], dtype=np.int8)
        arm_metrics["B2-nocpg"] = {
            "auroc": float(roc_auc_score(y, s_nc)),
            "ap": float(average_precision_score(y, s_nc)),
            "val_max_mcc": mcc_nc,
            "val_tau": tau_nc,
            "delta_z_shown": float(z_nc[dl_nc == 1].mean() - z_nc[dl_nc == 0].mean()),
        }

        # Linear post-hoc debiasing baselines on B2
        assert b2_demo_labels is not None
        z_sym = 0.5 * (arm_logits["B2"] + arm_logits["B2-flip"])
        s_sym = sigmoid(z_sym)
        mcc_sym, _ = best_val_mcc(y, s_sym)

        z_grp = arm_logits["B2"].copy()
        for lbl in (0, 1):
            mask = b2_demo_labels == lbl
            z_grp[mask] = z_grp[mask] - z_grp[mask].mean()
        s_grp = sigmoid(z_grp)
        mcc_grp, _ = best_val_mcc(y, s_grp)

        debias_baselines = {
            "SymAvg_B2_B2flip": {
                "auroc": float(roc_auc_score(y, s_sym)),
                "ap": float(average_precision_score(y, s_sym)),
                "val_max_mcc": mcc_sym,
            },
            "GroupMeanCenter_B2": {
                "auroc": float(roc_auc_score(y, s_grp)),
                "ap": float(average_precision_score(y, s_grp)),
                "val_max_mcc": mcc_grp,
            },
        }

        # Pure k-NN retriever baselines from whitened CodeT5 embeddings (train -> validation)
        tr_man = json.loads((GRACE / f"output/local_full/{ds}/embedding_cache/train/manifest.json").read_text(encoding="utf-8"))
        va_man = json.loads((GRACE / f"output/local_full/{ds}/embedding_cache/validation/manifest.json").read_text(encoding="utf-8"))
        tr_vecs = np.load(GRACE / f"output/local_full/{ds}/embedding_cache/train/vectors.npy")
        va_vecs = np.load(GRACE / f"output/local_full/{ds}/embedding_cache/validation/vectors.npy")

        tr_ids_all = [str(r["id"]) for r in tr_man["rows"]]
        keep_tr_idx = [idx for idx, tid in enumerate(tr_ids_all) if tid in bank]
        tr_ids = [tr_ids_all[idx] for idx in keep_tr_idx]
        tr_vecs = tr_vecs[keep_tr_idx]
        tr_y = np.array([bank[i] for i in tr_ids], dtype=np.float64)
        va_idx_map = {str(r["id"]): idx for idx, r in enumerate(va_man["rows"])}
        va_order = [va_idx_map[i] for i in ids]
        va_vecs_ord = va_vecs[va_order]

        mu, W = compute_whitening(tr_vecs, dim=256)
        tr_w = l2_norm((tr_vecs - mu) @ W)
        va_w = l2_norm((va_vecs_ord - mu) @ W)
        sims = va_w @ tr_w.T  # (N_val, N_train)

        knn_baselines: Dict[str, Any] = {
            "grace_1nn_raw_donor_label": {
                "auroc": float(roc_auc_score(y, b2_demo_labels)),
                "ap": float(average_precision_score(y, b2_demo_labels)),
            }
        }
        top20_idx = np.argpartition(-sims, kth=20, axis=1)[:, :20]
        top20_sims = np.take_along_axis(sims, top20_idx, axis=1)
        order = np.argsort(-top20_sims, axis=1)
        sorted_idx = np.take_along_axis(top20_idx, order, axis=1)
        sorted_sims = np.maximum(np.take_along_axis(top20_sims, order, axis=1), 0.0)

        for k in (1, 3, 5, 10, 20):
            w_k = sorted_sims[:, :k]
            y_k = tr_y[sorted_idx[:, :k]]
            denom = np.maximum(w_k.sum(axis=1), 1e-12)
            s_k = (w_k * y_k).sum(axis=1) / denom
            mcc_k, _ = best_val_mcc(y, s_k)
            knn_baselines[f"whitened_codet5_knn_{k}"] = {
                "auroc": float(roc_auc_score(y, s_k)),
                "ap": float(average_precision_score(y, s_k)),
                "val_max_mcc": mcc_k,
            }

        results["datasets"][ds] = {
            "n_val": len(ids),
            "n_pos": int(y.sum()),
            "pos_rate": float(y.mean()),
            "arms": arm_metrics,
            "posthoc_debiasing": debias_baselines,
            "pure_knn_retrievers": knn_baselines,
        }

    (OUT_DIR / "rq2_rq4_validation_diagnostics.json").write_text(
        json.dumps(results, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(results, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
