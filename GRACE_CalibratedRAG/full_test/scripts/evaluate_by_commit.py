#!/usr/bin/env python3
"""P0-df, CB-df-gated and the Chapter 3 arms on Devign test functions from commits unseen in train.

The official Devign split is random by function, not by commit: 1,777 of the 2,732 test functions belong to a
commit that also has functions in the train split. Both P0-df and CB-df-gated retrieve their demonstration from
train (P0-df: the GRACE donor; CB-df-gated: a clean vulnerability-fix pair mined from train), so a test function
may be shown a demonstration from its own commit. This script repeats the Full Test comparison on four subsets of
the Devign test split:

    all            every test function (reproduces full_test_evaluation.json / cb_full_test_evaluation.json)
    unseen_train   test functions whose commit_id does not occur in the frozen train manifest   (main check)
    unseen_trval   test functions whose commit_id occurs in neither train nor validation        (stricter: the
                   thresholds were locked on validation)
    seen_train     the complement of unseen_train

Every system keeps the threshold locked on validation; nothing is re-tuned on test. Deltas use the paired group
bootstrap of compute_arm_deltas.py (5,000 draws, seed 20261117, groups = commit) on each subset. It also counts how
often the demonstration in the prompt comes from the target's own commit. ReVeal is not checkable: its manifests
carry no commit_id. Only frozen predictions are read; the LLM is not called.

Run from the repository root:
    python GRACE_CalibratedRAG/full_test/scripts/evaluate_by_commit.py
Writes GRACE_CalibratedRAG/full_test/output/by_commit_evaluation.json
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import average_precision_score, matthews_corrcoef, roc_auc_score

FT_DIR = Path(__file__).resolve().parents[1]
CALRAG = FT_DIR.parent
REPO = CALRAG.parent
GRACE = REPO / "GRACE"
sys.path.insert(0, str(GRACE / "benchmarking"))
import compute_arm_deltas as cad  # noqa: E402

DS = "devign"
FREEZE = GRACE / "output/research_freeze_20261101" / DS
NOCPG_RECS = GRACE / "B2s/B2-nocpg/kaggle_test_output/devign/b2_nocpg_devign_test/devign/test/records.jsonl"
NOCPG_TAU = GRACE / "B2s/B2-nocpg/validation_outputs/devign/b2_nocpg_devign_validation/devign/validation/thresholds.json"
CB_RECS = CALRAG / "clean_contrastive_df/full_test/results/CB-df-gated/devign/output/seed_42/devign/test/records.jsonl"
CB_PROMPTS = CALRAG / "clean_contrastive_df/full_test/prompts/CB-df-gated/devign/test/prompts.jsonl"
P0_RECS = FT_DIR / "results/P0-df/devign/output/seed_42/devign/test/records.jsonl"
GATE_MARKER = "minimal security patch"
SYSTEMS = ("CB-df-gated", "P0-df", "B2", "B2-nocpg", "B1", "B0")
PAIRS = [("CB-df-gated", b) for b in SYSTEMS[1:]] + [("P0-df", b) for b in SYSTEMS[2:]]
SUBSETS = ("all", "unseen_train", "unseen_trval", "seen_train")
METRICS = ("AP", "AUROC", "MCC")


def jsonl(path: Path) -> list[dict]:
    with path.open(encoding="utf-8") as f:
        return [json.loads(line) for line in f]


def point(y, s, tau) -> dict:
    return {"AP": float(average_precision_score(y, s)), "AUROC": float(roc_auc_score(y, s)),
            "MCC": float(matthews_corrcoef(y, (s >= tau).astype(np.int8)))}


def main() -> None:
    commit = {r["id"]: r["commit_id"] for sp in ("train", "validation", "test") for r in jsonl(FREEZE / f"{sp}_manifest.jsonl")}
    train_commits = {r["commit_id"] for r in jsonl(FREEZE / "train_manifest.jsonl")}
    val_commits = {r["commit_id"] for r in jsonl(FREEZE / "validation_manifest.jsonl")}

    lab = pd.read_parquet(GRACE / "output/frozen_inputs/inputs.parquet")
    lab["id"] = lab["id"].astype(str)
    truth = lab[(lab.dataset == DS) & (lab.split == "test")].sort_values("id")
    ids = list(truth["id"])
    y = truth["target_label"].to_numpy(np.int8)
    groups = np.array([commit[i] for i in ids])

    bench = json.loads((GRACE / "benchmarking/output/benchmark_results.json").read_text(encoding="utf-8"))
    S, T = {}, {}
    for arm in ("B0", "B1", "B2"):
        table, meta = cad.load_scores(bench, arm, 42, DS)
        S[arm], T[arm] = np.array([table[i] for i in ids]), float(meta["threshold"])
    nc = {str(r["id"]): float(r["s"]) for r in jsonl(NOCPG_RECS)}
    S["B2-nocpg"], T["B2-nocpg"] = np.array([nc[i] for i in ids]), float(json.loads(NOCPG_TAU.read_text())["tau"])
    cb = {str(r["id"]): r for r in jsonl(CB_RECS)}
    p0 = {str(r["id"]): r for r in jsonl(P0_RECS)}
    for name, recs in (("CB-df-gated", cb), ("P0-df", p0)):
        S[name] = np.array([float(recs[i]["s"]) for i in ids])
        T[name] = float(recs[ids[0]]["tau"])
        pred = np.array([int(recs[i]["pred_locked"]) for i in ids])
        assert np.array_equal(pred, (S[name] >= T[name]).astype(int)), name

    prompts = {str(r["id"]): r["prompt"] for r in jsonl(CB_PROMPTS)}
    gate = np.array([GATE_MARKER in prompts[i] for i in ids])
    same_commit_p0 = np.array([commit.get(p0[i]["demo_ids"][0]) == commit[i] for i in ids])
    same_commit_cb = np.array([commit.get(cb[i]["demo_ids"][0]) == commit[i] for i in ids])

    masks = {"all": np.ones(len(ids), bool),
             "unseen_train": np.array([c not in train_commits for c in groups]),
             "unseen_trval": np.array([c not in train_commits and c not in val_commits for c in groups])}
    masks["seen_train"] = ~masks["unseen_train"]

    out = {"dataset": DS, "bootstrap": {"draws": cad.DRAWS, "seed": cad.SEED, "groups": "commit_id"},
           "thresholds_locked_on_validation": T, "subsets": {}}
    for name in SUBSETS:
        m = masks[name]
        ym, gm = y[m], groups[m]
        res = {"n": int(m.sum()), "n_pos": int(ym.sum()), "n_commits": int(len(np.unique(gm))),
               "gate_open": int(gate[m].sum()),
               "demo_same_commit_P0-df": int(same_commit_p0[m].sum()),
               "demo_same_commit_CB-df-gated": int(same_commit_cb[m].sum()),
               "demo_same_commit_CB-df-gated_gate_open": int((same_commit_cb & gate)[m].sum()),
               "point": {k: point(ym, S[k][m], T[k]) for k in SYSTEMS}}
        boot = {k: {mt: [] for mt in METRICS} for k in SYSTEMS}
        for w in cad.group_draws(gm, cad.DRAWS, cad.SEED):
            ix = np.repeat(np.arange(len(w)), w)
            if np.unique(ym[ix]).size < 2:
                continue
            for k in SYSTEMS:
                pm = point(ym[ix], S[k][m][ix], T[k])
                for mt in METRICS:
                    boot[k][mt].append(pm[mt])
        res["n_valid_draws"] = len(boot[SYSTEMS[0]]["AUROC"])
        res["deltas"] = {}
        for a, b in PAIRS:
            res["deltas"][f"{a} - {b}"] = {}
            for mt in METRICS:
                d = np.asarray(boot[a][mt]) - np.asarray(boot[b][mt])
                res["deltas"][f"{a} - {b}"][mt] = {
                    "delta": res["point"][a][mt] - res["point"][b][mt],
                    "ci95_low": float(np.percentile(d, 2.5)), "ci95_high": float(np.percentile(d, 97.5))}
        out["subsets"][name] = res

    dst = FT_DIR / "output/by_commit_evaluation.json"
    dst.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {dst}")


if __name__ == "__main__":
    main()
