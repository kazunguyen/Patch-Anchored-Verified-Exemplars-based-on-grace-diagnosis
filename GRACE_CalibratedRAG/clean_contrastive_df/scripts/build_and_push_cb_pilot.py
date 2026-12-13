#!/usr/bin/env python3
"""Render, bundle, and push 3 Contrastive Clean-Pair Demo-First (Clean-B3-df) Pilot arms:
- CB-df: Verified clean (before + after + fix summary) placed Demo-First, no CPG
- CB-df-diff: Verified clean (before + unified_diff + fix summary) placed Demo-First, no CPG
- CB-df-gated: Uses CB-df-diff when cosine similarity >= 0.25, otherwise falls back to P0-df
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
from typing import Any, Dict, List, Tuple

import numpy as np

os.environ["HF_HUB_OFFLINE"] = "1"

CB_DIR = Path(__file__).resolve().parents[1]
REPO = CB_DIR.parents[1]
CALRAG = REPO / "GRACE_CalibratedRAG"
GRACE = REPO / "GRACE"
WF = GRACE / "shared/kaggle_workflow"
sys.path[:0] = [str(WF), str(GRACE / "shared/diagnostic_kit/src")]

from grace_diag.probes import ANSWER, LABEL_WORD, QUESTION, ROLE  # noqa: E402
from grace_diag.token_budget import TokenCounter  # noqa: E402
from workflow_io import digest, prompt_set, read_json, text_hash, write_json  # noqa: E402

MODEL_KERNEL = "quangdung1111/qwen3coder30b-prepare-notebook"
SEED = 42
ARMS = ("CB-df", "CB-df-diff", "CB-df-gated")
GATE_COS_THRESHOLD = 0.25

ACCOUNTS = {
    "quang": {"owner": "quangdung1111", "home": None},
    "duchuy": {"owner": "duchuynguyen1802", "home": Path("C:/Users/yungn/.kaggle-duchuy/profile")},
    "huuhieu": {"owner": "huuhieu3333", "home": Path("C:/Users/yungn/.kaggle-huuhieu3333/profile")},
    "tomandjerry": {"owner": "tomandjerry223", "home": Path("C:/Users/yungn/.kaggle-tomandjerry223/profile")},
}
ASSIGNMENT = [
    ("CB-df", "quang"),
    ("CB-df-diff", "duchuy"),
    ("CB-df-gated", "huuhieu"),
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


def slug_of(arm: str) -> str:
    return f"grace-calrag-{arm.lower()}-pilot"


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


def staged_workflow_io() -> str:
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
    text = text.replace(old_spl, "SPLITS = ('pilot',)")
    text = text.replace(old_cnt, "COUNTS = {('devign', 'pilot'): 500, ('reveal', 'pilot'): 500}")
    text = text.replace(old_par, "PARENTS = {}")
    text = text.replace(old_arms, f"ARMS = {ARMS!r}")
    return text


def render_all(counter: TokenCounter) -> None:
    pilot_manifest = json.loads((CALRAG / "pilot/output/pilot_manifest.json").read_text(encoding="utf-8"))
    retrieval_stats: Dict[str, Any] = {}

    for ds in ("devign", "reveal"):
        pilot_ids: List[str] = pilot_manifest["datasets"][ds]["ids"]
        raw_funcs = {
            str(r["id"]): r["func"]
            for r in map(json.loads, (GRACE / f"output/research_freeze_20261101/{ds}/validation_raw.jsonl").open(encoding="utf-8"))
        }
        donor_bank = {
            str(r["id"]): {"func": r["func"], "target": int(r["target"])}
            for r in map(json.loads, (GRACE / f"output/local_full/donor_bank/{ds}_new_bank.jsonl").open(encoding="utf-8"))
        }
        b2_recs = {
            str(r["id"]): r
            for r in map(json.loads, (GRACE / f"history/{ds}/validation/B2/42/records.jsonl").open(encoding="utf-8"))
        }
        clean_path = (
            CALRAG / "devign_pair_cleaning/output/clean_devign_pairs.jsonl"
            if ds == "devign"
            else CALRAG / "reveal_pair_cleaning/output/clean_reveal_pairs.jsonl"
        )
        clean_pairs = [json.loads(l) for l in clean_path.open(encoding="utf-8") if l.strip()]

        # Train-fitted whitened embeddings
        tr_man = json.loads((GRACE / f"output/local_full/{ds}/embedding_cache/train/manifest.json").read_text(encoding="utf-8"))
        va_man = json.loads((GRACE / f"output/local_full/{ds}/embedding_cache/validation/manifest.json").read_text(encoding="utf-8"))
        tr_v = np.load(GRACE / f"output/local_full/{ds}/embedding_cache/train/vectors.npy")
        va_v = np.load(GRACE / f"output/local_full/{ds}/embedding_cache/validation/vectors.npy")
        mu = tr_v.mean(axis=0, keepdims=True)
        cov = np.cov(tr_v - mu, rowvar=False)
        evals, evecs = np.linalg.eigh(cov)
        idx = np.argsort(evals)[::-1][:256]
        W = evecs[:, idx] / np.sqrt(np.maximum(evals[idx], 1e-8))
        norm = lambda x: x / np.maximum(np.linalg.norm(x, axis=1, keepdims=True), 1e-12)
        tr_w = norm((tr_v - mu) @ W)
        va_w = norm((va_v - mu) @ W)
        tr_map = {str(r["id"]): tr_w[i] for i, r in enumerate(tr_man["rows"])}
        va_map = {str(r["id"]): va_w[i] for i, r in enumerate(va_man["rows"])}
        clean_mat = np.stack([tr_map[str(p["vulnerable_id"])] for p in clean_pairs])

        gated_count = 0
        best_match: Dict[str, Tuple[Dict[str, Any], float]] = {}
        for uid in pilot_ids:
            qvec = va_map[uid]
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
            best_match[uid] = (best_p, best_cos)
            if best_cos >= GATE_COS_THRESHOLD:
                gated_count += 1
        retrieval_stats[ds] = {"n_pilot": len(pilot_ids), "gated_use_clean_pair": gated_count}

        for arm in ARMS:
            out_path = CB_DIR / "prompts" / arm / ds / "pilot" / "prompts.jsonl"
            out_path.parent.mkdir(parents=True, exist_ok=True)
            with out_path.open("w", encoding="utf-8", newline="\n") as f:
                for uid in pilot_ids:
                    pair, cos_val = best_match[uid]
                    tfit = counter.fit(raw_funcs[uid].strip(), 3000, marker="\n/* [TRUNCATED TARGET] */")

                    if arm == "CB-df":
                        bfit = counter.fit(pair["before_code"].strip(), 1200)
                        afit = counter.fit(pair["after_code"].strip(), 1200)
                        ref = (
                            f"The following is a verified contrastive example pair ({pair['cwe_id']}):\n\n"
                            f"Vulnerable (1):\n{bfit.text}\n\n"
                            f"Non-vulnerable (0, Patched):\n{afit.text}\n\n"
                            f"Verified security fix: {pair['verified_fix_summary']}"
                        )
                        demo_ids = [str(pair["vulnerable_id"])]
                    elif arm == "CB-df-diff" or (arm == "CB-df-gated" and cos_val >= GATE_COS_THRESHOLD):
                        bfit = counter.fit(pair["before_code"].strip(), 1400)
                        dfit = counter.fit(make_unified_diff(pair), 450)
                        ref = (
                            f"The following is a verified vulnerable example and its minimal security patch ({pair['cwe_id']}):\n\n"
                            f"Vulnerable (1):\n{bfit.text}\n\n"
                            f"Minimal Security Patch Diff (Before -> After):\n```diff\n{dfit.text}\n```\n\n"
                            f"Verified security fix: {pair['verified_fix_summary']}"
                        )
                        demo_ids = [str(pair["vulnerable_id"])]
                    else:
                        # Fallback to P0-df when gated
                        did = str(b2_recs[uid]["demo_ids"][0])
                        d = donor_bank[did]
                        dfit = counter.fit(d["func"].strip(), 1500)
                        ref = f"The following is a related example, and it is {LABEL_WORD[d['target']]}.\n{dfit.text}"
                        demo_ids = [did]

                    prompt = "\n\n".join([ROLE, ref, "Target C/C++ function to audit:\n" + tfit.text, QUESTION, ANSWER])
                    assert counter.count_chat(prompt) + 64 <= 8192
                    row = {"id": uid, "prompt": prompt, "prompt_sha256": text_hash(prompt), "demo_ids": demo_ids}
                    f.write(json.dumps(row, ensure_ascii=False, allow_nan=False) + "\n")
            print(f"Rendered {arm}/{ds}: {len(pilot_ids)} prompts")

    (CB_DIR / "output").mkdir(parents=True, exist_ok=True)
    (CB_DIR / "output/cb_retrieval_stats.json").write_text(json.dumps(retrieval_stats, indent=2) + "\n", encoding="utf-8")


def build_and_push_one(arm: str, account: str, counter: TokenCounter) -> Dict[str, Any]:
    owner = ACCOUNTS[account]["owner"]
    runtime_sha = digest(WF / "inference_runtime_lock.json")
    slug = slug_of(arm)
    dest = CB_DIR / "kaggle" / arm
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)

    groups_manifest: Dict[str, Any] = {}
    with tempfile.TemporaryDirectory(dir=dest) as tmp:
        staging = Path(tmp)
        members = {name: WF / name for name in ("inference_runtime_lock.json", "grace_runtime_contract.py", "b3_native_runtime.py", "kaggle_run.py")}
        (staging / "kaggle_setup.py").write_text(staged_kaggle_setup(), encoding="utf-8", newline="\n")
        members["kaggle_setup.py"] = staging / "kaggle_setup.py"
        (staging / "workflow_io.py").write_text(staged_workflow_io(), encoding="utf-8", newline="\n")
        members["workflow_io.py"] = staging / "workflow_io.py"

        for ds in ("devign", "reveal"):
            p_in = CB_DIR / "prompts" / arm / ds / "pilot" / "prompts.jsonl"
            by_id = {}
            for line in p_in.open(encoding="utf-8"):
                r = json.loads(line)
                by_id[str(r["id"])] = {
                    "id": str(r["id"]), "prompt": r["prompt"], "prompt_sha256": r["prompt_sha256"],
                    "demo_ids": r["demo_ids"], "tokens": None, "graph_missing": None,
                }
            gname = f"seed_{SEED}/{ds}/pilot"
            rel = f"{gname}/prompts.jsonl"
            out_p = staging / rel
            out_p.parent.mkdir(parents=True, exist_ok=True)
            with out_p.open("w", encoding="utf-8", newline="\n") as f:
                for row in by_id.values():
                    f.write(json.dumps(row, ensure_ascii=False, allow_nan=False) + "\n")
            members[rel] = out_p
            groups_manifest[gname] = {
                "dataset": ds, "seed": SEED, "count": len(by_id), "path": rel,
                "prompt_set_sha256": prompt_set(by_id), "historical_match": False,
            }

        manifest = {
            "arm": arm, "split": "pilot", "schema": "grace_kaggle_bundle_v1",
            "runtime_sha256": runtime_sha, "groups": groups_manifest,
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

        nb = read_json(GRACE / "B3s/B3/notebooks/02_validation.ipynb")
        cell, = [c for c in nb["cells"] if c.get("metadata", {}).get("bundle_config")]
        cell["source"] = (
            f"ARM = {arm!r}\nSPLIT = 'pilot'\nBUNDLE_NAME = {bundle_name!r}\n"
            f"EXPECTED_MANIFEST_SHA256 = {digest(m_path)!r}\n"
        ).splitlines(keepends=True)
        nb["cells"][0]["source"] = [f"# Clean-B3-df Pilot: {arm}\n"]
        k_dir = dest / "kernel"
        k_dir.mkdir(parents=True, exist_ok=True)
        write_json(k_dir / "02_pilot.ipynb", nb)
        write_json(
            k_dir / "kernel-metadata.json",
            {
                "id": f"{owner}/{slug}", "title": slug, "code_file": "02_pilot.ipynb", "language": "python",
                "kernel_type": "notebook", "is_private": "true", "enable_gpu": "true", "enable_internet": "true",
                "kernel_sources": [MODEL_KERNEL], "dataset_sources": [f"{owner}/{slug}-inputs"],
                "competition_sources": [], "model_sources": [],
            },
        )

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
        "arm": arm, "account": account, "owner": owner,
        "dataset_ref": dataset_ref, "kernel_ref": kernel_ref,
        "initial_status": k_st,
        "dataset_dir": str(dest / "dataset"), "kernel_dir": str(dest / "kernel"),
    }


def main() -> None:
    tok = read_json(WF / "inference_runtime_lock.json")["tokenizer"]
    counter = TokenCounter(tok["repo"], revision=tok["revision"])
    assert not counter.approx and counter.tok.chat_template

    render_all(counter)
    launched = [build_and_push_one(arm, acc, counter) for arm, acc in ASSIGNMENT]
    out_path = CB_DIR / "output/cb_pilot_launch_manifest.json"
    out_path.write_text(json.dumps({"launched_sessions": launched}, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"launched_sessions": launched}, indent=2))


if __name__ == "__main__":
    main()
