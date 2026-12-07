#!/usr/bin/env python3
"""Step 1: Extract structurally clean ReVeal (vulnerable, non-vulnerable) candidate pairs.

Reads:
  - GRACE/output/local_full/donor_bank/reveal_new_bank.jsonl
  - GRACE/output/research_freeze_20261101/reveal/train_manifest.jsonl (for project metadata)
  - GRACE/B3v2/evidence/pairs/reveal_pairs.jsonl
  - GRACE/B3v2/evidence/pairs/accepted_reveal.jsonl

Outputs (under GRACE_CalibratedRAG/reveal_pair_cleaning/output/):
  - stage1_candidates.jsonl
  - stage1_structural_audit.jsonl
  - stage1_summary.json
  - review_batches/batch_XX.md
"""
from __future__ import annotations

import difflib
import hashlib
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

REPO_ROOT = Path(__file__).resolve().parents[3]
CLEAN_ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = CLEAN_ROOT / "output"
BATCH_DIR = OUT_DIR / "review_batches"

BANK_PATH = REPO_ROOT / "GRACE/output/local_full/donor_bank/reveal_new_bank.jsonl"
MANIFEST_PATH = REPO_ROOT / "GRACE/output/research_freeze_20261101/reveal/train_manifest.jsonl"
OLD_PAIRS_PATH = REPO_ROOT / "GRACE/B3v2/evidence/pairs/reveal_pairs.jsonl"
OLD_ACCEPTED_PATH = REPO_ROOT / "GRACE/B3v2/evidence/pairs/accepted_reveal.jsonl"

LINE_DIR_RE = re.compile(r'#\s*line\s+\d+(?:\s+"[^"]*")?')
TOKEN_RE = re.compile(
    r'"(?:\\.|[^"\\\n])*"|' + r"'(?:\\.|[^'\\\n])*'" +
    r'|//[^\n]*|/\*.*?\*/'
    r'|0[xX][0-9a-fA-F]+[uUlL]*|\d+(?:\.\d+)?(?:[eE][+-]?\d+)?[uUlLfF]*'
    r'|[A-Za-z_][A-Za-z_0-9]*'
    r'|>>=|<<=|\.\.\.|->|\+\+|--|<<|>>|<=|>=|==|!=|&&|\|\||[+\-*/%&|^]=|[^\s]',
    re.S,
)
KEYWORDS = {
    "if", "else", "while", "for", "switch", "case", "return", "goto", "break",
    "continue", "sizeof", "do", "default", "struct", "union", "enum", "typedef",
    "static", "const", "inline", "volatile", "void", "extern", "register",
    "unsigned", "signed", "virtual", "explicit", "typename", "template",
}
SKIP_PREFIX_MACROS = {
    "__attribute__", "__declspec", "G_GNUC_UNUSED", "UNUSED", "_U_",
    "DEPRECATED", "WARN_UNUSED_RESULT", "NOINLINE", "ALWAYS_INLINE",
}
MACRO_DECL_RE = re.compile(
    r'^(TEST_F|TEST_P|TEST|IN_PROC_BROWSER_TEST_F|IN_PROC_BROWSER_TEST_P|TYPED_TEST|TYPED_TEST_P|'
    r'DEFINE_TEST|SPL_METHOD|PHP_FUNCTION|ZEND_FUNCTION|PHP_METHOD|DEFUN)\s*\(([^)]*)\)'
)
TEST_HARNESS_RE = re.compile(
    r'\b(TEST_F|TEST_P|IN_PROC_BROWSER_TEST_F|IN_PROC_BROWSER_TEST_P|TYPED_TEST|TYPED_TEST_P|'
    r'DEFINE_TEST|TEST_CASE|SCENARIO|assertEqualInt|assertEqualString|assertEqual|'
    r'EXPECT_EQ|EXPECT_NE|EXPECT_TRUE|EXPECT_FALSE|EXPECT_STREQ|'
    r'ASSERT_EQ|ASSERT_NE|ASSERT_TRUE|ASSERT_FALSE|ASSERT_STREQ|CU_ASSERT|ck_assert)\s*\('
)


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def strip_line_directives(code: str) -> str:
    return LINE_DIR_RE.sub("", code.replace("\r\n", "\n"))


def clean_lines_for_diff(code: str) -> List[str]:
    stripped = strip_line_directives(code)
    out = []
    for ln in stripped.splitlines():
        s = ln.rstrip()
        if s.strip():
            out.append(s)
    return out


