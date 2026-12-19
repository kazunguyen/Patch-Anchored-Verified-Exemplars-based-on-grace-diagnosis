#!/usr/bin/env python3
"""Chạy trọn bộ demo: Bước 1 -> Bước 2 -> Bước 3 -> Bước 4.

  python demo/run_all.py                          # chọn ngẫu nhiên bộ dữ liệu và hàm test
  python demo/run_all.py --dataset devign --pause # dừng chờ Enter giữa các bước (khi quay video)
  python demo/run_all.py --dataset reveal --clean # xóa output cũ trước khi chạy
"""
from __future__ import annotations

import argparse
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import common as K  # noqa: E402


def run(script: str, *extra: str) -> None:
    cmd = [sys.executable, str(HERE / script), *extra]
    r = subprocess.run(cmd)
    if r.returncode != 0:
        K.fail(f"{script} dừng với mã {r.returncode}")
        raise SystemExit(r.returncode)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dataset", choices=("devign", "reveal"))
    ap.add_argument("--id", help="chọn đúng một hàm test thay vì chọn ngẫu nhiên")
    ap.add_argument("--pause", action="store_true", help="dừng chờ Enter giữa các bước")
    ap.add_argument("--clean", action="store_true", help="xóa demo/output trước khi chạy")
    ap.add_argument("--max-prompt-chars", type=int, default=0, help="rút gọn prompt khi in (0 = toàn văn)")
    ap.add_argument("--max-lines", type=int, default=60, help="giới hạn số dòng của hàm test được bốc (0 = không)")
    ap.add_argument("--skip-rules", action="store_true", help="Bước 3 bỏ phần chạy lại bộ luật Phụ lục A")
    ap.add_argument("--cpg-root", help="thư mục CPG ngoài repo")
    args = ap.parse_args()

    t0 = time.time()
    if args.clean:
        run("clean_demo_outputs.py")
    step1 = ["--max-lines", str(args.max_lines)]
    if args.id:
        step1 += ["--id", args.id]
    elif args.dataset:
        step1 += ["--dataset", args.dataset]
    pp = ["--max-prompt-chars", str(args.max_prompt_chars)]
    run("step1_sample_test.py", *step1)
    K.pause(args.pause, "Nhấn Enter để sang Bước 2 (GRACE)...")
    run("step2_run_grace.py", *pp, *(["--cpg-root", args.cpg_root] if args.cpg_root else []),
        *(["--pause"] if args.pause else []))
    K.pause(args.pause, "Nhấn Enter để sang Bước 3 (pha chuẩn bị của PAVE)...")
    run("step3_pave_offline.py", *(["--skip-rules"] if args.skip_rules else []), *(["--pause"] if args.pause else []))
    K.pause(args.pause, "Nhấn Enter để sang Bước 4 (PAVE trên hàm test)...")
    run("step4_pave_test.py", *pp, *(["--pause"] if args.pause else []))
    K.banner("HOÀN TẤT DEMO", f"Tổng thời gian {time.time() - t0:.0f} s | kết quả trong {K.rel(K.OUT)}")


if __name__ == "__main__":
    main()
