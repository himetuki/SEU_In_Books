# FDU-Sharing 多人贡献机制调研

> 调研对象：上游 [victkk/FDU-Sharing](https://github.com/victkk/FDU-Sharing)、下游 [akiyama-umi/FDU-Sharing](https://github.com/akiyama-umi/FDU-Sharing)。
> 方法：只读 `gh api`（contents + tree + runs），未 clone 1.4 GB 仓库，未向任何远端写入。
> 时间：2026-12-13。

## 1. 项目形态

FDU-Sharing 是 Next.js 14 + Nextra 3 的静态资料站。一门课对应三处：

| 位置 | 作用 |
| --- | --- |
| `public/resources/<课程中文名>/` | 资料文件，命名 `[年份]-[类型]-[描述].扩展名` |
| `pages/courses/<课程拼音>.mdx` | 课程页面，用 `<FileDownload name path />` 列出下载 |
| `pages/courses/_meta.ts` | 导航注册：`'拼音': 'emoji 课程中文名'` |

实测规模：972 个 blob、879 个资料文件、约 1.64 GB、54 门课，54 个页面 / 54 条导航 / 54 个资料目录一一对应。

## 2. 贡献流程

四条路径最终汇合到同一套目录规范：

1. **Issue 表单**（上游没有模板，SEU 版已补）；
2. **手动 PR**：Fork → Clone → 放 `public/resources/<课程>/` → 改对应 `.mdx` → 新课程再改 `_meta.ts` → PR；
3. **`tool-chains/scripts/easy_pr.py`**（主推）：扫描 `upload/` → 推断课程/年份/类型 → 选择文件与课程 → 复制到资料目录 → 插入 `<FileDownload>` → 建分支/提交/推送 → `gh pr create`；
4. **AI Agent**：读取 `Agent/AGENT_GUIDE.md`，按规范完成放置、页面更新与 PR。

## 3. 脚本清单

| 文件 | 职责 | 关键点 |
| --- | --- | --- |
| `tool-chains/scripts/easy_pr.py` | 交互式主向导（6 步） | 扫描、推断、选择、归位、改页面、建 PR |
| `tool-chains/scripts/utils/course_manager.py` | 课程注册表 | 正则读 `_meta.ts`、模糊匹配、新课程建目录 + MDX 模板 + 追加导航 |
| `tool-chains/scripts/utils/file_manager.py` | 文件推断与移动 | 解析年份/类型、校验体积与扩展名、生成规范名；`move_file` 实为 `copy2` |
| `tool-chains/scripts/utils/mdx_editor.py` | 页面编辑 | 按 `SECTION_MAP` 插入 `<FileDownload>`；缺章节插到 `<Comments />` 前；查重 |
| `tool-chains/scripts/utils/git_manager.py` | Git/GitHub | 分支、提交、推送、`is_fork()`、`gh pr create`、PR 正文生成 |
| `tool-chains/scripts/test_parser.py` | 文件名解析自测 | 8 个真实长文件名 |
| `tool-chains/scripts/requirements.txt` | 依赖 | questionary、colorama、gitpython、PyGithub（后两个实际未用） |

## 4. CI / GitHub Actions

上游只有一个工作流 `.github/workflows/maintainer.yml`，由 `pull_request_target`、`issues`、`issue_comment`、每小时 schedule、`workflow_dispatch` 触发，分三个 job：

| Job | 作用 |
| --- | --- |
| `prepare` | 取 base/head SHA，`git merge-tree --write-tree` 预演合并；校验路径安全、`_meta.ts` 路由唯一、每个 `path="/resources/..."` 真实存在、无符号链接/可执行位；模型审 diff 给出 `{approve, summary}`；通过则造候选合并提交并推临时分支 |
| `build` | 无 token 的干净 runner 上 `npm ci --ignore-scripts` + `npm run build`，只检出 `pages`/`components` |
| `finish` | 复核 base/head 未变、无 `CHANGES_REQUESTED`、外部 checks 全绿；`git push --force-with-lease` 做 CAS 合并；评论并删除临时分支 |

关键安全设计：**从不 checkout/执行 PR 里的代码**、构建 job 无写权限、合并用 `--force-with-lease`、失败即停止。

## 5. 下游差异

- 下游 fork 的 `tool-chains/scripts/`、`Agent/AGENT_GUIDE.md` 与上游逐字节相同；
- 下游没有 `.github/workflows/` 与 `.github/agent/`（停留在旧快照）；
- 下游 README 更详细，是因为保留了上游后来精简掉的“Codespaces + `upload/` + 脚本自动四件事 + AI Agent 用法”说明，并非机制更强；
- 下游 `CONTRIBUTING.md` 更旧，`FileDownload` 示例还写了不存在的 `date=` 属性。

## 6. 真实运行状态（重要）

- `maintainer.yml` 累计 **381 次运行、0 次成功**；最近 100 次全部失败；
- 机器人评论 0 条，含 “Reviewed by FDU-Sharing agent” 的合并提交 0 条；
- 失败根因：模型端点返回 `gateway_decision_error`（Key 已禁用），`prepare` 在回复第一个 issue 时即退出；
- 实际 PR 仍由维护者手动合并；失败时不会误合并，安全性尚可。

**结论：不要把“单一 AI 维护者”当作唯一校验通道。** 模型 key 一失效，整条校验链归零。

## 7. 对 SEU 的映射

| FDU | SEU（本项目） |
| --- | --- |
| `public/resources/<课程>/` | `<课程目录>/<资料类型>/` |
| `pages/courses/<拼音>.mdx` | README `<!-- BEGIN COURSE INDEX -->` 区块 |
| `pages/courses/_meta.ts` | `tool-chains/data/catalog.json` + 目录扫描 |
| `easy_pr.py` + `utils/` | `tool-chains/scripts/easy_pr.py`（仅标准库，支持单文件/整目录/自动 PR） |
| `maintainer.yml` 单点 AI | `validate.yml` 确定性校验 + `update-index.yml` 自动索引 |
| `.gitattributes` 换行治理 | 默认 `-text` 保留原始字节，二进制显式标记 |
| 无 CODEOWNERS | `.github/CODEOWNERS` 分离工具链与资料审核 |

## 8. 取舍

采纳：

- “Fork → 放资料 → 脚本归位 → PR”的主流程；
- 脚本 + CI + 贡献文档三层分工；
- 文件命名、体积上限、禁止内容、PR 检查清单；
- 失败即停止、构建隔离、原子合并的安全思路。

不采纳：

- Next.js 站点与 `_meta.ts`（现有资料是平铺目录，引入站点成本高）；
- 单一 AI 维护者（381/0 的教训）；
- questionary 等第三方交互依赖（标准库足够）；
- `upload/` 未忽略、`docsRepositoryBase` 分支写错等已知小问题。
