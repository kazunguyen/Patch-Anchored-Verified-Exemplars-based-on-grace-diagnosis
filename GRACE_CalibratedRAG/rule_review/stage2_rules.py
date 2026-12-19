#!/usr/bin/env python3
"""Run the deterministic Stage 2 rules on every Stage 1 candidate and compare them with the stored
AI-assistant verdicts.

Usage: python stage2_rules.py {devign|reveal}

Outputs (rule_review/output/):
  <ds>_stage2_rule_verdicts.jsonl   one rule verdict per Stage 1 candidate (all candidates, not only the
                                    ones the assistant reviewed)
  <ds>_stage2_agreement.json        agreement with stage2_verdicts.jsonl on the reviewed pairs, split into a
                                    development half (used while writing the rules) and a held-out half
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
from semantic_rules import review  # noqa: E402

CALRAG = HERE.parent
REPO = CALRAG.parent
FREEZE = REPO / "GRACE/output/research_freeze_20261101"
PATCH_CACHE = REPO / "GRACE/output/b3v2/patch_cache"
PATCH_REPOS = {"ffmpeg": "FFmpeg__FFmpeg", "qemu": "qemu__qemu"}
OUT = HERE / "output"
LABELS = ("keep", "borderline", "reject")
# Sign-off trailers carry names, not content ("Signed-off-by" would match the word "signed").
TRAILER_RE = re.compile(r"^(Signed-off-by|Reviewed-by|Acked-by|Tested-by|Cc|CC|Reported-by|Suggested-by|"
                        r"Message-Id|Message-ID|Co-authored-by|Backport-of|git-svn-id|Originally committed as)\b")


def read_jsonl(path: Path):
    with path.open(encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def is_holdout(pair_id: str) -> bool:
    return int(hashlib.sha256(pair_id.encode("utf-8")).hexdigest()[:8], 16) % 2 == 1


def commit_message(project: str, commit: str):
    path = PATCH_CACHE / PATCH_REPOS.get(project.lower(), "?") / f"{commit}.patch"
    if not path.is_file():
        return None
    lines, on = [], False
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        if line.startswith("Subject:"):
            on = True
            line = line.split("]", 1)[-1] if "[PATCH" in line else line[len("Subject:"):]
        elif on and line.strip() == "---":
            break
        if on and not TRAILER_RE.match(line.strip()):
            lines.append(line.strip())
    return "\n".join(lines).strip()


def kappa(pairs):
    n = len(pairs)
    if not n:
        return None
    po = sum(a == b for a, b in pairs) / n
    ca, cb = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    pe = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / (n * n)
    return (po - pe) / (1 - pe) if pe < 1 else None


def agreement(rows):
    pairs = [(r["ai"], r["rule"]) for r in rows]
    n = len(pairs)
    conf = {a: {b: sum(1 for x, y in pairs if x == a and y == b) for b in LABELS} for a in LABELS}
    rk = sum(1 for _, y in pairs if y == "keep")
    ak = sum(1 for x, _ in pairs if x == "keep")
    both = sum(1 for x, y in pairs if x == y == "keep")
    cat_both = [r for r in rows if r["ai"] == r["rule"] == "keep"]
    bin_pairs = [(x == "keep", y == "keep") for x, y in pairs]
    return {
        "n": n,
        "accuracy_3class": round(sum(a == b for a, b in pairs) / n, 4) if n else None,
        "cohen_kappa_3class": round(kappa(pairs), 4) if n else None,
        "accuracy_keep_vs_rest": round(sum(a == b for a, b in bin_pairs) / n, 4) if n else None,
        "cohen_kappa_keep_vs_rest": round(kappa(bin_pairs), 4) if n else None,
        "keep_precision": round(both / rk, 4) if rk else None,
        "keep_recall": round(both / ak, 4) if ak else None,
        "category_match_on_joint_keep": round(sum(r["ai_cat"] == r["rule_cat"] for r in cat_both) / len(cat_both), 4)
        if cat_both else None,
        "confusion_ai_rows_rule_cols": conf,
    }


def main() -> None:
    ds = sys.argv[1]
    assert ds in ("devign", "reveal")
    clean_dir = CALRAG / f"{ds}_pair_cleaning/output"
    cands = read_jsonl(clean_dir / "stage1_candidates.jsonl")
    ai = {r["pair_id"]: r for r in read_jsonl(clean_dir / "stage2_verdicts.jsonl")}
    manifest = {}
    if ds == "devign":
        manifest = {r["id"]: r for r in read_jsonl(FREEZE / "devign/train_manifest.jsonl")}

    OUT.mkdir(parents=True, exist_ok=True)
    rows, n_msg = [], 0
    with (OUT / f"{ds}_stage2_rule_verdicts.jsonl").open("w", encoding="utf-8", newline="\n") as f:
        for c in cands:
            msg = None
            if ds == "devign":
                m = manifest.get(c["vulnerable_id"], {})
                commit = c.get("commit_id") or m.get("commit_id")
                msg = commit_message(m.get("project", ""), commit) if commit else None
                n_msg += msg is not None
                msg = msg if msg is not None else ""
            v = review(c["before_code"], c["after_code"], commit_message=msg).as_dict()
            rec = {"pair_id": c["pair_id"], **v, "review_stage": "stage2_rules", "reviewer": "semantic_rules.py"}
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            if c["pair_id"] in ai:
                a = ai[c["pair_id"]]
                rows.append({"pair_id": c["pair_id"], "ai": a["verdict"], "rule": v["verdict"],
                             "ai_cat": a.get("vuln_category"), "rule_cat": v["vuln_category"],
                             "holdout": is_holdout(c["pair_id"])})
    all_rule = Counter(json.loads(l)["verdict"] for l in (OUT / f"{ds}_stage2_rule_verdicts.jsonl").open(encoding="utf-8"))
    not_reviewed = [c["pair_id"] for c in cands if c["pair_id"] not in ai]
    rule_by_id = {json.loads(l)["pair_id"]: json.loads(l)["verdict"]
                  for l in (OUT / f"{ds}_stage2_rule_verdicts.jsonl").open(encoding="utf-8")}
    report = {
        "dataset": ds,
        "n_candidates": len(cands),
        "n_ai_reviewed": len(rows),
        "n_commit_messages_found": n_msg if ds == "devign" else None,
        "rule_verdicts_all_candidates": dict(all_rule),
        "rule_verdicts_on_ai_unreviewed": dict(Counter(rule_by_id[p] for p in not_reviewed)),
        "agreement_development_half": agreement([r for r in rows if not r["holdout"]]),
        "agreement_heldout_half": agreement([r for r in rows if r["holdout"]]),
        "agreement_all_reviewed": agreement(rows),
    }
    (OUT / f"{ds}_stage2_agreement.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n",
                                                     encoding="utf-8")
    print(json.dumps({k: report[k] for k in ("dataset", "n_candidates", "n_ai_reviewed", "rule_verdicts_all_candidates")},
                     ensure_ascii=False))
    for k in ("agreement_development_half", "agreement_heldout_half"):
        a = report[k]
        print(k, {x: a[x] for x in ("n", "accuracy_3class", "cohen_kappa_3class", "keep_precision", "keep_recall",
                                    "category_match_on_joint_keep")})
        print("  confusion", a["confusion_ai_rows_rule_cols"])


if __name__ == "__main__":
    main()
