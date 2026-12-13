# Course-Sharing 迁移报告

- 日期：2026-12-13
- 目标结构：`Course-Sharing/<授课学院>/<课程>/<资料...>`
- 顶层分类：11 个（计软智、网安、电子与信息、物理、数学、机械、能环、马院、电气、通识、教务处）

## 结果

| 项目 | 数量 |
| --- | ---: |
| 顶层分类 | 11 |
| 课程/项目目录 | 69 |
| 其中普通课程 | 64 |
| 其中教务处栏目 | 5 |
| 课程来源文件 | 4,490 |
| 课程来源字节 | 5,079,297,777 |
| 来源课程根 README 改名保留 | 26 |
| 非 README 同名冲突 | 0 |

课程分类目录内实际文件数为 4,564：4,490 个来源资料 + 64 个课程 README + 10 个分类 README。

## 结构说明

- 所有来源资料直接合并到课程目录，不再有 `awesome-seu/`、`SEU_In_Books/`、`seucourseshare/` 子目录。
- `高等数学(A)`、`几何与代数(B)` 保留为课程内班号子目录。
- `微机原理` 的 `README.md` 与 `readme.md` 仅大小写不同，已分别保留为 `README--awesome-seu.md` 与 `README--awesome-seu--lower.md`。
- 来源课程根 README 统一改名为 `README--<来源>.md` 保留；课程根 `README.md` 为生成的来源/更新时间说明。
- `教务处/共享计划门户` 已重写门户 README，原 `readme.md` 保留为 `README--seucourseshare-original.md`。
- 来源仓库的 README、许可证、图片、分支说明归档在 `Course-Sharing/教务处/来源说明/`；`.git` 历史归档在 `tool-chains/source-git/`（仅本地保留，不推送）。
- 原顶层 `SEU-Sharing/`、`SEU_In_Books/`、`seucourseshare/` 已移除。

## 最后更新时间口径

按来源分支最后提交时间统计，不使用本机克隆/解压时间；多来源课程取最晚日期。全库最后更新：**2024-02-21**。

## 校验

- `python tool-chains/scripts/build_index.py --check`：通过
- `python tool-chains/scripts/validate_repo.py`：0 错误，1,599 警告（历史来源资料中的 `.asm`、`.lc`、`.xml`、`.jar` 等扩展名，以及 `.exe`/`.bat`/`.ps1` 等保留文件）
- `python tool-chains/scripts/easy_pr.py --file README.md --course 数学/高等数学 --category 笔记 --dry-run --yes`：通过，目标路径为 `Course-Sharing/数学/高等数学/笔记/README.md`

## 相关文件

- 根自述：`README.md`
- 课程总览：`Course-Sharing/README.md`
- 清单：`manifest.json`
- 数据索引：`tool-chains/data/catalog.json`
- 整理方案（已执行记录）：`tool-chains/docs/Course-Sharing-PLAN.md`