def tokenize_clean(code: str) -> List[str]:
    c = strip_line_directives(code)
    return [m.group() for m in TOKEN_RE.finditer(c) if not m.group().startswith(("//", "/*"))]


def extract_func_identity(code: str) -> Tuple[Optional[str], str]:
    """Return (canonical_func_id, normalized_signature_header)."""
    c = strip_line_directives(code).strip()
    head = c.split("{", 1)[0].strip()
    m = MACRO_DECL_RE.match(head)
    if m:
        macro = m.group(1)
        args = ",".join(a.strip() for a in m.group(2).split(","))
        return f"{macro}({args})", " ".join(tokenize_clean(head))

    toks = tokenize_clean(head)
    # Walk backwards from the parameter list's '(' if possible, else first valid ident before '('
    # Skip __attribute__((...)) or throw(...) by finding the '(' matching the parameter list at paren depth 0
    # Better: find identifiers immediately before '(' that are not skip macros or keywords,
    # preferring Class::Method if preceded by '::'.
    name = None
    for i in range(len(toks) - 1):
        if toks[i + 1] == "(" and re.fullmatch(r"[A-Za-z_]\w*", toks[i]) and toks[i] not in KEYWORDS:
            if toks[i] in SKIP_PREFIX_MACROS:
                continue
            if i >= 2 and toks[i - 1] == "::":
                name = f"{toks[i - 2]}::{toks[i]}"
            elif i >= 1 and toks[i - 1] == "~":
                name = f"~{toks[i]}"
            else:
                name = toks[i]
            break
    return name, " ".join(toks)


def is_test_function(code: str, func_id: Optional[str]) -> bool:
    c = strip_line_directives(code)
    if TEST_HARNESS_RE.search(c):
        return True
    if re.match(r'^\s*TEST\s*\(', c):
        return True
    if func_id and re.match(r'^(TEST|IN_PROC_BROWSER_TEST|DEFINE_TEST)\b', func_id):
        return True
    return False


def compute_token_edit_ops(ta: List[str], tb: List[str]) -> Tuple[float, List[Dict[str, Any]]]:
    sm = difflib.SequenceMatcher(None, ta, tb, autojunk=False)
    ratio = sm.ratio()
    ops = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag != "equal":
            ops.append({
                "tag": tag,
                "removed": ta[i1:i2],
                "added": tb[j1:j2],
            })
    return ratio, ops


def is_if0_only_diff(ops: List[Dict[str, Any]]) -> bool:
    if not ops:
        return False
    all_toks = []
    for op in ops:
        all_toks.extend(op["removed"])
        all_toks.extend(op["added"])
    joined = " ".join(all_toks)
    # Check if every op only inserts/deletes '# if 0' / '# endif' or '# ifdef 0'
    for op in ops:
        toks = op["removed"] + op["added"]
        s = " ".join(toks)
        if s not in ("# if 0", "# endif", "# if 0 # endif", "# else"):
            return False
    return "# if 0" in joined or "# endif" in joined


