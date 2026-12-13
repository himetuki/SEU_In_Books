# AI Agent 贡献指南

本文件供 Claude Code、GitHub Copilot、Codex 等 AI 编程助手阅读。目标：在不破坏仓库结构、不覆盖已有资料的前提下，把课程资料放进正确目录、维护来源与更新时间、更新索引并完成校验。

先读根目录 [`AGENTS.md`](../../AGENTS.md)；本文件是更详细的贡献流程。

---

## 0. 项目契约（MUST）

1. **课程目录只按授课学院分类**：只按“这门课由哪个学院开设/授课”归入顶层分类，不按哪些学院需要修读这门课来拆分或复制目录。
2. **课程内不设仓库名子目录**：不再创建 `awesome-seu/`、`SEU_In_Books/`、`seucourseshare/`；资料直接合并到课程目录。
3. **来源写进课程 README**：每个课程根目录的 `README.md` 记录来源仓库、原路径、最后更新时间与合并说明。
4. **带班号课程保留班号**：例如 `Course-Sharing/数学/高等数学/高等数学(A)/`；不要把不同班号资料混在一起。
5. **不覆盖已有资料**：新增文件前先检查同名文件；冲突时保留双方并加来源后缀，不得静默覆盖。
6. **每一级 README 都有最后更新时间**：课程 README、分类 README、`Course-Sharing/README.md`、根 README 均需保持更新时间可见。
7. **临时文件只能放在工作区内**：使用 `.tmp/` 或 `upload/`；不得写入 C 盘、`%TEMP%` 或工作区外目录。
8. **不推送上游**：只允许提交到自己的 Fork；未经明确授权不执行 `git push`。

---

## 1. 仓库结构

```text
SEU-Sharing/
├── AGENTS.md                              # 根级 Agent 规则（先读）
├── Course-Sharing/
│   ├── README.md                          # 分类/课程总览（生成）
│   ├── <分类>/README.md                   # 分类课程索引（生成）
│   ├── <分类>/<课程>/
│   │   ├── README.md                      # 课程来源与更新时间（维护）
│   │   └── <资料类型>/<文件>
│   └── 教务处/来源说明/                    # 来源 README、许可证、图片
├── tool-chains/
│   ├── scripts/                           # build_index / validate_repo / easy_pr / upload
│   ├── data/                              # catalog.json / open-source-projects.json
│   ├── docs/                              # 工作流、命名、Agent 指南、迁移报告
│   └── source-git/                        # 源仓库 .git 历史
├── .github/                               # 必须留在根目录（GitHub Actions）
├── upload/
├── README.md
├── CONTRIBUTING.md
├── LICENSE
└── manifest.json
```

顶层分类固定为：

```text
计软智、网安、电子与信息、物理、数学、机械、能环、马院、电气、通识、教务处、外国语
```

`能环` 当前来源暂无课程；`通识` 当前只有 `选修`。不要为了“凑满”分类而复制其他分类的课程。

---

## 2. 开始前先读

1. 根 [`AGENTS.md`](../../AGENTS.md)；
2. 根 [`README.md`](../../README.md) 的“课程目录规则”；
3. [`Course-Sharing/README.md`](../../Course-Sharing/README.md) 与目标分类 README；
4. 目标课程根 `README.md`（来源、更新时间、已有冲突记录）；
5. [`CONTRIBUTING.md`](../../CONTRIBUTING.md) 与 [`NAMING.md`](NAMING.md)。

如果无法判断课程属于哪个授课学院，或同名课程有多个候选，先问维护者；不要自行猜分类、复制目录或覆盖文件。

---

## 3. 添加资料

### 3.1 推荐：`easy_pr.py`

```bash
python tool-chains/scripts/easy_pr.py \
  --file "/path/to/资料.pdf" \
  --course "电子与信息/信号与系统" \
  --category "试卷" \
  --name "2024-期末-试卷A.pdf" \
  --yes
```

- `--course` 使用 `分类/课程`；只写课程名时，脚本会在唯一匹配时自动定位；
- 脚本复制文件、检查体积/扩展名、更新课程 README 的“课程最后更新”，并重建索引；
- 若课程目录不存在，会新建课程目录并生成最小 README 模板；
- 默认复制，不删除源文件；只有显式 `--move` 才移动。

### 3.2 手动放置

```text
Course-Sharing/<分类>/<课程>/<资料类型>/<文件>
```

带班号课程：

```text
Course-Sharing/数学/高等数学/高等数学(A)/<资料类型>/<文件>
```

放置后：

1. 打开课程根 `README.md`，把 `- 课程最后更新：YYYY-MM-DD` 改为今天；
2. 如果这是来自新来源仓库的资料，在“资料来源”表补一行（来源仓库、原路径、最后更新、说明）；
3. 运行：

