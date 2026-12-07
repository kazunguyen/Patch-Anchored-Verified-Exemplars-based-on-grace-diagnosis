#!/usr/bin/env python3
"""Step 3 (Devign): Apply adversarial structural checks on Stage 2 reviewed pairs,
build clean/borderline/rejected outputs, reconcile 91 accepted_devign.jsonl pairs,
and enforce Zero-Defect Gate invariants.
"""
from __future__ import annotations

import hashlib
import json
import re
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List, Tuple

REPO_ROOT = Path(__file__).resolve().parents[3]
CLEAN_ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = CLEAN_ROOT / "output"

BANK_PATH = REPO_ROOT / "GRACE/output/local_full/donor_bank/devign_new_bank.jsonl"
FREEZE_DIR = REPO_ROOT / "GRACE/output/research_freeze_20261101/devign"
OLD_ACCEPTED_PATH = REPO_ROOT / "GRACE/B3v2/evidence/pairs/accepted_devign.jsonl"

CATEGORY_TO_CWE = {
    "bounds_check": "CWE-125/787",
    "off_by_one_boundary": "CWE-193",
    "buffer_size_or_unsafe_copy": "CWE-119/120/131",
    "null_pointer_dereference": "CWE-476",
    "integer_overflow_signedness": "CWE-190/195/681",
    "use_after_free_double_free": "CWE-416/415",
    "memory_resource_leak": "CWE-401/772",
    "uninitialized_memory": "CWE-457/908",
    "infinite_loop_resource_exhaustion": "CWE-835/400",
    "error_return_check": "CWE-252/703",
    "input_or_type_validation": "CWE-20/843",
    "auth_access_or_path_validation": "CWE-22/285/862",
    "format_string_or_injection": "CWE-134/78/89",
    "concurrency_race_or_locking": "CWE-362/667",
}

LINE_DIR_RE = re.compile(r'#\s*line\s+\d+(?:\s+"[^"]*")?')
TOKEN_RE = re.compile(
    r'"(?:\\.|[^"\\\n])*"|' + r"'(?:\\.|[^'\\\n])*'" +
    r'|//[^\n]*|/\*.*?\*/'
    r'|0[xX][0-9a-fA-F]+[uUlL]*|\d+(?:\.\d+)?(?:[eE][+-]?\d+)?[uUlLfF]*'
    r'|[A-Za-z_][A-Za-z_0-9]*'
    r'|>>=|<<=|\.\.\.|->|\+\+|--|<<|>>|<=|>=|==|!=|&&|\|\||[+\-*/%&|^]=|[^\s]',
    re.S,
)
TEST_HARNESS_RE = re.compile(
    r'\b(TEST_F|TEST_P|IN_PROC_BROWSER_TEST_F|IN_PROC_BROWSER_TEST_P|TYPED_TEST|TYPED_TEST_P|'
    r'DEFINE_TEST|TEST_CASE|SCENARIO|EXPECT_[A-Z_]+|ASSERT_[A-Z_]+)\s*\('
)


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def tokenize_clean(code: str) -> Tuple[str, ...]:
    c = LINE_DIR_RE.sub("", code.replace("\r\n", "\n"))
    return tuple(m.group() for m in TOKEN_RE.finditer(c) if not m.group().startswith(("//", "/*")))


def check_braces(code: str) -> Tuple[bool, str]:
    depth = 0
    in_str = None
    esc = False
    i = 0
    n = len(code)
    while i < n:
        ch = code[i]
        if in_str:
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == in_str:
                in_str = None
        else:
            if ch == "/" and i + 1 < n and code[i + 1] == "/":
                nl = code.find("\n", i)
                i = n if nl == -1 else nl
                continue
            elif ch == "/" and i + 1 < n and code[i + 1] == "*":
                end = code.find("*/", i + 2)
                i = n if end == -1 else end + 1
                continue
            elif ch in ('"', "'"):
                in_str = ch
            elif ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
                if depth < 0:
                    return False, "negative_depth"
        i += 1
    return depth == 0, f"final_depth={depth}"


