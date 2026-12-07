#!/usr/bin/env python3
"""Step 3: Merge Stage 1 candidates, Stage 2 verdicts, and adversarial overrides,
build final clean/borderline/rejected outputs, and run hard zero-defect invariant assertions.
"""
from __future__ import annotations

import hashlib
import json
import re
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List

REPO_ROOT = Path(__file__).resolve().parents[3]
CLEAN_ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = CLEAN_ROOT / "output"

BANK_PATH = REPO_ROOT / "GRACE/output/local_full/donor_bank/reveal_new_bank.jsonl"
OLD_ACCEPTED_PATH = REPO_ROOT / "GRACE/B3v2/evidence/pairs/accepted_reveal.jsonl"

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
    r'DEFINE_TEST|TEST_CASE|SCENARIO|assertEqualInt|assertEqualString|assertEqual|'
    r'EXPECT_EQ|EXPECT_NE|EXPECT_TRUE|EXPECT_FALSE|EXPECT_STREQ|'
    r'ASSERT_EQ|ASSERT_NE|ASSERT_TRUE|ASSERT_FALSE|ASSERT_STREQ|CU_ASSERT|ck_assert)\s*\('
)


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def tokenize_clean(code: str) -> List[str]:
    c = LINE_DIR_RE.sub("", code.replace("\r\n", "\n"))
    return [m.group() for m in TOKEN_RE.finditer(c) if not m.group().startswith(("//", "/*"))]


