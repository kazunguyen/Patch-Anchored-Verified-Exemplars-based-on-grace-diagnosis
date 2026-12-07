#!/usr/bin/env python3
"""Render Full Test prompts (2,732 Devign + 2,274 ReVeal) for P0-df and P0-df-flip,
embed locked validation thresholds into each bundle, stage 4 Kaggle bundles,
and launch 4 parallel GPU sessions.
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import zipfile
from pathlib import Path
from typing import Any, Dict

os.environ["HF_HUB_OFFLINE"] = "1"

FT_DIR = Path(__file__).resolve().parents[1]
REPO = FT_DIR.parents[1]
CALRAG = REPO / "GRACE_CalibratedRAG"
GRACE = REPO / "GRACE"
WF = GRACE / "shared/kaggle_workflow"
sys.path[:0] = [str(WF), str(GRACE / "shared/diagnostic_kit/src")]

from grace_diag.probes import ANSWER, LABEL_WORD, QUESTION, ROLE  # noqa: E402
from grace_diag.token_budget import TokenCounter  # noqa: E402
from workflow_io import COUNTS, digest, frozen_labels, key, prompt_set, read_json, text_hash, write_json  # noqa: E402

FREEZE = GRACE / "output/research_freeze_20261101"
THRESHOLDS_PATH = CALRAG / "full_validation/output/thresholds_calrag.json"
RUNTIME_LOCKED_FILES = (
    "inference_runtime_lock.json",
    "grace_runtime_contract.py",
    "b3_native_runtime.py",
    "kaggle_run.py",
)
MODEL_KERNEL = "quangdung1111/qwen3coder30b-prepare-notebook"
SEED = 42
ARMS = ("P0-df", "P0-df-flip")
DATASETS = ("devign", "reveal")

ACCOUNTS = {
    "quang": {"owner": "quangdung1111", "home": None},
    "duchuy": {"owner": "duchuynguyen1802", "home": Path("C:/Users/yungn/.kaggle-duchuy/profile")},
    "huuhieu": {"owner": "huuhieu3333", "home": Path("C:/Users/yungn/.kaggle-huuhieu3333/profile")},
    "tomandjerry": {"owner": "tomandjerry223", "home": Path("C:/Users/yungn/.kaggle-tomandjerry223/profile")},
}
JOB_ASSIGNMENT = [
    ("P0-df", "devign", "quang"),
    ("P0-df", "reveal", "duchuy"),
    ("P0-df-flip", "devign", "huuhieu"),
    ("P0-df-flip", "reveal", "tomandjerry"),
]


def kaggle(account: str, *args: str, check: bool = True) -> str:
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    home = ACCOUNTS[account]["home"]
    if home is not None:
        env["HOME"] = str(home)
        env["USERPROFILE"] = str(home)
    p = subprocess.run(["kaggle", *args], env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
    out = (p.stdout or "") + (p.stderr or "")
    if check and p.returncode:
        raise RuntimeError(f"kaggle {' '.join(args)} failed: {out[-600:]}")
    return out


def slug_of(arm: str, ds: str) -> str:
    return f"grace-calrag-{arm.lower()}-test-{ds}"


def staged_kaggle_setup() -> str:
    text = (WF / "kaggle_setup.py").read_text(encoding="utf-8")
    anchor = "    subprocess.run([*pip, *pinned], check=True, env=env)\n"
    extra = "    subprocess.run([*pip, 'diskcache', 'jinja2', 'typing-extensions'], check=True, env=env)\n"
    assert anchor in text
    return text.replace(anchor, anchor + extra)


def staged_workflow_io(dataset: str) -> str:
    text = (WF / "workflow_io.py").read_text(encoding="utf-8")
    old_ds = "DATASETS = ('devign', 'reveal')"
    old_par = "PARENTS = {'B2-flip': 'B2', 'B2-rep': 'B2', 'B3-swap': 'B3', 'B3-flip': 'B3'}"
    old_arms = (
        "ARMS = ('B0', 'B1', 'B1-full', 'B1-shuf', 'B2', 'B2-flip', 'B2-rep', 'B2-rand',\n"
        "        'B2-nolabel', 'B2-labelonly', 'B3', 'B3-nodiff', 'B3-swap', 'B3-flip')"
    )
    assert old_ds in text and old_par in text and old_arms in text
    text = text.replace(old_ds, f"DATASETS = ({dataset!r},)")
    text = text.replace(old_par, "PARENTS = {'P0-df-flip': 'P0-df'}")
    text = text.replace(old_arms, f"ARMS = {ARMS!r}")
    return text


def render_prompts(counter: TokenCounter) -> None:
    for ds in DATASETS:
        targets = frozen_labels(FREEZE, ds, "test")
        raw_funcs = {
            str(r["id"]): r["func"]
            for r in map(json.loads, (FREEZE / f"{ds}/test_raw.jsonl").open(encoding="utf-8"))
        }
        donor_bank = {
            str(r["id"]): {"func": r["func"], "target": int(r["target"])}
            for r in map(json.loads, (GRACE / f"output/local_full/donor_bank/{ds}_new_bank.jsonl").open(encoding="utf-8"))
        }
        b2_recs = {
            str(r["id"]): r
            for r in map(json.loads, (GRACE / f"history/{ds}/test/B2/42/records.jsonl").open(encoding="utf-8"))
        }
        assert set(targets.keys()) == set(raw_funcs.keys()) == set(b2_recs.keys())

        for arm in ARMS:
            out_path = FT_DIR / "prompts" / arm / ds / "test" / "prompts.jsonl"
            out_path.parent.mkdir(parents=True, exist_ok=True)
            with out_path.open("w", encoding="utf-8", newline="\n") as f:
                for uid in sorted(targets.keys()):
                    did = str(b2_recs[uid]["demo_ids"][0])
                    d = donor_bank[did]
                    shown_lbl = (1 - d["target"]) if arm == "P0-df-flip" else d["target"]
                    dfit = counter.fit(d["func"].strip(), 1500)
                    tfit = counter.fit(raw_funcs[uid].strip(), 3000, marker="\n/* [TRUNCATED TARGET] */")
                    ref = f"The following is a related example, and it is {LABEL_WORD[shown_lbl]}.\n{dfit.text}"
                    prompt = "\n\n".join([ROLE, ref, "Target C/C++ function to audit:\n" + tfit.text, QUESTION, ANSWER])
                    assert counter.count_chat(prompt) + 64 <= 8192
                    row = {
                        "id": uid,
                        "prompt": prompt,
                        "prompt_sha256": text_hash(prompt),
                        "demo_ids": [did],
                    }
                    f.write(json.dumps(row, ensure_ascii=False, allow_nan=False) + "\n")
            print(f"Rendered TEST {arm}/{ds}: {len(targets)} prompts")


def build_bundle(arm: str, ds: str, owner: str, counter: TokenCounter) -> Path:
    runtime_sha = digest(WF / "inference_runtime_lock.json")
    slug = slug_of(arm, ds)
    dest = FT_DIR / "kaggle" / arm / ds
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)

    targets = frozen_labels(FREEZE, ds, "test")
    prompts_path = FT_DIR / "prompts" / arm / ds / "test" / "prompts.jsonl"
    group_name = f"seed_{SEED}/{ds}/test"
    registry = read_json(THRESHOLDS_PATH)["thresholds"]

    with tempfile.TemporaryDirectory(dir=dest) as tmp:
        staging = Path(tmp)
        by_id = {}
        for line in prompts_path.open(encoding="utf-8"):
            r = json.loads(line)
            assert "label" not in r
            uid = str(r["id"])
            by_id[uid] = {
                "id": uid,
                "prompt": r["prompt"],
                "prompt_sha256": r["prompt_sha256"],
                "demo_ids": r.get("demo_ids", []),
                "tokens": None,
                "graph_missing": None,
            }
        assert by_id.keys() == targets.keys() and len(by_id) == COUNTS[ds, "test"]

        members = {name: WF / name for name in RUNTIME_LOCKED_FILES}
        (staging / "kaggle_setup.py").write_text(staged_kaggle_setup(), encoding="utf-8", newline="\n")
        members["kaggle_setup.py"] = staging / "kaggle_setup.py"
        (staging / "workflow_io.py").write_text(staged_workflow_io(ds), encoding="utf-8", newline="\n")
        members["workflow_io.py"] = staging / "workflow_io.py"

        # Embed locked threshold receipt
        t_entry = registry[key(ds, arm, SEED)]
        receipt = {
            "arm": arm,
            "state": "locked",
            "runtime_sha256": runtime_sha,
            "thresholds": {key(ds, arm, SEED): {"tau": t_entry["tau"], "policy": t_entry["policy"]}},
        }
        write_json(staging / "thresholds.json", receipt)
        members["thresholds.json"] = staging / "thresholds.json"

        rel = f"{group_name}/prompts.jsonl"
        p_out = staging / rel
        p_out.parent.mkdir(parents=True, exist_ok=True)
        with p_out.open("w", encoding="utf-8", newline="\n") as f:
            for row in by_id.values():
                f.write(json.dumps(row, ensure_ascii=False, allow_nan=False) + "\n")
        members[rel] = p_out

        manifest = {
            "arm": arm,
            "split": "test",
            "schema": "grace_kaggle_bundle_v1",
            "runtime_sha256": runtime_sha,
            "groups": {
                group_name: {
                    "dataset": ds,
                    "seed": SEED,
                    "count": len(by_id),
                    "path": rel,
                    "prompt_set_sha256": prompt_set(by_id),
                    "historical_match": False,
                }
            },
            "files": {n: digest(p) for n, p in members.items()},
        }
        m_path = staging / "bundle_manifest.json"
        write_json(m_path, manifest)

        ds_dir = dest / "dataset"
        ds_dir.mkdir()
        bundle_name = f"{slug}.zip"
        with zipfile.ZipFile(staging / bundle_name, "w", zipfile.ZIP_DEFLATED) as zf:
            zf.write(m_path, "bundle_manifest.json")
            for n, p in members.items():
                zf.write(p, n)
        (staging / bundle_name).replace(ds_dir / bundle_name)
        write_json(dest / "bundle_manifest.json", manifest)
        write_json(ds_dir / "dataset-metadata.json", {"id": f"{owner}/{slug}-inputs", "title": f"{slug} inputs", "licenses": [{"name": "other"}]})

        nb = read_json(GRACE / "B3s/B3/notebooks/04_test.ipynb")
        cell, = [c for c in nb["cells"] if c.get("metadata", {}).get("bundle_config")]
        cell["source"] = (
            f"ARM = {arm!r}\nSPLIT = 'test'\nBUNDLE_NAME = {bundle_name!r}\n"
            f"EXPECTED_MANIFEST_SHA256 = {digest(m_path)!r}\n"
        ).splitlines(keepends=True)
        nb["cells"][0]["source"] = [f"# Full Test: {arm} ({ds})\n"]
        k_dir = dest / "kernel"
        k_dir.mkdir(parents=True, exist_ok=True)
        write_json(k_dir / "04_test.ipynb", nb)
        write_json(
            k_dir / "kernel-metadata.json",
            {
                "id": f"{owner}/{slug}",
                "title": slug,
                "code_file": "04_test.ipynb",
                "language": "python",
                "kernel_type": "notebook",
                "is_private": "true",
                "enable_gpu": "true",
                "enable_internet": "true",
                "kernel_sources": [MODEL_KERNEL],
                "dataset_sources": [f"{owner}/{slug}-inputs"],
                "competition_sources": [],
                "model_sources": [],
            },
        )
    return dest


def push_one(arm: str, ds: str, account: str, counter: TokenCounter) -> Dict[str, Any]:
    owner = ACCOUNTS[account]["owner"]
    dest = build_bundle(arm, ds, owner, counter)
    slug = slug_of(arm, ds)
    dataset_ref = f"{owner}/{slug}-inputs"
    kernel_ref = f"{owner}/{slug}"

    out_ds = kaggle(account, "datasets", "create", "-p", str(dest / "dataset"), check=False)
    if "already" in out_ds.lower() or "exists" in out_ds.lower() or "409" in out_ds:
        kaggle(account, "datasets", "version", "-p", str(dest / "dataset"), "-m", "refresh")
    for _ in range(30):
        st = kaggle(account, "datasets", "status", dataset_ref, check=False).strip()
        if "ready" in st.lower():
            break
        time.sleep(5)
    kaggle(account, "kernels", "push", "-p", str(dest / "kernel"), "--accelerator", "NvidiaTeslaT4")
    time.sleep(3)
    k_st = kaggle(account, "kernels", "status", kernel_ref, check=False).strip()
    return {
        "arm": arm,
        "dataset": ds,
        "account": account,
        "owner": owner,
        "dataset_ref": dataset_ref,
        "kernel_ref": kernel_ref,
        "initial_status": k_st,
        "dataset_dir": str(dest / "dataset"),
        "kernel_dir": str(dest / "kernel"),
    }


def main() -> None:
    assert THRESHOLDS_PATH.exists(), "Locked thresholds_calrag.json must exist first"
    tok = read_json(WF / "inference_runtime_lock.json")["tokenizer"]
    counter = TokenCounter(tok["repo"], revision=tok["revision"])
    assert not counter.approx and counter.tok.chat_template

    render_prompts(counter)
    launched = []
    for arm, ds, acc in JOB_ASSIGNMENT:
        launched.append(push_one(arm, ds, acc, counter))
    out = {"launched_sessions": launched}
    out_path = FT_DIR / "output/full_test_launch_manifest.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
