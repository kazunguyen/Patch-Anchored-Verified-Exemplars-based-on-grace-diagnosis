#!/usr/bin/env python3
"""Render Full Test prompts (2,732 Devign + 2,274 ReVeal) for CB-df-gated,
embed locked validation thresholds into each bundle, stage 2 Kaggle bundles,
and launch 2 parallel GPU sessions.
"""
from __future__ import annotations

import difflib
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

import numpy as np

os.environ["HF_HUB_OFFLINE"] = "1"

CB_DIR = Path(__file__).resolve().parents[1]
FV_DIR = CB_DIR / "full_validation"
FT_DIR = CB_DIR / "full_test"
REPO = CB_DIR.parents[1]
CALRAG = REPO / "GRACE_CalibratedRAG"
GRACE = REPO / "GRACE"
WF = GRACE / "shared/kaggle_workflow"
sys.path[:0] = [str(WF), str(GRACE / "shared/diagnostic_kit/src")]

from grace_diag.probes import ANSWER, LABEL_WORD, QUESTION, ROLE  # noqa: E402
from grace_diag.token_budget import TokenCounter  # noqa: E402
from workflow_io import COUNTS, digest, frozen_labels, key, prompt_set, read_json, text_hash, write_json  # noqa: E402

FREEZE = GRACE / "output/research_freeze_20261101"
THRESHOLDS_PATH = FV_DIR / "output/thresholds_cb.json"
RUNTIME_LOCKED_FILES = (
    "inference_runtime_lock.json",
    "grace_runtime_contract.py",
    "b3_native_runtime.py",
    "kaggle_run.py",
)
MODEL_KERNEL = "quangdung1111/qwen3coder30b-prepare-notebook"
SEED = 42
ARM = "CB-df-gated"
GATE_COS_THRESHOLD = 0.25
DATASETS = ("devign", "reveal")

