# data 目录说明

## catalog.json

由 `tool-chains/scripts/build_index.py` 自动生成，记录 `Course-Sharing/<分类>/<课程>` 下所有课程目录的：

- `name`：目录名；
- `files`：文件数；
- `bytes` / `human_bytes`：总字节 / 易读大小；
- `exts`：扩展名分布；
- `subdirs`：直接子目录列表。

不要手工编辑；运行脚本重新生成即可。

## open-source-projects.json

东南大学优秀开源项目索引的数据源。`build_index.py` 读取它，筛选 `pushed_at >= cutoff` 的项目，生成 README 的 `<!-- BEGIN OPEN SOURCE INDEX -->` 区块。

### 字段

```json
{
  "source": "seuite/awesome-seu",
  "source_url": "https://github.com/seuite/awesome-seu",
  "cutoff": "2022-05-01",
  "snapshot_at": "2026-12-13",
  "category_order": ["资源整合", "社团专供", "快乐学习", "幸福生活", "各式脚本", "项目参考"],
  "projects": [
    {
      "name": "项目名",
      "url": "https://github.com/owner/repo",
      "author": "@owner",
      "category": "资源整合",
      "description": "一句话描述",
      "stars": 123,
      "pushed_at": "2024-01-01T00:00:00Z",
      "language": "Python",
      "license": "MIT",
      "archived": false,
      "badge": "🥇"
    }
  ]
}
```

### 维护规则

1. 只收录东南大学相关的公开 GitHub 仓库；
2. `pushed_at` 取 GitHub API 的最近推送时间（UTC）；
3. `cutoff` 默认 `2022-05-01`，早于该日期的项目不会展示；
4. 项目重命名/转移后更新 `url` 与 `name`；
5. `archived=true` 的项目仍可展示，README 会标注“（已归档）”；
6. 数据快照时间写入 `snapshot_at`，便于判断时效；
7. 修改后运行 `python tool-chains/scripts/build_index.py` 更新 README。

### 来源与筛选

- 清单来自 [seuite/awesome-seu](https://github.com/seuite/awesome-seu)；
- 元数据（stars、pushed_at、license 等）来自 GitHub REST API；
- 未收录非 GitHub 链接（Gitee、个人站等）的项目，除非有可验证的 GitHub 仓库。
