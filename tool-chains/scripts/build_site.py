#!/usr/bin/env python3
"""从仓库现有索引与未 fork 项目课程元数据生成 GitHub Pages 静态站点数据。"""
from __future__ import annotations

import json
import re
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[2]
REPO = "himetuki/SEU-Learning-Materials"
REPO_URL = f"https://github.com/{REPO}"
SITE_URL = "https://himetuki.github.io/SEU-Learning-Materials/"
SITE_DIR = ROOT / "site"


def human(num: int) -> str:
    value = float(num)
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if value < 1024 or unit == "TB":
            return f"{value:.1f} {unit}" if unit != "B" else f"{int(value)} B"
        value /= 1024
    return f"{num} B"


def section(text: str, heading: str) -> str:
    start = text.find(f"## {heading}")
    if start < 0:
        return ""
    start += len(heading) + 3
    nxt = re.search(r"\n## ", text[start:])
    return text[start : start + nxt.start()] if nxt else text[start:]


def parse_links(text: str) -> list[dict]:
    links = []
    for match in re.finditer(r"^- \[([^\]]+)\]\(([^)]+)\)[：:]\s*(.+)$", text, re.M):
        links.append({"name": match.group(1).strip(), "url": match.group(2).strip(), "desc": match.group(3).strip()})
    return links


def parse_unpulled(text: str) -> list[dict]:
    rows = []
    for line in text.splitlines():
        m = re.match(r"^\|\s*\[([^\]]+)\]\(([^)]+)\)\s*\|\s*([^|]+)\|\s*([^|]+)\|\s*([^|]+)\|", line)
        if not m:
            continue
        rows.append(
            {
                "name": m.group(1).strip(),
                "url": m.group(2).strip(),
                "license": m.group(3).strip(),
                "status": m.group(4).strip(),
                "desc": m.group(5).strip(),
            }
        )
    return rows


def parse_frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end < 0:
        return {}
    fields: dict[str, str] = {}
    for line in text[3:end].splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            fields[key.strip()] = value.strip()
    return fields


def scan_external_courses() -> list[dict]:
    courses = []
    course_root = ROOT / "Course-Sharing"
    for college_dir in sorted(course_root.iterdir(), key=lambda p: p.name):
        if not college_dir.is_dir() or college_dir.name.startswith("."):
            continue
        for project_dir in sorted(college_dir.iterdir(), key=lambda p: p.name):
            if not project_dir.is_dir() or project_dir.name.startswith("."):
                continue
            container = project_dir / "README.md"
            if not container.exists() or "external-course-container" not in container.read_text(encoding="utf-8", errors="ignore"):
                continue
            for md in sorted(project_dir.glob("*.md")):
                if md.name == "README.md":
                    continue
                fields = parse_frontmatter(md)
                if not fields.get("课程名"):
                    continue
                repo = fields.get("来源仓库", "")
                source_name = repo.replace("https://github.com/", "").strip("/")
                courses.append(
                    {
                        "id": f"external-{college_dir.name}-{project_dir.name}-{fields['课程名']}",
                        "name": fields["课程名"],
                        "college": fields.get("授课学院", college_dir.name),
                        "files": 0,
                        "bytes": 0,
                        "human_bytes": "外部项目",
                        "last_update": fields.get("来源更新", "—"),
                        "subdirs": [fields.get("来源路径", "")],
                        "exts": {},
                        "path": md.relative_to(ROOT).as_posix(),
                        "url": repo,
                        "readme_url": repo,
                        "external": True,
                        "source_name": source_name,
                        "source_path": fields.get("来源路径", ""),
                        "license": fields.get("来源许可", "来源不明"),
                        "description": fields.get("简介", ""),
                        "repo_description": fields.get("来源定位", ""),
                    }
                )
    return courses


