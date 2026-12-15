# 许可证适用范围

> 结论日期：2026-12-13。本文件是仓库维护者的许可声明与来源说明，不构成法律意见。

## 结论

**不能把整个仓库作为单一 AGPL-3.0 作品整体更换。** 采用分层许可：

- **AGPL-3.0**：本仓库维护者原创的仓库结构、脚本、GitHub Actions、工具链、文档、索引与元数据，以及维护者拥有著作权的原创资料。
- **GPL-3.0**：来自 [`preminstrel/awesome-seu`](https://github.com/preminstrel/awesome-seu) 的内容，以及此前按 GPL-3.0 分发且维护者有权继续授权的部分。
- **CC0-1.0**：`SEU_In_Books` 来源分支原有的 CC0 声明仍然有效。
- **无许可证/原权利人保留**：`zjdx1998/seucourseshare` 的内容，以及仓库中的第三方教材、课件、试卷、图片、软件与 Release 素材；本仓库不对其再许可。

完整许可证文本：

- [AGPL-3.0](LICENSE)
- [GPL-3.0](LICENSES/GPL-3.0.txt)
- [CC0-1.0](LICENSES/CC0-1.0.txt)

## 判断依据

| 来源/对象 | 可核实许可 | 对整体 AGPL3 的影响 |
| --- | --- | --- |
| 当前根 `LICENSE`（更换前） | GPL-3.0 | 原仓库按 GPL-3.0 分发；不能单方面把第三方 GPL3 部分改写成 AGPL3 |
| `preminstrel/awesome-seu` | GPL-3.0（GitHub API 与上游 `LICENSE`） | GPL3 与 AGPL3 可以组合分发，但 GPL3 部分仍受 GPL3 约束，不能被整体重新许可为 AGPL3 |
| `zjdx1998/seucourseshare` | **无许可证**（GitHub API `license: null`，仓库无 LICENSE） | 未授予再许可权，不能纳入 AGPL3；也不应假定为 GPL3 |
| `himetuki/SEU-Learning-Materials` 源分支 | **CC0-1.0**（三个分支内 `LICENSE`） | 维护者对自己创作部分可选择 AGPL3；但已发出的 CC0 授权不可撤回，旧副本仍可依 CC0 使用 |
| `Course-Sharing` 中的教材、课件、试卷、论文、图片、软件 | 多数为第三方作者/出版社/教师权利 | 维护者无权将这些内容改为 AGPL3；AGPL3 不覆盖它们 |
| 仓库根脚本、工作流、文档、索引 | 维护者原创 | 可采用 AGPL-3.0 |

### 为什么不是“全部 AGPL3”

1. **GPL3 第三方内容不能被单方面重新许可。** AGPL3 与 GPL3 可以组合分发，但 GPL3 部分仍保留 GPL3 条款；把整仓库标成 AGPL3 会误导使用者。
2. **无许可证内容不能纳入。** `seucourseshare` 没有授予复制、修改或再许可的权利。
3. **课程素材的版权不在维护者手里。** 教材 PDF、教师课件、试卷、论文等不能由本仓库许可。
4. **CC0 不可撤回。** `SEU_In_Books` 原文件的 CC0 授权对已获得的副本继续有效；新的 AGPL3 声明只能覆盖维护者新作出的贡献，不能收回 CC0。

> AGPL-3.0 不是“禁止收费”的许可证。它允许商业使用和收费，但要求修改后的网络服务向用户提供对应源码。若目标是禁止任何商业使用，应使用非商业许可证；那将不再是 OSI 开源许可。

## 目录/文件范围

| 路径 | 适用许可 |
| --- | --- |
| `tool-chains/**`、`.github/**` | AGPL-3.0 |
| 根 `README.md`、`AGENTS.md`、`CONTRIBUTING.md`、`manifest.json`、`LICENSE-SCOPE.md`、`LICENSES/**` | AGPL-3.0（引用第三方许可证文本的除外） |
| `Course-Sharing/README.md`、分类/课程 README、索引与元数据 | AGPL-3.0（维护者原创部分） |
| `Course-Sharing/**` 中维护者原创且有权许可的资料 | AGPL-3.0；如同时来自 `SEU_In_Books`，原 CC0 授权继续有效 |
| `Course-Sharing/教务处/来源说明/awesome-seu/**` | GPL-3.0（上游） |
| `Course-Sharing/教务处/来源说明/seucourseshare/**` | 无许可证；原权利人保留权利，本仓库不作许可 |
| `Course-Sharing/教务处/来源说明/SEU_In_Books/**` | CC0-1.0（源分支 `LICENSE`） |
| `Course-Sharing/教务处/来源说明/Release-2024-02-20/**` | 说明文字 AGPL-3.0；其中引用的原始课程资料按各自权利 |
| `Course-Sharing/**` 第三方教材/课件/试卷/图片/软件及 `.7z.001` 等分卷 | 原权利人保留权利；不在 AGPL3/GPL3 再许可范围内 |

## 本次新增第三方项目（2026-12-13）

本次接入的第三方项目不并入 AGPL-3.0：

| 项目 | 许可 | 处理 |
| --- | --- | --- |
| [WCY-dt/SEU-CyberSecurity-courses](https://github.com/WCY-dt/SEU-CyberSecurity-courses) | MIT | 已落地；保留原 MIT 许可，不纳入 AGPL3 |
| [MoonOutCloudBack/SEUCSE_undergraduate_materials](https://github.com/MoonOutCloudBack/SEUCSE_undergraduate_materials) | MIT | 已落地；保留原 MIT 许可，不纳入 AGPL3 |
| [WellYLe/Source-of-Southeast-University-Cyber-Science-and-Law](https://github.com/WellYLe/Source-of-Southeast-University-Cyber-Science-and-Law) | MIT，但 README 明确“法学院禁止传播” | 仅外链，不复制内容 |
| 其余新增资料源 | 无许可证或来源不明 | 仅外链引用，不复制内容；不纳入 AGPL3 |
| 工具 / 模板类 | 各自许可 | 仅根 README 引用，不复制内容 |

新增 MIT 许可证文本见 [`LICENSES/MIT.txt`](LICENSES/MIT.txt)。第三方项目目录内的原始 `LICENSE` 与 README 保持不变。

## 本地自有学习资料（2026-12-14）

以下资料为维护者本人整理、已脱敏的学习资料，按 **AGPL-3.0** 授权；不包含本次新增第三方项目的内容：

- `Course-Sharing/机械/车辆拆装实验/`
- `Course-Sharing/机械/公差与测量实验/`
- `Course-Sharing/机械/机电控制实验/`
- `Course-Sharing/机械/机器人实验/`
- `Course-Sharing/机械/机械测控与系统实验/`
- `Course-Sharing/机械/机械基础实验/`
- `Course-Sharing/机械/机械制造工程实验/`
- `Course-Sharing/机械/特种加工与先进制造/`
- `Course-Sharing/机械/液压与气压传动实验/`
- `Course-Sharing/机械/测试技术/`
- `Course-Sharing/机械/机电控制技术/`
- `Course-Sharing/机械/机电装备运维/`
- `Course-Sharing/机械/机器人技术/`
- `Course-Sharing/机械/机械设计基础/`
- `Course-Sharing/机械/机械设计与制造综合实践/`
- `Course-Sharing/机械/机械制造工程学/`
- `Course-Sharing/机械/机械制造工艺课程设计/`
- `Course-Sharing/机械/控制工程基础/`
- `Course-Sharing/机械/热工基础/`
- `Course-Sharing/机械/液压与气压传动/`
- `Course-Sharing/数学/计算方法/本地课程资料/`
- `Course-Sharing/计软智/微机原理/本地课程资料/`
- `Course-Sharing/电子与信息/电磁场理论/医疗装备-电磁场参考/`

资料落位清单见 [`tool-chains/docs/LOCAL-MATERIALS-MAP.md`](tool-chains/docs/LOCAL-MATERIALS-MAP.md)。

## 贡献者

提交原创内容即表示同意该原创部分按 **AGPL-3.0** 授权。提交第三方资料时必须在课程 README 或来源说明中标注来源与许可；无法确认许可的资料不得声称适用 AGPL3/GPL3。

## 权利人异议

如你是某份资料的版权人且不希望其在本仓库中传播，请通过仓库 Issue 联系维护者；维护者会核实并移除相关内容。
