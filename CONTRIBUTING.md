# 贡献指南（Contributing）

感谢你愿意把资料分享给东南大学的同学。本仓库参考 [FDU-Sharing](https://github.com/victkk/FDU-Sharing) 的多人协作方式，提供**表单、手动 PR、脚本、AI Agent** 四条贡献路径，最终都落到同一套目录规范与 CI 校验上。

> 原则：只收录可以公开分享的资料；不收录付费课程、盗版教材、个人隐私或未经授权的教师课件。

---

## 1. 先选一种贡献方式

| 方式 | 适合谁 | 入口 |
| --- | --- | --- |
| 提交 Issue 表单 | 不熟悉 Git、只有网盘链接 | [贡献资料 Issue](../../issues/new?template=contribution.yml) |
| 手动 Pull Request | 熟悉 Git | 本文第 3 节 |
| 上传脚本 `upload.py` | 想少敲命令、批量上传 | 本文第 4 节 |
| 脚本 `easy_pr.py` | 单文件或指定目录 | 本文第 4.1 节 |
| AI Agent | 使用 Claude Code / Copilot / Codex 等 | [`AGENTS.md`](AGENTS.md)、[`tool-chains/docs/AGENT_GUIDE.md`](tool-chains/docs/AGENT_GUIDE.md) |

无论哪种方式，资料最终都应满足第 2 节的目录与命名规范，并通过 `python tool-chains/scripts/validate_repo.py`。

---

## 2. 目录与命名规范

### 2.1 放哪里

```
Course-Sharing/<分类>/<课程>/<资料类型>/<文件>
```

- `<分类>`：课程的授课学院，如 `电子与信息`、`数学`、`计软智`；`<课程>`：课程中文名。新课程在对应分类下新建目录。
- `<资料类型>`：建议使用 `试卷`、`课件`、`作业`、`实验`、`复习`、`教材`、`笔记`、`其他` 之一；已有目录可以沿用原有子目录。
- 不要把文件直接堆在仓库根目录。

### 2.2 怎么命名

推荐：`<年份>-<类型>-<简述>.<扩展名>`，例如：

```
Course-Sharing/电子与信息/信号与系统/试卷/2024-期末-试卷A.pdf
Course-Sharing/数学/工科数分/复习/2023-期末-知识点总结.pdf
Course-Sharing/计软智/C++/实验/2023-实验3-链表.cpp
```

- 保留中文，不要用空格，用 `-` 连接。
- 不要包含 `<>:"\|?*` 等跨平台非法字符；Windows 保留名（`CON`、`NUL`、`COM1` 等）不可用。
- 不要以空格或点结尾。

### 2.3 体积与格式

- 单文件 **不超过 100 MB**（GitHub 硬限制）；超过 50 MB 会提示，建议压缩或改用网盘链接。
- 文档优先 PDF；代码保留源码与必要说明。
- 不提交 `.exe`、`.dll`、`.msi`、`.bat` 等可执行/系统文件。
- 不提交 `Thumbs.db`、`.DS_Store` 等系统垃圾文件。

---

## 3. 手动 Pull Request

### 3.1 Fork 并克隆

仓库约 1 GB，建议用稀疏检出只拉需要的课程：

```bash
# 1. 在 GitHub 网页 Fork 本仓库
git clone --filter=blob:none --sparse https://github.com/<你的用户名>/SEU-Learning-Materials.git
cd SEU-Learning-Materials

# 2. 只检出你要贡献的课程 + 工具目录
git sparse-checkout set Course-Sharing tool-chains .github
```

如果使用 GitHub Codespaces，可以直接在网页上创建 Codespace，无需本地克隆。

### 3.2 放入资料并更新索引

```bash
mkdir -p "Course-Sharing/电子与信息/信号与系统/试卷"
cp ~/Downloads/2024期末.pdf "Course-Sharing/电子与信息/信号与系统/试卷/2024-期末-试卷A.pdf"

# 只为新文件补充稀疏检出路径（如果课程目录不在当前检出中）
git sparse-checkout add "Course-Sharing/电子与信息/信号与系统"

python tool-chains/scripts/build_index.py      # 更新 README 索引与 tool-chains/data/catalog.json
python tool-chains/scripts/validate_repo.py    # 本地自检
```

### 3.3 提交 PR

```bash
git checkout -b add/信号与系统-2024期末
git add "Course-Sharing/电子与信息/信号与系统/试卷/2024-期末-试卷A.pdf" README.md tool-chains/data/catalog.json Course-Sharing
git commit -m "add: 信号与系统 2024 期末试卷"
git push -u origin add/信号与系统-2024期末
```

然后在 GitHub 上发起 Pull Request，填写模板中的检查清单。

---

## 4. 上传脚本（推荐）

1. Fork 本仓库并克隆到本地；
2. 把资料放入 `upload/`（可带子目录）；
3. 安装依赖并运行：

```bash
pip install -r tool-chains/scripts/requirements.txt   # 实际上没有第三方依赖
python tool-chains/scripts/upload.py
```

4. 按提示选择分类、课程与资料类型；
5. 提交 Pull Request。

`upload.py` 会扫描 `upload/`，调用 `easy_pr.py` 完成归位与索引更新。

### 4.1 单文件 / 指定目录

也可以直接使用 `easy_pr.py`；不传 `--file/--dir` 且 `upload/` 中有文件时，它会自动扫描 `upload/`。

脚本会依次询问：

1. 资料文件路径；
2. 课程（可从现有目录中选择，或新建）；
3. 资料类型（试卷/课件/作业/...）；
4. 目标文件名；
5. 复制还是移动（默认复制，不删除原文件）。

确认后脚本会：

- 校验扩展名与体积；
- 把文件放到 `Course-Sharing/<分类>/<课程>/<类型>/`；
- 自动运行 `build_index.py` 更新索引；
- 打印后续的 `git` / `gh` 命令。

也可以非交互执行：

```bash
python tool-chains/scripts/easy_pr.py \
  --file ~/Downloads/2024期末.pdf \
  --course 电子与信息/信号与系统 \
  --category 试卷 \
  --name 2024-期末-试卷A.pdf
```

批量导入一个目录（保留相对子目录结构）：

```bash
python tool-chains/scripts/easy_pr.py --dir ~/Downloads/资料包 --course 电子与信息/信号与系统 --category 试卷
```

加 `--create-pr` 会在确认后自动创建分支、提交、推送并调用 `gh pr create`（需要已登录 `gh`，且只应在你自己的 Fork 中执行）。脚本会自动识别 fork 的 upstream 与 base 分支；如果自动创建失败，会打印可在浏览器打开的 compare 链接。

---

## 5. AI Agent 贡献

把 [`tool-chains/docs/AGENT_GUIDE.md`](tool-chains/docs/AGENT_GUIDE.md) 交给 AI 编程助手，它就能按规范完成：

- 识别课程与资料类型；
- 把文件放到正确目录；
- 运行索引与校验脚本；
- 创建提交与 PR。

示例提示词：

```
请阅读 tool-chains/docs/AGENT_GUIDE.md，然后帮我添加这份资料：
- 文件：~/Downloads/2024期末.pdf
- 分类：电子与信息
- 课程：信号与系统
- 类型：试卷
- 年份：2024
```

---

## 6. PR 检查清单

- [ ] 文件放在 `Course-Sharing/<分类>/<课程>/<资料类型>/` 下，未覆盖已有文件
- [ ] 已运行 `python tool-chains/scripts/build_index.py`
- [ ] 已运行 `python tool-chains/scripts/validate_repo.py` 且通过
- [ ] 不含付费课程、盗版教材、个人隐私或未授权内容
- [ ] 单文件小于 100 MB
- [ ] 文件名符合跨平台规范
- [ ] PR 描述中说明了来源与授权

维护者会重点检查：内容是否可公开分享、是否重复、是否放错目录、索引是否同步。

---

## 7. 版权与隐私

- 资料版权归原作者/整理者所有；如有侵权，请联系维护者删除。
- 本仓库采用分层许可：维护者原创的代码、工具链、文档与元数据按 AGPL-3.0 授权；来自 `awesome-seu` 的 GPL3 内容保留 GPL-3.0；`seucourseshare` 及第三方课程素材不纳入 AGPL3/GPL3 再许可。详见 [`LICENSE-SCOPE.md`](LICENSE-SCOPE.md)。
- 提交原创内容即表示同意该原创部分按 AGPL-3.0 授权；提交第三方资料必须注明来源与许可，无法确认许可的资料不得声称适用 AGPL3/GPL3。
- 教师课件仅在老师允许公开的前提下收录；不确定时请先通过 Issue 询问。
- 提交前请删除姓名、学号、手机号、成绩单等个人信息。
- 请勿将本仓库资料用于商业用途。

---

## 8. 维护者流程

1. 审阅 PR：目录、命名、体积、版权、重复文件；
2. 等待 `validate` 工作流通过；
3. 合并到 `master`；
4. `update-index` 工作流会自动重建 README 索引并提交（`[skip ci]`）；
5. 如索引未自动更新，本地运行 `python tool-chains/scripts/build_index.py` 后提交。

更多自动化细节见 [`tool-chains/docs/WORKFLOW.md`](tool-chains/docs/WORKFLOW.md)。
