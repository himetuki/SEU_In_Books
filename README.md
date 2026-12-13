# 📚 SEU-Sharing 东南大学课程资料共享

> 东南大学课程资料与开源项目索引，参考 [FDU-Sharing](https://github.com/victkk/FDU-Sharing) 的多人贡献机制。

本项目按“授课学院 → 课程”整理东南大学的学习资料、试卷、复习笔记与实验代码，并提供上传脚本、目录索引和贡献流程。课程资料位于 `Course-Sharing/`，项目工具链位于工作区根目录。

---

## 目录说明

| 路径 | 内容 | 最后更新 |
| --- | --- | --- |
| `Course-Sharing/` | 课程资料，按授课学院 → 课程组织 | 2024-02-21 |
| `Course-Sharing/教务处/来源说明/` | 来源仓库 README、许可证、图片、分支说明 | 2024-02-21 |
| `tool-chains/source-git/` | 来源仓库 `.git` 历史归档（仅本地保留，不推送） | 2024-02-21 |
| `tool-chains/scripts/` | 上传、索引、校验与 PR 辅助脚本 | — |
| `tool-chains/data/` | 课程清单与开源项目索引数据 | — |
| `tool-chains/docs/` | 工作流、命名、贡献指南、整理方案与迁移报告 | — |
| `AGENTS.md` | 协作者与 AI Agent 的仓库常驻规则 | — |
| `.github/` | CI 校验与索引工作流 | — |
| `upload/` | 上传中转目录 | — |

### 课程分类

| 分类 | 课程数 | 最后更新 | 入口 |
| --- | ---: | --- | --- |
| 外国语 | 1 | 2024-02-20 | [进入](Course-Sharing/外国语/README.md) |
| 教务处 | 5 | 2024-02-21 | [进入](Course-Sharing/教务处/README.md) |
| 数学 | 11 | 2024-02-20 | [进入](Course-Sharing/数学/README.md) |
| 机械 | 11 | 2025-06-30 | [进入](Course-Sharing/机械/README.md) |
| 物理 | 3 | 2024-02-21 | [进入](Course-Sharing/物理/README.md) |
| 电子与信息 | 27 | 2023-03-20 | [进入](Course-Sharing/电子与信息/README.md) |
| 电气 | 6 | 2024-02-21 | [进入](Course-Sharing/电气/README.md) |
| 研究生院 | 1 | 2024-12-23 | [进入](Course-Sharing/研究生院/README.md) |
| 网安 | 6 | 2020-09-30 | [进入](Course-Sharing/网安/README.md) |
| 计软智 | 14 | 2023-08-12 | [进入](Course-Sharing/计软智/README.md) |
| 通识 | 1 | 2018-10-17 | [进入](Course-Sharing/通识/README.md) |
| 马院 | 5 | 2024-02-20 | [进入](Course-Sharing/马院/README.md) |
| 工具与模板 | 0 | — | [进入](Course-Sharing/工具与模板/README.md) |
| 法学院 | 0 | — | [进入](Course-Sharing/法学院/README.md) |
| 能环 | 0 | — | [进入](Course-Sharing/能环/README.md) |
| 自动化 | 0 | — | [进入](Course-Sharing/自动化/README.md) |
| 集成电路 | 0 | — | [进入](Course-Sharing/集成电路/README.md) |

### 来源项目

| 来源项目 | 内容 | 本地归档 | 最后更新 |
| --- | --- | --- | --- |
| [preminstrel/awesome-seu](https://github.com/preminstrel/awesome-seu) | 课程资料主库 | `Course-Sharing/教务处/来源说明/awesome-seu/` | 2023-03-20 |
| [himetuki/SEU_In_Books](https://github.com/himetuki/SEU_In_Books) | 机械学习资料、C++ 实验代码（3 个分支） | `Course-Sharing/教务处/来源说明/SEU_In_Books/` | 2024-02-21 |
| [zjdx1998/seucourseshare](https://github.com/zjdx1998/seucourseshare) | 各学院课程资料（10 个分支） | `Course-Sharing/教务处/来源说明/seucourseshare/` | 2020-09-30 |
| [Release 2024-02-20](https://github.com/himetuki/SEU_In_Books/releases/tag/zip) | 机械大二上/下补充资料（a/b zip） | `Course-Sharing/教务处/来源说明/Release-2024-02-20/` | 2024-02-20 |

三个来源仓库的课程资料已合并到 `Course-Sharing/`；原顶层仓库目录不再保留，README、许可证、分支说明归档在 `Course-Sharing/教务处/来源说明/`，`.git` 历史归档在 `tool-chains/source-git/`。

---

## 课程目录规则

课程目录位于 `Course-Sharing/<授课学院>/<课程>/`；接入的第三方项目保留独立项目根目录 `Course-Sharing/<授课学院>/<项目>/`：

- **顶层只按课程的授课学院区分**，次顶层按课程或项目区分；
- 只按“这门课由哪个学院开设/授课”归类，**不按哪些学院需要修读这门课来拆分或复制目录**；
- 同一门课只在一个授课学院下建立一个课程目录，多个来源的同一课程资料直接合并到该目录，来源写入课程根 `README.md`；
- 单个课程目录内只放资料，不按仓库名再分子目录；第三方项目保留独立项目根目录及其原始目录层次，不把不同项目内容混合平铺；
- 带班号后缀的课程保留原班号作为课程内子目录（如 `高等数学/高等数学(A)/`、`几何与代数/几何与代数(B)/`），不把不同班号资料混在一起；
- 各级 README 都显示最后更新时间：课程 README 列出来源与整体时间，分类 README 列出课程时间，`Course-Sharing/README.md` 列出分类时间，根自述给出全库最新时间。

例如：大学物理归入 `物理`，高等数学归入 `数学`，毛概归入 `马院`；不会因为多个学院都修读而在多个学院下重复建同一门课。

> 全库最后更新：**2025-06-30**（按来源分支最后提交时间统计；各课程时间见课程 README）。

---

## 快速开始

- **找课程资料**：查看 [课程总览](Course-Sharing/README.md)，或直接进入 `Course-Sharing/<分类>/<课程>/`；
- **找东南大学优秀开源项目**：查看下方[开源项目索引](#东南大学优秀开源项目)；
- **贡献资料**：见下方“如何贡献”。

---

## 如何贡献

### 🚀 上传脚本（推荐）

1. Fork 并克隆本仓库；
2. 把资料放入根目录 `upload/`（可以带子目录）；
3. 运行上传脚本：

```bash
pip install -r tool-chains/scripts/requirements.txt
python tool-chains/scripts/upload.py
```

4. 按提示选择分类、课程与资料类型，脚本会自动归位并更新索引；
5. 提交 Pull Request。

### 🔧 手动 PR

1. Fork 本仓库；
2. 把资料放入 `Course-Sharing/<分类>/<课程>/<资料类型>/`；
3. 运行 `python tool-chains/scripts/build_index.py` 更新索引；
4. 提交 Pull Request。

### 🤖 AI Agent 辅助

把 [`AGENTS.md`](AGENTS.md) 或 [`tool-chains/docs/AGENT_GUIDE.md`](tool-chains/docs/AGENT_GUIDE.md) 交给 AI 编程助手，按根规则与贡献流程完成资料放置、索引更新与 PR。

---

## 脚本说明

| 脚本 | 作用 |
| --- | --- |
| `tool-chains/scripts/upload.py` | 上传脚本：扫描 `upload/`，按提示归位资料并更新索引 |
| `tool-chains/scripts/easy_pr.py` | 交互式贡献助手：单文件/整目录导入，可选创建 PR |
| `tool-chains/scripts/build_index.py` | 生成课程索引、开源项目索引与 `tool-chains/data/catalog.json` |
| `tool-chains/scripts/validate_repo.py` | 校验目录、命名、体积、重复文件与索引 |

支持脚本的 GitHub Actions：

- `validate.yml`：PR/push 时只读校验；
- `update-index.yml`：合并后自动重建索引。

---

## 东南大学优秀开源项目

> 筛选口径：GitHub 最近一次推送时间（`pushed_at`）不早于 **2022-05-01**；只列源目录索引，不复制项目内容。数据来自 [seuite/awesome-seu](https://github.com/seuite/awesome-seu) 与 GitHub API 元数据。

<!-- BEGIN OPEN SOURCE INDEX -->
> 筛选条件：GitHub `pushed_at` ≥ **2022-05-01**；共 **7** 个项目。元数据快照见 `data/open-source-projects.json`，来源 [seuite/awesome-seu](https://github.com/seuite/awesome-seu)。

### 资源整合

| 项目 | 说明 | 作者 | Stars | 最近更新 | 语言 · 许可证 |
| --- | --- | --- | ---: | --- | --- |
| [复习资料](https://github.com/lyMeiSEU/ly_schoolhelper) | SEU_schoolhelper | lyMeiSEU | 10 | 2023-07-20 | C++ · Apache-2.0 |

### 社团专供

| 项目 | 说明 | 作者 | Stars | 最近更新 | 语言 · 许可证 |
| --- | --- | --- | ---: | --- | --- |
| [小猴偷米后端代码](https://github.com/HeraldStudio/herald-webservice) | 小猴偷米 WebService3 使用 NodeJS + Koa 构建 | HeraldStudio | 44 | 2022-09-15 | JavaScript · MIT |

### 快乐学习

| 项目 | 说明 | 作者 | Stars | 最近更新 | 语言 · 许可证 |
| --- | --- | --- | ---: | --- | --- |
| [课表导出](https://github.com/NN708/SEU-Curriculum-Export) | 东南大学课程表导出工具 Southeast University Curriculum Export Tool | NN708 | 20 | 2023-04-24 | Python · MIT |

### 各式脚本

| 项目 | 说明 | 作者 | Stars | 最近更新 | 语言 · 许可证 |
| --- | --- | --- | ---: | --- | --- |
| [新版 seu-wlan 登录脚本](https://github.com/NN708/seu-wlan-login) | 新版东南大学 seu-wlan 一键登录脚本（包括 iOS 脚本） | NN708 | 26 | 2023-04-24 | Python · MIT |
| [seu-wlan 自动登录脚本](https://github.com/higuoxing/seu-wlan) | Login seu-wlan automatically（上游清单标注为 Go 版；GitHub 现识别为 Python） | higuoxing | 6 | 2022-05-10 | Python · BSD-3-Clause |

### 项目参考

| 项目 | 说明 | 作者 | Stars | 最近更新 | 语言 · 许可证 |
| --- | --- | --- | ---: | --- | --- |
| [小猴偷米 PWA 版](https://github.com/HeraldStudio/herald-web) | 小猴偷米 PWA 版 | HeraldStudio | 9 | 2023-01-10 | Vue · 无许可证 |
| [编译原理课程设计作业](https://github.com/Wolf-Tungsten/seu-compiler) | SEU 编译原理课程设计作业 | Wolf-Tungsten | 3 | 2022-07-07 | C++ · 无许可证 |
<!-- END OPEN SOURCE INDEX -->

## 其他未接入课程项目

以下项目暂未复制内容到本仓库，仅在根自述保留出处链接。**README 中“欢迎分享/帮助”不等于许可证**；无许可证项目仍需作者明确授权后才能再分发。 下载失败或未完成的项目按决定不再重试，全部保留外链。详细判断见 [`tool-chains/docs/PULL-DECISIONS.md`](tool-chains/docs/PULL-DECISIONS.md)。

| 项目 | 许可 | 未接入原因 |
| --- | --- | --- |
| [oneman233/seu-master](https://github.com/oneman233/seu-master) | 无 | README 欢迎分享；下载中断，按决定保留外链 |
| [ChangWinde/SouthEastUniversity](https://github.com/ChangWinde/SouthEastUniversity) | 无 | README 分享；体量大/下载中断，保留外链 |
| [Kamichanw/SEU-Course-Homework](https://github.com/Kamichanw/SEU-Course-Homework) | 无 | README 提供作业参考；下载包损坏未完成，保留外链 |
| [npubird/KnowledgeGraphCourse](https://github.com/npubird/KnowledgeGraphCourse) | 无 | 课程课件，无许可证 |
| [Golevka2001/Experiments-and-Homework-in-SEU](https://github.com/Golevka2001/Experiments-and-Homework-in-SEU) | 无 | README 表示为参考资料；下载未完成，保留外链 |
| [JimmyChenkk/Southeast-University-School-of-Automation-and-Control-Science-course-resource](https://github.com/JimmyChenkk/Southeast-University-School-of-Automation-and-Control-Science-course-resource) | 无 | README 共享但部分材料限制传播；下载未完成，保留外链 |
| [tangsongyunhai/southeast_university_automation_lab_course_resources](https://github.com/tangsongyunhai/southeast_university_automation_lab_course_resources) | 无 | README 分享实验报告；下载未完成，保留外链 |
| [TartyKisser/SEU-AI_Labwork](https://github.com/TartyKisser/SEU-AI_Labwork) | 无 | 个人课程内容，无许可证 |
| [npubird/softwaretesting](https://github.com/npubird/softwaretesting) | 无 | 课程课件，无许可证 |
| [JunlinWu-R/SEU-sophomore-2026](https://github.com/JunlinWu-R/SEU-sophomore-2026) | 无 | 个人归档，README 愿供参考；下载未完成，保留外链 |
| [z0gSh1u/typed-webgl](https://github.com/z0gSh1u/typed-webgl) | 无 | 图形学实验，无许可证 |
| [WellYLe/Source-of-Southeast-University-Cyber-Science-and-Law](https://github.com/WellYLe/Source-of-Southeast-University-Cyber-Science-and-Law) | MIT | README 明确“法学院禁止传播” |
| [KevinZhou6/Computer-Graphics](https://github.com/KevinZhou6/Computer-Graphics) | 无 | 图形学实验/教程，无许可证 |
| [taro3y6947/Integrated-Circuit-Academy-review-database](https://github.com/taro3y6947/Integrated-Circuit-Academy-review-database) | 无 | 无 README、无许可证 |
| [open-courseware-cn/seu-cs-courseware](https://github.com/open-courseware-cn/seu-cs-courseware) | 无 | 无 README、无许可证 |

## 工具、脚本与模板

以下项目只做引用，不复制内容到本仓库：

- [SEU-Master-LaTeX-Template](https://github.com/WCY-dt/SEU-Master-LaTeX-Template)：硕士论文 LaTeX 模板。
- [SEU-Auth](https://github.com/Golevka2001/SEU-Auth)：新版身份认证登录流程参考。
- [SEU-Beamer-Slide](https://github.com/TouchFishPioneer/SEU-Beamer-Slide)：东南大学 Beamer 幻灯片模板。
- [seu-bachelor-thesis-2022](https://github.com/SuikaXhq/seu-bachelor-thesis-2022)：本科毕业设计 XeLaTeX 模板（GPL-3.0）。
- [seu-handbook-skill](https://github.com/Andiii208/seu-handbook-skill)：大学生手册 Agent Skill（MIT）。
- [seu_utils](https://github.com/harkerhand/seu_utils)：东南大学学生工具集合。

## 常用网址

- [seucseweb.github.io](https://seucseweb.github.io/)：计软智常用网址导航。


---

## 新增来源清单

以下为本次评估的全部 27 项来源。**未落地不等于不引用**：未拉取的项目均在此保留出处链接，正文不复制内容；可拉取项已在对应分类落地。详细判断见 [`tool-chains/docs/PULL-DECISIONS.md`](tool-chains/docs/PULL-DECISIONS.md)。

| 序号 | 项目 | 许可 | 状态 | 落位 / 引用位置 |
| ---: | --- | --- | --- | --- |
| 1 | [WCY-dt/SEU-CyberSecurity-courses](https://github.com/WCY-dt/SEU-CyberSecurity-courses) | MIT | 已落地 | 网安；研究生公共课→研究生院/公共课 |
| 2 | [oneman233/seu-master](https://github.com/oneman233/seu-master) | 无 | 未落地，仅引用 | 研究生院 |
| 3 | 第 1 项研究生部分 | — | 已移入研究生院 | 研究生院/公共课 |
| 4 | [MoonOutCloudBack/SEUCSE_undergraduate_materials](https://github.com/MoonOutCloudBack/SEUCSE_undergraduate_materials) | MIT | 已落地 | 计软智 |
| 5 | [ChangWinde/SouthEastUniversity](https://github.com/ChangWinde/SouthEastUniversity) | 无 | 未落地，仅引用 | 计软智 |
| 6 | [WCY-dt/SEU-Master-LaTeX-Template](https://github.com/WCY-dt/SEU-Master-LaTeX-Template) | 无 | 工具，仅引用 | 工具、脚本与模板 |
| 7 | 工具与模板分类 | — | 空分类 | 工具与模板 |
| 8 | [seucseweb.github.io](https://seucseweb.github.io/) | — | 网址，仅引用 | 常用网址 |
| 9 | [Golevka2001/SEU-Auth](https://github.com/Golevka2001/SEU-Auth) | GPL-3.0 | 工具，仅引用 | 工具、脚本与模板 |
| 10 | [TouchFishPioneer/SEU-Beamer-Slide](https://github.com/TouchFishPioneer/SEU-Beamer-Slide) | GPL-3.0 | 工具，仅引用 | 工具、脚本与模板 |
| 11 | [Kamichanw/SEU-Course-Homework](https://github.com/Kamichanw/SEU-Course-Homework) | 无 | 未落地，仅引用 | 计软智 |
| 12 | [npubird/KnowledgeGraphCourse](https://github.com/npubird/KnowledgeGraphCourse) | 无 | 未落地，仅引用 | 研究生院 |
| 13 | [SuikaXhq/seu-bachelor-thesis-2022](https://github.com/SuikaXhq/seu-bachelor-thesis-2022) | GPL-3.0 | 工具，仅引用 | 工具、脚本与模板 |
| 14 | [Golevka2001/Experiments-and-Homework-in-SEU](https://github.com/Golevka2001/Experiments-and-Homework-in-SEU) | 无 | 未落地，仅引用 | 网安 |
| 15 | [JimmyChenkk/Southeast-University-School-of-Automation-and-Control-Science-course-resource](https://github.com/JimmyChenkk/Southeast-University-School-of-Automation-and-Control-Science-course-resource) | 无 | 未落地，仅引用 | 自动化 |
| 16 | [tangsongyunhai/southeast_university_automation_lab_course_resources](https://github.com/tangsongyunhai/southeast_university_automation_lab_course_resources) | 无 | 未落地，仅引用 | 自动化 |
| 17 | [southernEast/SEU_553](https://github.com/southernEast/SEU_553) | 无 | 已落地 | 网安/SEU_553 |
| 18 | [TartyKisser/SEU-AI_Labwork](https://github.com/TartyKisser/SEU-AI_Labwork) | 无 | 未落地，仅引用 | 计软智 |
| 19 | [Andiii208/seu-handbook-skill](https://github.com/Andiii208/seu-handbook-skill) | MIT / NOASSERTION | 工具，仅引用 | 工具、脚本与模板 |
| 20 | [npubird/softwaretesting](https://github.com/npubird/softwaretesting) | 无 | 未落地，仅引用 | 研究生院/软件学院 |
| 21 | [harkerhand/seu_utils](https://github.com/harkerhand/seu_utils) | 无 | 工具，仅引用 | 工具、脚本与模板 |
| 22 | [JunlinWu-R/SEU-sophomore-2026](https://github.com/JunlinWu-R/SEU-sophomore-2026) | 无 | 未落地，仅引用 | 电子与信息 |
| 23 | [z0gSh1u/typed-webgl](https://github.com/z0gSh1u/typed-webgl) | 无 | 未落地，仅引用 | 计软智 |
| 24 | [WellYLe/Source-of-Southeast-University-Cyber-Science-and-Law](https://github.com/WellYLe/Source-of-Southeast-University-Cyber-Science-and-Law) | MIT（README 禁止传播） | 未落地，仅引用 | 法学院 |
| 25 | [KevinZhou6/Computer-Graphics](https://github.com/KevinZhou6/Computer-Graphics) | 无 | 未落地，仅引用 | 计软智 |
| 26 | [taro3y6947/Integrated-Circuit-Academy-review-database](https://github.com/taro3y6947/Integrated-Circuit-Academy-review-database) | 无 | 未落地，仅引用 | 集成电路 |
| 27 | [open-courseware-cn/seu-cs-courseware](https://github.com/open-courseware-cn/seu-cs-courseware) | 无 | 未落地，仅引用 | 计软智 |

> 第 24 项虽然标注 MIT，但上游 README 明确写有“法学院禁止传播”，因此只外链、不落地。

## 文件规范

- 目录：`Course-Sharing/<分类>/<课程>/<资料类型>/`；带班号课程为 `Course-Sharing/<分类>/<课程>/<班号>/<资料类型>/`；
- 类型建议 `试卷`、`课件`、`作业`、`实验`、`复习`、`教材`、`笔记`、`其他`；
- 文件：`<年份>-<类型>-<简述>.<扩展名>`，空格用 `-`；
- 单文件不超过 100 MB；超过请压缩或改用网盘链接；
- 不收录付费课程、盗版教材、个人隐私或未授权课件。

---

## 许可证

本仓库采用**分层许可**，不是单一许可证仓库：

- **AGPL-3.0**：本仓库维护者原创的脚本、工具链、GitHub Actions、文档、索引与元数据，以及维护者拥有著作权的原创资料；
- **GPL-3.0**：来自 `preminstrel/awesome-seu` 的 GPL3 内容，以及此前按 GPL3 分发且维护者有权继续授权的部分；
- **第三方课程素材**：教材、课件、试卷、图片、软件等版权归原作者/出版社/教师所有，不在 AGPL3/GPL3 再许可范围内；
- **CC0 / 无许可证来源**：`SEU_In_Books` 源分支的 CC0 声明继续有效；`seucourseshare` 无许可证，本仓库不对其再许可。

完整范围与判断依据见 [`LICENSE-SCOPE.md`](LICENSE-SCOPE.md)，许可证文本见 [`LICENSE`](LICENSE) 与 [`LICENSES/`](LICENSES/)。

> AGPL-3.0 允许商业使用和收费，但要求修改后的网络服务提供对应源码；它不是“禁止收费”的非商业许可证。

---

## 免责声明

- 第三方课程资料仅供学习交流使用；其版权归原作者/整理者所有，请勿用于商业用途；
- 维护者原创且按 AGPL3 授权的代码、工具链、文档与元数据允许商业使用，但必须遵守 AGPL3（包括网络服务源码提供义务）；
- 如有侵权，请联系维护者删除。
