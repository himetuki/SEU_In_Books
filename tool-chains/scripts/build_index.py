#!/usr/bin/env python3
"""生成 Course-Sharing 的分类/课程索引与东南大学优秀开源项目索引。

用法：
    python scripts/build_index.py            # 更新 Course-Sharing 各级 README、根 README 开源索引与 data/catalog.json
    python scripts/build_index.py --check    # 只检查（CI 用）

课程 README 由迁移/贡献脚本维护；本脚本只生成：
    Course-Sharing/README.md
    Course-Sharing/<分类>/README.md
"""
from __future__ import annotations

import argparse
import difflib
import json
import re
import sys
from collections import OrderedDict
from pathlib import Path

import catalog

README = catalog.ROOT / "README.md"
COURSE_ROOT = catalog.COURSE_ROOT
COURSE_README = COURSE_ROOT / "README.md"
TOOLCHAINS = Path(__file__).resolve().parent.parent
CATALOG_JSON = TOOLCHAINS / "data" / "catalog.json"
OSS_JSON = TOOLCHAINS / "data" / "open-source-projects.json"

BEGIN_OSS = "<!-- BEGIN OPEN SOURCE INDEX -->"
END_OSS = "<!-- END OPEN SOURCE INDEX -->"

EXT_GROUPS = {
    "PDF": {".pdf"},
    "Word": {".doc", ".docx"},
    "PPT": {".ppt", ".pptx"},
    "表格": {".xls", ".xlsx", ".csv"},
    "压缩包": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "文本": {".md", ".txt", ".tex", ".bib"},
    "图片": {".png", ".jpg", ".jpeg", ".gif", ".svg", ".bmp"},
    "代码": {
        ".c", ".h", ".cpp", ".hpp", ".cc", ".py", ".java", ".js", ".ts",
        ".v", ".sv", ".vhd", ".vhdl", ".m", ".mlx", ".ipynb", ".r",
    },
    "音视频": {".mp4", ".mkv", ".mp3", ".wav"},
}


def classify_exts(exts: dict[str, int]) -> str:
    grouped: dict[str, int] = {}
    other = 0
    for ext, count in exts.items():
        matched = False
        for label, members in EXT_GROUPS.items():
            if ext in members:
                grouped[label] = grouped.get(label, 0) + count
                matched = True
                break
        if not matched:
            other += count
    if other:
        grouped["其他"] = grouped.get("其他", 0) + other
    ordered = sorted(grouped.items(), key=lambda kv: (-kv[1], kv[0]))
    parts = [f"{label} {count}" for label, count in ordered[:4]]
    if len(ordered) > 4:
        parts.append(f"其他 {sum(c for _, c in ordered[4:])}")
    return " · ".join(parts) if parts else "—"


def md_escape(text: str) -> str:
    return (text or "").replace("|", "\\|").replace("\n", " ").strip()


def human_size(num: int) -> str:
    return catalog.human_size(num)


def read_text_preserve(path: Path) -> str:
    with path.open(encoding="utf-8", newline="") as handle:
        return handle.read()


def newline_of(text: str) -> str:
    return "\r\n" if "\r\n" in text else "\n"


def replace_block(text: str, begin: str, end: str, body: str, nl: str = "\n") -> str:
    pattern = re.compile(re.escape(begin) + r".*?" + re.escape(end), re.S)
    if not pattern.search(text):
        raise SystemExit(f"README 缺少索引标记：{begin} ... {end}")
    normalized = body.replace("\r\n", "\n").replace("\n", nl).strip()
    return pattern.sub(lambda _: f"{begin}{nl}{normalized}{nl}{end}", text, count=1)


def course_last_update(course: dict) -> str:
    readme = course["dir"] / "README.md"
    if readme.exists():
        match = re.search(r"课程最后更新：(\d{4}-\d{2}-\d{2})", readme.read_text(encoding="utf-8"))
        if match:
            return match.group(1)
    return "—"


def course_source_count(course: dict) -> int:
    readme = course["dir"] / "README.md"
    if not readme.exists():
        return 0
    text = readme.read_text(encoding="utf-8")
    if "## 资料来源" not in text:
        return 0
    section = text.split("## 资料来源", 1)[1].split("##", 1)[0]
    rows = [line for line in section.splitlines() if line.strip().startswith("|")]
    return max(0, len(rows) - 2)


