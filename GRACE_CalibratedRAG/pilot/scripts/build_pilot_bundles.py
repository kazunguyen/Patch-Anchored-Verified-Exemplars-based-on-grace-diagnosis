#!/usr/bin/env python3
"""Stage 5 standalone Kaggle bundles (dataset/ + kernel/ + bundle_manifest.json)
for the 5 Pilot arms: P0-df, P1-rule, P2-rule-diff, P3-rule-rand, P4-rule-flip.

Each bundle covers BOTH devign and reveal at split='pilot' so 5 Kaggle GPU sessions
cover the entire Pilot experiment in parallel.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import sys
import tempfile
import zipfile
from pathlib import Path
from typing import Dict

os.environ["HF_HUB_OFFLINE"] = "1"

PILOT_DIR = Path(__file__).resolve().parents[1]
REPO = PILOT_DIR.parents[1]
GRACE = REPO / "GRACE"
WF = GRACE / "shared/kaggle_workflow"
sys.path[:0] = [str(WF), str(GRACE / "shared/diagnostic_kit/src")]

from grace_diag.token_budget import TokenCounter  # noqa: E402
from workflow_io import digest, prompt_set, read_json, text_hash, write_json  # noqa: E402

PROMPTS_DIR = PILOT_DIR / "prompts"
KAGGLE_OUT = PILOT_DIR / "kaggle"
RUNTIME_LOCKED_FILES = (
    "inference_runtime_lock.json",
    "grace_runtime_contract.py",
    "b3_native_runtime.py",
    "kaggle_run.py",
)
ARMS = ("P0-df", "P1-rule", "P2-rule-diff", "P3-rule-rand", "P4-rule-flip")
SEED = 42


def slug_of(arm: str) -> str:
    return f"grace-calrag-{arm.lower()}-pilot"


def staged_kaggle_setup() -> str:
    text = (WF / "kaggle_setup.py").read_text(encoding="utf-8")
    anchor = "    subprocess.run([*pip, *pinned], check=True, env=env)\n"
    if anchor not in text:
        raise ValueError("kaggle_setup.py anchor not found")
    extra = "    subprocess.run([*pip, 'diskcache', 'jinja2', 'typing-extensions'], check=True, env=env)\n"
    return text.replace(anchor, anchor + extra)


def staged_workflow_io(counts_by_ds: Dict[str, int]) -> str:
    text = (WF / "workflow_io.py").read_text(encoding="utf-8")
    old_spl = "SPLITS = ('validation', 'test')"
    old_cnt = (
        "COUNTS = {('devign', 'validation'): 2732, ('devign', 'test'): 2732,\n"
        "          ('reveal', 'validation'): 2273, ('reveal', 'test'): 2274}"
    )
    old_par = "PARENTS = {'B2-flip': 'B2', 'B2-rep': 'B2', 'B3-swap': 'B3', 'B3-flip': 'B3'}"
    old_arms = (
        "ARMS = ('B0', 'B1', 'B1-full', 'B1-shuf', 'B2', 'B2-flip', 'B2-rep', 'B2-rand',\n"
        "        'B2-nolabel', 'B2-labelonly', 'B3', 'B3-nodiff', 'B3-swap', 'B3-flip')"
    )
    for anc in (old_spl, old_cnt, old_par, old_arms):
        if anc not in text:
            raise ValueError(f"workflow_io.py anchor missing: {anc[:40]}")
    new_cnt = (
        f"COUNTS = {{('devign', 'pilot'): {counts_by_ds['devign']}, "
        f"('reveal', 'pilot'): {counts_by_ds['reveal']}}}"
    )
    new_arms = f"ARMS = {ARMS!r}"
    text = text.replace(old_spl, "SPLITS = ('pilot',)")
    text = text.replace(old_cnt, new_cnt)
    text = text.replace(old_par, "PARENTS = {}")
    text = text.replace(old_arms, new_arms)
    return text


def build_one(arm: str, owner: str, model_kernel: str, counter: TokenCounter) -> Path:
    if not re.fullmatch(r"[a-z0-9-]+", owner) or not re.fullmatch(r"[a-z0-9-]+/[a-z0-9-]+", model_kernel):
        raise ValueError(f"Invalid owner or model_kernel: {owner}, {model_kernel}")
    runtime = read_json(WF / "inference_runtime_lock.json")
    runtime_sha = digest(WF / "inference_runtime_lock.json")
    slug = slug_of(arm)
    dest = KAGGLE_OUT / arm
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)

    counts_by_ds: Dict[str, int] = {}
    groups_manifest: Dict[str, Dict] = {}

    with tempfile.TemporaryDirectory(dir=dest) as tmp:
        staging = Path(tmp)
        members = {name: WF / name for name in RUNTIME_LOCKED_FILES}
        (staging / "kaggle_setup.py").write_text(staged_kaggle_setup(), encoding="utf-8", newline="\n")
        members["kaggle_setup.py"] = staging / "kaggle_setup.py"

        for ds in ("devign", "reveal"):
            prompts_path = PROMPTS_DIR / arm / ds / "pilot" / "prompts.jsonl"
            by_id = {}
            for line in prompts_path.open(encoding="utf-8"):
                if not line.strip():
                    continue
                r = json.loads(line)
                assert "label" not in r, f"Forbidden label in prompt row {r.get('id')}"
                uid = str(r["id"])
                if uid in by_id:
                    raise ValueError(f"Duplicate id {uid}")
                if text_hash(r["prompt"]) != r["prompt_sha256"]:
                    raise ValueError(f"Prompt sha mismatch {uid}")
                if counter.count_chat(r["prompt"]) + 64 > runtime["constructor"]["n_ctx"]:
                    raise ValueError(f"Prompt exceeds n_ctx: {uid}")
                by_id[uid] = {
                    "id": uid,
                    "prompt": r["prompt"],
                    "prompt_sha256": r["prompt_sha256"],
                    "demo_ids": r.get("demo_ids", []),
                    "tokens": None,
                    "graph_missing": None,
                }
            counts_by_ds[ds] = len(by_id)
            group_name = f"seed_{SEED}/{ds}/pilot"
            rel_path = f"{group_name}/prompts.jsonl"
            out_p = staging / rel_path
            out_p.parent.mkdir(parents=True, exist_ok=True)
            with out_p.open("w", encoding="utf-8", newline="\n") as f:
                for row in by_id.values():
                    f.write(json.dumps(row, ensure_ascii=False, allow_nan=False) + "\n")
            members[rel_path] = out_p
            groups_manifest[group_name] = {
                "dataset": ds,
                "seed": SEED,
                "count": len(by_id),
                "path": rel_path,
                "prompt_set_sha256": prompt_set(by_id),
                "historical_match": False,
            }

        (staging / "workflow_io.py").write_text(staged_workflow_io(counts_by_ds), encoding="utf-8", newline="\n")
        members["workflow_io.py"] = staging / "workflow_io.py"

        manifest = {
            "arm": arm,
            "split": "pilot",
            "schema": "grace_kaggle_bundle_v1",
            "runtime_sha256": runtime_sha,
            "groups": groups_manifest,
            "files": {n: digest(p) for n, p in members.items()},
        }
        manifest_path = staging / "bundle_manifest.json"
        write_json(manifest_path, manifest)

        dataset_dir = dest / "dataset"
        dataset_dir.mkdir()
        bundle_name = f"{slug}.zip"
        with zipfile.ZipFile(staging / bundle_name, "w", zipfile.ZIP_DEFLATED) as zf:
            zf.write(manifest_path, "bundle_manifest.json")
            for n, p in members.items():
                zf.write(p, n)
        (staging / bundle_name).replace(dataset_dir / bundle_name)
        write_json(dest / "bundle_manifest.json", manifest)
        write_json(
            dataset_dir / "dataset-metadata.json",
            {"id": f"{owner}/{slug}-inputs", "title": f"{slug} inputs", "licenses": [{"name": "other"}]},
        )

        nb_name = "02_pilot.ipynb"
        notebook = read_json(GRACE / "B3s/B3/notebooks/02_validation.ipynb")
        cell, = [c for c in notebook["cells"] if c.get("metadata", {}).get("bundle_config")]
        cell["source"] = (
            f"ARM = {arm!r}\n"
            f"SPLIT = 'pilot'\n"
            f"BUNDLE_NAME = {bundle_name!r}\n"
            f"EXPECTED_MANIFEST_SHA256 = {digest(manifest_path)!r}\n"
        ).splitlines(keepends=True)
        notebook["cells"][0]["source"] = [
            f"# Calibrated Abstract-Rule RAG Pilot: {arm}\n",
            "\n",
            "Chạy suy luận Pilot trên Kaggle 2 x Tesla T4 với hợp đồng Qwen3-Coder khóa cứng.\n",
        ]
        kernel_dir = dest / "kernel"
        kernel_dir.mkdir(parents=True, exist_ok=True)
        write_json(kernel_dir / nb_name, notebook)
        write_json(
            kernel_dir / "kernel-metadata.json",
            {
                "id": f"{owner}/{slug}",
                "title": slug,
                "code_file": nb_name,
                "language": "python",
                "kernel_type": "notebook",
                "is_private": "true",
                "enable_gpu": "true",
                "enable_internet": "true",
                "kernel_sources": [model_kernel],
                "dataset_sources": [f"{owner}/{slug}-inputs"],
                "competition_sources": [],
                "model_sources": [],
            },
        )
    print(f"Built {slug}: devign={counts_by_ds['devign']}, reveal={counts_by_ds['reveal']}, manifest={digest(dest / 'bundle_manifest.json')[:12]}")
    return dest


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--arm", choices=ARMS, default=None)
    ap.add_argument("--owner", default="quangdung1111")
    ap.add_argument("--model-kernel", default="quangdung1111/qwen3coder30b-prepare-notebook")
    args = ap.parse_args()

    runtime = read_json(WF / "inference_runtime_lock.json")
    tok = runtime["tokenizer"]
    counter = TokenCounter(tok["repo"], revision=tok["revision"])
    assert not counter.approx and counter.tok.chat_template

    arms = (args.arm,) if args.arm else ARMS
    for arm in arms:
        build_one(arm, args.owner, args.model_kernel, counter)


if __name__ == "__main__":
    main()
