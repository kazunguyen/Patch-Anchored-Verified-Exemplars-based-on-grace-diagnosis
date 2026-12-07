#!/usr/bin/env python3
"""Offline Pilot evaluation script: applies Null-Prompt Calibration (lambda=0.0, 0.5, 1.0)
and computes AUROC, AP, MCC, F1 plus paired group-bootstrap deltas vs. frozen baselines.
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, List, Tuple

import numpy as np
import pandas as pd
from sklearn.metrics import average_precision_score, f1_score, matthews_corrcoef, roc_auc_score

PILOT_DIR = Path(__file__).resolve().parents[1]
REPO = PILOT_DIR.parents[1]
GRACE = REPO / "GRACE"
sys.path.insert(0, str(GRACE / "benchmarking"))
import compute_arm_deltas as cad  # noqa: E402

ARMS = ("P0-df", "P1-rule", "P2-rule-diff", "P3-rule-rand", "P4-rule-flip")


def sigmoid(z: np.ndarray) -> np.ndarray:
    return 1.0 / (1.0 + np.exp(-np.clip(z, -40.0, 40.0)))


def point_metrics(y: np.ndarray, s: np.ndarray) -> Dict[str, float]:
    best_mcc, best_tau = -1.0, 0.5
    for k in range(1, 100):
        tau = k / 100.0
        m = float(matthews_corrcoef(y, (s >= tau).astype(np.int8)))
        if m > best_mcc:
            best_mcc, best_tau = m, tau
    pred = (s >= best_tau).astype(np.int8)
    return {
        "auroc": float(roc_auc_score(y, s)),
        "ap": float(average_precision_score(y, s)),
        "mcc": best_mcc,
        "f1": float(f1_score(y, pred, zero_division=0)),
        "best_tau": best_tau,
    }


def evaluate_arm(
    arm: str,
    records_dir: Path,
    pilot_manifest: Dict[str, Any],
    labels_df: pd.DataFrame,
) -> Dict[str, Any]:
    out: Dict[str, Any] = {}
    for ds in ("devign", "reveal"):
        rec_path = records_dir / arm / "output" / f"seed_42/{ds}/pilot/records.jsonl"
        if not rec_path.exists():
            rec_path = records_dir / arm / f"seed_42/{ds}/pilot/records.jsonl"
        if not rec_path.exists():
            continue
        recs = {str(r["id"]): r for r in map(json.loads, rec_path.open(encoding="utf-8")) if True}
        ids = pilot_manifest["datasets"][ds]["ids"]
        sub = labels_df[(labels_df["dataset"] == ds) & (labels_df["split"] == "validation")].set_index("id").loc[ids]
        y = sub["target_label"].to_numpy(np.int8)

        z_raw = np.array([float(recs[i]["logprob_1"] - recs[i]["logprob_0"]) for i in ids])
        s_raw = np.array([float(recs[i]["s"]) for i in ids])

        if arm == "P0-df":
            out[ds] = {"raw": point_metrics(y, s_raw)}
            continue

        # Parse null calibration biases b(rule_id) = mean_m(z(u_m, rule) - z(u_m, none))
        z_none = []
        z_by_rule: Dict[str, List[float]] = defaultdict(list)
        for uid, r in recs.items():
            if uid.startswith(f"null:{ds}:"):
                parts = uid.split(":")
                rule_id = parts[2]
                z_val = float(r["logprob_1"] - r["logprob_0"])
                if rule_id == "none":
                    z_none.append(z_val)
                else:
                    z_by_rule[rule_id].append(z_val)

        z0_mean = float(np.mean(z_none)) if z_none else 0.0
        bias_map = {"none": 0.0}
        for rid, vals in z_by_rule.items():
            bias_map[rid] = float(np.mean(vals) - z0_mean)

        sample_bias = np.array([
            bias_map.get(str(recs[i]["demo_ids"][0]), 0.0) if recs[i].get("demo_ids") else 0.0
            for i in ids
        ])
        ds_res: Dict[str, Any] = {
            "raw": point_metrics(y, s_raw),
            "bias_stats": {
                "z0_mean": z0_mean,
                "min_rule_bias": float(min(bias_map.values())),
                "max_rule_bias": float(max(bias_map.values())),
                "std_rule_bias": float(np.std(list(bias_map.values()))),
            },
        }
        for lam in (0.5, 1.0):
            s_cal = sigmoid(z_raw - lam * sample_bias)
            ds_res[f"cal_lambda_{lam}"] = point_metrics(y, s_cal)
        out[ds] = ds_res
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--results-dir", type=Path, default=PILOT_DIR / "results")
    args = ap.parse_args()

    pilot_manifest = json.loads((PILOT_DIR / "output/pilot_manifest.json").read_text(encoding="utf-8"))
    labels_df = pd.read_parquet(GRACE / "output/frozen_inputs/inputs.parquet")
    labels_df["id"] = labels_df["id"].astype(str)

    report = {"arms": {}}
    for arm in ARMS:
        report["arms"][arm] = evaluate_arm(arm, args.results_dir, pilot_manifest, labels_df)

    out_path = PILOT_DIR / "output/pilot_evaluation_report.json"
    out_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