def main() -> None:
    cands = [json.loads(l) for l in (OUT_DIR / "stage1_candidates.jsonl").open(encoding="utf-8")]
    stage1_audit = [json.loads(l) for l in (OUT_DIR / "stage1_structural_audit.jsonl").open(encoding="utf-8")]
    verdicts_list = [json.loads(l) for l in (OUT_DIR / "stage2_verdicts.jsonl").open(encoding="utf-8")]
    overrides: Dict[str, Dict[str, Any]] = json.loads((OUT_DIR / "adversarial_overrides.json").read_text(encoding="utf-8"))

    cand_map = {c["pair_id"]: c for c in cands}
    verdict_map = {v["pair_id"]: v for v in verdicts_list}

    # Invariant 1: 100% coverage between Stage 1 and Stage 2
    assert len(cand_map) == len(cands), "Duplicate pair_id in stage1_candidates.jsonl"
    assert len(verdict_map) == len(verdicts_list), "Duplicate pair_id in stage2_verdicts.jsonl"
    assert set(cand_map.keys()) == set(verdict_map.keys()), (
        f"Mismatch stage1 vs stage2: missing={set(cand_map) - set(verdict_map)}, extra={set(verdict_map) - set(cand_map)}"
    )
    assert set(overrides.keys()).issubset(set(cand_map.keys())), "Unknown pair_id in adversarial_overrides.json"

    # Load donor bank for strict provenance verification
    bank: Dict[str, Dict[str, Any]] = {}
    with BANK_PATH.open(encoding="utf-8") as f:
        for line in f:
            r = json.loads(line)
            bank[r["id"]] = {"target": int(r["target"]), "raw_sha256": sha256_text(r["func"])}

    old_accepted = [json.loads(l) for l in OLD_ACCEPTED_PATH.open(encoding="utf-8")]
    old_acc_by_vid = {r["vulnerable_id"]: r for r in old_accepted}

    clean_pairs: List[Dict[str, Any]] = []
    borderline_pairs: List[Dict[str, Any]] = []
    rejected_pairs: List[Dict[str, Any]] = []

    stats = Counter()
    for c in cands:
        pid = c["pair_id"]
        v = dict(verdict_map[pid])
        audit_stage = "stage2_semantic"
        adversarial_reason = None
        if pid in overrides:
            ov = overrides[pid]
            v.update(ov)
            audit_stage = "stage3_adversarial"
            adversarial_reason = ov.get("adversarial_reason")
            if ov["verdict"] == "reject":
                stats["adversarial_rejected"] += 1
            elif ov["verdict"] == "borderline":
                stats["adversarial_moved_to_borderline"] += 1
            elif ov["verdict"] == "keep":
                stats["adversarial_category_realigned"] += 1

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
            "audit_stage": audit_stage,
            "adversarial_reason": adversarial_reason,
        }

        if verdict == "keep" and confidence == "high":
            # Normalize CWE strictly
            assert merged["vuln_category"] in CATEGORY_TO_CWE, f"Invalid category on {pid}: {merged['vuln_category']}"
            merged["cwe_id"] = CATEGORY_TO_CWE[merged["vuln_category"]]
            clean_pairs.append(merged)
            stats["final_clean"] += 1
            if merged["was_in_old_accepted"]:
                stats["final_clean_from_old_accepted"] += 1
            else:
                stats["final_clean_newly_recovered"] += 1
        elif verdict == "borderline":
            borderline_pairs.append(merged)
            stats["final_borderline"] += 1
        else:
            rejected_pairs.append(merged)
            stats["final_rejected_semantic_or_adversarial"] += 1

    # Hard automated zero-defect invariants on clean_pairs
    seen_vids, seen_pids, seen_hash_pairs = set(), set(), set()
    for p in clean_pairs:
        pid = p["pair_id"]
        vid, pat_id = p["vulnerable_id"], p["patched_id"]

        # Provenance & zero val/test leakage
        assert vid.startswith("reveal:train:") and pat_id.startswith("reveal:train:"), f"Non-train ID in {pid}"
        assert vid in bank and pat_id in bank, f"Missing donor bank ID in {pid}"
        assert bank[vid]["target"] == 1, f"vulnerable_id target != 1 in {pid}"
        assert bank[pat_id]["target"] == 0, f"patched_id target != 0 in {pid}"
        assert bank[vid]["raw_sha256"] == p["before_raw_sha256"], f"before SHA mismatch in {pid}"
        assert bank[pat_id]["raw_sha256"] == p["after_raw_sha256"], f"after SHA mismatch in {pid}"

        # Uniqueness
        assert vid not in seen_vids, f"Duplicate vulnerable_id {vid}"
        assert pat_id not in seen_pids, f"Duplicate patched_id {pat_id}"
        hp = (p["before_raw_sha256"], p["after_raw_sha256"])
        assert hp not in seen_hash_pairs, f"Duplicate raw hash pair in {pid}"
        seen_vids.add(vid)
        seen_pids.add(pat_id)
        seen_hash_pairs.add(hp)

        # Cleanliness checks
        tb, ta = tokenize_clean(p["before_code"]), tokenize_clean(p["after_code"])
        assert tb != ta, f"Identical normalized tokens in {pid}"
        assert "# line" not in p["unified_diff"] and "#line" not in p["unified_diff"], f"#line found in diff of {pid}"
        assert "# if 0" not in p["unified_diff"] and "#if 0" not in p["unified_diff"], f"#if 0 found in diff of {pid}"
        assert not TEST_HARNESS_RE.search(p["before_code"]), f"Test harness found in {pid}"
        assert not TEST_HARNESS_RE.search(p["after_code"]), f"Test harness found in after_code of {pid}"

        # Single-function extraction integrity
        bc = p["before_code"].strip()
        assert bc.endswith("}"), f"Truncated function (no trailing '}}') in {pid}"
        assert "##" not in bc, f"Macro token-pasting ## blob in {pid}"
        assert "#include" not in bc and "# include" not in bc, f"#include blob in {pid}"
        assert "\\ {" not in bc, f"Backslash macro blob in {pid}"

        # Semantic metadata checks
        assert p["same_function_patch"] is True, f"same_function_patch false in {pid}"
        assert p["clear_security_fix"] is True, f"clear_security_fix false in {pid}"
        assert p["self_contained"] is True, f"self_contained false in {pid}"
        assert p["vuln_category"] in CATEGORY_TO_CWE, f"Bad category in {pid}"
        assert p["cwe_id"] == CATEGORY_TO_CWE[p["vuln_category"]], f"Bad CWE in {pid}"
        assert isinstance(p["verified_fix_summary"], str) and len(p["verified_fix_summary"].strip()) >= 20, (
            f"Missing/short summary in {pid}"
        )

    # Write final JSONLs
    def write_jsonl(path: Path, rows: List[Dict[str, Any]]) -> None:
        with path.open("w", encoding="utf-8", newline="\n") as f:
            for r in rows:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")

    write_jsonl(OUT_DIR / "clean_reveal_pairs.jsonl", clean_pairs)
    write_jsonl(OUT_DIR / "borderline_reveal_pairs.jsonl", borderline_pairs)
    write_jsonl(OUT_DIR / "rejected_reveal_pairs.jsonl", rejected_pairs)

    # Reconciliation with old 237 accepted_reveal.jsonl
    clean_vids = {p["vulnerable_id"] for p in clean_pairs}
    border_vids = {p["vulnerable_id"] for p in borderline_pairs}
    rej_sem_vids = {p["vulnerable_id"]: p for p in rejected_pairs}
    s1_rej_vids = {r["vulnerable_id"]: r for r in stage1_audit}

    old_reconcile = Counter()
    for vid in old_acc_by_vid:
        if vid in clean_vids:
            old_reconcile["kept_in_final_clean"] += 1
        elif vid in border_vids:
            old_reconcile["moved_to_borderline"] += 1
        elif vid in rej_sem_vids:
            st = rej_sem_vids[vid]["audit_stage"]
            old_reconcile[f"rejected_{st}"] += 1
        elif vid in s1_rej_vids:
            old_reconcile[f"rejected_stage1_{s1_rej_vids[vid]['reason']}"] += 1
        else:
            raise AssertionError(f"Old accepted vulnerable_id unaccounted for: {vid}")

    assert sum(old_reconcile.values()) == len(old_acc_by_vid) == 237

    summary = {
        "funnel": {
            "total_reveal_train_donors": len(bank),
            "total_reveal_train_vulnerable_donors": len(cands) + len(stage1_audit),
            "stage1_structural_rejected": len(stage1_audit),
            "stage1_structural_rejection_reasons": dict(Counter(r["reason"] for r in stage1_audit)),
            "stage1_candidates": len(cands),
            "stage2_keep_before_adversarial": len(clean_pairs) + stats["adversarial_rejected"] + stats["adversarial_moved_to_borderline"],
            "stage3_adversarial_rejected": stats["adversarial_rejected"],
            "stage3_adversarial_moved_to_borderline": stats["adversarial_moved_to_borderline"],
            "stage3_adversarial_category_realigned": stats["adversarial_category_realigned"],
            "final_clean_pairs": len(clean_pairs),
            "final_borderline_pairs": len(borderline_pairs),
            "final_rejected_stage2_and_3": len(rejected_pairs),
        },
        "clean_pool_breakdown": {
            "by_vuln_category": dict(Counter(p["vuln_category"] for p in clean_pairs).most_common()),
            "by_cwe_id": dict(Counter(p["cwe_id"] for p in clean_pairs).most_common()),
            "by_project": dict(Counter(p["project_vuln"] for p in clean_pairs).most_common()),
            "from_old_accepted": stats["final_clean_from_old_accepted"],
            "newly_recovered_from_reveal_train": stats["final_clean_newly_recovered"],
            "repaired_counterpart_vs_old_pairs": sum(1 for p in clean_pairs if p["repaired_counterpart"]),
            "signature_changed_count": sum(1 for p in clean_pairs if p["signature_changed"]),
        },
        "reconciliation_with_old_237_accepted": dict(old_reconcile),
        "invariants_passed": True,
    }
    (OUT_DIR / "cleaning_stats.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
