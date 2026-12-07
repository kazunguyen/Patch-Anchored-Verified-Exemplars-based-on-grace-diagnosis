#!/usr/bin/env python3
"""Build a deterministic group-stratified Pilot split (500 Devign + 500 ReVeal validation IDs)
and record frozen baseline metrics on those exact Pilot IDs.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List

import numpy as np
import pandas as pd
from sklearn.metrics import average_precision_score, f1_score, matthews_corrcoef, roc_auc_score

PILOT_DIR = Path(__file__).resolve().parents[1]
REPO = PILOT_DIR.parents[1]
GRACE = REPO / "GRACE"
OUT_DIR = PILOT_DIR / "output"

SEED = 20261206
TARGET_N = 500


def load_records(path: Path) -> Dict[str, Dict[str, Any]]:
    recs = {}
    with path.open(encoding="utf-8") as f:
        for line in f:
            if line.strip():
                r = json.loads(line)
                recs[str(r["id"])] = r
    return recs


def best_val_metrics(y: np.ndarray, s: np.ndarray) -> Dict[str, float]:
    best_mcc, best_tau = -1.0, 0.5
    for k in range(1, 100):
        tau = k / 100.0
        m = float(matthews_corrcoef(y, (s >= tau).astype(np.int8)))
        if m > best_mcc:
            best_mcc, best_tau = m, tau
    pred = (s >= best_tau).astype(np.int8)
    return {
        "auroc": float(roc_auc_score(y, s)),
        "ap": float(average_precision_score(y, s)),
        "mcc_at_best_tau": best_mcc,
        "f1_at_best_tau": float(f1_score(y, pred, zero_division=0)),
        "best_tau": best_tau,
    }


def stratified_group_sample(df: pd.DataFrame, target_n: int, seed: int) -> List[str]:
    rng = np.random.default_rng(seed)
    target_pos_rate = float(df["target_label"].mean())

    # Group by group_id
    grp_rows = []
    for gid, gdf in df.groupby("group_id"):
        grp_rows.append({
            "group_id": str(gid),
            "ids": sorted(gdf["id"].astype(str).tolist()),
            "n": len(gdf),
            "n_pos": int(gdf["target_label"].sum()),
            "pos_rate": float(gdf["target_label"].mean()),
        })

    # Shuffle groups deterministically, then greedy stratified selection by group
    rng.shuffle(grp_rows)
    pos_groups = [g for g in grp_rows if g["n_pos"] > 0]
    neg_groups = [g for g in grp_rows if g["n_pos"] == 0]

    chosen_ids: List[str] = []
    cur_pos = 0
    pi, ni = 0, 0

    while len(chosen_ids) < target_n and (pi < len(pos_groups) or ni < len(neg_groups)):
        cur_n = len(chosen_ids)
        cur_rate = (cur_pos / cur_n) if cur_n > 0 else 0.0
        need_pos = (cur_rate < target_pos_rate and pi < len(pos_groups)) or ni >= len(neg_groups)
        g = pos_groups[pi] if need_pos else neg_groups[ni]
        if need_pos:
            pi += 1
        else:
            ni += 1

        remaining = target_n - len(chosen_ids)
        if g["n"] <= remaining:
            chosen_ids.extend(g["ids"])
            cur_pos += g["n_pos"]
        else:
            # Take deterministic subset of this final group to hit exact target_n
            sub_df = df[df["id"].astype(str).isin(g["ids"])].copy()
            sub_ids = list(sub_df["id"].astype(str))
            sub_y = list(sub_df["target_label"].astype(int))
            paired = list(zip(sub_ids, sub_y))
            rng.shuffle(paired)
            for sid, sy in paired[:remaining]:
                chosen_ids.append(sid)
                cur_pos += sy

    assert len(chosen_ids) == target_n and len(set(chosen_ids)) == target_n
    return sorted(chosen_ids)


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    df = pd.read_parquet(GRACE / "output/frozen_inputs/inputs.parquet")

    manifest: Dict[str, Any] = {"seed": SEED, "target_per_dataset": TARGET_N, "datasets": {}}
    baselines: Dict[str, Any] = {"seed": SEED, "datasets": {}}

    for ds in ("devign", "reveal"):
        vdf = df[(df["dataset"] == ds) & (df["split"] == "validation")].copy()
        vdf["id"] = vdf["id"].astype(str)
        pilot_ids = stratified_group_sample(vdf, TARGET_N, SEED + (1 if ds == "reveal" else 0))

        sub = vdf.set_index("id").loc[pilot_ids]
        y = sub["target_label"].to_numpy(np.int8)
        groups = sub["group_id"].astype(str).tolist()

        manifest["datasets"][ds] = {
            "n_pilot": len(pilot_ids),
            "n_pos": int(y.sum()),
            "pos_rate": float(y.mean()),
            "full_val_pos_rate": float(vdf["target_label"].mean()),
            "n_unique_groups": len(set(groups)),
            "ids": pilot_ids,
        }

        ds_base: Dict[str, Any] = {}
        for arm in ("B0", "B1", "B2", "B2-labelonly", "B2-nolabel", "B2-flip", "B3"):
            recs = load_records(GRACE / f"history/{ds}/validation/{arm}/42/records.jsonl")
            s = np.array([float(recs[i]["s"]) for i in pilot_ids])
            ds_base[arm] = best_val_metrics(y, s)
        nc_recs = load_records(GRACE / f"B2s/B2-nocpg/validation_outputs/{ds}/b2_nocpg_{ds}_validation/{ds}/validation/records.jsonl")
        s_nc = np.array([float(nc_recs[i]["s"]) for i in pilot_ids])
        ds_base["B2-nocpg"] = best_val_metrics(y, s_nc)
        baselines["datasets"][ds] = ds_base

    (OUT_DIR / "pilot_manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (OUT_DIR / "pilot_frozen_baselines.json").write_text(json.dumps(baselines, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    for ds in ("devign", "reveal"):
        m = manifest["datasets"][ds]
        print(f"{ds}: n={m['n_pilot']}, pos={m['n_pos']} ({m['pos_rate']:.4f} vs full {m['full_val_pos_rate']:.4f}), groups={m['n_unique_groups']}")
        print("  baselines AUROC:", {k: round(v["auroc"], 4) for k, v in baselines["datasets"][ds].items()})


if __name__ == "__main__":
    main()
