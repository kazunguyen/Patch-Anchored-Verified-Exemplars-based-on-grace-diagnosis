#!/usr/bin/env python3
"""ReVeal counterpart of evaluate_by_commit.py.

ReVeal carries no commit_id and no file group for train, so the commit split of evaluate_by_commit.py cannot be
repeated. The closest check uses the near-duplicate flag of the research freeze (GRACE/freeze_research_data.py):
a test function is `near_train` when some original train function has token-3gram Jaccard >= 0.9 with it. This
script compares the systems of the Full Test on the test functions that are not near-duplicates of train, with
locked thresholds and the paired group bootstrap (5,000 draws, seed 20261117, groups = file, as in Chapter 3).

Run from the repository root:
    python GRACE_CalibratedRAG/full_test/scripts/evaluate_reveal_near_train.py
Writes GRACE_CalibratedRAG/full_test/output/reveal_near_train_evaluation.json
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import evaluate_by_commit as ebc  # noqa: E402

DS = "reveal"
FREEZE = ebc.GRACE / "output/research_freeze_20261101" / DS
NOCPG_RECS = ebc.GRACE / "B2s/B2-nocpg/kaggle_test_output/reveal/b2_nocpg_reveal_test/reveal/test/records.jsonl"
NOCPG_TAU = ebc.GRACE / "B2s/B2-nocpg/validation_outputs/reveal/b2_nocpg_reveal_validation/reveal/validation/thresholds.json"
CB_RECS = ebc.CALRAG / "clean_contrastive_df/full_test/results/CB-df-gated/reveal/output/seed_42/reveal/test/records.jsonl"
CB_PROMPTS = ebc.CALRAG / "clean_contrastive_df/full_test/prompts/CB-df-gated/reveal/test/prompts.jsonl"
P0_RECS = ebc.FT_DIR / "results/P0-df/reveal/output/seed_42/reveal/test/records.jsonl"
SUBSETS = ("all", "not_near_train", "near_train")


def main() -> None:
    near = {r["id"]: bool(r["near_train"]) for r in ebc.jsonl(FREEZE / "test_manifest.jsonl")}
    lab = pd.read_parquet(ebc.GRACE / "output/frozen_inputs/inputs.parquet")
    lab["id"] = lab["id"].astype(str)
    truth = lab[(lab.dataset == DS) & (lab.split == "test")].sort_values("id")
    ids = list(truth["id"])
    y = truth["target_label"].to_numpy(np.int8)
    groups = truth["group_id"].astype(str).to_numpy()

    bench = json.loads((ebc.GRACE / "benchmarking/output/benchmark_results.json").read_text(encoding="utf-8"))
    S, T = {}, {}
    for arm in ("B0", "B1", "B2"):
        table, meta = ebc.cad.load_scores(bench, arm, 42, DS)
        S[arm], T[arm] = np.array([table[i] for i in ids]), float(meta["threshold"])
    nc = {str(r["id"]): float(r["s"]) for r in ebc.jsonl(NOCPG_RECS)}
    S["B2-nocpg"], T["B2-nocpg"] = np.array([nc[i] for i in ids]), float(json.loads(NOCPG_TAU.read_text())["tau"])
    for name, path in (("CB-df-gated", CB_RECS), ("P0-df", P0_RECS)):
        recs = {str(r["id"]): r for r in ebc.jsonl(path)}
        S[name] = np.array([float(recs[i]["s"]) for i in ids])
        T[name] = float(recs[ids[0]]["tau"])
        assert np.array_equal(np.array([int(recs[i]["pred_locked"]) for i in ids]), (S[name] >= T[name]).astype(int))
    prompts = {str(r["id"]): r["prompt"] for r in ebc.jsonl(CB_PROMPTS)}
    gate = np.array([ebc.GATE_MARKER in prompts[i] for i in ids])

    nearm = np.array([near[i] for i in ids])
    masks = {"all": np.ones(len(ids), bool), "not_near_train": ~nearm, "near_train": nearm}
    out = {"dataset": DS, "bootstrap": {"draws": ebc.cad.DRAWS, "seed": ebc.cad.SEED, "groups": "file (group_id)"},
           "near_definition": "token-3gram Jaccard >= 0.9 with an original train function",
           "thresholds_locked_on_validation": T, "subsets": {}}
    for name in SUBSETS:
        m = masks[name]
        ym, gm = y[m], groups[m]
        res = {"n": int(m.sum()), "n_pos": int(ym.sum()), "n_groups": int(len(np.unique(gm))),
               "gate_open": int(gate[m].sum()), "gate_open_pos": int((gate & (y == 1))[m].sum()),
               "point": {k: ebc.point(ym, S[k][m], T[k]) for k in ebc.SYSTEMS}}
        boot = {k: {mt: [] for mt in ebc.METRICS} for k in ebc.SYSTEMS}
        for w in ebc.cad.group_draws(gm, ebc.cad.DRAWS, ebc.cad.SEED):
            ix = np.repeat(np.arange(len(w)), w)
            if np.unique(ym[ix]).size < 2:
                continue
            for k in ebc.SYSTEMS:
                pm = ebc.point(ym[ix], S[k][m][ix], T[k])
                for mt in ebc.METRICS:
                    boot[k][mt].append(pm[mt])
        res["n_valid_draws"] = len(boot[ebc.SYSTEMS[0]]["AUROC"])
        res["deltas"] = {}
        for a, b in ebc.PAIRS:
            res["deltas"][f"{a} - {b}"] = {}
            for mt in ebc.METRICS:
                d = np.asarray(boot[a][mt]) - np.asarray(boot[b][mt])
                res["deltas"][f"{a} - {b}"][mt] = {
                    "delta": res["point"][a][mt] - res["point"][b][mt],
                    "ci95_low": float(np.percentile(d, 2.5)), "ci95_high": float(np.percentile(d, 97.5))}
        out["subsets"][name] = res

    dst = ebc.FT_DIR / "output/reveal_near_train_evaluation.json"
    dst.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {dst}")


if __name__ == "__main__":
    main()
