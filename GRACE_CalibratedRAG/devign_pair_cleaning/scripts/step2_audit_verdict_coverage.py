#!/usr/bin/env python3
"""Validate semantic-review verdict schema and account for every Stage 1 pair."""
from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "output"
CATEGORY_TO_CWE = {
    "bounds_check": "CWE-125/787", "off_by_one_boundary": "CWE-193",
    "buffer_size_or_unsafe_copy": "CWE-119/120/131", "null_pointer_dereference": "CWE-476",
    "integer_overflow_signedness": "CWE-190/195/681", "use_after_free_double_free": "CWE-416/415",
    "memory_resource_leak": "CWE-401/772", "uninitialized_memory": "CWE-457/908",
    "infinite_loop_resource_exhaustion": "CWE-835/400", "error_return_check": "CWE-252/703",
    "input_or_type_validation": "CWE-20/843", "auth_access_or_path_validation": "CWE-22/285/862",
    "format_string_or_injection": "CWE-134/78/89", "concurrency_race_or_locking": "CWE-362/667",
}


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    with path.open(encoding="utf-8") as stream:
        return [json.loads(line) for line in stream if line.strip()]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--require-complete", action="store_true")
    args = parser.parse_args()
    candidates = read_jsonl(OUT / "stage1_candidates.jsonl")
    verdicts = read_jsonl(OUT / "stage2_verdicts.jsonl") if (OUT / "stage2_verdicts.jsonl").exists() else []
    candidate_ids = [str(r["pair_id"]) for r in candidates]
    verdict_ids = [str(r["pair_id"]) for r in verdicts]
    if len(candidate_ids) != len(set(candidate_ids)):
        raise ValueError("duplicate pair_id in Stage 1 candidates")
    if len(verdict_ids) != len(set(verdict_ids)):
        raise ValueError("duplicate pair_id in Stage 2 verdicts")
    unknown = sorted(set(verdict_ids) - set(candidate_ids))
    if unknown:
        raise ValueError(f"verdicts refer to unknown pair_id(s), first: {unknown[:5]}")
    for row in verdicts:
        pid = row["pair_id"]
        if row.get("review_stage") != "stage2_semantic" or not row.get("reviewer") or not row.get("review_basis"):
            raise ValueError(f"missing review provenance for {pid}")
        if row.get("verdict") not in ("keep", "borderline", "reject"):
            raise ValueError(f"invalid verdict for {pid}")
        if row.get("confidence") not in ("low", "medium", "high"):
            raise ValueError(f"invalid confidence for {pid}")
        if not isinstance(row.get("verified_fix_summary"), str) or len(row["verified_fix_summary"].strip()) < 20:
            raise ValueError(f"missing semantic rationale for {pid}")
        if type(row.get("same_function_patch")) is not bool or type(row.get("clear_security_fix")) is not bool or type(row.get("self_contained")) is not bool:
            raise ValueError(f"missing semantic checks for {pid}")
        if row["verdict"] == "keep":
            category = row.get("vuln_category")
            if not (row["confidence"] == "high" and row["same_function_patch"] and row["clear_security_fix"] and row["self_contained"]
                    and category in CATEGORY_TO_CWE and row.get("cwe_id") == CATEGORY_TO_CWE[category]):
                raise ValueError(f"keep verdict fails strict invariants for {pid}")
        elif row.get("clear_security_fix") and row["verdict"] == "reject":
            raise ValueError(f"reject verdict conflicts with clear_security_fix for {pid}")

    counts = Counter(row["verdict"] for row in verdicts)
    summary = {
        "stage1_candidates": len(candidate_ids), "stage2_reviewed": len(verdicts),
        "stage2_remaining": len(set(candidate_ids) - set(verdict_ids)),
        "verdict_counts": dict(counts), "coverage_complete": len(verdict_ids) == len(candidate_ids),
        "unknown_verdict_ids": len(unknown), "strict_keep_invariants_passed": True,
    }
    (OUT / "stage2_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 2 if args.require_complete and not summary["coverage_complete"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
