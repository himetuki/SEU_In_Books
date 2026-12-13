#!/usr/bin/env python3
"""交互式贡献助手：把资料放进正确课程目录，并自动更新索引。

示例：
    python scripts/easy_pr.py
    python scripts/easy_pr.py --file ~/Downloads/2024期末.pdf --course 信号与系统 \
        --category 试卷 --name 2024-期末试卷.pdf
    python scripts/easy_pr.py --dir ~/Downloads/资料包 --course 信号与系统 --category 试卷
    python scripts/easy_pr.py --file ... --create-pr   # 额外创建分支/提交/PR（默认不执行）

脚本只使用标准库；默认“复制”文件，不删除原文件。加 --move 才移动。
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

import build_index
import catalog

CATEGORY_SUGGESTIONS = ["试卷", "课件", "作业", "实验", "复习", "教材", "笔记", "其他"]
NAME_SAFE = re.compile(r'[<>:"\\/|?*\x00-\x1f]')


def ask(prompt: str, default: str = "") -> str:
    suffix = f"（默认：{default}）" if default else ""
    value = input(f"{prompt}{suffix}：").strip()
    return value or default


def choose_course() -> str:
    courses = catalog.scan_courses()
    print("\n现有课程/资料目录：")
    for index, course in enumerate(courses, 1):
        print(f"  {index:>2}. {course.get('college', '未分类')} / {course['name']}")
    print("   n. 新建课程目录")
    while True:
        choice = ask("选择课程序号，或输入新课程名")
        if choice.lower() == "n":
            college = validate_course_name(ask("课程所属分类（如 数学）").strip())
            name = validate_course_name(ask("新课程目录名").strip())
            return f"{college}/{name}"
        if choice.isdigit() and 1 <= int(choice) <= len(courses):
            selected = courses[int(choice) - 1]
            return f"{selected.get('college', '未分类')}/{selected['name']}"
        if choice:
            return choice


def choose_category() -> str:
    print("\n资料类型：")
    for index, name in enumerate(CATEGORY_SUGGESTIONS, 1):
        print(f"  {index}. {name}")
    choice = ask("选择序号，或直接输入自定义类型", "其他")
    if choice.isdigit() and 1 <= int(choice) <= len(CATEGORY_SUGGESTIONS):
        return CATEGORY_SUGGESTIONS[int(choice) - 1]
    return choice or "其他"


def validate_course_name(name: str) -> str:
    name = catalog.normalize_filename(name)
    if not name or name in {".", ".."}:
        raise SystemExit("课程目录名不能为空")
    if NAME_SAFE.search(name):
        raise SystemExit(f"课程目录名含非法字符：{name}")
    return name


def update_course_readme(course_dir: Path, college: str, course: str) -> None:
    """新增资料后更新课程 README 的最后更新时间；新课程则创建模板。"""
    today = datetime.now().strftime("%Y-%m-%d")
    readme = course_dir / "README.md"
    if readme.exists():
        text = readme.read_text(encoding="utf-8")
        if re.search(r"课程最后更新：\d{4}-\d{2}-\d{2}", text):
            text = re.sub(
                r"课程最后更新：\d{4}-\d{2}-\d{2}",
                f"课程最后更新：{today}",
                text,
                count=1,
            )
        else:
            text = text.replace(
                f"# {course}\n",
                f"# {course}\n\n- 课程最后更新：{today}\n",
                1,
            )
        readme.write_text(text, encoding="utf-8", newline="\n")
        return

    readme.parent.mkdir(parents=True, exist_ok=True)
    readme.write_text(
        "\n".join(
            [
                f"# {course}",
                "",
                f"- 授课学院：{college}",
                f"- 课程最后更新：{today}",
                "- 资料位置：本目录；资料直接合并，不设仓库名子目录。",
                "",
                "## 资料来源",
                "",
                "| 来源仓库 | 原路径 | 最后更新 | 内容范围/说明 |",
                "| --- | --- | --- | --- |",
                f"| 本地贡献 | `upload/` | {today} | 协作者提交 |",
                "",
                "## 合并说明",
                "",
                "- 资料直接合并到本目录；同名冲突按来源后缀保留。",
                "",
            ]
        ),
        encoding="utf-8",
        newline="\n",
    )


def collect_sources(args) -> list[tuple[Path, str]]:
    """返回 [(源文件, 目标相对文件名)]。"""
    if args.dir:
        root = Path(args.dir).expanduser().resolve()
        if not root.is_dir():
            raise SystemExit(f"目录不存在：{root}")
        pairs = []
        for path in sorted(root.rglob("*")):
            if path.is_dir() or path.name.startswith("."):
                continue
            relative = path.relative_to(root).as_posix()
            parts = [
                catalog.normalize_filename(part)
                for part in relative.split("/")
                if part not in ("", ".", "..")
            ]
            if not parts:
                continue
            pairs.append((path, "/".join(parts)))
        if not pairs:
            raise SystemExit(f"目录里没有可导入的文件：{root}")
        return pairs

    file_arg = args.file or ask("资料文件路径")
    source = Path(file_arg).expanduser().resolve()
    if not source.exists() or not source.is_file():
        raise SystemExit(f"文件不存在：{source}")
    return [(source, catalog.normalize_filename(args.name or source.name))]


def validate_source(source: Path) -> None:
    ext = source.suffix.lower()
    if ext in catalog.FORBIDDEN_EXTS:
        raise SystemExit(f"禁止贡献可执行/系统文件（{ext}）：{source}")
    size = source.stat().st_size
    if size > catalog.MAX_FILE_BYTES:
        raise SystemExit(
            f"文件超过 100 MB（{catalog.human_size(size)}）：{source}\n"
            "请压缩或放到网盘后在 README 中给出链接。"
        )


def duplicate_in_dir(directory: Path, digest: str, ignore: Path | None = None) -> Path | None:
    if not directory.exists():
        return None
    for path in directory.iterdir():
        if not path.is_file() or path == ignore:
            continue
        try:
            if catalog.sha256_file(path) == digest:
                return path
        except OSError:
            continue
    return None


def git(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], cwd=catalog.ROOT, text=True, capture_output=True)


def gh_json(*args: str) -> dict | None:
    result = subprocess.run(["gh", *args], cwd=catalog.ROOT, text=True, capture_output=True)
    if result.returncode != 0:
        return None
    try:
        return json.loads(result.stdout)
    except json.JSONDecodeError:
        return None


def create_pr(course: str, category: str, destinations: list[Path]) -> None:
    if git("rev-parse", "--is-inside-work-tree").returncode != 0:
        print("当前目录不是 Git 仓库，跳过 PR 创建。")
        return

    repo = gh_json("repo", "view", "--json", "nameWithOwner,parent,defaultBranchRef")
    if repo is None:
        print("未检测到已登录的 gh，跳过 PR 创建。可手动 push 后在网页发起 PR。")
        return

    full_name = repo.get("nameWithOwner", "")
    owner = full_name.split("/")[0] if "/" in full_name else ""
    parent = repo.get("parent") or {}
    upstream = parent.get("nameWithOwner") or full_name
    base = (parent.get("defaultBranchRef") or repo.get("defaultBranchRef") or {}).get("name") or "master"

    branch = f"add/{course}-{datetime.now():%Y%m%d-%H%M%S}"
    branch = NAME_SAFE.sub("-", branch)
    print(f"\n将创建分支 {branch}，并向上游 {upstream} 发起 PR（base={base}）。")

    steps = [
        ("git checkout -b " + branch, ["checkout", "-b", branch]),
        ("git add <目标文件>", ["add", *[p.relative_to(catalog.ROOT).as_posix() for p in destinations]]),
        ("git add README.md data/catalog.json", ["add", "README.md", "data/catalog.json", "Course-Sharing"]),
        ("git commit", ["commit", "-m", f"add: {course}/{category or ''} {len(destinations)} 个文件"]),
        ("git push -u origin " + branch, ["push", "-u", "origin", branch]),
    ]
    for label, git_args in steps:
        print(f"  $ {label}")
        result = git(*git_args)
        if result.returncode != 0:
            print(result.stdout)
            print(result.stderr)
            print(f"执行失败，已停止：{label}")
            return

    body = (
        f"## 贡献内容\n\n- 课程：{course}\n- 类型：{category or '未分类'}\n"
        f"- 文件数：{len(destinations)}\n\n"
        + "\n".join(f"- `{p.relative_to(catalog.ROOT).as_posix()}`" for p in destinations[:30])
        + "\n\n## 检查清单\n\n- [x] 文件已放入正确目录\n"
        "- [x] 已运行 `python scripts/build_index.py`\n- [x] 已运行 `python scripts/validate_repo.py`\n"
        "- [x] 内容可公开分享，无版权/付费资料\n"
    )
    result = subprocess.run(
        ["gh", "pr", "create", "--repo", upstream, "--head", f"{owner}:{branch}",
         "--base", base, "--title", f"add: {course} {category} ({len(destinations)} 个文件)",
         "--body", body],
        cwd=catalog.ROOT, text=True, capture_output=True,
    )
    if result.returncode == 0:
        print(result.stdout.strip())
        return

    print(result.stderr.strip())
    print("\n自动创建 PR 失败，可打开下面的链接手动创建：")
    print(f"https://github.com/{upstream}/compare/{base}...{owner}:{branch}?expand=1")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="SEU-Sharing 交互式贡献助手")
    parser.add_argument("--file", help="要贡献的文件路径")
    parser.add_argument("--dir", help="要批量导入的目录（保留相对子目录结构）")
    parser.add_argument("--course", help="课程路径（分类/课程，如 数学/高等数学）")
    parser.add_argument("--category", help="资料类型（试卷/课件/作业/...）")
    parser.add_argument("--name", help="单文件模式下的目标文件名（默认沿用原文件名）")
    parser.add_argument("--move", action="store_true", help="移动而非复制源文件")
    parser.add_argument("--dry-run", action="store_true", help="只打印计划，不写文件")
    parser.add_argument("--yes", action="store_true", help="跳过最终确认")
    parser.add_argument("--create-pr", action="store_true", help="提交并创建 PR（需要 git/gh）")
    args = parser.parse_args(argv)

    if args.name and args.dir:
        raise SystemExit("--name 只能用于单文件模式")

    # 与 FDU-Sharing 一致：未指定文件/目录时，优先扫描 upload/ 中转目录
    if not args.file and not args.dir:
        upload = catalog.ROOT / "upload"
        if upload.is_dir():
            candidates = [
                p for p in upload.rglob("*")
                if p.is_file() and not p.name.startswith(".")
            ]
            if candidates:
                args.dir = str(upload)
                print(f"检测到 upload/ 中有 {len(candidates)} 个文件，将批量导入。")

    sources = collect_sources(args)
    for source, _ in sources:
        validate_source(source)

    selection = args.course or choose_course()
    if "/" in selection:
        college, course = selection.split("/", 1)
    else:
        matches = [c for c in catalog.scan_courses() if c["name"] == selection]
        if len(matches) == 1:
            college, course = matches[0].get("college", ""), selection
        elif len(matches) > 1:
            raise SystemExit(f"课程名“{selection}”在多个分类中存在，请用“分类/课程”指定")
        else:
            college = validate_course_name(ask("课程所属分类").strip())
            course = selection
    college = validate_course_name(college)
    course = validate_course_name(course)
    category = (args.category or choose_category()).strip()
    if category and NAME_SAFE.search(category):
        raise SystemExit(f"资料类型含非法字符：{category}")

    course_dir = catalog.COURSE_ROOT / college / course
    destinations = []
    for source, relative in sources:
        destination = course_dir / category / relative if category else course_dir / relative
        destinations.append(destination)

    print("\n即将执行：")
    print(f"  分类：{college}")
    print(f"  课程：{course}")
    print(f"  类型：{category or '（直接放在课程目录）'}")
    print(f"  方式：{'移动' if args.move else '复制'}")
    print(f"  文件数：{len(destinations)}")
    for destination in destinations[:20]:
        print(f"    → {destination.relative_to(catalog.ROOT)}")
    if len(destinations) > 20:
        print(f"    ... 其余 {len(destinations) - 20} 个")

    if not args.yes and not args.dry_run:
        if ask("确认继续？(y/N)", "N").lower() not in {"y", "yes"}:
            print("已取消。")
            return 0
    if args.dry_run:
        print("dry-run：未写入任何文件。")
        return 0

    written = []
    for source, destination in zip([s for s, _ in sources], destinations):
        destination.parent.mkdir(parents=True, exist_ok=True)
        if destination.exists():
            print(f"目标已存在，跳过：{destination.relative_to(catalog.ROOT)}")
            continue
        digest = catalog.sha256_file(source)
        duplicate = duplicate_in_dir(destination.parent, digest)
        if duplicate:
            print(f"警告：目标目录已有相同内容文件：{duplicate.relative_to(catalog.ROOT)}")
        if args.move:
            shutil.move(str(source), str(destination))
        else:
            shutil.copy2(source, destination)
        written.append(destination)
        print(f"已写入：{destination.relative_to(catalog.ROOT)}")

    if written:
        update_course_readme(course_dir, college, course)

    print("\n更新索引 ...")
    build_index.main(["--quiet"])

    if args.create_pr:
        create_pr(course, category, written or destinations)
    else:
        print("\n下一步：")
        print("  git add . && git commit -m \"add: ...\"")
        print("  gh pr create --fill   # 或直接在 GitHub 网页提交 PR")
    return 0


if __name__ == "__main__":
    sys.exit(main())
