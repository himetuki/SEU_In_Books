# 机电装备智能运维与健康管理：轴承故障诊断（PRONOSTIA，Python 复现说明）

> 复现指南

## 0. 项目简介

用 PRONOSTIA 轴承全寿命振动数据做一个“正常 vs 故障”的二分类：提取时域/频域特征 → 随机森林训练 → 输出指标 + 一堆图 → 生成可打开的 Word 文档（`.doc`）。

## 1. 你需要准备什么

- **系统**：Windows（本项目就在 Windows 上跑通的）。
- **Python**：建议 3.10+（我这里是 3.13 也能跑）。
- **数据**：工程目录下应有 `Bearing*/acc_*.csv`（例如 `Bearing1_1/acc_00001.csv`）。

目录（不用一模一样，但 Bearing 数据要在）：

- `diagnostics_pipeline.py`
- `generate_report.py`
- `md_to_doc.py`
- `报告文本v.2.1.0.md`
- `Bearing1_1/acc_00001.csv` ...
- `outputs/`（运行后自动生成）

## 2. 从零开始配置环境

下面命令建议在 VS Code 终端（PowerShell）里跑。

### 2.1 创建虚拟环境

在项目根目录执行：

```powershell
python -m venv .venv
```

### 2.2 激活虚拟环境

```powershell
.\.venv\Scripts\Activate.ps1
```

### 2.3 安装依赖

本项目主要用到：numpy / scipy / scikit-learn / matplotlib。

```powershell
python -m pip install -U pip
python -m pip install numpy scipy scikit-learn matplotlib
```

> 装 matplotlib 报错了，说明该重装 Windows SDK 了 。

## 3. 一键跑出结果

### 3.1 跑诊断主流程：特征提取 + 训练 + 指标输出

```powershell
python diagnostics_pipeline.py --data-root . --label-scheme binary --test-size 0.2 --seed 42 --out-dir outputs
```

跑完后你会看到终端打印 Accuracy / Macro F1，并且 `outputs/` 下会生成：

- `outputs/metrics.json`
- `outputs/classification_report.txt`
- `outputs/confusion_matrix.txt`
- `outputs/features_with_labels.csv`

### 3.2 生成图表

```powershell
python generate_report.py
```

成功后通常会生成：

- `outputs/plots/*.png`（很多图）

## 5. 成果包含

- 指标：`outputs/metrics.json`（Accuracy、Macro F1）
- 图：`outputs/plots/` 目录（RMS 趋势、混淆矩阵、特征重要性 等）
- 报告 doc（二选一交）：
  - `outputs/报告_故障诊断_新版.doc`（脚本自动生成版）
  - `outputs/报告_故障诊断_v2.1.doc` 或 `outputs/报告_故障诊断_v2.1_重新生成.doc`（Markdown 转 doc，图和解释更全）

## 6. 说明

- 标签怎么来的？
  - 数据集没给明确故障类型标签，所以我用“时间分段伪标签”：每条轴承序列前 40% 记为 normal，后 60% 记为 fault。
- 为什么能分开？
  - 后期段的振动能量（RMS）和冲击性（峭度等）一般更明显，频带能量/谱质心也会变化，模型就能学到差异。
- 为什么选随机森林？
  - 代码简单、抗过拟合能力还行、勉强能输出特征重要性。
