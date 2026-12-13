# scripts：索引、校验与贡献助手

所有脚本只依赖 Python 3.10+ 标准库。

| 脚本 | 作用 | 何时运行 |
| --- | --- | --- |
| `build_index.py` | 扫描资料目录，生成 README 的课程索引与开源项目索引，并写入 `tool-chains/data/catalog.json` | 每次增删资料后；CI 用 `--check` 检查是否最新 |
| `validate_repo.py` | 校验目录结构、文件名、体积、重复文件、README 索引与开源项目数据 | 提交 PR 前；GitHub Actions 自动运行 |
| `upload.py` | 上传脚本：扫描 `upload/`，按提示把资料归位并更新索引 | 批量上传资料时 |
| `easy_pr.py` | 交互式贡献助手：单文件/指定目录导入、更新索引，可选创建分支/提交/PR | 单文件或指定目录贡献时 |

## 常用命令

```bash
# 1. 更新索引（会改写 README.md 的标记区块与 tool-chains/data/catalog.json）
python tool-chains/scripts/build_index.py

# 2. 校验（不写文件）
python tool-chains/scripts/validate_repo.py

# 3. 校验并做全量重复文件检测（较慢，约需读取全部资料）
python tool-chains/scripts/validate_repo.py --deep

# 4. 上传脚本：先把资料放入 upload/，再运行
python tool-chains/scripts/upload.py

# 5. 单文件添加（复制文件；加 --move 则移动）
python tool-chains/scripts/easy_pr.py --file ~/Downloads/2024期末.pdf \
    --course 信号与系统 --category 试卷 --name 2024-期末试卷.pdf
```

### 批量导入与自动 PR

```bash
# 批量导入一个目录（保留相对子目录结构）
python tool-chains/scripts/easy_pr.py --dir ~/Downloads/资料包 \
    --course 信号与系统 --category 试卷 --yes

# 添加并自动创建 PR（在 fork 中运行；自动识别 upstream 与 base 分支）
python tool-chains/scripts/easy_pr.py --file ~/Downloads/2024期末.pdf \
    --course 信号与系统 --category 试卷 --create-pr
```

## 索引标记

`README.md` 中只有两个标记区块会被 `build_index.py` 改写：

```markdown
<!-- BEGIN COURSE INDEX -->
...
<!-- END COURSE INDEX -->

<!-- BEGIN OPEN SOURCE INDEX -->
...
<!-- END OPEN SOURCE INDEX -->
```

标记之外的正文请手工维护；不要在标记内手写内容，否则会被下次生成覆盖。

## 开源项目数据

`tool-chains/data/open-source-projects.json` 是东南大学优秀开源项目索引的数据源，字段说明见 `tool-chains/data/README.md`。
`build_index.py` 只展示 `pushed_at` 不早于 `cutoff`（默认 `2022-05-01`）的项目。
