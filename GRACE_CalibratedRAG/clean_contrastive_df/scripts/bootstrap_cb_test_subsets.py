#!/usr/bin/env python3
"""Paired group-bootstrap (5,000 draws, seed 20261117) of CB-df-gated vs P0-df on the Full Test split,
restricted to the gate-open subset (prompt carries the clean contrastive block, i.e. cos >= 0.25) and the
fallback subset (prompt carries the P0-df demonstration). Thresholds are the locked ones, so MCC/F1 use
each configuration's own tau. Usage: python bootstrap_cb_test_subsets.py
Output: clean_contrastive_df/full_test/output/cb_full_test_subset_bootstrap.json
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import average_precision_score, f1_score, matthews_corrcoef, roc_auc_score

CB_DIR = Path(__file__).resolve().parents[1]
CALRAG = CB_DIR.parent
GRACE = CALRAG.parent / "GRACE"
DRAWS, SEED = 5000, 20261117
MARKER = "minimal security patch"


def recs(p: Path) -> dict:
    return {str(r["id"]): r for r in map(json.loads, p.open(encoding="utf-8"))}


def metrics(y, s, pred) -> dict:
    return {"AUROC": float(roc_auc_score(y, s)), "AP": float(average_precision_score(y, s)),
            "MCC": float(matthews_corrcoef(y, pred)), "F1": float(f1_score(y, pred, zero_division=0))}


def main() -> None:
    lab = pd.read_parquet(GRACE / "output/frozen_inputs/inputs.parquet")
    lab["id"] = lab["id"].astype(str)
    out = {"bootstrap": {"draws": DRAWS, "seed": SEED}, "datasets": {}}
    for ds in ("devign", "reveal"):
        truth = lab[(lab.dataset == ds) & (lab.split == "test")].sort_values("id")
        ids = list(truth["id"])
        y = truth["target_label"].to_numpy(np.int8)
        g = truth["group_id"].astype(str).to_numpy()
        cb = recs(CB_DIR / f"full_test/results/CB-df-gated/{ds}/output/seed_42/{ds}/test/records.jsonl")
        p0 = recs(CALRAG / f"full_test/results/P0-df/{ds}/output/seed_42/{ds}/test/records.jsonl")
        prompts = {str(r["id"]): r["prompt"] for r in map(json.loads, (
            CB_DIR / f"full_test/prompts/CB-df-gated/{ds}/test/prompts.jsonl").open(encoding="utf-8"))}
        gate = np.array([MARKER in prompts[i] for i in ids])
        same_demo = np.array([cb[i]["demo_ids"] == p0[i]["demo_ids"] for i in ids])
        S = {"CB-df-gated": np.array([float(cb[i]["s"]) for i in ids]),
             "P0-df": np.array([float(p0[i]["s"]) for i in ids])}
        P = {"CB-df-gated": np.array([int(cb[i]["pred_locked"]) for i in ids]),
             "P0-df": np.array([int(p0[i]["pred_locked"]) for i in ids])}
        res = {"n": len(ids), "n_gate_open": int(gate.sum()),
               "n_gate_open_same_demo_id": int((gate & same_demo).sum()),
               "fallback_scores_identical": bool(np.allclose(S["CB-df-gated"][~gate], S["P0-df"][~gate])),
               "subsets": {}}
        rng = np.random.default_rng(SEED)
        for name, mask in (("gate_open", gate), ("fallback", ~gate)):
            ys, gs = y[mask], g[mask]
            point = {a: metrics(ys, S[a][mask], P[a][mask]) for a in S}
            ug = np.unique(gs)
            idx = {k: np.where(gs == k)[0] for k in ug}
            diffs = {m: [] for m in ("AUROC", "AP", "MCC", "F1")}
            for _ in range(DRAWS):
                ii = np.concatenate([idx[k] for k in rng.choice(ug, len(ug))])
                if ys[ii].min() == ys[ii].max():
                    continue
                a = metrics(ys[ii], S["CB-df-gated"][mask][ii], P["CB-df-gated"][mask][ii])
                b = metrics(ys[ii], S["P0-df"][mask][ii], P["P0-df"][mask][ii])
                for m in diffs:
                    diffs[m].append(a[m] - b[m])
            res["subsets"][name] = {
                "n": int(mask.sum()), "n_pos": int(ys.sum()), "n_groups": int(len(ug)), "point": point,
                "delta_CB_minus_P0": {m: {"delta": point["CB-df-gated"][m] - point["P0-df"][m],
                                          "ci95_low": float(np.percentile(v, 2.5)),
                                          "ci95_high": float(np.percentile(v, 97.5)),
                                          "n_valid_draws": len(v)} for m, v in diffs.items()}}
        out["datasets"][ds] = res
    dst = CB_DIR / "full_test/output/cb_full_test_subset_bootstrap.json"
    dst.write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(out, indent=1)[:6000])


if __name__ == "__main__":
    main()
