#!/usr/bin/env python3
"""Official Full Test evaluation for P0-df and P0-df-flip (locked thresholds)
with paired group-bootstrap 95% CIs (5,000 draws, seed 20261117) against B2, B0, B2-nocpg, B1, B3.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any, Dict, List, Tuple

import numpy as np
import pandas as pd
from sklearn.metrics import average_precision_score, f1_score, matthews_corrcoef, roc_auc_score

FT_DIR = Path(__file__).resolve().parents[1]
REPO = FT_DIR.parents[1]
CALRAG = REPO / "GRACE_CalibratedRAG"
GRACE = REPO / "GRACE"
sys.path.insert(0, str(GRACE / "benchmarking"))
import compute_arm_deltas as cad  # noqa: E402

NOCPG_RECS = {
    "devign": GRACE / "B2s/B2-nocpg/kaggle_test_output/devign/b2_nocpg_devign_test/devign/test/records.jsonl",
    "reveal": GRACE / "B2s/B2-nocpg/kaggle_test_output/reveal/b2_nocpg_reveal_test/reveal/test/records.jsonl",
}
NOCPG_TAU = {
    ds: GRACE / f"B2s/B2-nocpg/validation_outputs/{ds}/b2_nocpg_{ds}_validation/{ds}/validation/thresholds.json"
    for ds in ("devign", "reveal")
}
LOCKED_THRESHOLDS = CALRAG / "full_validation/output/thresholds_calrag.json"
METRICS = ("AUROC", "AP", "MCC", "F1")


def point(y: np.ndarray, s: np.ndarray, pred: np.ndarray) -> Dict[str, float]:
    return {
        "AUROC": float(roc_auc_score(y, s)),
        "AP": float(average_precision_score(y, s)),
        "MCC": float(matthews_corrcoef(y, pred)),
        "F1": float(f1_score(y, pred, zero_division=0)),
    }


def main() -> None:
    bench = json.loads((GRACE / "benchmarking/output/benchmark_results.json").read_text(encoding="utf-8"))
    locked = json.loads(LOCKED_THRESHOLDS.read_text(encoding="utf-8"))["thresholds"]
    labels_df = pd.read_parquet(GRACE / "output/frozen_inputs/inputs.parquet")
    labels_df["id"] = labels_df["id"].astype(str)

    report: Dict[str, Any] = {"bootstrap": {"draws": cad.DRAWS, "seed": cad.SEED}, "datasets": {}}

    for ds in ("devign", "reveal"):
        truth = labels_df[(labels_df["dataset"] == ds) & (labels_df["split"] == "test")].sort_values("id")
        ids = list(truth["id"])
        y = truth["target_label"].to_numpy(np.int8)
        groups = truth["group_id"].astype(str).to_numpy()
        bank = {
            str(r["id"]): int(r["target"])
            for r in map(json.loads, (GRACE / f"output/local_full/donor_bank/{ds}_new_bank.jsonl").open(encoding="utf-8"))
        }

        systems: Dict[str, Tuple[np.ndarray, np.ndarray, float]] = {}
        extra_stats: Dict[str, Any] = {}

        # Historical baselines from benchmark_results.json
        for arm in ("B0", "B1", "B2", "B2-flip", "B3"):
            table, meta = cad.load_scores(bench, arm, 42, ds)
            s = np.array([table[i] for i in ids], dtype=np.float64)
            tau = float(meta["threshold"])
            systems[arm] = (s, (s >= tau).astype(np.int8), tau)

        # B2-nocpg
        nc_recs = {str(r["id"]): float(r["s"]) for r in map(json.loads, NOCPG_RECS[ds].open(encoding="utf-8"))}
        nc_tau = float(json.loads(NOCPG_TAU[ds].read_text(encoding="utf-8"))["tau"])
        s_nc = np.array([nc_recs[i] for i in ids], dtype=np.float64)
        systems["B2-nocpg"] = (s_nc, (s_nc >= nc_tau).astype(np.int8), nc_tau)

        # P0-df and P0-df-flip
        for arm in ("P0-df", "P0-df-flip"):
            rec_path = FT_DIR / f"results/{arm}/{ds}/output/seed_42/{ds}/test/records.jsonl"
            recs = {str(r["id"]): r for r in map(json.loads, rec_path.open(encoding="utf-8")) if True}
            assert set(recs.keys()) == set(ids), f"Incomplete test records for {arm}/{ds}"
            s = np.array([float(recs[i]["s"]) for i in ids], dtype=np.float64)
            tau = float(locked[f"{ds}|{arm}|42"]["tau"])
            pred = np.array([int(recs[i]["pred_locked"]) for i in ids], dtype=np.int8)
            assert np.array_equal(pred, (s >= tau).astype(np.int8)), f"pred_locked mismatch on {arm}/{ds}"
            systems[arm] = (s, pred, tau)

            z = np.array([float(recs[i]["logprob_1"] - recs[i]["logprob_0"]) for i in ids])
            dl = np.array([bank[str(recs[i]["demo_ids"][0])] for i in ids], dtype=np.int8)
            shown = (1 - dl) if arm == "P0-df-flip" else dl
            extra_stats[arm] = {
                "delta_z_shown": float(z[shown == 1].mean() - z[shown == 0].mean()),
                "mean_z_shown_1": float(z[shown == 1].mean()),
                "mean_z_shown_0": float(z[shown == 0].mean()),
            }

        # Point metrics
        point_metrics = {
            name: {**point(y, s, pred), "tau": tau}
            for name, (s, pred, tau) in systems.items()
        }

        # Paired group-bootstrap deltas: P0-df vs baselines and P0-df-flip
        pairs = [
            ("P0-df_vs_B2", "P0-df", "B2"),
            ("P0-df_vs_B0", "P0-df", "B0"),
            ("P0-df_vs_B2-nocpg", "P0-df", "B2-nocpg"),
            ("P0-df_vs_B1", "P0-df", "B1"),
            ("P0-df_vs_B3", "P0-df", "B3"),
            ("P0-df_vs_P0-df-flip", "P0-df", "P0-df-flip"),
        ]
        draws_mat = cad.group_draws(groups, cad.DRAWS, cad.SEED)
        boot_scores: Dict[str, Dict[str, np.ndarray]] = {name: {m: [] for m in METRICS} for name in systems}
        n_valid_draws = 0
        for w in draws_mat:
            ix = np.repeat(np.arange(len(w)), w)
            if len(ix) == 0 or np.unique(y[ix]).size < 2:
                continue
            n_valid_draws += 1
            for name, (s, pred, _) in systems.items():
                pm = point(y[ix], s[ix], pred[ix])
                for m in METRICS:
                    boot_scores[name][m].append(pm[m])
        for name in systems:
            for m in METRICS:
                boot_scores[name][m] = np.asarray(boot_scores[name][m])

        deltas: Dict[str, Any] = {}
        for label, a_name, b_name in pairs:
            deltas[label] = {}
            for m in METRICS:
                pt = point_metrics[a_name][m] - point_metrics[b_name][m]
                diff = boot_scores[a_name][m] - boot_scores[b_name][m]
                lo, hi = float(np.percentile(diff, 2.5)), float(np.percentile(diff, 97.5))
                deltas[label][m] = {
                    "delta": float(pt),
                    "ci95_low": lo,
                    "ci95_high": hi,
                    "significant_gt_0": lo > 0.0,
                }

        report["datasets"][ds] = {
            "n_test": len(ids),
            "n_pos": int(y.sum()),
            "n_valid_bootstrap_draws": n_valid_draws,
            "point_metrics": point_metrics,
            "extra_logit_stats": extra_stats,
            "paired_bootstrap_deltas": deltas,
        }

    out_path = FT_DIR / "output/full_test_evaluation.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