def group_courses(courses: list[dict]) -> OrderedDict[str, list[dict]]:
    groups: OrderedDict[str, list[dict]] = OrderedDict()
    for course in courses:
        groups.setdefault(course.get("college") or "未分类", []).append(course)
    return groups


def render_college_index(college: str, courses: list[dict]) -> str:
    if not courses:
        text = f"# {college}\n\n当前来源中暂无对应课程。\n"
        sidecar = COURSE_ROOT / college / "README--sources.md"
        if sidecar.exists():
            text += "\n" + sidecar.read_text(encoding="utf-8").strip() + "\n"
        return text
    lines = [
        f"# {college}",
        "",
        "| 课程 | 来源数 | 最后更新 | 文件数 |",
        "| --- | ---: | --- | ---: |",
    ]
    for course in courses:
        lines.append(
            f"| {md_escape(course['name'])} | {course_source_count(course)} "
            f"| {course_last_update(course)} | {course['files']} |"
        )
    lines.append("")
    sidecar = COURSE_ROOT / college / "README--sources.md"
    if sidecar.exists():
        lines += [sidecar.read_text(encoding="utf-8").strip(), ""]
    return "\n".join(lines)


def render_course_sharing_index(groups: OrderedDict[str, list[dict]]) -> str:
    lines = [
        "# Course-Sharing 课程总览",
        "",
        "课程按**授课学院**分类；单个课程资料直接合并；第三方项目保留独立项目根目录。",
        "",
        "| 分类 | 课程数 | 最后更新 |",
        "| --- | ---: | --- |",
    ]
    all_dates: list[str] = []
    total_courses = 0
    for college, courses in groups.items():
        total_courses += len(courses)
        dates = [d for d in (course_last_update(c) for c in courses) if d != "—"]
        date = max(dates) if dates else "—"
        if date != "—":
            all_dates.append(date)
        lines.append(f"| [{md_escape(college)}](./{college}/README.md) | {len(courses)} | {date} |")
    lines += [
        "",
        f"共 **{total_courses}** 个课程/项目目录；全库最后更新：**{max(all_dates) if all_dates else '—'}**。",
        "",
    ]
    return "\n".join(lines)


def build_course_indexes() -> dict[Path, str]:
    """返回需要写入的 Course-Sharing 各级 README。"""
    courses = catalog.scan_courses()
    groups = group_courses(courses)
    # 保证空分类也生成 README
    if COURSE_ROOT.is_dir():
        for college_dir in sorted(COURSE_ROOT.iterdir(), key=lambda p: p.name):
            if college_dir.is_dir() and not college_dir.name.startswith("."):
                groups.setdefault(college_dir.name, [])
    files: dict[Path, str] = {}
    files[COURSE_README] = render_course_sharing_index(groups)
    for college, items in groups.items():
        files[COURSE_ROOT / college / "README.md"] = render_college_index(college, items)
    return files


def load_oss_projects() -> dict:
    if not OSS_JSON.exists():
        return {"projects": [], "category_order": [], "cutoff": "2022-05-01"}
    with OSS_JSON.open(encoding="utf-8") as handle:
        return json.load(handle)