def main() -> int:
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    catalog = json.loads((ROOT / "tool-chains/data/catalog.json").read_text(encoding="utf-8"))
    readme = (ROOT / "README.md").read_text(encoding="utf-8")

    manifest_courses = {(c.get("college"), c.get("name")): c for c in manifest.get("courses", [])}
    category_order = [c["name"] for c in manifest.get("categories", [])]
    courses = []
    for course in catalog.get("courses", []):
        key = (course.get("college"), course.get("name"))
        meta = manifest_courses.get(key, {})
        path = f"Course-Sharing/{course['college']}/{course['name']}"
        courses.append(
            {
                "id": f"{course['college']}-{course['name']}",
                "name": course["name"],
                "college": course["college"],
                "files": course.get("files", 0),
                "bytes": course.get("bytes", 0),
                "human_bytes": course.get("human_bytes", human(course.get("bytes", 0))),
                "last_update": meta.get("last_update", "—"),
                "subdirs": course.get("subdirs", []),
                "exts": course.get("exts", {}),
                "path": path,
                "url": f"{REPO_URL}/tree/master/{quote(path, safe='/')}",
                "readme_url": f"{REPO_URL}/blob/master/{quote(path + '/README.md', safe='/')}",
                "external": False,
            }
        )
    internal_count = len(courses)
    external = scan_external_courses()
    courses.extend(external)
    order = {name: i for i, name in enumerate(category_order)}
    courses.sort(key=lambda c: (order.get(c["college"], 999), c["name"]))

    categories = []
    for cat in manifest.get("categories", []):
        items = [c for c in courses if c["college"] == cat["name"]]
        dates = [c["last_update"] for c in items if c.get("last_update") and c["last_update"] != "—"]
        categories.append(
            {
                "name": cat["name"],
                "courses": len(items),
                "files": sum(c["files"] for c in items),
                "last_update": max(dates) if dates else cat.get("last_update", "—"),
            }
        )

    release_text = ""
    release_readme = ROOT / "Course-Sharing/教务处/来源说明/Release-2024-02-20/README.md"
    if release_readme.exists():
        release_text = release_readme.read_text(encoding="utf-8")
    release_assets = []
    for line in release_text.splitlines():
        m = re.match(r"^\|\s*(SEU-[^|]+\.zip)\s*\|\s*([^|]+)\|\s*([^|]+)\|", line)
        if m:
            release_assets.append({"name": m.group(1).strip(), "size": m.group(2).strip(), "desc": m.group(3).strip()})

    totals = catalog.get("totals", {})
    data = {
        "repo": {
            "name": "SEU-Learning-Materials",
            "title": "SEU-Learning-Materials",
            "description": "SEU（东南大学）课程资料与学习资源索引：按授课学院组织课程资料、实验课程、复习资料与开源项目引用，面向本校学生共享学习资料。",
            "url": REPO_URL,
            "pages": SITE_URL,
            "source_note": "原 himetuki/SEU_In_Books 作为历史来源保留；当前仓库名为 SEU-Learning-Materials。",
        },
        "stats": {
            "categories": len(categories),
            "courses": internal_count + len(external),
            "internal_courses": internal_count,
            "external_courses": len(external),
            "files": totals.get("files", 0),
            "bytes": totals.get("bytes", 0),
            "human_bytes": human(totals.get("bytes", 0)),
        },
        "categories": categories,
        "courses": courses,
        "references": {
            "unpulled": parse_unpulled(section(readme, "其他未接入课程项目")),
            "tools": parse_links(section(readme, "工具、脚本与模板")),
            "urls": parse_links(section(readme, "常用网址")),
        },
        "sources": manifest.get("sources", []),
        "releases": [
            {
                "name": "最新课程分类分发包",
                "url": f"{REPO_URL}/releases/latest",
                "note": "按授课分类打包的课程资料 Release。",
            },
            {
                "name": "Release 2024-02-20",
                "url": f"{REPO_URL}/releases/tag/zip",
                "note": "机械大二上/下补充资料（a/b zip），已解压去重入库。",
                "assets": release_assets,
            },
        ],
        "license": {
            "name": "AGPL-3.0",
            "url": f"{REPO_URL}/blob/master/LICENSE",
            "scope_url": f"{REPO_URL}/blob/master/LICENSE-SCOPE.md",
            "summary": "维护者原创内容按 AGPL-3.0；GPL3、CC0、无许可证及第三方资料按 LICENSE-SCOPE 分别适用。",
        },
    }
    SITE_DIR.mkdir(parents=True, exist_ok=True)
    (SITE_DIR / "data.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"site data: {internal_count} internal + {len(external)} external courses, {len(categories)} categories")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