def make_unified_diff(before_code: str, after_code: str, vid: str, pid: str, context: int = 5) -> Tuple[str, int]:
    la = clean_lines_for_diff(before_code)
    lb = clean_lines_for_diff(after_code)
    diff_lines = list(difflib.unified_diff(la, lb, fromfile=vid, tofile=pid, n=context, lineterm=""))
    changed_lines = sum(
        1 for ln in diff_lines
        if (ln.startswith("+") or ln.startswith("-")) and not ln.startswith(("+++", "---"))
    )
    return "\n".join(diff_lines), changed_lines


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    BATCH_DIR.mkdir(parents=True, exist_ok=True)

    print("Loading donor bank (discarding ast_repr)...")
    bank: Dict[str, Dict[str, Any]] = {}
    with BANK_PATH.open(encoding="utf-8") as f:
        for line in f:
            r = json.loads(line)
            bank[r["id"]] = {
                "id": r["id"],
                "func": r["func"],
                "target": int(r["target"]),
                "raw_sha256": sha256_text(r["func"]),
            }

    manifest_meta: Dict[str, Dict[str, Any]] = {}
    if MANIFEST_PATH.exists():
        with MANIFEST_PATH.open(encoding="utf-8") as f:
            for line in f:
                r = json.loads(line)
                manifest_meta[r["id"]] = {
                    "project": r.get("project"),
                    "commit_id": r.get("commit_id"),
                }

    old_pairs: Dict[str, Dict[str, Any]] = {}
    with OLD_PAIRS_PATH.open(encoding="utf-8") as f:
        for line in f:
            r = json.loads(line)
            old_pairs[r["vulnerable_id"]] = r

    old_accepted: Dict[str, Dict[str, Any]] = {}
    with OLD_ACCEPTED_PATH.open(encoding="utf-8") as f:
        for line in f:
            r = json.loads(line)
            old_accepted[r["vulnerable_id"]] = r

    print("Precomputing cleaned tokens and function identities...")
    nv_by_name: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    vuln_items: List[Dict[str, Any]] = []
    parsed_cache: Dict[str, Dict[str, Any]] = {}

    for uid, row in bank.items():
        fid, sig = extract_func_identity(row["func"])
        toks = tokenize_clean(row["func"])
        tset = set(toks)
        entry = {
            "id": uid,
            "func": row["func"],
            "target": row["target"],
            "raw_sha256": row["raw_sha256"],
            "func_id": fid,
            "sig": sig,
            "toks": toks,
            "tset": tset,
            "project": manifest_meta.get(uid, {}).get("project"),
        }
        parsed_cache[uid] = entry
        if row["target"] == 0:
            if fid:
                nv_by_name[fid].append(entry)
        else:
            vuln_items.append(entry)

    print(f"Total donors: {len(bank)} | vuln: {len(vuln_items)} | non-vuln: {len(bank) - len(vuln_items)}")

    stats = Counter()
    raw_matched_candidates: List[Dict[str, Any]] = []
    audit_records: List[Dict[str, Any]] = []

    for v in vuln_items:
        vid = v["id"]
        stats["total_vuln_donors"] += 1
        old_p = old_pairs.get(vid)
        old_acc = old_accepted.get(vid)
        was_old_acc = old_acc is not None
        old_main_kind = old_acc["key_difference"]["main_kind"] if old_acc else (old_p["key_difference"]["main_kind"] if old_p else None)

        # Gather candidate non-vulnerable counterparts
        cand_map: Dict[str, Dict[str, Any]] = {}
        if v["func_id"] and v["func_id"] in nv_by_name:
            for c in nv_by_name[v["func_id"]]:
                cand_map[c["id"]] = c
        if old_p and old_p["patched_id"] in parsed_cache:
            op_entry = parsed_cache[old_p["patched_id"]]
            if op_entry["target"] == 0:
                cand_map[op_entry["id"]] = op_entry

        # Prefilter by length ratio and Jaccard similarity
        vtoks, vtset = v["toks"], v["tset"]
        scored_prefilter: List[Tuple[float, str]] = []
        identical_hits: List[str] = []
        for pid, c in cand_map.items():
            ptoks = c["toks"]
            if vtoks == ptoks:
                identical_hits.append(pid)
                continue
            lr = min(len(vtoks), len(ptoks)) / max(1, max(len(vtoks), len(ptoks)))
            if lr < 0.70 and not (old_p and pid == old_p["patched_id"]):
                continue
            jacc = len(vtset & c["tset"]) / max(1, len(vtset | c["tset"]))
            if jacc >= 0.65 or (old_p and pid == old_p["patched_id"]):
                scored_prefilter.append((jacc, pid))

        scored_prefilter.sort(reverse=True)
        top_pids = [pid for _, pid in scored_prefilter[:5]]
        if old_p and old_p["patched_id"] in cand_map and old_p["patched_id"] not in top_pids:
            op_pid = old_p["patched_id"]
            if parsed_cache[op_pid]["toks"] != vtoks:
                top_pids.append(op_pid)

        best_match = None
        for pid in top_pids:
            c = cand_map[pid]
            sim, ops = compute_token_edit_ops(vtoks, c["toks"])
            n_edits = len(ops)
            key = (round(sim, 6), -n_edits)
            if best_match is None or key > best_match[0]:
                best_match = (key, sim, ops, c)

        def log_reject(reason: str, extra: Optional[Dict[str, Any]] = None) -> None:
            stats[f"reject_{reason}"] += 1
            if was_old_acc:
                stats[f"old_accepted_rejected_{reason}"] += 1
            rec = {
                "vulnerable_id": vid,
                "function_name": v["func_id"],
                "project": v["project"],
                "was_in_old_accepted": was_old_acc,
                "old_patched_id": old_acc["patched_id"] if old_acc else (old_p["patched_id"] if old_p else None),
                "old_main_kind": old_main_kind,
                "status": "rejected_stage1",
                "reason": reason,
            }
            if extra:
                rec.update(extra)
            audit_records.append(rec)

        # Filter 1: Test functions
        if is_test_function(v["func"], v["func_id"]):
            log_reject("test_function")
            continue

        # Filter 2: Identical after #line / comment stripping (when no non-identical >=0.85 match exists)
        if best_match is None:
            if identical_hits:
                log_reject("identical_after_normalization", {"identical_patched_ids": identical_hits[:3]})
            else:
                log_reject("no_candidate_ge_085", {"best_sim": 0.0})
            continue

        _, sim, ops, best_c = best_match

        if sim < 0.85:
            if identical_hits and old_acc and old_acc["patched_id"] in identical_hits:
                log_reject("identical_after_normalization", {"identical_patched_ids": identical_hits[:3], "best_other_sim": round(sim, 4)})
            else:
                log_reject("no_candidate_ge_085", {"best_sim": round(sim, 4), "best_pid": best_c["id"]})
            continue

        # Check if old_accepted specifically was identical after stripping #line, even if another match existed
        if was_old_acc and old_acc["patched_id"] in identical_hits and best_c["id"] != old_acc["patched_id"]:
            # Still log note that old counterpart was identical, while proceeding with the genuine counterpart!
            stats["old_accepted_identical_repaired_to_new_counterpart"] += 1

        # Filter 3: Check test function on counterpart too
        if is_test_function(best_c["func"], best_c["func_id"]):
            log_reject("test_function", {"matched_pid": best_c["id"]})
            continue

        # Filter 4: Different function name (only possible if came from old_p fallback)
        if v["func_id"] != best_c["func_id"]:
            log_reject("different_function_name", {
                "matched_pid": best_c["id"],
                "patched_func_id": best_c["func_id"],
                "sim": round(sim, 4),
            })
            continue

        # Filter 5: #if 0 dead code masking
        if is_if0_only_diff(ops):
            log_reject("if0_deadcode_masking", {"matched_pid": best_c["id"], "sim": round(sim, 4)})
            continue

        # Filter 6: Edit budget
        unified_diff, changed_lines = make_unified_diff(v["func"], best_c["func"], vid, best_c["id"])
        if len(ops) == 0 or changed_lines == 0:
            log_reject("identical_after_normalization", {"matched_pid": best_c["id"], "sim": round(sim, 4)})
            continue
        if len(ops) > 6 or changed_lines > 25:
            log_reject("edit_budget_exceeded", {
                "matched_pid": best_c["id"],
                "sim": round(sim, 4),
                "n_edits": len(ops),
                "changed_lines": changed_lines,
            })
            continue

        sig_changed = (v["sig"] != best_c["sig"])
        raw_matched_candidates.append({
            "pair_id": f"reveal_clean_{vid.split(':')[-1]}_{best_c['id'].split(':')[-1]}",
            "vulnerable_id": vid,
            "patched_id": best_c["id"],
            "function_name": v["func_id"],
            "project_vuln": v["project"],
            "project_patched": best_c["project"],
            "cleaned_token_sim": round(sim, 4),
            "n_edits": len(ops),
            "changed_lines": changed_lines,
            "signature_changed": sig_changed,
            "before_sig": v["sig"],
            "after_sig": best_c["sig"],
            "was_in_old_pairs": old_p is not None,
            "was_in_old_accepted": was_old_acc,
            "old_patched_id": old_p["patched_id"] if old_p else None,
            "repaired_counterpart": bool(old_p and old_p["patched_id"] != best_c["id"]),
            "old_main_kind": old_main_kind,
            "before_raw_sha256": v["raw_sha256"],
            "after_raw_sha256": best_c["raw_sha256"],
            "unified_diff": unified_diff,
            "diff_norm_sha256": sha256_text("\n".join(
                ln for ln in unified_diff.splitlines() if (ln.startswith("+") or ln.startswith("-")) and not ln.startswith(("+++", "---"))
            )),
            "before_code": v["func"],
            "after_code": best_c["func"],
        })

    # Deduplicate strictly 1-to-1 on patched_id (keep highest sim, then fewest edits)
    by_patched: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    for c in raw_matched_candidates:
        by_patched[c["patched_id"]].append(c)

    stage1_candidates: List[Dict[str, Any]] = []
    for pid, grp in by_patched.items():
        grp.sort(key=lambda x: (x["cleaned_token_sim"], -x["n_edits"], -x["changed_lines"]), reverse=True)
        winner = grp[0]
        stage1_candidates.append(winner)
        for loser in grp[1:]:
            stats["reject_duplicate_patched_id"] += 1
            if loser["was_in_old_accepted"]:
                stats["old_accepted_rejected_duplicate_patched_id"] += 1
            audit_records.append({
                "vulnerable_id": loser["vulnerable_id"],
                "function_name": loser["function_name"],
                "project": loser["project_vuln"],
                "was_in_old_accepted": loser["was_in_old_accepted"],
                "old_patched_id": loser["old_patched_id"],
                "old_main_kind": loser["old_main_kind"],
                "status": "rejected_stage1",
                "reason": "duplicate_patched_id",
                "kept_vulnerable_id": winner["vulnerable_id"],
                "patched_id": pid,
            })

    # Sort deterministically by numeric train index
    stage1_candidates.sort(key=lambda x: int(x["vulnerable_id"].split(":")[-1]))
    stats["stage1_candidates_total"] = len(stage1_candidates)
    stats["stage1_from_old_accepted"] = sum(1 for c in stage1_candidates if c["was_in_old_accepted"])
    stats["stage1_newly_recovered_or_upgraded"] = sum(1 for c in stage1_candidates if not c["was_in_old_accepted"])
    stats["stage1_repaired_counterpart"] = sum(1 for c in stage1_candidates if c["repaired_counterpart"])
    stats["stage1_signature_changed"] = sum(1 for c in stage1_candidates if c["signature_changed"])

    # Write stage1 outputs
    cand_path = OUT_DIR / "stage1_candidates.jsonl"
    with cand_path.open("w", encoding="utf-8", newline="\n") as f:
        for c in stage1_candidates:
            f.write(json.dumps(c, ensure_ascii=False) + "\n")

    audit_path = OUT_DIR / "stage1_structural_audit.jsonl"
    with audit_path.open("w", encoding="utf-8", newline="\n") as f:
        for r in audit_records:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    # Write review batches (35 pairs per batch)
    for old_b in BATCH_DIR.glob("batch_*.md"):
        old_b.unlink()

    batch_size = 35
    num_batches = (len(stage1_candidates) + batch_size - 1) // batch_size
    for b_idx in range(num_batches):
        chunk = stage1_candidates[b_idx * batch_size : (b_idx + 1) * batch_size]
        lines = [
            f"# ReVeal Stage 1 Candidates — Batch {b_idx + 1:02d}/{num_batches:02d} (n={len(chunk)})\n",
            "Review every pair strictly on actual code diff (`vulnerable_id` -> `patched_id`).\n",
        ]
        for c in chunk:
            lines.append(f"## {c['pair_id']}")
            lines.append(
                f"- **IDs**: `{c['vulnerable_id']}` -> `{c['patched_id']}` | **func**: `{c['function_name']}` "
                f"| **project**: `{c['project_vuln']}` | **sim**: {c['cleaned_token_sim']} | **n_edits**: {c['n_edits']} "
                f"| **sig_changed**: {c['signature_changed']} | **old_acc**: {c['was_in_old_accepted']} ({c['old_main_kind']})"
            )
            if c["signature_changed"]:
                lines.append(f"- **before_sig**: `{c['before_sig'][:180]}`")
                lines.append(f"- **after_sig**: `{c['after_sig'][:180]}`")
            lines.append("```diff")
            lines.append(c["unified_diff"])
            lines.append("```\n")
        (BATCH_DIR / f"batch_{b_idx + 1:02d}.md").write_text("\n".join(lines), encoding="utf-8")

    summary = {
        "stats": dict(stats),
        "num_batches": num_batches,
        "batch_size": batch_size,
        "old_accepted_total": len(old_accepted),
        "old_accepted_accounted_in_stage1_plus_rejects": stats["stage1_from_old_accepted"] + sum(
            v for k, v in stats.items() if k.startswith("old_accepted_rejected_")
        ),
    }
    (OUT_DIR / "stage1_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
