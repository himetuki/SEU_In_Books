#!/usr/bin/env python3
"""SEU-Sharing 目录扫描与通用工具。

只依赖 Python 标准库，供 build_index.py / validate_repo.py / easy_pr.py 复用。
"""
from __future__ import annotations

import hashlib
import os
import re
import unicodedata
from pathlib import Path

# SEU-Sharing 仓库根目录（tool-chains/scripts/ 的上两级）
ROOT = Path(__file__).resolve().parents[2]
TOOLCHAINS = Path(__file__).resolve().parents[1]
COURSE_ROOT = ROOT / "Course-Sharing"

# 顶层非资料目录：工具、元数据、文档、README 图片、课程根
EXCLUDE_TOP_DIRS = {".git", ".github", "tool-chains", "scripts", "data", "docs", "figures", "upload", "Course-Sharing"}

# 允许进入资料目录的常见扩展名（其余只警告，不直接拒绝）
RESOURCE_EXTS = {
    ".pdf", ".md", ".txt", ".tex", ".bib",
    ".doc", ".docx", ".ppt", ".pptx", ".xls", ".xlsx", ".csv",
    ".zip", ".rar", ".7z", ".tar", ".gz",
    ".c", ".h", ".cpp", ".hpp", ".cc", ".py", ".java", ".js", ".ts",
    ".v", ".sv", ".vhd", ".vhdl", ".m", ".mlx", ".ipynb", ".r",
    ".png", ".jpg", ".jpeg", ".gif", ".svg", ".bmp",
    ".mp4", ".mkv", ".mp3", ".wav",
    ".json", ".yaml", ".yml", ".toml", ".ini", ".cfg",
}

# 明确拒绝的可执行/系统文件
FORBIDDEN_EXTS = {
    ".exe", ".dll", ".so", ".dylib", ".msi", ".scr", ".com", ".pif",
    ".bat", ".cmd", ".ps1", ".vbs", ".jar", ".apk",
}

FORBIDDEN_NAMES = {
    "thumbs.db", "desktop.ini", ".ds_store", "ehthumbs.db",
}

# Windows 不允许的 ASCII 字符（全角标点不受影响）
WINDOWS_INVALID_CHARS = re.compile(r'[<>:"\\|?*\x00-\x1f]')
RESERVED_BASENAMES = re.compile(
    r"^(con|prn|aux|nul|com[1-9]|lpt[1-9])(\..*)?$", re.IGNORECASE
)

MAX_FILE_BYTES = 100 * 1024 * 1024   # GitHub 单文件上限 100 MB
WARN_FILE_BYTES = 50 * 1024 * 1024


def human_size(num: int) -> str:
    """把字节数格式化为易读字符串。"""
    value = float(num)
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if value < 1024 or unit == "TB":
            if unit == "B":
                return f"{int(value)} B"
            return f"{value:.1f} {unit}"
        value /= 1024
    return f"{num} B"


def is_hidden(name: str) -> bool:
    return name.startswith(".")


def iter_course_files(course_dir: Path):
    """遍历一个课程目录下的所有文件（跳过隐藏文件/目录与本地临时文件）。"""
    for dirpath, dirnames, filenames in os.walk(course_dir):
        dirnames[:] = [d for d in dirnames if not is_hidden(d) and d not in {"__pycache__"}]
        for filename in filenames:
            if is_hidden(filename):
                continue
            if filename.lower().endswith((".bak", ".log", ".pyc", ".pyo")):
                continue
            yield Path(dirpath) / filename


def scan_course(course_dir: Path, college: str = "") -> dict:
    """统计单个课程目录；课程根 README 不计入资料文件。"""
    files = 0
    total = 0
    ext_counts: dict[str, int] = {}
    subdirs = sorted(
        p.name for p in course_dir.iterdir()
        if p.is_dir() and not is_hidden(p.name)
    )
    for path in iter_course_files(course_dir):
        if path.parent == course_dir and path.name.lower() == "readme.md":
            continue
        files += 1
        try:
            total += path.stat().st_size
        except OSError:
            pass
        ext = path.suffix.lower() or "(无扩展名)"
        ext_counts[ext] = ext_counts.get(ext, 0) + 1
    return {
        "name": course_dir.name,
        "college": college,
        "dir": course_dir,
        "files": files,
        "bytes": total,
        "exts": dict(sorted(ext_counts.items(), key=lambda kv: (-kv[1], kv[0]))),
        "subdirs": subdirs,
    }


def scan_courses() -> list[dict]:
    """扫描 Course-Sharing/<分类>/<课程>；兼容旧的顶层课程布局。"""
    if COURSE_ROOT.is_dir():
        courses = []
        for college_dir in sorted(COURSE_ROOT.iterdir(), key=lambda p: p.name):
            if not college_dir.is_dir() or is_hidden(college_dir.name):
                continue
            for course_dir in sorted(college_dir.iterdir(), key=lambda p: p.name):
                if not course_dir.is_dir() or is_hidden(course_dir.name):
                    continue
                if not any(course_dir.iterdir()):
                    continue
                container_readme = course_dir / "README.md"
                if container_readme.exists() and "external-course-container" in container_readme.read_text(encoding="utf-8", errors="ignore"):
                    continue
                courses.append(scan_course(course_dir, college_dir.name))
        return courses

    courses = []
    for child in sorted(ROOT.iterdir(), key=lambda p: p.name):
        if not child.is_dir() or is_hidden(child.name):
            continue
        if child.name in EXCLUDE_TOP_DIRS:
            continue
        courses.append(scan_course(child))
    return courses


def totals(courses: list[dict]) -> dict:
    return {
        "dirs": len(courses),
        "files": sum(c["files"] for c in courses),
        "bytes": sum(c["bytes"] for c in courses),
    }


def sha256_file(path: Path, chunk_size: int = 1024 * 1024) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(chunk_size), b""):
            digest.update(chunk)
    return digest.hexdigest()


def normalize_filename(name: str) -> str:
    """去掉首尾空白、替换路径分隔符，保留中文与全角标点。"""
    name = unicodedata.normalize("NFC", name).strip()
    name = name.replace("/", "-").replace("\\", "-")
    return name


def safe_rel(path: Path) -> str:
    """返回相对仓库根目录的 POSIX 路径。"""
    return path.relative_to(ROOT).as_posix()


def markdown_link_target(path: Path) -> str:
    """README 中的相对链接（目录以 / 结尾）。"""
    rel = path.relative_to(ROOT).as_posix()
    return rel + "/" if path.is_dir() else rel
