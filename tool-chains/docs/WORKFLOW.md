# 贡献与维护工作流

本仓库参考 FDU-Sharing 的“资料目录 + 脚本 + CI”模式，但针对东南大学的实际情况做了简化：

- **没有独立网站**：索引直接生成到 `README.md`；
- **资源目录即课程目录**：不引入 `public/resources` 与 `pages/courses` 两层结构，减少迁移成本；
- **脚本只用标准库**：贡献者不需要安装 Node.js 或第三方 Python 包；
- **CI 只读校验 + 自动索引**：PR 阶段只检查，不写回；合并后由 `update-index` 重建索引。

---

## 1. 贡献者流程

```
选择贡献方式
   │
   ├─ Issue 表单 ──────────────► 维护者代放资料
   │
   ├─ 手动 PR
   │    1. Fork / Codespaces / 稀疏检出
   │    2. 放到 Course-Sharing/<分类>/<课程>/<类型>/
   │    3. python tool-chains/scripts/build_index.py
   │    4. python tool-chains/scripts/validate_repo.py
   │    5. git commit & push
   │    6. 发起 PR（填写模板）
   │
   ├─ upload.py（上传脚本）
   │    1. 把资料放入 upload/
   │    2. 运行 python tool-chains/scripts/upload.py
   │    3. 按提示选择分类/课程/类型
   │    4. 脚本归位资料并更新索引
   │
   ├─ easy_pr.py
   │    1. 运行脚本，按提示选择分类/课程/类型/文件
   │    2. 脚本复制文件并更新索引
   │    3. 按脚本提示提交 PR
   │
   └─ AI Agent
        1. 读取 tool-chains/docs/AGENT_GUIDE.md
        2. Agent 完成放置/索引/校验/提交
```

---

## 2. PR 阶段（只读校验）

`.github/workflows/validate.yml` 在 `pull_request` 与 `push` 到 `master` 时运行：

| 步骤 | 命令 | 作用 |
| --- | --- | --- |
| Validate | `python tool-chains/scripts/validate_repo.py` | 结构、命名、体积、重复文件、Course-Sharing 索引、开源项目数据 |
| Index check | `python tool-chains/scripts/build_index.py --check` | 确认 Course-Sharing 各级 README、根 README 开源索引与 `tool-chains/data/catalog.json` 已是最新 |

任何一步失败，PR 会被标记为未通过。常见失败原因：

| 报错 | 原因 | 修复 |
| --- | --- | --- |
| `Course-Sharing 索引不是最新` | 未运行生成脚本 | `python tool-chains/scripts/build_index.py` 后提交 |
| `tool-chains/data/catalog.json 不是最新` | 同上 | 同上 |
| `禁止的可执行/系统文件` | 新增了 `.exe` / `.dll` / `.bat` | 删除或改为源码/压缩包；历史来源资料会保留为警告 |
| `文件超过 GitHub 100 MB 限制` | 单文件过大 | 压缩、拆分或改用网盘链接 |
| `Windows 保留文件名` | 文件名是 `CON`、`NUL` 等 | 重命名 |
| `README 缺少 OPEN SOURCE 标记` | 误删标记 | 从 git 历史恢复标记 |

---

## 3. 合并之后（自动索引）

`.github/workflows/update-index.yml` 在 `master` 收到推送后运行：

1. 检出仓库；
2. 运行 `python tool-chains/scripts/build_index.py`；
3. 如果 `Course-Sharing/README.md`、分类 README、根 `README.md` 或 `tool-chains/data/catalog.json` 有变化，使用 `github-actions[bot]` 提交并推送，提交信息带 `[skip ci]`，避免循环触发。

该工作流也可以手动触发（Actions → update-index → Run workflow）。

> 维护者注意：如果开启了分支保护，允许 `github-actions[bot]` 推送，或改用 PR 方式提交索引。

---

## 4. 索引是怎么生成的

`tool-chains/scripts/build_index.py` 扫描 `Course-Sharing/<分类>/<课程>`：

- 读取每个课程 README 的“课程最后更新”和资料来源表；
- 统计：文件数、总字节、扩展名分布、子目录；
- 生成 `Course-Sharing/README.md` 与 `Course-Sharing/<分类>/README.md`；
- 读取 `tool-chains/data/open-source-projects.json`，筛选 `pushed_at >= cutoff` 的项目，生成根 README 的 `<!-- BEGIN OPEN SOURCE INDEX -->` 区块；
- 写入 `tool-chains/data/catalog.json`（机器可读的完整目录清单）。

`--check` 模式只比较、不写文件，供 CI 使用。

---

## 5. 维护者日常