def render_oss_index(data: dict) -> str:
    cutoff = data.get("cutoff", "2022-05-01")
    projects = [
        p for p in data.get("projects", [])
        if str(p.get("pushed_at", ""))[:10] >= cutoff
    ]
    if not projects:
        return (
            f"> 暂无可展示项目（筛选条件：最近更新 ≥ {cutoff}）。"
            "数据由 `data/open-source-projects.json` 维护。"
        )

    category_order = data.get("category_order") or []
    groups: dict[str, list[dict]] = {}
    for project in projects:
        groups.setdefault(project.get("category") or "其他", []).append(project)

    def category_key(name: str):
        return (category_order.index(name) if name in category_order else 10_000, name)

    lines = [
        f"> 筛选条件：GitHub `pushed_at` ≥ **{cutoff}**；"
        f"共 **{len(projects)}** 个项目。元数据快照见 "
        "`data/open-source-projects.json`，来源 "
        f"[{data.get('source', 'seuite/awesome-seu')}]"
        f"({data.get('source_url', 'https://github.com/seuite/awesome-seu')})。",
        "",
    ]
    for category in sorted(groups, key=category_key):
        lines.append(f"### {category}")
        lines.append("")
        lines.append("| 项目 | 说明 | 作者 | Stars | 最近更新 | 语言 · 许可证 |")
        lines.append("| --- | --- | --- | ---: | --- | --- |")
        for project in sorted(
            groups[category],
            key=lambda p: (str(p.get("pushed_at", "")), p.get("stars", 0)),
            reverse=True,
        ):
            name = md_escape(project.get("name") or project.get("url", ""))
            url = project.get("url", "")
            badge = project.get("badge", "")
            archived = "（已归档）" if project.get("archived") else ""
            label = f"{badge} [{name}]({url}){archived}".strip()
            description = md_escape(project.get("description") or "—")
            author = md_escape(project.get("author") or "—")
            stars = project.get("stars")
            stars_text = f"{stars:,}" if isinstance(stars, int) else "—"
            updated = str(project.get("pushed_at", ""))[:10] or "—"
            language = md_escape(project.get("language") or "—")
            license_text = md_escape(project.get("license") or "无许可证")
            lines.append(
                f"| {label} | {description} | {author} | {stars_text} | {updated} "
                f"| {language} · {license_text} |"
            )
        lines.append("")
    return "\n".join(lines).rstrip()


def build_root_readme_text() -> str:
    text = read_text_preserve(README)
    nl = newline_of(text)
    return replace_block(text, BEGIN_OSS, END_OSS, render_oss_index(load_oss_projects()), nl)


def build_catalog_json() -> dict:
    courses = catalog.scan_courses()
    return {
        "root": "Course-Sharing",
        "totals": catalog.totals(courses),
        "categories": sorted({c.get("college") or "未分类" for c in courses}),
        "courses": [
            {
                "college": c.get("college") or "",
                "name": c["name"],
                "files": c["files"],
                "bytes": c["bytes"],
                "human_bytes": catalog.human_size(c["bytes"]),
                "exts": c["exts"],
                "subdirs": c["subdirs"],
            }
            for c in courses
        ],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="生成/检查 Course-Sharing 索引")
    parser.add_argument("--check", action="store_true", help="只检查，不写文件")
    parser.add_argument("--quiet", action="store_true", help="减少输出")
    args = parser.parse_args(argv)

    if not COURSE_ROOT.is_dir():
        print("找不到 Course-Sharing/，请先完成目录迁移。")
        return 1

    index_files = build_course_indexes()
    new_readme = build_root_readme_text()
    new_catalog = json.dumps(build_catalog_json(), ensure_ascii=False, indent=2) + "\n"

    dirty: list[str] = []
    for path, new_text in index_files.items():
        old_text = read_text_preserve(path) if path.exists() else ""
        if old_text != new_text:
            dirty.append(str(path.relative_to(catalog.ROOT)))
            if args.check and not args.quiet:
                diff = difflib.unified_diff(
                    old_text.splitlines(), new_text.splitlines(),
                    fromfile=f"{path} (current)", tofile=f"{path} (generated)", lineterm="",
                )
                for line in list(diff)[:40]:
                    print(line)
    old_readme = read_text_preserve(README)
    if old_readme != new_readme:
        dirty.append("README.md (开源项目索引)")
    old_catalog = CATALOG_JSON.read_text(encoding="utf-8") if CATALOG_JSON.exists() else ""
    if old_catalog != new_catalog:
        dirty.append("data/catalog.json")

    if args.check:
        if dirty:
            print("以下索引不是最新：")
            for item in dirty:
                print(f"  - {item}")
            return 1
        if not args.quiet:
            print("索引已是最新。")
        return 0

    for path, new_text in index_files.items():
        if not path.exists() or read_text_preserve(path) != new_text:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(new_text, encoding="utf-8", newline="\n")
            print(f"已更新：{path.relative_to(catalog.ROOT)}")
    if old_readme != new_readme:
        README.write_text(new_readme, encoding="utf-8", newline="\n")
        print("已更新：README.md 开源项目索引")
    if old_catalog != new_catalog:
        CATALOG_JSON.parent.mkdir(parents=True, exist_ok=True)
        CATALOG_JSON.write_text(new_catalog, encoding="utf-8", newline="\n")
        print("已更新：data/catalog.json")
    if not dirty and not args.quiet:
        print("索引已是最新，无需修改。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