def main() -> None:
    cands = [json.loads(l) for l in (OUT_DIR / "stage1_candidates.jsonl").open(encoding="utf-8") if l.strip()]
    s1_audit = [json.loads(l) for l in (OUT_DIR / "stage1_structural_audit.jsonl").open(encoding="utf-8") if l.strip()]
    verdicts_list = [json.loads(l) for l in (OUT_DIR / "stage2_verdicts.jsonl").open(encoding="utf-8") if l.strip()]

    cand_map = {c["pair_id"]: c for c in cands}
    verdict_map = {v["pair_id"]: v for v in verdicts_list}
    assert set(verdict_map.keys()).issubset(set(cand_map.keys())), "Unknown pair_id in stage2_verdicts.jsonl"

    # Load validation/test source fingerprints for zero-leakage check
    forbidden_raw: set[str] = set()
    forbidden_toks: set[Tuple[str, ...]] = set()
    for split in ("validation", "test"):
        for line in (FREEZE_DIR / f"{split}_raw.jsonl").open(encoding="utf-8"):
            if not line.strip():
                continue
            r = json.loads(line)
            code = r.get("func")
            if isinstance(code, str) and code.strip():
                forbidden_raw.add(sha256_text(code))
                forbidden_toks.add(tokenize_clean(code))

    bank: Dict[str, Dict[str, Any]] = {}
    for line in BANK_PATH.open(encoding="utf-8"):
        if not line.strip():
            continue
        r = json.loads(line)
        bank[r["id"]] = {"target": int(r["target"]), "raw_sha256": sha256_text(r["func"])}

    old_accepted = [json.loads(l) for l in OLD_ACCEPTED_PATH.open(encoding="utf-8") if l.strip()]
    old_acc_by_pid = {r["pair_id"]: r for r in old_accepted}

    # Build deterministic adversarial overrides on keep pairs
    overrides: Dict[str, Dict[str, Any]] = {}
    seen_vid: Dict[str, str] = {}
    seen_hp: Dict[Tuple[str, str], str] = {}

    # Process legacy_b3v2 first so legacy pair_id wins over duplicate commit_* pair_id
    ordered_verdicts = sorted(
        verdicts_list,
        key=lambda v: (0 if cand_map[v["pair_id"]].get("legacy_b3v2") else 1),
    )
    for v in ordered_verdicts:
        if v["verdict"] != "keep":
            continue
        pid = v["pair_id"]
        c = cand_map[pid]
        bc = c["before_code"].strip()
        ac = c["after_code"].strip()
        vid = str(c["vulnerable_id"])
        hp = (c["before_raw_sha256"], c["after_raw_sha256"])

        if vid in seen_vid:
            overrides[pid] = {
                "verdict": "reject",
                "adversarial_reason": f"duplicate_vulnerable_id_with:{seen_vid[vid]}",
            }
            continue
        if hp in seen_hp:
            overrides[pid] = {
                "verdict": "reject",
                "adversarial_reason": f"duplicate_raw_hash_pair_with:{seen_hp[hp]}",
            }
            continue
        ok_b, msg_b = check_braces(bc)
        ok_a, msg_a = check_braces(ac)
        if not bc.endswith("}") or not ac.endswith("}") or not ok_b or not ok_a:
            overrides[pid] = {
                "verdict": "borderline",
                "adversarial_reason": f"truncated_or_unbalanced_function({msg_b},{msg_a})",
            }
            continue
        if "\\ {" in bc or "\\ {" in ac or "#if 0" in bc or "# if 0" in bc or "#if 0" in ac or "# if 0" in ac:
            overrides[pid] = {
                "verdict": "reject",
                "adversarial_reason": "macro_continuation_or_if0_block",
            }
            continue
        tb, ta = tokenize_clean(bc), tokenize_clean(ac)
        if tb in forbidden_toks or ta in forbidden_toks:
            overrides[pid] = {
                "verdict": "reject",
                "adversarial_reason": "validation_or_test_comment_stripped_token_overlap",
            }
            continue

        seen_vid[vid] = pid
        seen_hp[hp] = pid

    (OUT_DIR / "adversarial_overrides.json").write_text(
        json.dumps(overrides, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    clean_pairs: List[Dict[str, Any]] = []
    borderline_pairs: List[Dict[str, Any]] = []
    rejected_pairs: List[Dict[str, Any]] = []
    not_reviewed_count = 0
    stats = Counter()

    for c in cands:
        pid = c["pair_id"]
        if pid not in verdict_map:
            not_reviewed_count += 1
            continue
        v = dict(verdict_map[pid])
        audit_stage = "stage2_semantic"
        adv_reason = None
        if pid in overrides:
            ov = overrides[pid]
            v.update(ov)
            audit_stage = "stage3_adversarial"
            adv_reason = ov["adversarial_reason"]
            if ov["verdict"] == "reject":
                stats["adversarial_rejected"] += 1
            elif ov["verdict"] == "borderline":
                stats["adversarial_moved_to_borderline"] += 1

        verdict = v["verdict"]
        confidence = v["confidence"]
        merged = {
            **c,
            "verdict": verdict,
            "confidence": confidence,
            "same_function_patch": bool(v["same_function_patch"]),
            "clear_security_fix": bool(v["clear_security_fix"]),
            "self_contained": bool(v["self_contained"]),
            "vuln_category": v["vuln_category"],
            "cwe_id": CATEGORY_TO_CWE[v["vuln_category"]] if v["vuln_category"] in CATEGORY_TO_CWE else v["cwe_id"],
            "verified_fix_summary": v["verified_fix_summary"],
            "source_commit_url": v.get("source_commit_url"),
            "audit_stage": audit_stage,
            "adversarial_reason": adv_reason,
        }

        if verdict == "keep" and confidence == "high":
            assert merged["vuln_category"] in CATEGORY_TO_CWE, f"Bad category on {pid}"
            merged["cwe_id"] = CATEGORY_TO_CWE[merged["vuln_category"]]
            clean_pairs.append(merged)
            stats["final_clean"] += 1
            if merged.get("was_in_old_accepted"):
                stats["final_clean_from_old_accepted"] += 1
            elif merged.get("legacy_b3v2"):
                stats["final_clean_from_old_b3v2_nonaccepted"] += 1
            else:
                stats["final_clean_newly_recovered_from_commits"] += 1
        elif verdict == "borderline":
            borderline_pairs.append(merged)
            stats["final_borderline"] += 1
        else:
            rejected_pairs.append(merged)
            stats["final_rejected_semantic_or_adversarial"] += 1

    # Hard automated Zero-Defect Gate invariants on clean_pairs
    final_vids, final_hps = set(), set()
    for p in clean_pairs:
        pid = p["pair_id"]
        vid = str(p["vulnerable_id"])
        assert vid.startswith("devign:train:"), f"Non-train vulnerable_id in {pid}: {vid}"
        assert vid in bank, f"Missing vulnerable_id in donor bank: {pid}"
        assert bank[vid]["target"] == 1, f"vulnerable_id target != 1 in {pid}"
        assert bank[vid]["raw_sha256"] == p["before_raw_sha256"], f"before SHA mismatch in {pid}"

        assert p["before_raw_sha256"] not in forbidden_raw and p["after_raw_sha256"] not in forbidden_raw, f"Raw overlap in {pid}"
        tb, ta = tokenize_clean(p["before_code"]), tokenize_clean(p["after_code"])
        assert tb not in forbidden_toks and ta not in forbidden_toks, f"Token overlap in {pid}"
        assert tb != ta, f"Identical tokens in {pid}"

        assert vid not in final_vids, f"Duplicate vulnerable_id in clean_pairs: {vid}"
        hp = (p["before_raw_sha256"], p["after_raw_sha256"])
        assert hp not in final_hps, f"Duplicate hash pair in clean_pairs: {pid}"
        final_vids.add(vid)
        final_hps.add(hp)

        bc, ac = p["before_code"].strip(), p["after_code"].strip()
        assert bc.endswith("}") and ac.endswith("}"), f"Truncated brace in {pid}"
        assert check_braces(bc)[0] and check_braces(ac)[0], f"Unbalanced braces in {pid}"
        assert "##" not in bc and "##" not in ac, f"## macro blob in {pid}"
        assert "#include" not in bc and "#include" not in ac, f"#include in {pid}"
        assert not TEST_HARNESS_RE.search(bc) and not TEST_HARNESS_RE.search(ac), f"Test harness in {pid}"

        assert p["same_function_patch"] is True
        assert p["clear_security_fix"] is True
        assert p["self_contained"] is True
        assert p["vuln_category"] in CATEGORY_TO_CWE
        assert p["cwe_id"] == CATEGORY_TO_CWE[p["vuln_category"]]
        assert isinstance(p["verified_fix_summary"], str) and len(p["verified_fix_summary"].strip()) >= 20

    def write_jsonl(path: Path, rows: List[Dict[str, Any]]) -> None:
        with path.open("w", encoding="utf-8", newline="\n") as f:
            for r in rows:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")

    write_jsonl(OUT_DIR / "clean_devign_pairs.jsonl", clean_pairs)
    write_jsonl(OUT_DIR / "borderline_devign_pairs.jsonl", borderline_pairs)
    write_jsonl(OUT_DIR / "rejected_devign_pairs.jsonl", rejected_pairs)

    # Reconcile all 91 accepted_devign.jsonl pairs
    clean_pids = {p["pair_id"] for p in clean_pairs}
    border_pids = {p["pair_id"] for p in borderline_pairs}
    rej_pids = {p["pair_id"]: p for p in rejected_pairs}
    s1_pids = {r["pair_id"]: r for r in s1_audit}

    old_reconcile = Counter()
    for pid in old_acc_by_pid:
        if pid in clean_pids:
            old_reconcile["kept_in_final_clean"] += 1
        elif pid in border_pids:
            old_reconcile["moved_to_borderline"] += 1
        elif pid in rej_pids:
            old_reconcile[f"rejected_{rej_pids[pid]['audit_stage']}"] += 1
        elif pid in s1_pids:
            old_reconcile[f"rejected_stage1_{s1_pids[pid]['reason']}"] += 1
        else:
            raise AssertionError(f"Accepted Devign pair unaccounted for: {pid}")
    assert sum(old_reconcile.values()) == len(old_acc_by_pid) == 91

    summary = {
        "scope_policy": "Locked at 1,536 semantically reviewed pairs (all 215 Stage-1 legacy B3v2 pairs + first 1,321 commit-recovery pairs); remaining 5,552 pairs recorded as not_reviewed_beyond_budget.",
        "funnel": {
            "total_input_pairs": len(cands) + len(s1_audit),
            "stage1_structural_rejected": len(s1_audit),
            "stage1_structural_rejection_reasons": dict(Counter(r["reason"] for r in s1_audit)),
            "stage1_candidates": len(cands),
            "stage2_reviewed_pairs": len(verdicts_list),
            "not_reviewed_beyond_budget": not_reviewed_count,
            "stage2_keep_before_adversarial": len(clean_pairs) + stats["adversarial_rejected"] + stats["adversarial_moved_to_borderline"],
            "stage3_adversarial_rejected": stats["adversarial_rejected"],
            "stage3_adversarial_moved_to_borderline": stats["adversarial_moved_to_borderline"],
            "final_clean_pairs": len(clean_pairs),
            "final_borderline_pairs": len(borderline_pairs),
            "final_rejected_stage2_and_3": len(rejected_pairs),
        },
        "clean_pool_breakdown": {
            "by_vuln_category": dict(Counter(p["vuln_category"] for p in clean_pairs).most_common()),
            "by_cwe_id": dict(Counter(p["cwe_id"] for p in clean_pairs).most_common()),
            "from_old_accepted": stats["final_clean_from_old_accepted"],
            "from_old_b3v2_nonaccepted": stats["final_clean_from_old_b3v2_nonaccepted"],
            "newly_recovered_from_commits": stats["final_clean_newly_recovered_from_commits"],
        },
        "old_91_accepted_reconciliation": dict(old_reconcile),
        "invariants_passed": True,
    }
    (OUT_DIR / "cleaning_stats.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
