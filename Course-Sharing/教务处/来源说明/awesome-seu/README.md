# 📚 SEU-Sharing 东南大学课程资料共享

> 东南大学课程资料共享项目，参考 [FDU-Sharing](https://github.com/victkk/FDU-Sharing) 的多人贡献机制。

## 前言

本仓库整理东南大学课程资料、考试试卷、复习笔记与实验代码，按课程目录组织，方便同学查找和贡献资料。课程资料来自 [preminstrel/awesome-seu](https://github.com/preminstrel/awesome-seu) 的完整 fork（两仓库同步）。

---

## 如何贡献

### 🚀 快速贡献（上传脚本）

1. **Fork** 本仓库并克隆到本地；
2. 把资料放入 `upload/` 目录（可以带子目录）；
3. 安装依赖并运行上传脚本：

```bash
pip install -r scripts/requirements.txt
python scripts/upload.py
```

4. 按提示选择课程与资料类型；
5. 提交 Pull Request。

脚本会自动：

- ✅ 校验文件体积与扩展名；
- ✅ 把资料放到 `<课程>/<资料类型>/`；
- ✅ 更新 README 索引与 `data/catalog.json`；
- ✅ 处理完成后按提示提交 Pull Request。

### 🔧 手动 PR

1. **Fork** 本仓库；
2. 把资料放入对应课程目录：`<课程>/<资料类型>/`；
3. 运行 `python scripts/build_index.py` 更新索引；
4. 提交 Pull Request。

详细规范见 [CONTRIBUTING.md](CONTRIBUTING.md)。

### 🤖 AI Agent 辅助贡献

如果你使用 AI 编程助手，可以把 [docs/AGENT_GUIDE.md](docs/AGENT_GUIDE.md) 交给它，按指南完成资料放置、索引更新与 PR。

---

## 文件放置与命名

```text
<课程目录>/<资料类型>/<文件>
```

- 资料类型建议：`试卷`、`课件`、`作业`、`实验`、`复习`、`教材`、`笔记`、`其他`；
- 文件命名建议：`<年份>-<类型>-<简述>.<扩展名>`，例如 `2024-期末-试卷A.pdf`；
- 单文件不超过 100 MB；超过请压缩或改用网盘链接；
- 不收录付费课程、盗版教材、个人隐私或未授权课件。

---

## 课程资料目录

> 下表由 `scripts/build_index.py` 扫描仓库目录自动生成；资料增删后请重新运行脚本。

<!-- BEGIN COURSE INDEX -->
> 共 **33** 个资料目录、**556** 个文件、**983.6 MB**。所有目录均来自 `preminstrel/awesome-seu@master`；此表由 `scripts/build_index.py` 自动生成，请勿手工编辑标记区块。

| 目录 | 来源项目 | 文件数 | 大小 | 类型分布 |
| --- | --- | ---: | ---: | --- |
| [2019及各专业院系人才培养方案](./2019及各专业院系人才培养方案/) | [awesome-seu@master](https://github.com/preminstrel/awesome-seu/tree/master) | 33 | 8.8 MB | PDF 33 |
| [C++](./C++/) | [awesome-seu@master](https://github.com/preminstrel/awesome-seu/tree/master) | 19 | 60.3 MB | PDF 17 · 文本 2 |
| [VLSI基础](./VLSI基础/) | [awesome-seu@master](https://github.com/preminstrel/awesome-seu/tree/master) | 20 | 13.4 MB | PDF 19 · 文本 1 |
| [exp-report](./exp-report/) | [awesome-seu@master](https://github.com/preminstrel/awesome-seu/tree/master) | 2 | 415.8 KB | PDF 1 · 文本 1 |
| [信号与系统](./信号与系统/) | [awesome-seu@master](https://github.com/preminstrel/awesome-seu/tree/master) | 21 | 58.2 MB | PDF 17 · 图片 3 · 文本 1 |
| [信号与系统实验](./信号与系统实验/) | [awesome-seu@master](https://github.com/preminstrel/awesome-seu/tree/master) | 5 | 1.6 MB | PDF 3 · 图片 1 · 文本 1 |
| [半导体物理基础](./半导体物理基础/) | [awesome-seu@master](https://github.com/preminstrel/awesome-seu/tree/master) | 28 | 93.1 MB | PDF 27 · 文本 1 |
| [固体物理基础](./固体物理基础/) | [awesome-seu@master](https://github.com/preminstrel/awesome-seu/tree/master) | 9 | 12.0 MB | PDF 8 · 文本 1 |
| [大学物理](./大学物理/) | [awesome-seu@master](https://github.com/preminstrel/awesome-seu/tree/master) | 12 | 19.0 MB | PDF 11 · 文本 1 |
| [工科数分](./工科数分/) | [awesome-seu@master](https://github.com/preminstrel/awesome-seu/tree/master) | 91 | 143.9 MB | PDF 88 · 文本 3 |
| [微机原理](./微机原理/) | [awesome-seu@master](https://github.com/preminstrel/awesome-seu/tree/master) | 25 | 135.4 MB | PDF 22 · 文本 2 · 压缩包 1 |
| [微机实验](./微机实验/) | [awesome-seu@master](https://github.com/preminstrel/awesome-seu/tree/master) | 4 | 13.3 MB | PDF 3 · 文本 1 |
| [数字模拟集成电路课程设计](./数字模拟集成电路课程设计/) | [awesome-seu@master](https://github.com/preminstrel/awesome-seu/tree/master) | 7 | 1.9 MB | 文本 4 · PDF 3 |
| [数字电路](./数字电路/) | [awesome-seu@master](https://github.com/preminstrel/awesome-seu/tree/master) | 3 | 1.7 MB | PDF 3 |
| [数字集成电路设计](./数字集成电路设计/) | [awesome-seu@master](https://github.com/preminstrel/awesome-seu/tree/master) | 24 | 45.3 MB | PDF 21 · 图片 3 |
| [数学物理方法](./数学物理方法/) | [awesome-seu@master](https://github.com/preminstrel/awesome-seu/tree/master) | 28 | 9.4 MB | PDF 27 · 文本 1 |
| [无线通讯模拟集成电路设计研讨课（全英文）](./无线通讯模拟集成电路设计研讨课（全英文）/) | [awesome-seu@master](https://github.com/preminstrel/awesome-seu/tree/master) | 21 | 38.7 MB | PDF 21 |
| [概率论](./概率论/) | [awesome-seu@master](https://github.com/preminstrel/awesome-seu/tree/master) | 11 | 25.8 MB | PDF 10 · 文本 1 |
| [模拟电路](./模拟电路/) | [awesome-seu@master](https://github.com/preminstrel/awesome-seu/tree/master) | 14 | 29.7 MB | PDF 13 · 文本 1 |
| [模电实验](./模电实验/) | [awesome-seu@master](https://github.com/preminstrel/awesome-seu/tree/master) | 8 | 11.0 MB | PDF 7 · 文本 1 |
| [毛概](./毛概/) | [awesome-seu@master](https://github.com/preminstrel/awesome-seu/tree/master) | 7 | 3.6 MB | PDF 6 · 文本 1 |
| [现代光学基础](./现代光学基础/) | [awesome-seu@master](https://github.com/preminstrel/awesome-seu/tree/master) | 16 | 25.1 MB | PDF 16 |
| [生产实习](./生产实习/) | [awesome-seu@master](https://github.com/preminstrel/awesome-seu/tree/master) | 3 | 16.4 MB | PDF 2 · 文本 1 |
| [电子信息新生研讨课](./电子信息新生研讨课/) | [awesome-seu@master](https://github.com/preminstrel/awesome-seu/tree/master) | 2 | 1.2 MB | PDF 1 · 文本 1 |
| [电子器件](./电子器件/) | [awesome-seu@master](https://github.com/preminstrel/awesome-seu/tree/master) | 2 | 24.3 MB | PDF 1 · 压缩包 1 |
| [电子器件可靠性](./电子器件可靠性/) | [awesome-seu@master](https://github.com/preminstrel/awesome-seu/tree/master) | 3 | 15.3 MB | PDF 3 |
| [电磁场理论](./电磁场理论/) | [awesome-seu@master](https://github.com/preminstrel/awesome-seu/tree/master) | 39 | 26.6 MB | PDF 37 · 压缩包 1 · 文本 1 |
| [电路基础](./电路基础/) | [awesome-seu@master](https://github.com/preminstrel/awesome-seu/tree/master) | 5 | 4.7 MB | PDF 4 · 文本 1 |
| [电路实验](./电路实验/) | [awesome-seu@master](https://github.com/preminstrel/awesome-seu/tree/master) | 9 | 7.5 MB | PDF 8 · 文本 1 |
| [线性代数](./线性代数/) | [awesome-seu@master](https://github.com/preminstrel/awesome-seu/tree/master) | 23 | 25.8 MB | PDF 22 · 文本 1 |
| [计算方法](./计算方法/) | [awesome-seu@master](https://github.com/preminstrel/awesome-seu/tree/master) | 16 | 36.0 MB | PDF 12 · 代码 3 · 文本 1 |
| [通信原理](./通信原理/) | [awesome-seu@master](https://github.com/preminstrel/awesome-seu/tree/master) | 19 | 31.8 MB | PDF 19 |
| [集成电路CAD](./集成电路CAD/) | [awesome-seu@master](https://github.com/preminstrel/awesome-seu/tree/master) | 27 | 42.3 MB | PDF 26 · 文本 1 |
<!-- END COURSE INDEX -->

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

---

## 脚本说明

| 脚本 | 作用 |
| --- | --- |
| `scripts/upload.py` | 上传脚本：扫描 `upload/`，按提示归位资料并更新索引 |
| `scripts/easy_pr.py` | 交互式贡献助手：单文件/整目录导入，可选创建 PR |
| `scripts/build_index.py` | 生成课程索引、开源项目索引与 `data/catalog.json` |
| `scripts/validate_repo.py` | 校验目录、命名、体积、重复文件与索引 |

支持脚本的 GitHub Actions：

- `validate.yml`：PR/push 时只读校验；
- `update-index.yml`：合并后自动重建索引。

---

## 目录来源

- 本仓库课程资料来自 [preminstrel/awesome-seu](https://github.com/preminstrel/awesome-seu)（完整 fork，两仓库同步）；
- 工作区其他资料源：`SEU_In_Books/`（[himetuki/SEU_In_Books](https://github.com/himetuki/SEU_In_Books)，3 个分支）、`seucourseshare/`（[zjdx1998/seucourseshare](https://github.com/zjdx1998/seucourseshare)，10 个分支）。

---

## 免责声明

- 所有资料仅供学习交流使用；
- 资料版权归原作者/整理者所有；
- 如有侵权，请联系维护者删除；
- 请勿将资料用于商业用途。
