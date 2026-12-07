#!/usr/bin/env python3
"""Verify CPU Risk-Signature Hybrid Retriever via Leave-One-Out on clean train pairs."""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List

import numpy as np

RULE_DIR = Path(__file__).resolve().parents[1]
REPO = RULE_DIR.parents[1]
GRACE = REPO / "GRACE"
OUT_DIR = RULE_DIR / "output"

sys.path.insert(0, str(RULE_DIR))
from retriever import RuleRetriever, compute_whitening, l2_norm  # noqa: E402


def eval_dataset(ds: str, pairs_path: Path, bank_path: Path) -> Dict[str, Any]:
    bank = json.loads(bank_path.read_text(encoding="utf-8"))
    pairs = [json.loads(l) for l in pairs_path.open(encoding="utf-8") if l.strip()]

    tr_man = json.loads((GRACE / f"output/local_full/{ds}/embedding_cache/train/manifest.json").read_text(encoding="utf-8"))
    tr_vecs = np.load(GRACE / f"output/local_full/{ds}/embedding_cache/train/vectors.npy")
    tr_ids = [str(r["id"]) for r in tr_man["rows"]]

    mu, W = compute_whitening(tr_vecs, dim=256)
    tr_w = l2_norm((tr_vecs - mu) @ W)
    id_to_vec = {tid: tr_w[idx] for idx, tid in enumerate(tr_ids)}

    summary: Dict[str, Any] = {"n_pairs": len(pairs), "n_rules": bank["n_rules"], "grid": []}
    for alpha in (0.60,):
        for tau in (0.25, 0.35, 0.45):
            ret = RuleRetriever(bank, id_to_vec, alpha=alpha, tau_match=tau)
            top1_hits = 0
            top3_hits = 0
            abstained = 0
            for p in pairs:
                vid = str(p["vulnerable_id"])
                qvec = id_to_vec[vid]
                res = ret.retrieve(p["before_code"], qvec, exclude_vid=vid)
                if res["abstain"]:
                    abstained += 1
                if res["best_vuln_category"] == p["vuln_category"]:
                    top1_hits += 1
                if p["vuln_category"] in res["top3_categories"]:
                    top3_hits += 1
            summary["grid"].append({
                "alpha": alpha,
                "tau_match": tau,
                "top1_cwe_recall_all": top1_hits / len(pairs),
                "top3_cwe_recall_all": top3_hits / len(pairs),
                "abstain_rate": abstained / len(pairs),
            })

    # Random baseline expected Top-1 recall
    cat_counts = Counter(p["vuln_category"] for p in pairs)
    rule_cats = Counter(r["vuln_category"] for r in bank["rules"])
    n_rules = len(bank["rules"])
    random_top1 = sum((cnt / len(pairs)) * (rule_cats[cat] / n_rules) for cat, cnt in cat_counts.items())
    summary["random_expected_top1"] = random_top1
    return summary


def main() -> None:
    report = {
        "devign": eval_dataset(
            "devign",
            REPO / "GRACE_CalibratedRAG/devign_pair_cleaning/output/clean_devign_pairs.jsonl",
            OUT_DIR / "devign_rule_bank.json",
        ),
        "reveal": eval_dataset(
            "reveal",
            REPO / "GRACE_CalibratedRAG/reveal_pair_cleaning/output/clean_reveal_pairs.jsonl",
            OUT_DIR / "reveal_rule_bank.json",
        ),
    }
    (OUT_DIR / "retriever_loo_metrics.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
