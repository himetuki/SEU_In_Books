# tool-chains

项目工具链与来源仓库 Git 历史，不放入 `Course-Sharing/` 课程目录。

```text
tool-chains/
├── scripts/       # build_index / validate_repo / easy_pr / upload
├── data/          # catalog.json / open-source-projects.json
├── docs/          # 工作流、命名、Agent 指南、迁移报告、整理方案
└── source-git/    # 来源仓库 .git 历史（仅本地保留，不推送）
```

## 常用命令

```bash
python tool-chains/scripts/build_index.py
python tool-chains/scripts/build_index.py --check
python tool-chains/scripts/validate_repo.py
python tool-chains/scripts/easy_pr.py
python tool-chains/scripts/upload.py
```

## 为什么 `.github/` 还在根目录

GitHub Actions 只读取仓库根目录的 `.github/workflows/`，因此 `.github/` 保留在根目录；工作流内部调用 `tool-chains/scripts/`。

`upload/` 也保留在根目录，作为贡献者的上传中转区。
