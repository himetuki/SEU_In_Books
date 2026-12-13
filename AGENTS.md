# AGENTS.md

本文件是整个仓库的 Agent 常驻规则，适用于所有协作者与 AI 编程助手。详细贡献流程见 [`tool-chains/docs/AGENT_GUIDE.md`](tool-chains/docs/AGENT_GUIDE.md)；人类贡献说明见 [`CONTRIBUTING.md`](CONTRIBUTING.md)。

---

## 0. 先读

修改任何文件前，至少阅读：

1. 本文件；
2. [`README.md`](README.md) 的“课程目录规则”；
3. [`Course-Sharing/README.md`](Course-Sharing/README.md) 与目标分类的 `README.md`；
4. 目标课程根 `README.md`；
5. 涉及贡献流程时读 [`tool-chains/docs/AGENT_GUIDE.md`](tool-chains/docs/AGENT_GUIDE.md)。

---

## 1. 项目模型

- 课程资料根目录：`Course-Sharing/`。
- 结构：`Course-Sharing/<授课学院>/<课程>/<资料...>`；第三方项目保留独立项目根目录：`Course-Sharing/<授课学院>/<项目>/...`。
- 顶层分类固定为：

```text
计软智
网安
电子与信息
物理
数学
机械
自动化
集成电路
能环
马院
电气
通识
外国语
教务处
研究生院
法学院
工具与模板
```

- `能环` 当前暂无课程；`通识` 当前只有 `选修`；不要为了填满分类复制其他分类的课程。
- `教务处` 是 `Course-Sharing/` 下的分类，包含培养方案、转专业栏、竞赛栏、共享计划门户、来源说明。
- 来源仓库的 README、许可证、图片、分支说明归档在 `Course-Sharing/教务处/来源说明/`；`.git` 历史归档在 `tool-chains/source-git/`（仅本地保留，不推送）。

---

## 2. 硬性规则（MUST / NEVER）

### MUST

1. **只按授课学院分类**：按“这门课由哪个学院开设/授课”归入顶层分类；不按哪些学院需要修读这门课来拆分或复制目录。
2. **同一门课只建一个课程目录**：多来源资料直接合并到同一个课程目录。
3. **来源写入课程 README**：课程根 `README.md` 记录来源仓库、原始路径、最后更新时间与合并说明。
4. **带班号课程保留班号子目录**：如 `Course-Sharing/数学/高等数学/高等数学(A)/`；不同班号资料不混放。
5. **每一级 README 显示最后更新时间**：课程 README、分类 README、`Course-Sharing/README.md`、根 `README.md`。
6. **新增资料保持命名/体积规范**：单文件 ≤ 100 MB；优先 PDF/源码；不新增可执行/系统文件。
7. **使用工作区目录**：临时文件、脚本、上传中转放 `.tmp/` 或 `upload/`；不写入 C 盘、`%TEMP%` 或工作区外目录。
8. **提交前运行校验**：`build_index.py --check` 与 `validate_repo.py` 必须通过。

### NEVER

1. **课程内不混入仓库名子目录**：单个课程的资料直接合并；本次接入的第三方项目例外，必须保留独立项目根目录（如 `SEU-CyberSecurity-courses/`、`SEUCSE_undergraduate_materials/`）。
2. **不要覆盖已有资料**：同名文件必须保留双方；冲突文件加来源后缀并在课程 README 记录。
3. **不要删除课程/项目内容**：除非用户明确要求；历史来源资料中的可执行文件只作警告保留，不追删。
4. **不要重写生成区块**：`Course-Sharing/README.md`、分类 README 的表格由 `build_index.py` 生成；根 README 只由脚本替换开源项目标记区块。
5. **不要修改无关文件**：只改任务需要的文件；不要顺手重构课程内容。
6. **不要推送上游**：只提交到自己的 Fork；未经明确授权不执行 `git push`，绝不 `git push --force`。
7. **不要读取/提交密钥**：`.env`、令牌、个人身份信息一律不碰。

---

## 3. 目录示例

