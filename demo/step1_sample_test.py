#!/usr/bin/env python3
"""BƯỚC 1 — Chọn ngẫu nhiên một hàm test (không cố định seed).

  python demo/step1_sample_test.py                     # chọn ngẫu nhiên cả bộ dữ liệu lẫn hàm
  python demo/step1_sample_test.py --dataset devign    # chỉ chọn trong Devign
  python demo/step1_sample_test.py --id devign:test:18562   # chọn đúng một hàm (để quay lại)
"""
from __future__ import annotations

import argparse
import json
import secrets
from random import SystemRandom

import common as K


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dataset", choices=("devign", "reveal"), help="bỏ trống để chọn ngẫu nhiên bộ dữ liệu")
    ap.add_argument("--id", help="chọn đúng một hàm test, ví dụ devign:test:18562")
    ap.add_argument("--max-lines", type=int, default=60,
                    help="chỉ bốc hàm có tối đa N dòng mã khác rỗng cho dễ xem trên màn hình (0 = không giới hạn)")
    ap.add_argument("--max-code-chars", type=int, default=0, help="rút gọn mã nguồn khi in (0 = in đầy đủ)")
    args = ap.parse_args()

    K.banner("BƯỚC 1 — CHỌN NGẪU NHIÊN MỘT HÀM TEST",
             "Nguồn: split test đã đóng băng (research_freeze_20261101) + nhãn trong frozen_inputs/inputs.parquet")
    import pandas as pd

    rng = SystemRandom()  # nguồn ngẫu nhiên của hệ điều hành, không seed
    if args.id:
        ds = args.id.split(":")[0]
    else:
        ds = args.dataset or rng.choice(["devign", "reveal"])
    K.info(f"Bộ dữ liệu: {K.color(ds, 'b')}" + ("" if args.dataset or args.id else " (chọn ngẫu nhiên)"))

    K.section("1.1 Nạp danh sách hàm test")
    inputs = pd.read_parquet(K.INPUTS)
    inp = inputs[(inputs.dataset == ds) & (inputs.split == "test")].set_index("id")
    raw = {r["id"]: r for r in K.read_jsonl(K.FREEZE / ds / "test_raw.jsonl")}
    manifest = {r["id"]: r for r in K.read_jsonl(K.FREEZE / ds / "test_manifest.jsonl")}
    ids = sorted(set(inp.index) & set(raw))
    K.kv([("Hàm test trong test_raw.jsonl", f"{len(raw):,}"),
          ("Hàm test có nhãn trong inputs.parquet", f"{len(inp):,}"),
          ("Hàm có đủ cả hai nguồn", f"{len(ids):,}")])

    def n_lines(code: str) -> int:
        return sum(1 for l in code.splitlines() if l.strip())

    if args.id:
        if args.id not in ids:
            K.fail(f"Không tìm thấy {args.id} trong split test của {ds}.")
            raise SystemExit(2)
        tid = args.id
    else:
        pool = ids if args.max_lines <= 0 else [i for i in ids if n_lines(raw[i]["func"]) <= args.max_lines]
        if args.max_lines > 0:
            K.info(f"Lọc hàm ≤ {args.max_lines} dòng mã cho dễ quay: còn {len(pool):,} hàm")
        tid = pool[secrets.randbelow(len(pool))]

    row = inp.loc[tid]
    rec, man = raw[tid], manifest.get(tid, {})
    code = rec["func"]
    label = int(row["target_label"])

    K.section("1.2 Hàm test được chọn")
    extra = []
    if ds == "devign":
        train_commits = {r.get("commit_id") for r in K.read_jsonl(K.FREEZE / ds / "train_manifest.jsonl")}
        seen = man.get("commit_id") in train_commits
        extra = [("Commit gốc", man.get("commit_id")),
                 ("Commit đã có hàm trong split train", "CÓ (seen commit)" if seen else "KHÔNG (unseen commit)")]
    else:
        seen = None
    K.kv([("Bộ dữ liệu", ds), ("ID hàm", K.color(tid, "b")), ("Dự án", man.get("project", "-")),
          ("Số dòng mã (khác rỗng)", n_lines(code)), ("Số ký tự", f"{len(code):,}"),
          *extra,
          ("Gần trùng với hàm train (near_train)", man.get("near_train", "-")),
          ("Nhãn thật (ground truth)", K.color(K.LABEL_VI[label], "grn" if label == 0 else "red", "b"))])
    shown = "\n".join(l for l in code.strip().splitlines() if l.strip())
    K.show_text(f"Mã nguồn hàm {tid} (đã bỏ dòng trống khi in)", shown, args.max_code_chars)

    session = {
        "dataset": ds, "id": tid, "target_label": label, "func": code, "project": man.get("project"),
        "commit_id": man.get("commit_id"), "seen_commit_in_train": seen, "near_train": man.get("near_train"),
        "group_id": row.get("group_id"), "donor_id_b2": row.get("donor_id"),
        "n_lines": n_lines(code), "selected_by": "--id" if args.id else "secrets.randbelow (không seed)",
    }
    K.save_session(session)
    src = K.OUT / f"target_{tid.replace(':', '_')}.c"
    src.write_text(code, encoding="utf-8")
    K.ok(f"Đã lưu phiên demo: {K.rel(K.SESSION)}")
    K.ok(f"Đã lưu mã nguồn đầy đủ: {K.rel(src)}")


if __name__ == "__main__":
    main()
