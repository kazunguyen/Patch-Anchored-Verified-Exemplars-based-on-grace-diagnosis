#!/usr/bin/env python3
"""Official Full Test evaluation for CB-df-gated (locked thresholds)
with paired group-bootstrap 95% CIs (5,000 draws, seed 20261117) against P0-df, B2, B0, B2-nocpg, B1, B3,
plus breakdown on gated-open vs fallback subsets.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any, Dict, Tuple

import numpy as np
import pandas as pd
from sklearn.metrics import average_precision_score, f1_score, matthews_corrcoef, roc_auc_score

CB_DIR = Path(__file__).resolve().parents[1]
FV_DIR = CB_DIR / "full_validation"
FT_DIR = CB_DIR / "full_test"
REPO = CB_DIR.parents[1]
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
P0_LOCKED_THRESHOLDS = CALRAG / "full_validation/output/thresholds_calrag.json"
CB_LOCKED_THRESHOLDS = FV_DIR / "output/thresholds_cb.json"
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
    p0_locked = json.loads(P0_LOCKED_THRESHOLDS.read_text(encoding="utf-8"))["thresholds"]
    cb_locked = json.loads(CB_LOCKED_THRESHOLDS.read_text(encoding="utf-8"))["thresholds"]
    labels_df = pd.read_parquet(GRACE / "output/frozen_inputs/inputs.parquet")
    labels_df["id"] = labels_df["id"].astype(str)

    report: Dict[str, Any] = {"bootstrap": {"draws": cad.DRAWS, "seed": cad.SEED}, "datasets": {}}

    for ds in ("devign", "reveal"):
        truth = labels_df[(labels_df["dataset"] == ds) & (labels_df["split"] == "test")].sort_values("id")
        ids = list(truth["id"])
        y = truth["target_label"].to_numpy(np.int8)
        groups = truth["group_id"].astype(str).to_numpy()

        systems: Dict[str, Tuple[np.ndarray, np.ndarray, float]] = {}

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

        # P0-df
        p0_path = CALRAG / f"full_test/results/P0-df/{ds}/output/seed_42/{ds}/test/records.jsonl"
        p0_recs = {str(r["id"]): r for r in map(json.loads, p0_path.open(encoding="utf-8"))}
        assert set(p0_recs.keys()) == set(ids), f"Incomplete test records for P0-df/{ds}"
        s_p0 = np.array([float(p0_recs[i]["s"]) for i in ids], dtype=np.float64)
        tau_p0 = float(p0_locked[f"{ds}|P0-df|42"]["tau"])
        pred_p0 = np.array([int(p0_recs[i]["pred_locked"]) for i in ids], dtype=np.int8)
        systems["P0-df"] = (s_p0, pred_p0, tau_p0)

        # CB-df-gated
        cb_path = FT_DIR / f"results/CB-df-gated/{ds}/output/seed_42/{ds}/test/records.jsonl"
        cb_recs = {str(r["id"]): r for r in map(json.loads, cb_path.open(encoding="utf-8"))}
        assert set(cb_recs.keys()) == set(ids), f"Incomplete test records for CB-df-gated/{ds}"
        s_cb = np.array([float(cb_recs[i]["s"]) for i in ids], dtype=np.float64)
        tau_cb = float(cb_locked[f"{ds}|CB-df-gated|42"]["tau"])
        pred_cb = np.array([int(cb_recs[i]["pred_locked"]) for i in ids], dtype=np.int8)
        assert np.array_equal(pred_cb, (s_cb >= tau_cb).astype(np.int8)), f"pred_locked mismatch on CB-df-gated/{ds}"
        systems["CB-df-gated"] = (s_cb, pred_cb, tau_cb)

        point_metrics = {
            name: {**point(y, s, pred), "tau": tau}
            for name, (s, pred, tau) in systems.items()
        }

        pairs = [
            ("CB-df-gated_vs_P0-df", "CB-df-gated", "P0-df"),
            ("CB-df-gated_vs_B2", "CB-df-gated", "B2"),
            ("CB-df-gated_vs_B0", "CB-df-gated", "B0"),
            ("CB-df-gated_vs_B2-nocpg", "CB-df-gated", "B2-nocpg"),
            ("CB-df-gated_vs_B1", "CB-df-gated", "B1"),
            ("CB-df-gated_vs_B3", "CB-df-gated", "B3"),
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

        # Gated-open vs fallback breakdown
        gate_mask = np.array([cb_recs[i]["demo_ids"] != p0_recs[i]["demo_ids"] for i in ids], dtype=bool)
        subset_breakdown: Dict[str, Any] = {}
        for sub_name, mask in (("gated_open_diff_demo", gate_mask), ("fallback_same_demo", ~gate_mask)):
            sub_y = y[mask]
            subset_breakdown[sub_name] = {
                "n": int(mask.sum()),
                "n_pos": int(sub_y.sum()),
                "P0-df": point(sub_y, s_p0[mask], pred_p0[mask]),
                "CB-df-gated": point(sub_y, s_cb[mask], pred_cb[mask]),
            }

        report["datasets"][ds] = {
            "n_test": len(ids),
            "n_pos": int(y.sum()),
            "n_valid_bootstrap_draws": n_valid_draws,
            "point_metrics": point_metrics,
            "paired_bootstrap_deltas": deltas,
            "subset_breakdown": subset_breakdown,
        }

    out_path = FT_DIR / "output/cb_full_test_evaluation.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