```text
SEU-Sharing/
├── Course-Sharing/
│   ├── README.md
│   ├── 数学/
│   │   ├── README.md
│   │   ├── 高等数学/
│   │   │   ├── README.md
│   │   │   └── 高等数学(A)/
│   │   │       ├── 试卷/
│   │   │       └── 整理资料/
│   │   └── 线性代数/
│   ├── 计软智/
│   │   ├── README.md
│   │   ├── C++/
│   │   └── 计算机组成原理/
│   ├── 网安/
│   │   ├── README.md
│   │   └── 参考书籍/
│   └── 教务处/
│       ├── README.md
│       ├── 培养方案/
│       ├── 转专业栏/
│       ├── 竞赛栏/
│       ├── 共享计划门户/
│       └── 来源说明/
├── tool-chains/
│   ├── scripts/
│   ├── data/
│   ├── docs/
│   └── source-git/          # 源仓库 .git 历史
├── .github/                 # 必须留在根目录，GitHub Actions 只读这里
├── upload/
├── README.md
├── AGENTS.md
├── CONTRIBUTING.md
├── LICENSE
└── manifest.json
```

---

## 4. 添加资料

### 推荐

```bash
python tool-chains/scripts/easy_pr.py \
  --file "/path/to/资料.pdf" \
  --course "电子与信息/信号与系统" \
  --category "试卷" \
  --name "2024-期末-试卷A.pdf" \
  --yes
```

`easy_pr.py` 会：

- 校验扩展名/体积；
- 复制到 `Course-Sharing/<分类>/<课程>/<类型>/`；
- 更新课程 README 的“课程最后更新”；
- 运行索引生成。

### 手动

```text
Course-Sharing/<分类>/<课程>/<类型>/<文件>
```

带班号：

```text
Course-Sharing/数学/高等数学/高等数学(A)/<类型>/<文件>
```

然后：

1. 更新课程 README 的 `- 课程最后更新：YYYY-MM-DD`；
2. 如来自新来源，补“资料来源”表；
3. 运行 `python tool-chains/scripts/build_index.py`；
4. 运行 `python tool-chains/scripts/validate_repo.py`。

### 新建课程

- 在正确分类下创建课程目录；
- 创建课程根 `README.md`，至少写：授课学院、课程最后更新、资料来源表、合并说明；
- 单个课程不新建仓库名子目录；第三方项目保留独立项目根目录；
- 运行索引与校验。

---

## 5. 索引与 README

`python tool-chains/scripts/build_index.py` 会更新：

```text
Course-Sharing/README.md
Course-Sharing/<分类>/README.md
README.md 的 <!-- BEGIN OPEN SOURCE INDEX --> ... <!-- END OPEN SOURCE INDEX -->
tool-chains/data/catalog.json
```

不会重写课程根 `README.md`。课程来源、合并说明与更新时间由维护者/Agent 维护。

`python tool-chains/scripts/build_index.py --check` 只检查，不写文件。

---

## 6. 校验与完成标准

```bash
python tool-chains/scripts/build_index.py --check
python tool-chains/scripts/validate_repo.py
```

- 索引必须最新；
- `validate_repo.py` 必须 **0 错误**；
- 警告可以接受（历史来源资料中的 `.asm`、`.lc`、`.xml`、`.jar`、`.exe`、`.bat`、`.ps1` 等），但新增文件不要引入可执行/系统文件；
- 不通过删除来源资料来消除警告。

完成前确认：

- [ ] 文件在正确的分类/课程/类型目录；
- [ ] 单个课程没混入仓库名子目录，第三方项目保留独立项目根目录，没覆盖已有文件；
- [ ] 课程 README 的来源与最后更新已更新；
- [ ] `build_index.py --check` 通过；
- [ ] `validate_repo.py` 0 错误；
- [ ] 未推送上游，未修改无关文件。

---

## 7. 参考

- 详细贡献流程：[`tool-chains/docs/AGENT_GUIDE.md`](tool-chains/docs/AGENT_GUIDE.md)
- 人类贡献指南：[`CONTRIBUTING.md`](CONTRIBUTING.md)
- 命名规范：[`tool-chains/docs/NAMING.md`](tool-chains/docs/NAMING.md)
- 迁移报告：[`tool-chains/docs/MIGRATION-REPORT.md`](tool-chains/docs/MIGRATION-REPORT.md)
- 已执行方案：[`tool-chains/docs/Course-Sharing-PLAN.md`](tool-chains/docs/Course-Sharing-PLAN.md)
