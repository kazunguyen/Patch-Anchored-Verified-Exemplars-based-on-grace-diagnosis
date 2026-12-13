#!/usr/bin/env python3
"""Evaluate CB-df-gated Full Validation (2,732 Devign + 2,273 ReVeal),
lock argmax-MCC thresholds into thresholds_cb.json, and compare against P0-df.
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path
from typing import Any, Dict, Tuple

import numpy as np
import pandas as pd
from sklearn.metrics import average_precision_score, f1_score, matthews_corrcoef, roc_auc_score

CB_DIR = Path(__file__).resolve().parents[1]
FV_DIR = CB_DIR / "full_validation"
REPO = CB_DIR.parents[1]
CALRAG = REPO / "GRACE_CalibratedRAG"
GRACE = REPO / "GRACE"
sys.path.insert(0, str(GRACE / "shared/kaggle_workflow"))
from workflow_io import key, write_json  # noqa: E402

ARM = "CB-df-gated"
DATASETS = ("devign", "reveal")
SEED = 42


def best_mcc_tau(y: np.ndarray, s: np.ndarray) -> Tuple[float, float, float]:
    best_mcc, best_tau = -1.0, 0.5
    for k in range(1, 100):
        tau = k / 100.0
        m = float(matthews_corrcoef(y, (s >= tau).astype(np.int8)))
        if m > best_mcc:
            best_mcc, best_tau = m, tau
    f1 = float(f1_score(y, (s >= best_tau).astype(np.int8), zero_division=0))
    return best_mcc, best_tau, f1


def main() -> None:
    labels_df = pd.read_parquet(GRACE / "output/frozen_inputs/inputs.parquet")
    labels_df["id"] = labels_df["id"].astype(str)
    p0_val = json.loads((CALRAG / "full_validation/output/full_val_evaluation.json").read_text(encoding="utf-8"))["datasets"]

    eval_out: Dict[str, Any] = {"datasets": {}}
    runtime_sha = hashlib.sha256(
        (GRACE / "shared/kaggle_workflow/inference_runtime_lock.json").read_bytes()
    ).hexdigest()
    thresholds_out: Dict[str, Any] = {
        "schema": "grace_calrag_thresholds_v1",
        "runtime_sha256": runtime_sha,
        "thresholds": {},
    }

    for ds in DATASETS:
        sub = labels_df[(labels_df["dataset"] == ds) & (labels_df["split"] == "validation")].sort_values("id")
        ids = list(sub["id"])
        y = sub["target_label"].to_numpy(np.int8)

        rec_path = FV_DIR / f"results/{ARM}/{ds}/output/seed_{SEED}/{ds}/validation/records.jsonl"
        recs = {str(r["id"]): r for r in map(json.loads, rec_path.open(encoding="utf-8"))}
        assert set(recs.keys()) == set(ids), f"Incomplete records for {ARM}/{ds}"
        s = np.array([float(recs[i]["s"]) for i in ids])

        mcc, tau, f1 = best_mcc_tau(y, s)
        thresholds_out["thresholds"][key(ds, ARM, SEED)] = {
            "tau": tau,
            "policy": "argmax_mcc_validation",
            "val_mcc": mcc,
        }

        auroc = float(roc_auc_score(y, s))
        ap = float(average_precision_score(y, s))
        p0_metrics = p0_val[ds]["arms"]["P0-df"]

        eval_out["datasets"][ds] = {
            "n_val": len(ids),
            "n_pos": int(y.sum()),
            "CB-df-gated": {
                "auroc": auroc,
                "ap": ap,
                "val_max_mcc": mcc,
                "val_tau": tau,
                "f1_at_val_tau": f1,
            },
            "P0-df": p0_metrics,
            "delta_vs_P0-df": {
                "auroc": auroc - p0_metrics["auroc"],
                "ap": ap - p0_metrics["ap"],
                "val_max_mcc": mcc - p0_metrics["val_max_mcc"],
            },
        }

    write_json(FV_DIR / "output/cb_full_val_evaluation.json", eval_out)
    write_json(FV_DIR / "output/thresholds_cb.json", thresholds_out)
    print(json.dumps(eval_out, indent=2))


if __name__ == "__main__":
    main()
