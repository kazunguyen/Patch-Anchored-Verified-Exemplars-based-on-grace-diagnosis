#!/usr/bin/env python3
"""Evaluate Full Validation (2,732 Devign + 2,273 ReVeal) for P0-df and P0-df-flip,
and lock argmax-MCC thresholds into thresholds_calrag.json.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any, Dict, Tuple

import numpy as np
import pandas as pd
from sklearn.metrics import average_precision_score, f1_score, matthews_corrcoef, roc_auc_score

FV_DIR = Path(__file__).resolve().parents[1]
REPO = FV_DIR.parents[1]
GRACE = REPO / "GRACE"
sys.path.insert(0, str(GRACE / "shared/kaggle_workflow"))
from workflow_io import key, write_json  # noqa: E402

ARMS = ("P0-df", "P0-df-flip")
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

    eval_out: Dict[str, Any] = {"datasets": {}}
    thresholds_out: Dict[str, Any] = {
        "schema": "grace_calrag_thresholds_v1",
        "runtime_sha256": (GRACE / "shared/kaggle_workflow/inference_runtime_lock.json").read_bytes(),
        "thresholds": {},
    }
    import hashlib
    thresholds_out["runtime_sha256"] = hashlib.sha256(thresholds_out["runtime_sha256"]).hexdigest()

    for ds in DATASETS:
        sub = labels_df[(labels_df["dataset"] == ds) & (labels_df["split"] == "validation")].sort_values("id")
        ids = list(sub["id"])
        y = sub["target_label"].to_numpy(np.int8)
        bank = {
            str(r["id"]): int(r["target"])
            for r in map(json.loads, (GRACE / f"output/local_full/donor_bank/{ds}_new_bank.jsonl").open(encoding="utf-8"))
        }

        ds_res: Dict[str, Any] = {"n_val": len(ids), "n_pos": int(y.sum()), "arms": {}}
        p0_tau = None
        for arm in ARMS:
            rec_path = FV_DIR / f"results/{arm}/{ds}/output/seed_{SEED}/{ds}/validation/records.jsonl"
            recs = {str(r["id"]): r for r in map(json.loads, rec_path.open(encoding="utf-8")) if True}
            assert set(recs.keys()) == set(ids), f"Incomplete records for {arm}/{ds}"
            s = np.array([float(recs[i]["s"]) for i in ids])
            z = np.array([float(recs[i]["logprob_1"] - recs[i]["logprob_0"]) for i in ids])
            dl = np.array([bank[str(recs[i]["demo_ids"][0])] for i in ids], dtype=np.int8)
            shown = (1 - dl) if arm == "P0-df-flip" else dl
            dz = float(z[shown == 1].mean() - z[shown == 0].mean())

            mcc, tau, f1 = best_mcc_tau(y, s)
            if arm == "P0-df":
                p0_tau = tau
                thresholds_out["thresholds"][key(ds, arm, SEED)] = {
                    "tau": tau,
                    "policy": "argmax_mcc_validation",
                    "val_mcc": mcc,
                }
            else:
                assert p0_tau is not None
                thresholds_out["thresholds"][key(ds, arm, SEED)] = {
                    "tau": p0_tau,
                    "policy": "inherit_from:P0-df",
                    "val_mcc_at_inherited_tau": float(matthews_corrcoef(y, (s >= p0_tau).astype(np.int8))),
                }

            ds_res["arms"][arm] = {
                "auroc": float(roc_auc_score(y, s)),
                "ap": float(average_precision_score(y, s)),
                "val_max_mcc": mcc,
                "val_tau": tau,
                "f1_at_val_tau": f1,
                "delta_z_shown": dz,
                "mean_z_shown_1": float(z[shown == 1].mean()),
                "mean_z_shown_0": float(z[shown == 0].mean()),
            }
        eval_out["datasets"][ds] = ds_res

    write_json(FV_DIR / "output/full_val_evaluation.json", eval_out)
    write_json(FV_DIR / "output/thresholds_calrag.json", thresholds_out)
    print(json.dumps(eval_out, ensure_ascii=False, indent=2))
    print("Locked thresholds:", json.dumps(thresholds_out["thresholds"], ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
