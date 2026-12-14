# IEEE PHM 2012 数据挑战赛数据集（已清理）

## 说明

本目录原包含 **IEEE PHM 2012 Data Challenge** 轴承退化数据集（FEMTO-ST 实验室 PRONOSTIA 平台）。该数据集为公开开源数据，体积约 3 GB，已从本机删除，仅保留本说明与官方说明文档 `IEEEPHM2012-Challenge-Details.pdf`。

同一份数据此前也被复制到了 `..\结题报告要求-2025\Bearing1_1\`，已一并删除；原分卷压缩包 `..\phm数据集-分卷包\` 也已删除。

## 数据集简介

- 来源：IEEE PHM 2012 Data Challenge，FEMTO-ST 研究所 PRONOSTIA 实验平台
- 内容：加速寿命试验下滚动轴承的振动全寿命数据
- 训练集：6 个轴承（3 种工况）
- 测试集：11 个轴承（含部分/完整寿命）
- 采样：25.6 kHz，每 10 秒采集 0.1 秒（2560 个采样点）
- CSV 列：`hour, minute, second, microsecond, horizontal_acceleration, vertical_acceleration`

## 目录结构（下载后应还原为）

```
phm-ieee-2012-data-challenge-dataset-master/
├── Learning_set/
│   ├── Bearing1_1/   Bearing1_2/
│   ├── Bearing2_1/   Bearing2_2/
│   └── Bearing3_1/   Bearing3_2/
├── Test_set/
│   ├── Bearing1_3/   Bearing1_4/   Bearing1_5/
│   ├── Bearing2_3/   Bearing2_4/   Bearing2_5/
│   └── Bearing3_3/
├── Full_Test_Set/
│   ├── Bearing1_3/ ... Bearing1_7/
│   ├── Bearing2_3/ ... Bearing2_7/
│   └── Bearing3_3/
├── IEEEPHM2012-Challenge-Details.pdf
└── README.md
```

> 注：`Test_set` 与 `Full_Test_Set` 内容有重叠，`Full_Test_Set` 更完整；按需下载即可。

## 下载方式

该数据集为开源数据，原始 FEMTO-ST 下载页已下线，可使用 GitHub 镜像：

1. **主镜像（shenhehong/phm-ieee-2012-data-challenge-dataset）**
   ```
   git clone https://github.com/shenhehong/phm-ieee-2012-data-challenge-dataset.git
   ```
   或在页面点击 `Code → Download ZIP`。

2. **备用镜像**
   - https://github.com/Lucky-Loek/ieee-phm-2012-data-challenge-dataset
   - https://github.com/ruizheng-wq/phm-ieee-2012-data-challenge-dataset

3. **NASA PCoE 数据仓库**（相关轴承数据集，可检索 Bearing Data Set）
   - https://www.nasa.gov/intelligent-systems-division/discovery-and-systems-health/pcoe/pcoe-data-set-repository/

## 放置方式

下载后把 `Learning_set`、`Test_set`、`Full_Test_Set` 三个目录放回本目录即可，代码按以下相对路径读取：

```
课程资料/机电装备运维/设备健康管理PHM/phm-ieee-2012-data-challenge-dataset-master/
    phm-ieee-2012-data-challenge-dataset-master/
        Learning_set/ ...
```

## 许可与引用

数据集由 FEMTO-ST 发布用于 IEEE PHM 2012 数据挑战赛，供学术研究使用。发表成果时请引用：

> Nectoux P., Gouriveau R., Medjaher K., Ramasso E., Chebel-Morello B., Zerhouni N., Varnier C. "PRONOSTIA: An experimental platform for bearings accelerated degradation tests." IEEE International Conference on Prognostics and Health Management, Denver, 2012.
