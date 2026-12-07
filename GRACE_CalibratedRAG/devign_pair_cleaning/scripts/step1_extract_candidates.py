#!/usr/bin/env python3
"""Extract Devign train patch candidates and exclude validation/test code overlaps.

Only source text is read from validation/test files. Labels and scores are not used.
This stage creates a review queue; it does not assign semantic security verdicts.
"""
from __future__ import annotations

import hashlib
import json
import re
from collections import Counter
from pathlib import Path
from typing import Any, Iterator

REPO = Path(__file__).resolve().parents[3]
ROOT = REPO / "GRACE_CalibratedRAG" / "devign_pair_cleaning"
OUT = ROOT / "output"
FREEZE = REPO / "GRACE/output/research_freeze_20261101/devign"
BANK = REPO / "GRACE/output/local_full/donor_bank/devign_new_bank.jsonl"
OLD = REPO / "GRACE/output/b3v2/pairs/devign_pairs.jsonl"
RECOVERY = REPO / "GRACE/output/b3v2/recovery/devign_patched_candidates.jsonl"

TOKEN = re.compile(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|[A-Za-z_]\w*|0[xX][0-9a-fA-F]+|\d+|>>=|<<=|->|\+\+|--|==|!=|<=|>=|&&|\|\||[^\s]')
TEST = re.compile(r"\b(TEST_F|TEST_P|IN_PROC_BROWSER_TEST_F|IN_PROC_BROWSER_TEST_P|TYPED_TEST|TEST_CASE|SCENARIO|EXPECT_[A-Z_]+|ASSERT_[A-Z_]+)\s*\(")
TEST_FUNCTION = re.compile(r"\btest_[A-Za-z0-9_]+\s*\(")
LINE = re.compile(r"#\s*line\s+\d+(?:\s+\"[^\"]*\")?")


def rows(path: Path) -> Iterator[dict[str, Any]]:
    with path.open(encoding="utf-8") as stream:
        for line in stream:
            if line.strip():
                yield json.loads(line)


def raw_sha(code: str) -> str:
    return hashlib.sha256(code.encode("utf-8")).hexdigest()


def normalized_tokens(code: str) -> tuple[str, ...]:
    code = LINE.sub("", code.replace("\r\n", "\n"))
    return tuple(TOKEN.findall(code))


def write_jsonl(path: Path, values: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as stream:
        for value in values:
            stream.write(json.dumps(value, ensure_ascii=False, allow_nan=False) + "\n")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    # Build overlap fingerprints from source code only; never read/use target labels.
    forbidden_raw: set[str] = set()
    forbidden_tokens: set[tuple[str, ...]] = set()
    for split in ("validation", "test"):
        for row in rows(FREEZE / f"{split}_raw.jsonl"):
            code = row.get("func")
            if isinstance(code, str) and code.strip():
                forbidden_raw.add(raw_sha(code))
                forbidden_tokens.add(normalized_tokens(code))

    donors = {str(r["id"]): r["func"] for r in rows(BANK)}
    accepted = {str(r["pair_id"]) for r in rows(REPO / "GRACE/B3v2/evidence/pairs/accepted_devign.jsonl")}
    candidates: list[dict[str, Any]] = []
    rejected: list[dict[str, Any]] = []
    seen_pair_ids: set[str] = set()
    counts: Counter[str] = Counter()

    def consider(pair_id: str, before: str, after: str, source: dict[str, Any], legacy: bool) -> None:
        counts["input_pairs"] += 1
        if pair_id in seen_pair_ids:
            rejected.append({"pair_id": pair_id, "reason": "duplicate_pair_id"})
            counts["duplicate_pair_id"] += 1
            return
        seen_pair_ids.add(pair_id)
        if not before or not after:
            rejected.append({"pair_id": pair_id, "reason": "missing_function_text"})
            counts["missing_function_text"] += 1
            return
        bh, ah = raw_sha(before), raw_sha(after)
        bt, at = normalized_tokens(before), normalized_tokens(after)
        if bh in forbidden_raw or ah in forbidden_raw or bt in forbidden_tokens or at in forbidden_tokens:
            rejected.append({"pair_id": pair_id, "reason": "validation_or_test_code_overlap",
                             "before_raw_overlap": bh in forbidden_raw, "after_raw_overlap": ah in forbidden_raw,
                             "before_token_overlap": bt in forbidden_tokens, "after_token_overlap": at in forbidden_tokens})
            counts["validation_or_test_code_overlap"] += 1
            return
        if bt == at:
            rejected.append({"pair_id": pair_id, "reason": "identical_normalized_tokens"})
            counts["identical_normalized_tokens"] += 1
            return
        before_signature = before.split("{", 1)[0]
        after_signature = after.split("{", 1)[0]
        if (TEST.search(before) or TEST.search(after)
                or TEST_FUNCTION.search(before_signature) or TEST_FUNCTION.search(after_signature)):
            rejected.append({"pair_id": pair_id, "reason": "test_harness"})
            counts["test_harness"] += 1
            return
        if "##" in before or "##" in after or "#include" in before or "#include" in after:
            rejected.append({"pair_id": pair_id, "reason": "macro_or_multifunction_extraction"})
            counts["macro_or_multifunction_extraction"] += 1
            return
        candidates.append({"pair_id": pair_id, "before_code": before, "after_code": after,
                           "before_raw_sha256": bh, "after_raw_sha256": ah,
                           "vulnerable_id": source.get("vulnerable_id", source.get("id")),
                           "patched_id": source.get("patched_id"), "commit_id": source.get("commit_id"),
                           "function_name": source.get("function_name"), "legacy_b3v2": legacy,
                           "was_in_old_accepted": pair_id in accepted,
                           "source_record_sha256": source.get("source_code_sha256"),
                           "patch_hunks": source.get("patch_hunks"),
                           "review_status": "PENDING_SEMANTIC_REVIEW"})
        counts["stage1_candidate"] += 1

    for pair in rows(OLD):
        before = donors.get(str(pair.get("vulnerable_id")), "")
        after = donors.get(str(pair.get("patched_id")), "")
        consider(str(pair["pair_id"]), before, after, pair, True)

    recovery_count = 0
    for row in rows(RECOVERY):
        if row.get("patch_status") != "PAIR_EXTRACTED_REVIEW_REQUIRED":
            continue
        recovery_count += 1
        pair_id = "commit_" + str(row.get("commit_id", "unknown")) + "_" + str(row.get("id", "unknown")).replace(":", "_")
        consider(pair_id, row.get("source_code", ""), row.get("patched_code", ""), row, False)
    counts["recovery_review_required_input"] = recovery_count

    write_jsonl(OUT / "stage1_candidates.jsonl", candidates)
    write_jsonl(OUT / "stage1_structural_audit.jsonl", rejected)
    summary = {"validation_test_overlap_policy": "raw sha256 OR normalized token sequence; source text only, labels unused",
               "validation_test_code_fingerprints": len(forbidden_raw), "candidate_count": len(candidates),
               "rejected_count": len(rejected), "counts": dict(counts),
               "semantic_review_complete": False,
               "accepted_91_ids_present_in_candidates": sum(c["was_in_old_accepted"] for c in candidates)}
    (OUT / "stage1_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