```bash
python tool-chains/scripts/build_index.py
python tool-chains/scripts/validate_repo.py
```

### 3.3 新建课程

- 在正确的授课学院分类下创建课程目录；
- 课程根 `README.md` 至少包含：授课学院、课程最后更新、资料来源表、合并说明；
- 不要创建 `awesome-seu/`、`SEU_In_Books/`、`seucourseshare/` 等仓库名子目录；
- 运行索引与校验脚本。

---

## 4. 索引生成规则

`python tool-chains/scripts/build_index.py` 会更新：

```text
Course-Sharing/README.md                         # 分类总览
Course-Sharing/<分类>/README.md                  # 分类课程索引
README.md 中 <!-- BEGIN OPEN SOURCE INDEX --> ... <!-- END OPEN SOURCE INDEX -->
tool-chains/data/catalog.json
```

注意：

- 脚本**不会**重写课程根 `README.md`，课程来源与合并说明由人/Agent 维护；
- 不要手工编辑 `Course-Sharing/README.md` 和分类 README 的表格，运行脚本生成；
- 根 README 只自动替换开源项目标记区块，其他正文不要动；
- 课程 README 中的“课程最后更新”是分类索引的日期来源，必须保持为 `YYYY-MM-DD`。

---

## 5. 校验

```bash
python tool-chains/scripts/build_index.py --check
python tool-chains/scripts/validate_repo.py
```

要求：

- `build_index.py --check` 返回 0；
- `validate_repo.py` **0 错误**；警告可以接受（例如来源资料中历史遗留的 `.asm`、`.lc`、`.xml`、`.jar`、`.exe`、`.bat`、`.ps1` 等），但新增文件不应引入可执行/系统文件；
- 不要通过删除来源资料来消除警告。

---

## 6. 命名、体积与格式

- 目录：`Course-Sharing/<分类>/<课程>/<类型>/`；带班号课程为 `.../<课程>/<班号>/<类型>/`；
- 类型建议：`试卷`、`课件`、`作业`、`实验`、`复习`、`教材`、`笔记`、`其他`；
- 文件：`<年份>-<类型>-<简述>.<扩展名>`，空格用 `-`；
- 禁止 `<>:"\|?*`、Windows 保留名、以空格/点结尾；
- 单文件 ≤ 100 MB；> 50 MB 建议压缩或改用网盘链接；
- 新增文件不要提交 `.exe`、`.dll`、`.msi`、`.bat`、`.ps1`、`.jar` 等可执行/系统文件（历史来源资料保留，不追溯删除）。

---

## 7. 来源与更新时间

- 时间口径：按来源分支最后提交时间统计，不使用本机克隆/解压时间；多来源课程取最晚日期；
- 来源仓库的 README、许可证、图片、分支说明在 `Course-Sharing/教务处/来源说明/`；`.git` 历史在 `tool-chains/source-git/`（仅本地保留，不推送）；
- 课程根 README 的资料来源表使用原始路径（如 `SEU-Sharing/信号与系统`、`seucourseshare/04-.../大三上/通信原理（双语）`），便于追溯；
- 新增贡献可记为“本地贡献”，并写清提交者/授权说明。

---

## 8. 安全与合规

- 不读取、不提交 `.env`、密钥、令牌、个人身份信息；
- 不上传付费课程、盗版教材、未授权课件；
- 不执行 `git push --force`；
- 不删除他人文件；
- 如资料涉及版权疑虑，停止并在 PR/Issue 中说明，交给维护者判断；
- 临时文件放工作区 `.tmp/` 或 `upload/`，不要写入 C 盘或系统临时目录。

---

## 9. 完成标准

- [ ] 文件位于 `Course-Sharing/<分类>/<课程>/<类型>/`（或班号子目录）下；
- [ ] 没有创建仓库名子目录，没有覆盖已有文件；
- [ ] 课程 README 的“课程最后更新”和资料来源表已更新；
- [ ] `python tool-chains/scripts/build_index.py` 已运行；
- [ ] `python tool-chains/scripts/validate_repo.py` 0 错误；
- [ ] `python tool-chains/scripts/build_index.py --check` 返回 0；
- [ ] PR 描述包含来源与授权说明；
- [ ] 未推送上游，未修改无关文件。

---

## 10. 示例提示词（给人类用户）

```text
请阅读 AGENTS.md 和 tool-chains/docs/AGENT_GUIDE.md，然后帮我添加这份资料：
- 文件：~/Downloads/2024期末.pdf
- 分类：电子与信息
- 课程：信号与系统
- 类型：试卷
- 年份：2024
- 来源：本人整理，可公开分享
完成后更新课程 README、运行索引与校验，并说明改了哪些文件。
```
