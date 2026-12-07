#!/usr/bin/env python3
"""Render Context-First prompts + Null-Prompt Calibration rows for the 5 Pilot arms:
P0-df, P1-rule, P2-rule-diff, P3-rule-rand, P4-rule-flip.

Zero 'label' fields are ever written to prompts.jsonl.
Every prompt is verified < 8192 - 64 tokens using the locked offline Qwen3-Coder tokenizer.
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional

import numpy as np

os.environ["HF_HUB_OFFLINE"] = "1"

PILOT_DIR = Path(__file__).resolve().parents[1]
REPO = PILOT_DIR.parents[1]
CALRAG = REPO / "GRACE_CalibratedRAG"
GRACE = REPO / "GRACE"

sys.path[:0] = [
    str(GRACE / "shared/diagnostic_kit/src"),
    str(GRACE / "shared/kaggle_workflow"),
    str(CALRAG / "rule_rag"),
]
from grace_diag.probes import ANSWER, LABEL_WORD, QUESTION, ROLE, stable_seed  # noqa: E402
from grace_diag.token_budget import TokenCounter  # noqa: E402
from retriever import RuleRetriever, compute_whitening, l2_norm  # noqa: E402
from workflow_io import text_hash  # noqa: E402

TOKENIZER_REPO = "Qwen/Qwen3-Coder-30B-A3B-Instruct"
TOKENIZER_REV = "b2cff646eb4bb1d68355c01b18ae02e7cf42d120"
MAX_CTX = 8192
RESERVE = 64

NEUTRAL_FUNCTIONS = [
    "int get_default_port(void) {\n    return 8080;\n}",
    "int add_bounded(int a, int b) {\n    if (a > 1000 || b > 1000 || a < 0 || b < 0) return -1;\n    return a + b;\n}",
    "struct pair_val { int x; int y; };\nstruct pair_val make_pair_val(int x, int y) {\n    struct pair_val p = {0, 0};\n    p.x = x;\n    p.y = y;\n    return p;\n}",
]

ARMS = ("P0-df", "P1-rule", "P2-rule-diff", "P3-rule-rand", "P4-rule-flip")


def format_rule_card(card: Dict[str, Any], include_diff: bool, flip_labels: bool) -> str:
    vuln_cond = card["vulnerable_condition"]
    safe_cond = card["safe_guard"]
    diff_txt = card["abstract_diff"]
    if flip_labels:
        vuln_cond, safe_cond = safe_cond, vuln_cond
        lines = []
        for ln in diff_txt.splitlines():
            if ln.startswith("- "):
                lines.append("+ " + ln[2:])
            elif ln.startswith("+ "):
                lines.append("- " + ln[2:])
            else:
                lines.append(ln)
        diff_txt = "\n".join(lines)

    parts = [
        f"Security Check Rule ({card['cwe_id']} - {card['pattern_title']}):",
        f"- Risk trigger: {card['risk_trigger']}",
        f"- Vulnerable (1) if: {vuln_cond}",
        f"- Non-vulnerable (0) if: {safe_cond}",
    ]
    if include_diff:
        parts.append(f"- Minimal Contrast (Before -> After):\n```c\n{diff_txt}\n```")
    return "\n".join(parts)


def assemble_prompt(reference_block: Optional[str], target_code: str, counter: TokenCounter) -> str:
    fit = counter.fit(target_code.strip(), 3000, marker="\n/* [TRUNCATED TARGET] */")
    parts = [ROLE]
    if reference_block:
        parts.append(reference_block)
    parts.append("Target C/C++ function to audit:\n" + fit.text)
    parts.append(QUESTION)
    parts.append(ANSWER)
    prompt = "\n\n".join(parts)
    n_tok = counter.count_chat(prompt)
    if n_tok + RESERVE > MAX_CTX:
        raise ValueError(f"Prompt exceeds budget: {n_tok} + {RESERVE} > {MAX_CTX}")
    return prompt


def main() -> None:
    counter = TokenCounter(TOKENIZER_REPO, revision=TOKENIZER_REV)
    assert not counter.approx and counter.tok.chat_template

    pilot_manifest = json.loads((PILOT_DIR / "output/pilot_manifest.json").read_text(encoding="utf-8"))
    retrieval_meta: Dict[str, Any] = {"datasets": {}}
    counts_summary: Dict[str, Any] = {}

    for ds in ("devign", "reveal"):
        pilot_ids: List[str] = pilot_manifest["datasets"][ds]["ids"]
        raw_funcs = {
            str(r["id"]): r["func"]
            for r in map(json.loads, (GRACE / f"output/research_freeze_20261101/{ds}/validation_raw.jsonl").open(encoding="utf-8"))
        }
        donor_bank = {
            str(r["id"]): {"func": r["func"], "target": int(r["target"])}
            for r in map(json.loads, (GRACE / f"output/local_full/donor_bank/{ds}_new_bank.jsonl").open(encoding="utf-8"))
        }
        b2_recs = {
            str(r["id"]): r
            for r in map(json.loads, (GRACE / f"history/{ds}/validation/B2/42/records.jsonl").open(encoding="utf-8"))
        }

        # Load train-fitted whitened embeddings + rule bank
        rule_bank = json.loads((CALRAG / f"rule_rag/output/{ds}_rule_bank.json").read_text(encoding="utf-8"))
        tr_man = json.loads((GRACE / f"output/local_full/{ds}/embedding_cache/train/manifest.json").read_text(encoding="utf-8"))
        va_man = json.loads((GRACE / f"output/local_full/{ds}/embedding_cache/validation/manifest.json").read_text(encoding="utf-8"))
        tr_vecs = np.load(GRACE / f"output/local_full/{ds}/embedding_cache/train/vectors.npy")
        va_vecs = np.load(GRACE / f"output/local_full/{ds}/embedding_cache/validation/vectors.npy")

        mu, W = compute_whitening(tr_vecs, dim=256)
        tr_w = l2_norm((tr_vecs - mu) @ W)
        va_w = l2_norm((va_vecs - mu) @ W)

        tr_id_to_vec = {str(r["id"]): tr_w[idx] for idx, r in enumerate(tr_man["rows"])}
        va_id_to_vec = {str(r["id"]): va_w[idx] for idx, r in enumerate(va_man["rows"])}

        retriever = RuleRetriever(rule_bank, tr_id_to_vec, alpha=0.60, tau_match=0.45)

        ds_ret_meta: Dict[str, Any] = {}
        retrieved_by_id: Dict[str, Dict[str, Any]] = {}
        rand_by_id: Dict[str, Dict[str, Any]] = {}
        rules_list = rule_bank["rules"]

        for uid in pilot_ids:
            ret = retriever.retrieve(raw_funcs[uid], va_id_to_vec[uid])
            retrieved_by_id[uid] = ret
            r_idx = stable_seed(uid, 42) % len(rules_list)
            rand_card = rules_list[r_idx]
            rand_by_id[uid] = rand_card
            ds_ret_meta[uid] = {
                "retrieved_rule_id": "none" if ret["abstain"] else ret["rule"]["rule_id"],
                "abstain": ret["abstain"],
                "score_total": ret["score_total"],
                "score_mech": ret["score_mech"],
                "score_sem": ret["score_sem"],
                "rand_rule_id": rand_card["rule_id"],
            }
        retrieval_meta["datasets"][ds] = ds_ret_meta

        for arm in ARMS:
            out_path = PILOT_DIR / "prompts" / arm / ds / "pilot" / "prompts.jsonl"
            out_path.parent.mkdir(parents=True, exist_ok=True)
            rows_out: List[Dict[str, Any]] = []

            for uid in pilot_ids:
                if arm == "P0-df":
                    did = str(b2_recs[uid]["demo_ids"][0])
                    d = donor_bank[did]
                    dfit = counter.fit(d["func"].strip(), 1500)
                    ref = f"The following is a related example, and it is {LABEL_WORD[d['target']]}.\n{dfit.text}"
                    demo_ids = [did]
                elif arm == "P1-rule":
                    ret = retrieved_by_id[uid]
                    ref = None if ret["abstain"] else format_rule_card(ret["rule"], include_diff=False, flip_labels=False)
                    demo_ids = [] if ret["abstain"] else [ret["rule"]["rule_id"]]
                elif arm == "P2-rule-diff":
                    ret = retrieved_by_id[uid]
                    ref = None if ret["abstain"] else format_rule_card(ret["rule"], include_diff=True, flip_labels=False)
                    demo_ids = [] if ret["abstain"] else [ret["rule"]["rule_id"]]
                elif arm == "P3-rule-rand":
                    rc = rand_by_id[uid]
                    ref = format_rule_card(rc, include_diff=True, flip_labels=False)
                    demo_ids = [rc["rule_id"]]
                elif arm == "P4-rule-flip":
                    ret = retrieved_by_id[uid]
                    ref = None if ret["abstain"] else format_rule_card(ret["rule"], include_diff=True, flip_labels=True)
                    demo_ids = [] if ret["abstain"] else [ret["rule"]["rule_id"]]
                else:
                    raise ValueError(arm)

                prompt = assemble_prompt(ref, raw_funcs[uid], counter)
                rows_out.append({
                    "id": uid,
                    "prompt": prompt,
                    "prompt_sha256": text_hash(prompt),
                    "demo_ids": demo_ids,
                })

            # Append Null-Prompt Calibration rows for rule-based arms
            if arm != "P0-df":
                inc_diff = arm in ("P2-rule-diff", "P3-rule-rand", "P4-rule-flip")
                flip_lbl = arm == "P4-rule-flip"
                for m, neutral_code in enumerate(NEUTRAL_FUNCTIONS):
                    p_none = assemble_prompt(None, neutral_code, counter)
                    rows_out.append({
                        "id": f"null:{ds}:none:u{m}",
                        "prompt": p_none,
                        "prompt_sha256": text_hash(p_none),
                        "demo_ids": [],
                    })
                    for card in rules_list:
                        ref = format_rule_card(card, include_diff=inc_diff, flip_labels=flip_lbl)
                        p_rule = assemble_prompt(ref, neutral_code, counter)
                        rows_out.append({
                            "id": f"null:{ds}:{card['rule_id']}:u{m}",
                            "prompt": p_rule,
                            "prompt_sha256": text_hash(p_rule),
                            "demo_ids": [card["rule_id"]],
                        })

            with out_path.open("w", encoding="utf-8", newline="\n") as f:
                for r in rows_out:
                    assert "label" not in r
                    f.write(json.dumps(r, ensure_ascii=False, allow_nan=False) + "\n")
            counts_summary[f"{arm}/{ds}"] = len(rows_out)

    (PILOT_DIR / "output/pilot_retrieval_metadata.json").write_text(
        json.dumps(retrieval_meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    (PILOT_DIR / "output/pilot_prompt_counts.json").write_text(
        json.dumps(counts_summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(counts_summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
