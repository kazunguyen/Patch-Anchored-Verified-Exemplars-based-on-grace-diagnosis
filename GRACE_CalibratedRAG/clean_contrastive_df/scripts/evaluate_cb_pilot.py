#!/usr/bin/env python3
"""Evaluate Clean-B3-df Pilot arms (CB-df, CB-df-diff, CB-df-gated) on the 500+500
Pilot split and compare directly against P0-df and frozen GRACE baselines.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict

import numpy as np
import pandas as pd
from sklearn.metrics import average_precision_score, f1_score, matthews_corrcoef, roc_auc_score

CB_DIR = Path(__file__).resolve().parents[1]
REPO = CB_DIR.parents[1]
CALRAG = REPO / "GRACE_CalibratedRAG"
GRACE = REPO / "GRACE"

ARMS = ("CB-df", "CB-df-diff", "CB-df-gated")


def metrics(y: np.ndarray, s: np.ndarray) -> Dict[str, float]:
    best_mcc, best_tau = -1.0, 0.5
    for k in range(1, 100):
        tau = k / 100.0
        m = float(matthews_corrcoef(y, (s >= tau).astype(np.int8)))
        if m > best_mcc:
            best_mcc, best_tau = m, tau
    return {
        "auroc": float(roc_auc_score(y, s)),
        "ap": float(average_precision_score(y, s)),
        "mcc": best_mcc,
        "f1": float(f1_score(y, (s >= best_tau).astype(np.int8), zero_division=0)),
        "best_tau": best_tau,
    }


def main() -> None:
    pilot_manifest = json.loads((CALRAG / "pilot/output/pilot_manifest.json").read_text(encoding="utf-8"))
    frozen_base = json.loads((CALRAG / "pilot/output/pilot_frozen_baselines.json").read_text(encoding="utf-8"))
    pilot_eval = json.loads((CALRAG / "pilot/output/pilot_evaluation_report.json").read_text(encoding="utf-8"))
    labels_df = pd.read_parquet(GRACE / "output/frozen_inputs/inputs.parquet")
    labels_df["id"] = labels_df["id"].astype(str)

    report: Dict[str, Any] = {"datasets": {}}
    for ds in ("devign", "reveal"):
        ids = pilot_manifest["datasets"][ds]["ids"]
        y = labels_df[(labels_df["dataset"] == ds) & (labels_df["split"] == "validation")].set_index("id").loc[ids]["target_label"].to_numpy(np.int8)

        ds_out: Dict[str, Any] = {
            "baselines": {
                "B0": frozen_base["datasets"][ds]["B0"],
                "B2": frozen_base["datasets"][ds]["B2"],
                "B2-nocpg": frozen_base["datasets"][ds]["B2-nocpg"],
                "B3": frozen_base["datasets"][ds]["B3"],
                "P0-df": pilot_eval["arms"]["P0-df"][ds]["raw"],
            },
            "clean_b3_df_arms": {},
        }
        for arm in ARMS:
            rec_path = CB_DIR / f"results/{arm}/output/seed_42/{ds}/pilot/records.jsonl"
            recs = {str(r["id"]): r for r in map(json.loads, rec_path.open(encoding="utf-8"))}
            assert set(recs.keys()) == set(ids), f"Incomplete {arm}/{ds}"
            s = np.array([float(recs[i]["s"]) for i in ids])
            ds_out["clean_b3_df_arms"][arm] = metrics(y, s)
        report["datasets"][ds] = ds_out

    out_path = CB_DIR / "output/cb_pilot_evaluation.json"
    out_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
