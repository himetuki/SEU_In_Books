#!/usr/bin/env python3
"""校验 SEU-Sharing 仓库结构、命名、体积、重复文件与索引同步状态。

用法：
    python scripts/validate_repo.py          # 快速校验（CI 默认）
    python scripts/validate_repo.py --deep   # 额外做全量 SHA-256 重复检测

退出码：0 = 通过（可能有警告），1 = 有错误。
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime

import build_index
import catalog

ALLOWED_ROOT_FILES = {
    "README.md", "AGENTS.md", "LICENSE", "CONTRIBUTING.md",
    ".gitignore", ".gitattributes", "CODE_OF_CONDUCT.md", "SECURITY.md",
    "manifest.json",
}
ALLOWED_ROOT_DIRS = {
    ".git", ".github", "tool-chains", "scripts", "data", "docs", "figures", "upload",
    "Course-Sharing",
}


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, message: str) -> None:
        self.errors.append(message)

    def warn(self, message: str) -> None:
        self.warnings.append(message)


def check_readme(report: Report) -> None:
    if catalog.COURSE_ROOT.is_dir():
        for path, new_text in build_index.build_course_indexes().items():
            old_text = build_index.read_text_preserve(path) if path.exists() else ""
            if old_text != new_text:
                report.error(f"{path.relative_to(catalog.ROOT)} 索引不是最新，请运行 python scripts/build_index.py")
        root_text = build_index.read_text_preserve(build_index.README)
        if root_text != build_index.build_root_readme_text():
            report.error("README.md 开源项目索引不是最新，请运行 python scripts/build_index.py")
    else:
        text = build_index.read_text_preserve(build_index.README)
        for marker in (
            build_index.BEGIN_OSS, build_index.END_OSS,
        ):
            if marker not in text:
                report.error(f"README.md 缺少索引标记：{marker}")
        if report.errors:
            return
        try:
            new_text = build_index.build_root_readme_text()
        except SystemExit as exc:
            report.error(str(exc))
            return
        if text != new_text:
            report.error("README.md 索引不是最新，请运行 python scripts/build_index.py")

    new_catalog = json.dumps(
        build_index.build_catalog_json(), ensure_ascii=False, indent=2
    ) + "\n"
    old_catalog = (
        build_index.CATALOG_JSON.read_text(encoding="utf-8")
        if build_index.CATALOG_JSON.exists() else ""
    )
    if old_catalog != new_catalog:
        report.error("data/catalog.json 不是最新，请运行 python scripts/build_index.py")


def check_root_entries(report: Report) -> None:
    for child in catalog.ROOT.iterdir():
        if child.name in ALLOWED_ROOT_DIRS:
            continue
        if child.is_file() and child.name in ALLOWED_ROOT_FILES:
            continue
        if child.is_dir():
            # 其余顶层目录视为资料目录，由 scan_courses 处理
            continue
        report.warn(f"仓库根目录存在未约定的文件：{child.name}")


def check_files(report: Report, deep: bool) -> None:
    courses = catalog.scan_courses()
    for course in courses:
        if course["files"] == 0:
            report.warn(f"资料目录为空：{course['name']}")

    seen_hashes: dict[tuple[str, str], str] = {}
    checked = 0
    for course in courses:
        for path in catalog.iter_course_files(course["dir"]):
            checked += 1
            rel = catalog.safe_rel(path)
            name = path.name
            lower_name = name.lower()
            ext = path.suffix.lower()

            try:
                size = path.stat().st_size
            except OSError as exc:
                report.error(f"无法读取 {rel}: {exc}")
                continue

            if ext in catalog.FORBIDDEN_EXTS:
                report.warn(f"来源资料中的可执行/系统文件（保留原资料，不建议新增）：{rel}")
            if lower_name in catalog.FORBIDDEN_NAMES:
                report.error(f"禁止的系统/临时文件：{rel}")
            if catalog.RESERVED_BASENAMES.match(name):
                report.error(f"Windows 保留文件名：{rel}")
            if catalog.WINDOWS_INVALID_CHARS.search(name):
                report.warn(f"文件名含 Windows 非法字符，跨平台可能失败：{rel}")
            if name != name.rstrip(" ."):
                report.warn(f"文件名以空格或点结尾，Windows 可能无法检出：{rel}")
            if ext not in catalog.RESOURCE_EXTS:
                report.warn(f"不常见的资料扩展名（{ext or '无'}）：{rel}")

            if size > catalog.MAX_FILE_BYTES:
                report.error(
                    f"文件超过 GitHub 100 MB 限制（{catalog.human_size(size)}）：{rel}"
                )
            elif size > catalog.WARN_FILE_BYTES:
                report.warn(
                    f"大文件（{catalog.human_size(size)}），建议压缩或放网盘：{rel}"
                )

            if deep:
                digest = catalog.sha256_file(path)
                key = (course.get("college") or "", course["name"], digest)
                if key in seen_hashes:
                    report.warn(f"同一课程目录内重复文件：{rel} 与 {seen_hashes[key]}")
                else:
                    seen_hashes[key] = rel

    print(f"已检查 {checked} 个资料文件（{len(courses)} 个目录）。")


def parse_date(value: str) -> datetime | None:
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00"))
    except (ValueError, AttributeError):
        return None


def check_oss_data(report: Report) -> None:
    path = build_index.OSS_JSON
    if not path.exists():
        report.error("缺少 data/open-source-projects.json")
        return
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        report.error(f"data/open-source-projects.json 不是合法 JSON：{exc}")
        return

    cutoff_text = str(data.get("cutoff", "2022-05-01"))
    cutoff = parse_date(cutoff_text)
    if cutoff is None:
        report.error(f"cutoff 不是合法日期：{cutoff_text}")
        return

    projects = data.get("projects")
    if not isinstance(projects, list) or not projects:
        report.error("open-source-projects.json 的 projects 为空或格式错误")
        return

    seen_urls: set[str] = set()
    for index, project in enumerate(projects, 1):
        if not isinstance(project, dict):
            report.error(f"projects[{index}] 不是对象")
            continue
        name = project.get("name")
        url = project.get("url")
        pushed_at = project.get("pushed_at")
        if not name:
            report.error(f"projects[{index}] 缺 name")
        if not url or not str(url).startswith("https://github.com/"):
            report.error(f"projects[{index}] 的 url 不是 GitHub 仓库链接：{url}")
        if url in seen_urls:
            report.error(f"项目 URL 重复：{url}")
        seen_urls.add(url)
        parsed = parse_date(str(pushed_at or ""))
        if parsed is None:
            report.error(f"项目 {name or url} 的 pushed_at 不是合法 ISO 时间：{pushed_at}")
        elif parsed.date() < cutoff.date():
            report.warn(
                f"项目 {name or url} 的 pushed_at ({parsed.date()}) 早于 cutoff "
                f"({cutoff.date()})，不会出现在 README 索引中"
            )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="校验 SEU-Sharing 仓库")
    parser.add_argument("--deep", action="store_true", help="额外做全量 SHA-256 重复检测")
    args = parser.parse_args(argv)

    report = Report()
    check_root_entries(report)
    check_files(report, args.deep)
    check_readme(report)
    check_oss_data(report)

    for warning in report.warnings:
        print(f"[警告] {warning}")
    for error in report.errors:
        print(f"[错误] {error}")

    print(
        f"\n校验完成：{len(report.errors)} 个错误，{len(report.warnings)} 个警告。"
    )
    if report.errors:
        print("请修复错误后重试。")
        return 1
    print("校验通过。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
