# 滚动轴承故障诊断课程报告 v2.0.0

## 1. 研究对象与项目背景

本报告的研究对象为机械装备中的滚动轴承（PRONOSTIA 全寿命试验数据）。滚动轴承在制造过程自动化、机器人关节、机床主轴等场景中是高频核心部件，失效会导致整机停机与经济损失。课程目标要求“有具体的方法研究与仿真分析”，因此本项目基于实际振动数据，以 Python 完成一条端到端的故障诊断流程，包含特征提取、模型训练、可视化与结果分析，便于课堂汇报和复现。

## 2. 数据来源与采样设定

- 数据集：PRONOSTIA（IEEE PHM 2012），提供多条全寿命轴承振动记录。
- 采样：振动 25.6 kHz，每 10 s 采集一段，单段 2560 点；双通道（水平、垂直）。
- 工况：三种转速/载荷组合（1800 rpm/4000 N；1650 rpm/4200 N；1500 rpm/5000 N）。
- 标签策略：按时间分段生成伪标签——每条轴承记录的前 40% 段为“正常”，后 60% 为“故障”（可在脚本中切换四阶段标签）。

## 3. 方法与流程（Python 实现）

1. 数据预处理：批量读取 `Bearing*/acc_*.csv`，提取双通道加速度，按采样率生成时间轴；可选去均值或带通滤波。
2. 特征工程：对每段 2560 点，提取时域特征（均值、标准差、RMS、峰峰值、峭度、偏度、峰值因子、脉冲因子、裕度因子）与频域特征（Welch PSD 主峰频率、谱质心、带宽、总能量、分段能量 0–1k/1–3k/3–6k Hz、谱熵），双通道拼接共 34 维。
3. 模型训练：StandardScaler 标准化 + RandomForestClassifier（300 棵，balanced_subsample）。
4. 验证与评估：8:2 划分，输出准确率与宏 F1，绘制混淆矩阵；记录特征重要性。
5. 可视化：波形、PSD、RMS 趋势/分布、峭度分布、RMS-峭度散点、主峰频率箱线、频带能量对比、谱质心趋势、水平/垂直 RMS 对比、混淆矩阵、特征重要性。

## 4. 实验结果与关键图表

- 训练集/测试集：全量 2803 段，8:2 划分。
- 结果：二分类 Accuracy≈0.984，Macro F1≈0.983。
- 主要图表（以下为占位符，生成脚本会嵌入真实图片）：
  - ![样本类别分布](outputs/plots/label_distribution.png)
  - ![波形示例](outputs/plots/waveform.png)
  - ![PSD 示例](outputs/plots/psd.png)
  - ![RMS 趋势图](outputs/plots/rms_trend.png)
  - ![RMS 分布直方图](outputs/plots/rms_hist.png)
  - ![峭度分布直方图](outputs/plots/kurt_hist.png)
  - ![RMS-峭度散点](outputs/plots/scatter_rms_kurt.png)
  - ![主峰频率箱线图](outputs/plots/box_freq_peak.png)
  - ![频带能量对比](outputs/plots/band_energy.png)
  - ![谱质心趋势](outputs/plots/centroid_trend.png)
  - ![水平/垂直 RMS 对比](outputs/plots/channel_rms.png)
  - ![混淆矩阵](outputs/plots/confusion_matrix.png)
  - ![特征重要性](outputs/plots/feature_importance.png)

## 5. 仿真与实现细节

- 语言/环境：Python 3.13 + numpy/scipy/scikit-learn/matplotlib（纯 wheel 环境，无需 pandas/lxml）。
- 脚本：`diagnostics_pipeline.py` 完成特征与模型；`generate_report.py` 生成可视化与 doc（HTML 封装）。
- 运行命令示例：

  ```bash
  .venv/Scripts/python.exe diagnostics_pipeline.py \
    --data-root E:/.../_大作业 \
    --label-scheme binary \
    --test-size 0.2 \
    --seed 42 \
    --out-dir E:/.../_大作业/outputs

  .venv/Scripts/python.exe generate_report.py
  ```

- 输出：`outputs/metrics.json`、`classification_report.txt`、`confusion_matrix.txt`、`features_with_labels.csv`、`outputs/plots/*.png`、`报告_故障诊断_新版.doc`。

## 6. 结果分析（平实学生口吻）

- 模型表现：0.98 左右的准确率说明传统特征+随机森林在此数据上足够好用，满足课程作业展示需求。
- 标签局限：采用时间分段伪标签，可能把部分“早期”样本标成正常或故障；若有真实失效时间或能量/RMS 拐点，可精细化标签。
- 特征观察：RMS/能量随时间整体抬升，峭度在后段更尖锐；特征重要性显示频带能量和谱峰特征权重较高。
- 工况差异：三种转速/载荷未做域自适应，可能对普适性有影响；但课堂演示可强调“同方法可扩展到多工况”。

## 7. 改进与拓展

1. 更精细标签：用能量或包络 RMS 拐点自动分段，或用 20 g 阈值定义失效时刻。
2. 特征增强：加入包络谱、小波包能量，提升早期故障敏感度。
3. 模型对比：LightGBM、1D-CNN/TCN 端到端对比，看是否能提升对早期段的识别率。
4. 多工况自适应：做工况条件归一或对抗迁移，减小载荷/转速差异影响。
5. 报告/PPT：保留 6–8 张关键图即可（波形、PSD、RMS 趋势、混淆矩阵、特征重要性、能量对比）。

## 8. 结论

在不依赖深度学习的前提下，基于传统时频特征与随机森林，可以在 PRONOSTIA 全寿命轴承数据上取得约 0.98 的准确率。流程简单、依赖轻量、易于课堂复现，也符合“有具体方法研究与仿真分析”的课程要求。后续若有时间，可围绕标签精化、包络/小波特征、多工况适应与端到端模型做进一步探索。
