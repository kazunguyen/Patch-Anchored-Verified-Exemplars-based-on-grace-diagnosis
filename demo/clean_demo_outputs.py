#!/usr/bin/env python3
"""Xóa sạch output của demo: mọi tệp trong demo/output/ và bộ đệm __pycache__ của demo/.

Không đụng vào bất kỳ tệp nào khác: mọi đường dẫn bị xóa đều được kiểm tra là nằm trong demo/.
  python demo/clean_demo_outputs.py
"""
from __future__ import annotations

import shutil
import sys
from pathlib import Path

DEMO = Path(__file__).resolve().parent
TARGETS = [DEMO / "output", DEMO / "__pycache__"]


def main() -> None:
    try:
        sys.stdout.reconfigure(encoding="utf-8")  # in được tiếng Việt cả khi output bị chuyển hướng
    except Exception:
        pass
    removed = 0
    for target in TARGETS:
        target = target.resolve()
        if DEMO not in target.parents:  # chặn mọi đường dẫn ra ngoài demo/
            raise SystemExit(f"Từ chối xóa ngoài demo/: {target}")
        if not target.exists():
            continue
        removed += sum(1 for p in target.rglob("*") if p.is_file())
        shutil.rmtree(target)
    left = [p for p in (DEMO / "output").rglob("*")] if (DEMO / "output").exists() else []
    print(f"  [OK] Đã xóa {removed} tệp trong demo/output và demo/__pycache__; còn lại: {len(left)} tệp.")


if __name__ == "__main__":
    main()
