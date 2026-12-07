#!/usr/bin/env python3
"""Push datasets and notebooks for the 5 Pilot arms (P0-df, P1-rule, P2-rule-diff,
P3-rule-rand, P4-rule-flip) across the 4 Kaggle profiles to run 5 parallel GPU sessions.

Does NOT wait for the ~45-55 min GPU runs to complete.
If fewer than 5 sessions can be launched due to access-token failure or GPU session
quota limits, stops immediately and reports exact local dataset/ and kernel/ paths.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import time
from pathlib import Path
from typing import Any, Dict, List, Optional

os.environ["HF_HUB_OFFLINE"] = "1"

PILOT_DIR = Path(__file__).resolve().parents[1]
REPO = PILOT_DIR.parents[1]
GRACE = REPO / "GRACE"
WF = GRACE / "shared/kaggle_workflow"
sys.path[:0] = [str(Path(__file__).resolve().parent), str(WF), str(GRACE / "shared/diagnostic_kit/src")]

import build_pilot_bundles as bb  # noqa: E402
from grace_diag.token_budget import TokenCounter  # noqa: E402
from workflow_io import read_json  # noqa: E402

ACCOUNTS = {
    "quang": {"owner": "quangdung1111", "home": None},
    "duchuy": {"owner": "duchuynguyen1802", "home": Path("C:/Users/yungn/.kaggle-duchuy/profile")},
    "huuhieu": {"owner": "huuhieu3333", "home": Path("C:/Users/yungn/.kaggle-huuhieu3333/profile")},
    "tomandjerry": {"owner": "tomandjerry223", "home": Path("C:/Users/yungn/.kaggle-tomandjerry223/profile")},
}
ACCOUNT_ORDER = ("quang", "duchuy", "huuhieu", "tomandjerry")
MODEL_KERNEL = "quangdung1111/qwen3coder30b-prepare-notebook"
MAX_SESSIONS_PER_ACCOUNT = 2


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


def whoami(account: str) -> Optional[str]:
    try:
        out = kaggle(account, "config", "view")
        for ln in out.splitlines():
            if "username" in ln:
                return ln.split(":", 1)[1].strip()
    except Exception:
        return None
    return None


def kernel_status(account: str, kernel_ref: str) -> str:
    out = kaggle(account, "kernels", "status", kernel_ref, check=False).strip()
    if "KernelWorkerStatus." in out:
        return out.rsplit("KernelWorkerStatus.", 1)[-1].strip('" \n\r')
    return out[-160:]


def count_busy_slots(account: str) -> int:
    # Check status of user's recent kernels to see if any are RUNNING/QUEUED
    out = kaggle(account, "kernels", "list", "--mine", "--page-size", "10", check=False)
    busy = 0
    for ln in out.splitlines():
        parts = ln.split()
        if not parts:
            continue
        ref = parts[0]
        if "/" in ref and not ref.startswith("---"):
            st = kernel_status(account, ref)
            if st in ("RUNNING", "QUEUED"):
                busy += 1
    return busy


def stage_one(account: str, arm: str, counter: TokenCounter) -> Dict[str, Any]:
    owner = ACCOUNTS[account]["owner"]
    dest = bb.build_one(arm, owner, MODEL_KERNEL, counter)
    slug = bb.slug_of(arm)
    dataset_ref = f"{owner}/{slug}-inputs"
    kernel_ref = f"{owner}/{slug}"

    out_ds = kaggle(account, "datasets", "create", "-p", str(dest / "dataset"), check=False)
    if "already" in out_ds.lower() or "exists" in out_ds.lower() or "409" in out_ds:
        out_ds = kaggle(account, "datasets", "version", "-p", str(dest / "dataset"), "-m", "refresh")
    elif "401" in out_ds or "403" in out_ds or "error" in out_ds.lower():
        if "your dataset" not in out_ds.lower() and "successfully" not in out_ds.lower():
            raise RuntimeError(f"Dataset push failed on {account}: {out_ds[-400:]}")

    for _ in range(30):
        st = kaggle(account, "datasets", "status", dataset_ref, check=False).strip()
        if "ready" in st.lower():
            break
        time.sleep(5)
    else:
        raise RuntimeError(f"Dataset {dataset_ref} did not become ready: {st[-200:]}")

    out_k = kaggle(account, "kernels", "push", "-p", str(dest / "kernel"), "--accelerator", "NvidiaTeslaT4")
    time.sleep(3)
    k_st = kernel_status(account, kernel_ref)
    if k_st == "ERROR":
        raise RuntimeError(f"Kernel {kernel_ref} entered ERROR immediately: {out_k[-300:]}")

    return {
        "arm": arm,
        "account": account,
        "owner": owner,
        "dataset_ref": dataset_ref,
        "kernel_ref": kernel_ref,
        "initial_status": k_st,
        "dataset_dir": str(dest / "dataset"),
        "kernel_dir": str(dest / "kernel"),
        "push_output": out_k.strip()[-300:],
    }


def main() -> None:
    runtime = read_json(WF / "inference_runtime_lock.json")
    tok = runtime["tokenizer"]
    counter = TokenCounter(tok["repo"], revision=tok["revision"])
    assert not counter.approx and counter.tok.chat_template

    # Build all 5 bundles locally first so all paths always exist even if push halts early
    for arm in bb.ARMS:
        bb.build_one(arm, ACCOUNTS["quang"]["owner"], MODEL_KERNEL, counter)

    slot_pool: List[str] = []
    account_check: Dict[str, Any] = {}
    for acc in ACCOUNT_ORDER:
        user = whoami(acc)
        if user != ACCOUNTS[acc]["owner"]:
            account_check[acc] = {"ok": False, "reason": f"whoami_mismatch_or_token_error:{user}"}
            continue
        busy = count_busy_slots(acc)
        free = max(0, MAX_SESSIONS_PER_ACCOUNT - busy)
        account_check[acc] = {"ok": True, "owner": user, "busy": busy, "free": free}
        slot_pool.extend([acc] * free)

    launched: List[Dict[str, Any]] = []
    failed_or_unlaunched: List[Dict[str, Any]] = []
    slot_idx = 0

    for arm in bb.ARMS:
        pushed = False
        while slot_idx < len(slot_pool):
            acc = slot_pool[slot_idx]
            slot_idx += 1
            try:
                res = stage_one(acc, arm, counter)
                launched.append(res)
                pushed = True
                break
            except Exception as exc:
                account_check[acc]["last_error"] = str(exc)[-300:]
                continue
        if not pushed:
            dest = bb.KAGGLE_OUT / arm
            failed_or_unlaunched.append({
                "arm": arm,
                "dataset_dir": str(dest / "dataset"),
                "kernel_dir": str(dest / "kernel"),
                "reason": "no_available_working_kaggle_slot",
            })
            # Stop immediately per user rule when 5 parallel sessions cannot be created
            break

    # Record any remaining arms if halted early
    launched_arms = {r["arm"] for r in launched}
    unlaunched_arms = {r["arm"] for r in failed_or_unlaunched}
    for arm in bb.ARMS:
        if arm not in launched_arms and arm not in unlaunched_arms:
            dest = bb.KAGGLE_OUT / arm
            failed_or_unlaunched.append({
                "arm": arm,
                "dataset_dir": str(dest / "dataset"),
                "kernel_dir": str(dest / "kernel"),
                "reason": "halted_after_slot_or_token_failure",
            })

    manifest = {
        "all_5_launched": len(launched) == 5,
        "accounts": account_check,
        "launched_sessions": launched,
        "unlaunched_bundles": failed_or_unlaunched,
    }
    out_path = PILOT_DIR / "output/pilot_launch_manifest.json"
    out_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(manifest, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
