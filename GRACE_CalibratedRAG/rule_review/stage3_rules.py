#!/usr/bin/env python3
"""Deterministic rules for the manual part of the Stage 3 adversarial audit, and a fully rule-based run of
the whole cleaning pipeline.

The ReVeal Stage 3 overrides in reveal_pair_cleaning/output/adversarial_overrides.json were decided by hand
(13 pairs). The Devign Stage 3 overrides are already produced by code (devign step3_verify_clean_pool.py).
This script encodes the manual ReVeal checks as five rules:

  A1 corrupted extraction   a side containing '##' token pasting or '#include', not ending in '}',
                            or holding more than one top-level body
  A2 clone of a kept pair   same function name and same normalised change (removed/added lines) as a
                            shorter kept pair (another version of the same file)
  A3 non-releasing release  a leak fix whose only added release-like call resolves, in the donor bank, to
                            a function that releases nothing (no free/unref/close/destroy call inside)
  A4 outside definitions    the change only renames a macro (ALL_CAPS call) or only swaps integer types of
                            locals, so judging it needs a definition outside the function -> borderline
  A5 category alignment     a call replaced by a Safe*/secure* variant is filed under
                            auth_access_or_path_validation

Usage: python stage3_rules.py
Outputs (rule_review/output/):
  reveal_stage3_rule_overrides.json   A1-A5 applied to the assistant's Stage 2 keep pairs
  stage3_agreement.json               comparison with the hand-made overrides, and the pools obtained when
                                      Stage 2 and Stage 3 are both rule-based
  <ds>_rule_clean_pairs.jsonl         the fully rule-based clean pool per dataset
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from semantic_rules import CATEGORY_TO_CWE, RELEASE_CALL_RE, _calls, func_name, line_diff  # noqa: E402

CALRAG = HERE.parent
REPO = CALRAG.parent
OUT = HERE / "output"
BANK = REPO / "GRACE/output/local_full/donor_bank/{ds}_new_bank.jsonl"
FREEZE = REPO / "GRACE/output/research_freeze_20261101/{ds}"
INT_TYPES_RE = re.compile(r"\b(int|unsigned|signed|long|short|size_t|ssize_t|u?int(8|16|32|64)_t|g?u?int\d*|"
                          r"guint|gint|gsize|off_t)\b")
SAFE_VARIANT_RE = re.compile(r"^(Safe\w+|\w+_safe|secure_\w+|\w*Secure\w*)$")
LINE_DIR_RE = re.compile(r'#\s*line\s+\d+(?:\s+"[^"]*")?')
TOK_RE = re.compile(r'//[^\n]*|/\*.*?\*/|"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|[A-Za-z_]\w*|\d+\w*|\S', re.S)


def read_jsonl(path: Path):
    with path.open(encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def tokenize_clean(code: str):
    c = LINE_DIR_RE.sub("", code.replace("\r\n", "\n"))
    return tuple(m.group() for m in TOK_RE.finditer(c) if not m.group().startswith(("//", "/*")))


def top_level_bodies(code: str) -> int:
    depth, bodies = 0, 0
    for tok in tokenize_clean(code):
        if tok == "{":
            if depth == 0:
                bodies += 1
            depth += 1
        elif tok == "}":
            depth = max(depth - 1, 0)
    return bodies


def braces_balanced(code: str) -> bool:
    t = tokenize_clean(code)
    return t.count("{") == t.count("}")


# ---------------------------------------------------------------- A1-A5
def a1_corrupted(code: str):
    s = code.strip()
    if "##" in tokenize_clean(s):
        return "'##' token pasting"
    if re.search(r"^\s*#\s*include\b", s, re.M):
        return "#include inside the function"
    if not s.endswith("}"):
        return "does not end in '}'"
    if top_level_bodies(s) > 1:
        return f"{top_level_bodies(s)} top-level bodies"
    return None


def callee_definitions(bank_rows):
    defs = {}
    for r in bank_rows:
        name = func_name(r["func"])
        if name and name not in defs:
            defs[name] = r
    return defs


def a3_non_releasing(diff, defs):
    rem = Counter(c for l in diff.removed for c in _calls(l))
    add = Counter(c for l in diff.added for c in _calls(l))
    new_rel = [c for c in (add - rem) if RELEASE_CALL_RE.search(c + "(")]
    if not new_rel:
        return None
    verdicts = []
    for c in new_rel:
        d = defs.get(c)
        if d is None:
            return None                      # unknown callee: keep the stage 2 judgement
        body = d["func"].split("{", 1)[-1]
        inner = [x for x in _calls(body) if x != c and RELEASE_CALL_RE.search(x + "(")]
        verdicts.append((c, d["id"], inner))
    if all(not inner for _, _, inner in verdicts):
        c, did, _ = verdicts[0]
        return f"{c}() defined at {did} releases nothing"
    return None


def a4_outside_definitions(diff):
    if not diff.hunks or len(diff.removed) != len(diff.added):
        return None
    macro_only, types_only, n_swapped = True, True, 0
    for r, a in zip(diff.removed, diff.added):
        rt, at = r.split(), a.split()
        if len(rt) != len(at):
            return None
        changed = [(x, y) for x, y in zip(rt, at) if x != y]
        if not changed:
            continue
        n_swapped += 1
        if not all(re.fullmatch(r"[A-Z][A-Z0-9_]+", x) and re.fullmatch(r"[A-Z][A-Z0-9_]+", y) for x, y in changed):
            macro_only = False
        if not all(INT_TYPES_RE.fullmatch(x) and INT_TYPES_RE.fullmatch(y) for x, y in changed):
            types_only = False
    if n_swapped == 0:                       # lines only moved (reordering), nothing swapped
        return None
    if macro_only:
        return "only an ALL_CAPS macro is swapped; its definition is outside the function"
    if types_only:
        return "only integer types of locals change; the operand types are defined outside the function"
    return None


def a5_category(diff):
    rem = set(c for l in diff.removed for c in _calls(l))
    add = set(c for l in diff.added for c in _calls(l))
    for c in sorted(add - rem):
        if SAFE_VARIANT_RE.match(c):
            return c
    return None


def stage3_reveal(keeps, cands, defs):
    """A1-A5 over Stage 2 keep pairs; returns {pair_id: override}."""
    overrides = {}
    seen = {}
    for pid in sorted(keeps, key=lambda p: (len(cands[p]["before_code"]), p)):
        c = cands[pid]
        reason = a1_corrupted(c["before_code"]) or a1_corrupted(c["after_code"])
        if reason:
            overrides[pid] = {"verdict": "reject", "rule": "A1", "reason": f"corrupted extraction: {reason}"}
            continue
        d = line_diff(c["before_code"], c["after_code"])
        key = sha(json.dumps([func_name(c["before_code"]), d.removed, d.added]))
        if key in seen:
            overrides[pid] = {"verdict": "reject", "rule": "A2", "reason": f"same change as kept pair {seen[key]}"}
            continue
        seen[key] = pid
        if keeps[pid].get("vuln_category") == "memory_resource_leak":
            reason = a3_non_releasing(d, defs)
            if reason:
                overrides[pid] = {"verdict": "reject", "rule": "A3", "reason": reason}
                continue
        reason = a4_outside_definitions(d)
        if reason:
            overrides[pid] = {"verdict": "borderline", "rule": "A4", "reason": reason}
            continue
        safe = a5_category(d)
        if safe and keeps[pid].get("vuln_category") != "auth_access_or_path_validation":
            overrides[pid] = {"verdict": "keep", "rule": "A5", "reason": f"call replaced by {safe}",
                              "vuln_category": "auth_access_or_path_validation",
                              "cwe_id": CATEGORY_TO_CWE["auth_access_or_path_validation"]}
    return overrides


def stage3_devign(keeps, cands, forbidden_toks):
    """The deterministic Devign Stage 3 checks of devign step3_verify_clean_pool.py."""
    overrides, seen_vid, seen_hp = {}, {}, {}
    for pid in sorted(keeps, key=lambda p: (0 if cands[p].get("legacy_b3v2") else 1, p)):
        c = cands[pid]
        bc, ac = c["before_code"].strip(), c["after_code"].strip()
        vid, hp = str(c["vulnerable_id"]), (c["before_raw_sha256"], c["after_raw_sha256"])
        if vid in seen_vid:
            overrides[pid] = {"verdict": "reject", "reason": f"duplicate vulnerable_id with {seen_vid[vid]}"}
        elif hp in seen_hp:
            overrides[pid] = {"verdict": "reject", "reason": f"duplicate raw pair with {seen_hp[hp]}"}
        elif not bc.endswith("}") or not ac.endswith("}") or not braces_balanced(bc) or not braces_balanced(ac):
            overrides[pid] = {"verdict": "borderline", "reason": "truncated or unbalanced function"}
        elif "\\ {" in bc or "\\ {" in ac or re.search(r"#\s*if 0", bc + ac):
            overrides[pid] = {"verdict": "reject", "reason": "macro continuation or #if 0 block"}
        elif tokenize_clean(bc) in forbidden_toks or tokenize_clean(ac) in forbidden_toks:
            overrides[pid] = {"verdict": "reject", "reason": "token overlap with validation/test"}
        else:
            seen_vid[vid], seen_hp[hp] = pid, pid
    return overrides


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    report = {}

    # ---- ReVeal: rules A1-A5 against the hand-made overrides, on the assistant's Stage 2 keeps
    ds = "reveal"
    cands = {c["pair_id"]: c for c in read_jsonl(CALRAG / f"{ds}_pair_cleaning/output/stage1_candidates.jsonl")}
    ai = {v["pair_id"]: v for v in read_jsonl(CALRAG / f"{ds}_pair_cleaning/output/stage2_verdicts.jsonl")}
    manual = json.loads((CALRAG / f"{ds}_pair_cleaning/output/adversarial_overrides.json").read_text(encoding="utf-8"))
    defs = callee_definitions(read_jsonl(Path(str(BANK).format(ds=ds))))
    ai_keeps = {p: v for p, v in ai.items() if v["verdict"] == "keep"}
    rule_ov = stage3_reveal(ai_keeps, cands, defs)
    (OUT / "reveal_stage3_rule_overrides.json").write_text(json.dumps(rule_ov, indent=2, ensure_ascii=False) + "\n",
                                                           encoding="utf-8")
    same = [p for p in manual if p in rule_ov and rule_ov[p]["verdict"] == manual[p]["verdict"]]
    report["reveal_stage3_on_assistant_keeps"] = {
        "n_stage2_keeps": len(ai_keeps),
        "n_manual_overrides": len(manual),
        "n_rule_overrides": len(rule_ov),
        "manual_reproduced_same_action": len(same),
        "manual_missed": sorted(set(manual) - set(same)),
        "rule_extra": {p: rule_ov[p] for p in sorted(set(rule_ov) - set(manual))},
        "rule_overrides_by_rule": dict(Counter(v["rule"] for v in rule_ov.values())),
    }
    final_keep = {p for p in ai_keeps if rule_ov.get(p, {}).get("verdict", "keep") == "keep"}
    official = {r["pair_id"] for r in read_jsonl(CALRAG / f"{ds}_pair_cleaning/output/clean_{ds}_pairs.jsonl")}
    report["reveal_stage3_on_assistant_keeps"]["pool_with_rule_stage3"] = len(final_keep)
    report["reveal_stage3_on_assistant_keeps"]["overlap_with_official_pool"] = len(final_keep & official)

    # ---- fully rule-based pipeline: Stage 1 (code) -> Stage 2 rules -> Stage 3 rules
    for ds in ("devign", "reveal"):
        cands = {c["pair_id"]: c for c in read_jsonl(CALRAG / f"{ds}_pair_cleaning/output/stage1_candidates.jsonl")}
        rule2 = {v["pair_id"]: v for v in read_jsonl(OUT / f"{ds}_stage2_rule_verdicts.jsonl")}
        keeps = {p: v for p, v in rule2.items() if v["verdict"] == "keep"}
        if ds == "reveal":
            ov = stage3_reveal(keeps, cands, defs)
        else:
            forbidden = set()
            for split in ("validation", "test"):
                for r in read_jsonl(Path(str(FREEZE).format(ds=ds)) / f"{split}_raw.jsonl"):
                    if isinstance(r.get("func"), str) and r["func"].strip():
                        forbidden.add(tokenize_clean(r["func"]))
            ov = stage3_devign(keeps, cands, forbidden)
        pool = []
        for p in sorted(keeps):
            o = ov.get(p, {})
            if o.get("verdict", "keep") != "keep":
                continue
            v = dict(keeps[p])
            if o.get("vuln_category"):
                v["vuln_category"], v["cwe_id"] = o["vuln_category"], o["cwe_id"]
            c = cands[p]
            pool.append({"pair_id": p, "vulnerable_id": c["vulnerable_id"], "patched_id": c.get("patched_id"),
                         "before_code": c["before_code"], "after_code": c["after_code"],
                         "vuln_category": v["vuln_category"], "cwe_id": v["cwe_id"],
                         "verified_fix_summary": v["verified_fix_summary"], "rule_trace": v["rule_trace"]})
        with (OUT / f"{ds}_rule_clean_pairs.jsonl").open("w", encoding="utf-8", newline="\n") as f:
            for r in pool:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
        official = {r["pair_id"] for r in read_jsonl(CALRAG / f"{ds}_pair_cleaning/output/clean_{ds}_pairs.jsonl")}
        reviewed = {v["pair_id"] for v in read_jsonl(CALRAG / f"{ds}_pair_cleaning/output/stage2_verdicts.jsonl")}
        ids = {r["pair_id"] for r in pool}
        report[f"{ds}_fully_rule_based"] = {
            "stage1_candidates": len(cands),
            "stage2_rule_keeps": len(keeps),
            "stage3_rule_overrides": dict(Counter(o["verdict"] for o in ov.values())),
            "rule_pool": len(pool),
            "official_pool": len(official),
            "overlap": len(ids & official),
            "official_pairs_recovered": round(len(ids & official) / len(official), 4),
            "rule_pool_pairs_in_official": round(len(ids & official) / len(ids), 4) if ids else None,
            "rule_pool_within_assistant_reviewed": len(ids & reviewed),
            "rule_pool_from_assistant_unreviewed": len(ids - reviewed),
            "official_pairs_recovered_within_reviewed": round(len(ids & official) / len(official), 4),
            "rule_pool_reviewed_pairs_in_official": round(len(ids & reviewed & official) / len(ids & reviewed), 4)
            if ids & reviewed else None,
        }
    (OUT / "stage3_agreement.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=1, ensure_ascii=False)[:4000])


if __name__ == "__main__":
    main()