| 场景 | 操作 |
| --- | --- |
| 新增课程目录 | 在 `Course-Sharing/<分类>/` 下新建课程目录并放资料，运行 `build_index.py`，提交 |
| 调整开源项目索引 | 修改 `tool-chains/data/open-source-projects.json`，运行 `build_index.py` |
| 批量导入资料 | `python tool-chains/scripts/easy_pr.py` 逐个处理，或按规范放好后统一生成索引 |
| 检查重复文件 | `python tool-chains/scripts/validate_repo.py --deep`（较慢） |
| 更新筛选日期 | 修改 `tool-chains/data/open-source-projects.json` 的 `cutoff` 字段 |

---

## 6. 设计参考

- [FDU-Sharing（上游）](https://github.com/victkk/FDU-Sharing)：Fork → 放资料 → `easy_pr.py` → PR 的流程，以及 `tool-chains/scripts/` + `.github/` 的分工；
- [FDU-Sharing（下游）](https://github.com/akiyama-umi/FDU-Sharing)：更详细的 README、AI Agent 指南；
- 本仓库在保留 SEU 既有课程目录结构的前提下，把“课程页面”替换为“README 自动索引”，把“网站构建”替换为“CI 校验”。

### 6.1 与 FDU-Sharing 的对照

| 维度 | FDU-Sharing | 本项目（seu-sharing） |
| --- | --- | --- |
| 项目形态 | Next.js 14 + Nextra 静态站 | 资料仓库 + README 索引 |
| 资料位置 | `public/resources/<课程中文名>/` | `Course-Sharing/<分类>/<课程>/<资料类型>/` |
| 索引注册 | `pages/courses/<拼音>.mdx` + `pages/courses/_meta.ts` | `README.md` 标记区块 + `tool-chains/data/catalog.json` |
| 贡献脚本 | `tool-chains/scripts/easy_pr.py` + 4 个 `utils`，依赖 questionary/colorama | `tool-chains/scripts/easy_pr.py`，仅标准库 |
| 自动校验 | `.github/workflows/maintainer.yml`（单一 AI 维护者） | `validate.yml` + `validate_repo.py`（确定性校验） |
| 合并方式 | AI 审稿 + `--force-with-lease` CAS 合并 | 人工审阅 + GitHub 默认合并 |
| 索引更新 | 脚本改 MDX + CI 构建 | 合并后 `update-index.yml` 自动重建 README |
| 适用规模 | 54 门课 / 879 文件 / 1.6 GB | 33 个资料目录 / 556 文件 / 约 1 GB |

### 6.2 为什么不照搬 FDU 的 AI 维护者

调研发现 FDU 上游的 `maintainer.yml` 从上线起 **381 次运行、0 次成功**（模型 key 失效导致 `prepare` 阶段直接退出），实际 PR 仍由维护者手动合并。这说明：

- **单点 AI 通道一坏，整条校验链就归零**；本项目把 `validate.yml` 作为必需检查，不依赖任何模型；
- FDU 的“失败即停止、绝不静默放行”值得保留：本项目校验失败直接阻断合并，不自动修复、不自动放行；
- 如果未来要引入 AI 审稿，前置条件是：确定性校验先跑通、模型 key 有失效告警、失败只评论不合并且可重试。

### 6.3 多人协作的工程件

| 文件 | 作用 |
| --- | --- |
| `.gitattributes` | 默认禁止 Git 换行转换，保留原始字节；二进制资料显式标记，避免 diff 噪音 |
| `.github/CODEOWNERS` | `tool-chains/scripts/`、`.github/`、`tool-chains/data/`、`tool-chains/docs/` 的改动需维护者审核 |
| `.github/PULL_REQUEST_TEMPLATE.md` | 统一 PR 信息与检查清单 |
| `.github/ISSUE_TEMPLATE/contribution.yml` | 不熟悉 Git 的贡献者用表单提交 |
| `.gitignore` | 忽略 `upload/` 中转目录、`__pycache__`、系统垃圾文件 |

### 6.4 三个上游仓库的分工

| 仓库 | 建议定位 | 处理方式 |
| --- | --- | --- |
| `SEU-Sharing` | 主库 / 索引 / 贡献流程 | 本仓库，新增 `tool-chains/scripts/`、`.github/`、`tool-chains/data/`、`tool-chains/docs/` |
| `SEU_In_Books` | 机械工程学院资料、C++ 实验代码 | 保留分支结构，作为补充来源；不合并进主库，避免破坏分支语义 |
| `seucourseshare` | 课程共享计划门户（branch-per-college） | 只读归档；其 branch 模型与单一 master 冲突，不并入主库 |
