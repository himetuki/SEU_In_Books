#!/usr/bin/env python3
"""上传脚本：扫描 upload/，按提示把资料归入课程目录并更新索引。

用法：
    python scripts/upload.py
    python scripts/upload.py --dry-run
    python scripts/upload.py --course 信号与系统 --category 试卷 --yes
"""
from __future__ import annotations

import sys
from pathlib import Path

import easy_pr

ROOT = Path(__file__).resolve().parents[2]
UPLOAD = ROOT / "upload"


def main() -> int:
    if not UPLOAD.is_dir():
        print(f"未找到上传目录：{UPLOAD}")
        print("请先创建 upload/，把资料放进去后再运行。")
        return 1
    files = [p for p in UPLOAD.rglob("*") if p.is_file() and not p.name.startswith(".")]
    if not files:
        print(f"上传目录为空：{UPLOAD}")
        print("请把要贡献的资料放入 upload/（可带子目录）后再运行。")
        return 1
    return easy_pr.main(["--dir", str(UPLOAD), *sys.argv[1:]])


if __name__ == "__main__":
    sys.exit(main())