ACCOUNTS = {
    "quang": {"owner": "quangdung1111", "home": None},
    "duchuy": {"owner": "duchuynguyen1802", "home": Path("C:/Users/yungn/.kaggle-duchuy/profile")},
    "huuhieu": {"owner": "huuhieu3333", "home": Path("C:/Users/yungn/.kaggle-huuhieu3333/profile")},
    "tomandjerry": {"owner": "tomandjerry223", "home": Path("C:/Users/yungn/.kaggle-tomandjerry223/profile")},
}
JOB_ASSIGNMENT = [
    ("devign", "huuhieu"),
    ("reveal", "quang"),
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


def slug_of(ds: str) -> str:
    return f"grace-calrag-cb-df-gated-test-{ds}"


def make_unified_diff(pair: Dict[str, Any]) -> str:
    if pair.get("unified_diff"):
        return str(pair["unified_diff"]).strip()
    b_lines = pair["before_code"].splitlines()
    a_lines = pair["after_code"].splitlines()
    diff = list(difflib.unified_diff(b_lines, a_lines, fromfile="vulnerable.c", tofile="patched.c", n=2, lineterm=""))
    return "\n".join(diff)


def jaccard_tokens(a: str, b: str) -> float:
    sa, sb = set(a.split()), set(b.split())
    if not sa or not sb:
        return 0.0
    return len(sa & sb) / len(sa | sb)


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
    text = text.replace(old_par, "PARENTS = {}")
    text = text.replace(old_arms, f"ARMS = ({ARM!r},)")
    return text


def render_prompts(counter: TokenCounter) -> None:
    retrieval_stats: Dict[str, Any] = {}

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

        clean_path = (
            CALRAG / "devign_pair_cleaning/output/clean_devign_pairs.jsonl"
            if ds == "devign"
            else CALRAG / "reveal_pair_cleaning/output/clean_reveal_pairs.jsonl"
        )
        clean_pairs = [json.loads(l) for l in clean_path.open(encoding="utf-8") if l.strip()]

        tr_man = json.loads((GRACE / f"output/local_full/{ds}/embedding_cache/train/manifest.json").read_text(encoding="utf-8"))
        te_man = json.loads((GRACE / f"output/local_full/{ds}/embedding_cache/test/manifest.json").read_text(encoding="utf-8"))
        tr_v = np.load(GRACE / f"output/local_full/{ds}/embedding_cache/train/vectors.npy")
        te_v = np.load(GRACE / f"output/local_full/{ds}/embedding_cache/test/vectors.npy")
        mu = tr_v.mean(axis=0, keepdims=True)
        cov = np.cov(tr_v - mu, rowvar=False)
        evals, evecs = np.linalg.eigh(cov)
        idx = np.argsort(evals)[::-1][:256]
        W = evecs[:, idx] / np.sqrt(np.maximum(evals[idx], 1e-8))
        norm = lambda x: x / np.maximum(np.linalg.norm(x, axis=1, keepdims=True), 1e-12)
        tr_w = norm((tr_v - mu) @ W)
        te_w = norm((te_v - mu) @ W)
        tr_map = {str(r["id"]): tr_w[i] for i, r in enumerate(tr_man["rows"])}
        te_map = {str(r["id"]): te_w[i] for i, r in enumerate(te_man["rows"])}
        clean_mat = np.stack([tr_map[str(p["vulnerable_id"])] for p in clean_pairs])

        gated_count = 0
        out_path = FT_DIR / "prompts" / ARM / ds / "test" / "prompts.jsonl"
        out_path.parent.mkdir(parents=True, exist_ok=True)
        with out_path.open("w", encoding="utf-8", newline="\n") as f:
            for uid in sorted(targets.keys()):
                qvec = te_map[uid]
                cos_sims = clean_mat @ qvec
                top10 = np.argsort(-cos_sims)[:10]
                qcode = raw_funcs[uid]
                best_p, best_score, best_cos = None, -1.0, -1.0
                for ci in top10:
                    p = clean_pairs[int(ci)]
                    c_sim = float(cos_sims[int(ci)])
                    j_sim = jaccard_tokens(qcode, p["before_code"])
                    comb = 0.5 * c_sim + 0.5 * j_sim
                    if comb > best_score:
                        best_score = comb
                        best_p = p
                        best_cos = c_sim
                assert best_p is not None

                tfit = counter.fit(qcode.strip(), 3000, marker="\n/* [TRUNCATED TARGET] */")
                if best_cos >= GATE_COS_THRESHOLD:
                    gated_count += 1
                    bfit = counter.fit(best_p["before_code"].strip(), 1400)
                    dfit = counter.fit(make_unified_diff(best_p), 450)
                    ref = (
                        f"The following is a verified vulnerable example and its minimal security patch ({best_p['cwe_id']}):\n\n"
                        f"Vulnerable (1):\n{bfit.text}\n\n"
                        f"Minimal Security Patch Diff (Before -> After):\n```diff\n{dfit.text}\n```\n\n"
                        f"Verified security fix: {best_p['verified_fix_summary']}"
                    )
                    demo_ids = [str(best_p["vulnerable_id"])]
                else:
                    did = str(b2_recs[uid]["demo_ids"][0])
                    d = donor_bank[did]
                    dfit = counter.fit(d["func"].strip(), 1500)
                    ref = f"The following is a related example, and it is {LABEL_WORD[d['target']]}.\n{dfit.text}"
                    demo_ids = [did]

                prompt = "\n\n".join([ROLE, ref, "Target C/C++ function to audit:\n" + tfit.text, QUESTION, ANSWER])
                assert counter.count_chat(prompt) + 64 <= 8192
                row = {
                    "id": uid,
                    "prompt": prompt,
                    "prompt_sha256": text_hash(prompt),
                    "demo_ids": demo_ids,
                }
                f.write(json.dumps(row, ensure_ascii=False, allow_nan=False) + "\n")

        retrieval_stats[ds] = {
            "n_test": len(targets),
            "gated_use_clean_pair": gated_count,
            "gated_rate": gated_count / len(targets),
        }
        print(f"Rendered TEST {ARM}/{ds}: {len(targets)} prompts (gated_use_clean_pair={gated_count})")

    (FT_DIR / "output").mkdir(parents=True, exist_ok=True)
    (FT_DIR / "output/cb_full_test_retrieval_stats.json").write_text(
        json.dumps(retrieval_stats, indent=2) + "\n", encoding="utf-8"
    )


def build_bundle(ds: str, owner: str) -> Path:
    runtime_sha = digest(WF / "inference_runtime_lock.json")
    slug = slug_of(ds)
    dest = FT_DIR / "kaggle" / ARM / ds
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)

    targets = frozen_labels(FREEZE, ds, "test")
    prompts_path = FT_DIR / "prompts" / ARM / ds / "test" / "prompts.jsonl"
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

        t_entry = registry[key(ds, ARM, SEED)]
        receipt = {
            "arm": ARM,
            "state": "locked",
            "runtime_sha256": runtime_sha,
            "thresholds": {key(ds, ARM, SEED): {"tau": t_entry["tau"], "policy": t_entry["policy"]}},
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
            "arm": ARM,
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
            f"ARM = {ARM!r}\nSPLIT = 'test'\nBUNDLE_NAME = {bundle_name!r}\n"
            f"EXPECTED_MANIFEST_SHA256 = {digest(m_path)!r}\n"
        ).splitlines(keepends=True)
        nb["cells"][0]["source"] = [f"# Full Test: {ARM} ({ds})\n"]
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


def push_one(ds: str, account: str) -> Dict[str, Any]:
    owner = ACCOUNTS[account]["owner"]
    dest = build_bundle(ds, owner)
    slug = slug_of(ds)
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
        "arm": ARM,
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
    assert THRESHOLDS_PATH.exists(), f"Missing locked thresholds: {THRESHOLDS_PATH}"
    tok = read_json(WF / "inference_runtime_lock.json")["tokenizer"]
    counter = TokenCounter(tok["repo"], revision=tok["revision"])
    assert not counter.approx and counter.tok.chat_template

    render_prompts(counter)
    launched = [push_one(ds, acc) for ds, acc in JOB_ASSIGNMENT]
    out = {"launched_sessions": launched}
    out_path = FT_DIR / "output/cb_full_test_launch_manifest.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
