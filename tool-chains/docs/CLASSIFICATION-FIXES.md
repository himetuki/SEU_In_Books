# 外部课程分类归属修正清单

对 `Course-Sharing` 及 `site/data.json` 中 189 条未 fork 项目课程元数据做全量核查。

## 结果摘要

- 核查条目：189
- 并入既有内部课程（20 门课程、36 个来源条目）去重：36
- 迁移分类：51
- 保持原分类：99
- 归属不确定、未修改：3
- 站点卡片：内部课程 112 + 外部课程 153；外部同名重复卡片为 0

## 判定规则（默认值可配置）

1. 课程名与既有内部课程完全同名时，优先并入既有课程目录 `<分类>/<课程>/<课程名>.md`，保留原卡片及子目录，不新增重复卡片。
2. 其余按课程名/课程内容所对应的授课学院归类；跨学科课程按课程主题归位，不按来源项目所在学院简单归位。
3. 研究生院来源项目（`seu-master`、`KnowledgeGraphCourse`、`softwaretesting`）按既有来源优先规则保留在 `研究生院`。
4. 无法确认归属的条目保留原分类并单列，不臆断迁移。
5. 默认迁移来源元数据文件；不修改课程正文、卡片字段结构、渲染与构建脚本。

## 逐条清单

| 课程名 | 来源项目 | 原分类 | 新分类 | 处理 | 判定依据 |
| --- | --- | --- | --- | --- | --- |
| 刑法学 | WellYLe/Source-of-Southeast-University-Cyber-Science-and-Law | 法学院 | 法学院 | 保持原分类 | 课程名与内容属于法学课程 |
| 国际公法 | WellYLe/Source-of-Southeast-University-Cyber-Science-and-Law | 法学院 | 法学院 | 保持原分类 | 课程名与内容属于法学课程 |
| 宪法学 | WellYLe/Source-of-Southeast-University-Cyber-Science-and-Law | 法学院 | 法学院 | 保持原分类 | 课程名与内容属于法学课程 |
| 民商法 | WellYLe/Source-of-Southeast-University-Cyber-Science-and-Law | 法学院 | 法学院 | 保持原分类 | 课程名与内容属于法学课程 |
| 法理学 | WellYLe/Source-of-Southeast-University-Cyber-Science-and-Law | 法学院 | 法学院 | 保持原分类 | 课程名与内容属于法学课程 |
| 离散数学 | WellYLe/Source-of-Southeast-University-Cyber-Science-and-Law | 法学院 | 数学 | 迁移到目标分类 | 课程名与内容属于数学基础课程（数学学院） |
| 网络空间安全数学基础 | WellYLe/Source-of-Southeast-University-Cyber-Science-and-Law | 法学院 | 数学 | 迁移到目标分类 | 课程名与内容属于数学基础课程（数学学院） |
| 网络空间安全法律基础 | WellYLe/Source-of-Southeast-University-Cyber-Science-and-Law | 法学院 | 法学院 | 保持原分类 | 课程名与内容属于法学课程 |
| 习概 | JunlinWu-R/SEU-sophomore-2026 | 电子与信息 | 马院 | 并入既有课程 | 与既有内部课程同名；并入既有课程目录，不新增站点卡片 |
| 信号 | JunlinWu-R/SEU-sophomore-2026 | 电子与信息 | 电子与信息 | 保持原分类 | 课程名与内容属于电子、通信或信息类课程 |
| 形策 | JunlinWu-R/SEU-sophomore-2026 | 电子与信息 | 马院 | 迁移到目标分类 | 课程名与内容属于思想政治理论课程 |
| 微机 | JunlinWu-R/SEU-sophomore-2026 | 电子与信息 | 计软智 | 迁移到目标分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 数模 | JunlinWu-R/SEU-sophomore-2026 | 电子与信息 | 数学 | 迁移到目标分类 | 课程名与内容属于数学基础课程（数学学院） |
| 概率论 | JunlinWu-R/SEU-sophomore-2026 | 电子与信息 | 数学 | 并入既有课程 | 与既有内部课程同名；并入既有课程目录，不新增站点卡片 |
| 毛概 | JunlinWu-R/SEU-sophomore-2026 | 电子与信息 | 马院 | 并入既有课程 | 与既有内部课程同名；并入既有课程目录，不新增站点卡片 |
| 电子工艺 | JunlinWu-R/SEU-sophomore-2026 | 电子与信息 | 电子与信息 | 保持原分类 | 课程名与内容属于电子、通信或信息类课程 |
| 电磁场 | JunlinWu-R/SEU-sophomore-2026 | 电子与信息 | 电子与信息 | 保持原分类 | 课程名与内容属于电子、通信或信息类课程 |
| 人工智能通识导论MOOC | oneman233/seu-master | 研究生院 | 研究生院 | 保持原分类 | 来源项目属研究生院，保留既有顶层来源分类（来源优先规则） |
| 优化方法及最优控制 | oneman233/seu-master | 研究生院 | 研究生院 | 保持原分类 | 来源项目属研究生院，保留既有顶层来源分类（来源优先规则） |
| 创新思维与创业实验MOOC | oneman233/seu-master | 研究生院 | 研究生院 | 保持原分类 | 来源项目属研究生院，保留既有顶层来源分类（来源优先规则） |
| 尊重学术道德，遵守学术规范MOOC | oneman233/seu-master | 研究生院 | 研究生院 | 保持原分类 | 来源项目属研究生院，保留既有顶层来源分类（来源优先规则） |
| 工程矩阵理论 | oneman233/seu-master | 研究生院 | 研究生院 | 保持原分类 | 来源项目属研究生院，保留既有顶层来源分类（来源优先规则） |
| 应用泛函分析 | oneman233/seu-master | 研究生院 | 研究生院 | 保持原分类 | 来源项目属研究生院，保留既有顶层来源分类（来源优先规则） |
| 数值分析 | oneman233/seu-master | 研究生院 | 研究生院 | 保持原分类 | 来源项目属研究生院，保留既有顶层来源分类（来源优先规则） |
| 模式识别 | oneman233/seu-master | 研究生院 | 研究生院 | 保持原分类 | 来源项目属研究生院，保留既有顶层来源分类（来源优先规则） |
| 知识图谱 | npubird/KnowledgeGraphCourse | 研究生院 | 研究生院 | 保持原分类 | 来源项目属研究生院，保留既有顶层来源分类（来源优先规则） |
| 移动通信安全 | oneman233/seu-master | 研究生院 | 研究生院 | 保持原分类 | 来源项目属研究生院，保留既有顶层来源分类（来源优先规则） |
| 线性系统理论 | oneman233/seu-master | 研究生院 | 研究生院 | 保持原分类 | 来源项目属研究生院，保留既有顶层来源分类（来源优先规则） |
| 网络安全与信息隐藏 | oneman233/seu-master | 研究生院 | 研究生院 | 保持原分类 | 来源项目属研究生院，保留既有顶层来源分类（来源优先规则） |
| 自辩和中特 | oneman233/seu-master | 研究生院 | 研究生院 | 保持原分类 | 来源项目属研究生院，保留既有顶层来源分类（来源优先规则） |
| 英语相关 | oneman233/seu-master | 研究生院 | 研究生院 | 保持原分类 | 来源项目属研究生院，保留既有顶层来源分类（来源优先规则） |
| 计算机网络体系结构 | oneman233/seu-master | 研究生院 | 研究生院 | 保持原分类 | 来源项目属研究生院，保留既有顶层来源分类（来源优先规则） |
| 软件测试及应用 | npubird/softwaretesting | 研究生院 | 研究生院 | 保持原分类 | 来源项目属研究生院，保留既有顶层来源分类（来源优先规则） |
| 领导力素养MOOC | oneman233/seu-master | 研究生院 | 研究生院 | 保持原分类 | 来源项目属研究生院，保留既有顶层来源分类（来源优先规则） |
| 【选】二进制代码分析 | Golevka2001/Experiments-and-Homework-in-SEU | 网安 | 网安 | 保持原分类 | 课程名与内容属于网络空间安全类课程 |
| 【选】分布式系统设计 | Golevka2001/Experiments-and-Homework-in-SEU | 网安 | 计软智 | 迁移到目标分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 【选】强化学习技术与方法 | Golevka2001/Experiments-and-Homework-in-SEU | 网安 | 计软智 | 迁移到目标分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 【选】最优化理论与技术 | Golevka2001/Experiments-and-Homework-in-SEU | 网安 | 数学 | 迁移到目标分类 | 课程名与内容属于数学基础课程（数学学院） |
| 【选】物联网安全与漏洞挖掘 | Golevka2001/Experiments-and-Homework-in-SEU | 网安 | 网安 | 保持原分类 | 课程名与内容属于网络空间安全类课程 |
| 【选】算法分析与设计 | Golevka2001/Experiments-and-Homework-in-SEU | 网安 | 计软智 | 迁移到目标分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 信号与系统 | Golevka2001/Experiments-and-Homework-in-SEU | 网安 | 电子与信息 | 并入既有课程 | 与既有内部课程同名；并入既有课程目录，不新增站点卡片 |
| 复变函数 | Golevka2001/Experiments-and-Homework-in-SEU | 网安 | 数学 | 迁移到目标分类 | 课程名与内容属于数学基础课程（数学学院） |
| 密码学 | Golevka2001/Experiments-and-Homework-in-SEU | 网安 | 网安 | 保持原分类 | 课程名与内容属于网络空间安全类课程 |
| 工科数学分析 | Golevka2001/Experiments-and-Homework-in-SEU | 网安 | 数学 | 迁移到目标分类 | 课程名与内容属于数学基础课程（数学学院） |
| 操作系统 | Golevka2001/Experiments-and-Homework-in-SEU | 网安 | 计软智 | 并入既有课程 | 与既有内部课程同名；并入既有课程目录，不新增站点卡片 |
| 操作系统课程设计 | Golevka2001/Experiments-and-Homework-in-SEU | 网安 | 计软智 | 迁移到目标分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 数字逻辑电路实验 | Golevka2001/Experiments-and-Homework-in-SEU | 网安 | 电子与信息 | 迁移到目标分类 | 课程名与内容属于电子、通信或信息类课程 |
| 数据结构基础 | Golevka2001/Experiments-and-Homework-in-SEU | 网安 | 计软智 | 迁移到目标分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 概率论与数理统计 | Golevka2001/Experiments-and-Homework-in-SEU | 网安 | 数学 | 迁移到目标分类 | 课程名与内容属于数学基础课程（数学学院） |
| 模式识别 | Golevka2001/Experiments-and-Homework-in-SEU | 网安 | 计软智 | 迁移到目标分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 离散数学 | Golevka2001/Experiments-and-Homework-in-SEU | 网安 | 数学 | 迁移到目标分类 | 课程名与内容属于数学基础课程（数学学院） |
| 程序设计语言基础(C++) | Golevka2001/Experiments-and-Homework-in-SEU | 网安 | 计软智 | 迁移到目标分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 系统安全 | Golevka2001/Experiments-and-Homework-in-SEU | 网安 | 网安 | 保持原分类 | 课程名与内容属于网络空间安全类课程 |
| 线性代数 | Golevka2001/Experiments-and-Homework-in-SEU | 网安 | 数学 | 并入既有课程 | 与既有内部课程同名；并入既有课程目录，不新增站点卡片 |
| 编译方法 | Golevka2001/Experiments-and-Homework-in-SEU | 网安 | 计软智 | 迁移到目标分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 网络入侵检测与数字取证 | Golevka2001/Experiments-and-Homework-in-SEU | 网安 | 网安 | 保持原分类 | 课程名与内容属于网络空间安全类课程 |
| 网络安全实验基础 | Golevka2001/Experiments-and-Homework-in-SEU | 网安 | 网安 | 保持原分类 | 课程名与内容属于网络空间安全类课程 |
| 网络安全综合课程设计 | Golevka2001/Experiments-and-Homework-in-SEU | 网安 | 网安 | 保持原分类 | 课程名与内容属于网络空间安全类课程 |
| 网络工程与组网技术 | Golevka2001/Experiments-and-Homework-in-SEU | 网安 | 网安 | 保持原分类 | 课程名与内容属于网络空间安全类课程 |
| 网络测量 | Golevka2001/Experiments-and-Homework-in-SEU | 网安 | 网安 | 保持原分类 | 课程名与内容属于网络空间安全类课程 |
| 网络空间安全数学基础 | Golevka2001/Experiments-and-Homework-in-SEU | 网安 | 数学 | 迁移到目标分类 | 课程名与内容属于数学基础课程（数学学院） |
| 计算机组成原理 | Golevka2001/Experiments-and-Homework-in-SEU | 网安 | 计软智 | 并入既有课程 | 与既有内部课程同名；并入既有课程目录，不新增站点卡片 |
| 计算机网络安全 | Golevka2001/Experiments-and-Homework-in-SEU | 网安 | 网安 | 保持原分类 | 课程名与内容属于网络空间安全类课程 |
| 计算机网络概论 | Golevka2001/Experiments-and-Homework-in-SEU | 网安 | 计软智 | 迁移到目标分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 语言课程设计(Qt) | Golevka2001/Experiments-and-Homework-in-SEU | 网安 | 计软智 | 迁移到目标分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 通信原理 | Golevka2001/Experiments-and-Homework-in-SEU | 网安 | 电子与信息 | 并入既有课程 | 与既有内部课程同名；并入既有课程目录，不新增站点卡片 |
| AIdaolun | JimmyChenkk/Southeast-University-School-of-Automation-and-Control-Science-course-resource | 自动化 | 计软智 | 迁移到目标分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| C++ | JimmyChenkk/Southeast-University-School-of-Automation-and-Control-Science-course-resource | 自动化 | 计软智 | 并入既有课程 | 与既有内部课程同名；并入既有课程目录，不新增站点卡片 |
| MCU | JimmyChenkk/Southeast-University-School-of-Automation-and-Control-Science-course-resource | 自动化 | 自动化 | 保持原分类 | 课程名与内容属于自动化/控制类课程 |
| PLC | JimmyChenkk/Southeast-University-School-of-Automation-and-Control-Science-course-resource | 自动化 | 自动化 | 保持原分类 | 课程名与内容属于自动化/控制类课程 |
| 习概毛概 | JimmyChenkk/Southeast-University-School-of-Automation-and-Control-Science-course-resource | 自动化 | 马院 | 迁移到目标分类 | 课程名与内容属于思想政治理论课程 |
| 优化方法 | JimmyChenkk/Southeast-University-School-of-Automation-and-Control-Science-course-resource | 自动化 | 自动化 | 未修正 | 归属不确定，保留原分类；未新建或合并目录 |
| 信号与系统 | JimmyChenkk/Southeast-University-School-of-Automation-and-Control-Science-course-resource | 自动化 | 电子与信息 | 并入既有课程 | 与既有内部课程同名；并入既有课程目录，不新增站点卡片 |
| 复变函数 | JimmyChenkk/Southeast-University-School-of-Automation-and-Control-Science-course-resource | 自动化 | 数学 | 迁移到目标分类 | 课程名与内容属于数学基础课程（数学学院） |
| 复杂系统过程控制(作者推荐) | JimmyChenkk/Southeast-University-School-of-Automation-and-Control-Science-course-resource | 自动化 | 自动化 | 保持原分类 | 课程名与内容属于自动化/控制类课程 |
| 大物实验&课本答案 | JimmyChenkk/Southeast-University-School-of-Automation-and-Control-Science-course-resource | 自动化 | 物理 | 迁移到目标分类 | 课程名与内容属于物理课程（物理学院） |
| 微机 | JimmyChenkk/Southeast-University-School-of-Automation-and-Control-Science-course-resource | 自动化 | 计软智 | 迁移到目标分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 微机实验 | tangsongyunhai/southeast_university_automation_lab_course_resources | 自动化 | 计软智 | 并入既有课程 | 与既有内部课程同名；并入既有课程目录，不新增站点卡片 |
| 数据结构实验 | JimmyChenkk/Southeast-University-School-of-Automation-and-Control-Science-course-resource | 自动化 | 计软智 | 迁移到目标分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 数电 | JimmyChenkk/Southeast-University-School-of-Automation-and-Control-Science-course-resource | 自动化 | 电子与信息 | 迁移到目标分类 | 课程名与内容属于电子、通信或信息类课程 |
| 数电实验 | tangsongyunhai/southeast_university_automation_lab_course_resources | 自动化 | 电子与信息 | 迁移到目标分类 | 课程名与内容属于电子、通信或信息类课程 |
| 检测技术 | JimmyChenkk/Southeast-University-School-of-Automation-and-Control-Science-course-resource | 自动化 | 自动化 | 保持原分类 | 课程名与内容属于自动化/控制类课程 |
| 概率论(自动化院wxy教授) | JimmyChenkk/Southeast-University-School-of-Automation-and-Control-Science-course-resource | 自动化 | 数学 | 迁移到目标分类 | 课程名与内容属于数学基础课程（数学学院） |
| 模电 | JimmyChenkk/Southeast-University-School-of-Automation-and-Control-Science-course-resource | 自动化 | 电子与信息 | 迁移到目标分类 | 课程名与内容属于电子、通信或信息类课程 |
| 模电实验 | tangsongyunhai/southeast_university_automation_lab_course_resources | 自动化 | 电子与信息 | 迁移到目标分类 | 课程名与内容属于电子、通信或信息类课程 |
| 现代检测技术实验 | tangsongyunhai/southeast_university_automation_lab_course_resources | 自动化 | 自动化 | 保持原分类 | 课程名与内容属于自动化/控制类课程 |
| 电机与电力电子(作者推荐) | JimmyChenkk/Southeast-University-School-of-Automation-and-Control-Science-course-resource | 自动化 | 自动化 | 保持原分类 | 课程名与内容属于自动化/控制类课程 |
| 电机与运动控制 | JimmyChenkk/Southeast-University-School-of-Automation-and-Control-Science-course-resource | 自动化 | 自动化 | 保持原分类 | 课程名与内容属于自动化/控制类课程 |
| 电机实验 | tangsongyunhai/southeast_university_automation_lab_course_resources | 自动化 | 自动化 | 保持原分类 | 课程名与内容属于自动化/控制类课程 |
| 电路 | JimmyChenkk/Southeast-University-School-of-Automation-and-Control-Science-course-resource | 自动化 | 电子与信息 | 迁移到目标分类 | 课程名与内容属于电子、通信或信息类课程 |
| 电路实验 | tangsongyunhai/southeast_university_automation_lab_course_resources | 自动化 | 电子与信息 | 并入既有课程 | 与既有内部课程同名；并入既有课程目录，不新增站点卡片 |
| 离散数学 | JimmyChenkk/Southeast-University-School-of-Automation-and-Control-Science-course-resource | 自动化 | 数学 | 迁移到目标分类 | 课程名与内容属于数学基础课程（数学学院） |
| 自控原理II | tangsongyunhai/southeast_university_automation_lab_course_resources | 自动化 | 自动化 | 保持原分类 | 课程名与内容属于自动化/控制类课程 |
| 自控原理上(经典部分) | JimmyChenkk/Southeast-University-School-of-Automation-and-Control-Science-course-resource | 自动化 | 自动化 | 保持原分类 | 课程名与内容属于自动化/控制类课程 |
| 自控原理下(现代部分) | JimmyChenkk/Southeast-University-School-of-Automation-and-Control-Science-course-resource | 自动化 | 自动化 | 保持原分类 | 课程名与内容属于自动化/控制类课程 |
| 计算机控制技术(作者推荐) | JimmyChenkk/Southeast-University-School-of-Automation-and-Control-Science-course-resource | 自动化 | 自动化 | 保持原分类 | 课程名与内容属于自动化/控制类课程 |
| 计算机网络 | JimmyChenkk/Southeast-University-School-of-Automation-and-Control-Science-course-resource | 自动化 | 计软智 | 并入既有课程 | 与既有内部课程同名；并入既有课程目录，不新增站点卡片 |
| 运动控制实验 | tangsongyunhai/southeast_university_automation_lab_course_resources | 自动化 | 自动化 | 保持原分类 | 课程名与内容属于自动化/控制类课程 |
| IO实验 | ChangWinde/SouthEastUniversity | 计软智 | 计软智 | 并入既有课程 | 与既有内部课程同名；并入既有课程目录，不新增站点卡片 |
| IT新技术讲座 | ChangWinde/SouthEastUniversity | 计软智 | 计软智 | 未修正 | 归属不确定，保留原分类；未新建或合并目录 |
| Oracle | ChangWinde/SouthEastUniversity | 计软智 | 计软智 | 保持原分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 专业技能实训-电影推荐系统 | TartyKisser/SEU-AI_Labwork | 计软智 | 计软智 | 保持原分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 习概 | TartyKisser/SEU-AI_Labwork | 计软智 | 马院 | 并入既有课程 | 与既有内部课程同名；并入既有课程目录，不新增站点卡片 |
| 人工智能 | ChangWinde/SouthEastUniversity | 计软智 | 计软智 | 保持原分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 人智导论 | Kamichanw/SEU-Course-Homework | 计软智 | 计软智 | 保持原分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 人智导论大作业 | TartyKisser/SEU-AI_Labwork | 计软智 | 计软智 | 保持原分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 传感器技术 | ChangWinde/SouthEastUniversity | 计软智 | 自动化 | 迁移到目标分类 | 课程名与内容属于自动化/控制类课程 |
| 几何与代数 | ChangWinde/SouthEastUniversity | 计软智 | 数学 | 并入既有课程 | 与既有内部课程同名；并入既有课程目录，不新增站点卡片 |
| 凸优化 | Kamichanw/SEU-Course-Homework | 计软智 | 数学 | 迁移到目标分类 | 课程名与内容属于数学基础课程（数学学院） |
| 多智能体系统 | Kamichanw/SEU-Course-Homework | 计软智 | 计软智 | 保持原分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 多智能体系统 | TartyKisser/SEU-AI_Labwork | 计软智 | 计软智 | 保持原分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 大学物理 | ChangWinde/SouthEastUniversity | 计软智 | 物理 | 并入既有课程 | 与既有内部课程同名；并入既有课程目录，不新增站点卡片 |
| 大学物理实验 | ChangWinde/SouthEastUniversity | 计软智 | 物理 | 并入既有课程 | 与既有内部课程同名；并入既有课程目录，不新增站点卡片 |
| 就业导论 | ChangWinde/SouthEastUniversity | 计软智 | 通识 | 迁移到目标分类 | 课程名/来源属于通识、就业、领导力或 MOOC 类课程 |
| 就业导论 | TartyKisser/SEU-AI_Labwork | 计软智 | 通识 | 迁移到目标分类 | 课程名/来源属于通识、就业、领导力或 MOOC 类课程 |
| 就业导论 | open-courseware-cn/seu-cs-courseware | 计软智 | 通识 | 迁移到目标分类 | 课程名/来源属于通识、就业、领导力或 MOOC 类课程 |
| 工科数学分析 | ChangWinde/SouthEastUniversity | 计软智 | 数学 | 迁移到目标分类 | 课程名与内容属于数学基础课程（数学学院） |
| 操作系统 | ChangWinde/SouthEastUniversity | 计软智 | 计软智 | 并入既有课程 | 与既有内部课程同名；并入既有课程目录，不新增站点卡片 |
| 操作系统 | open-courseware-cn/seu-cs-courseware | 计软智 | 计软智 | 并入既有课程 | 与既有内部课程同名；并入既有课程目录，不新增站点卡片 |
| 数字图像处理 | Kamichanw/SEU-Course-Homework | 计软智 | 电子与信息 | 迁移到目标分类 | 课程名与内容属于电子、通信或信息类课程 |
| 数据库 | ChangWinde/SouthEastUniversity | 计软智 | 计软智 | 保持原分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 数据库 | open-courseware-cn/seu-cs-courseware | 计软智 | 计软智 | 保持原分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 数据结构 | ChangWinde/SouthEastUniversity | 计软智 | 计软智 | 并入既有课程 | 与既有内部课程同名；并入既有课程目录，不新增站点卡片 |
| 数据结构 | Kamichanw/SEU-Course-Homework | 计软智 | 计软智 | 并入既有课程 | 与既有内部课程同名；并入既有课程目录，不新增站点卡片 |
| 数据结构 | TartyKisser/SEU-AI_Labwork | 计软智 | 计软智 | 并入既有课程 | 与既有内部课程同名；并入既有课程目录，不新增站点卡片 |
| 数据结构 | open-courseware-cn/seu-cs-courseware | 计软智 | 计软智 | 并入既有课程 | 与既有内部课程同名；并入既有课程目录，不新增站点卡片 |
| 数据结构算法实践 | TartyKisser/SEU-AI_Labwork | 计软智 | 计软智 | 保持原分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 无线网络安全 | ChangWinde/SouthEastUniversity | 计软智 | 网安 | 迁移到目标分类 | 课程名与内容属于网络空间安全类课程 |
| 机器学习 | Kamichanw/SEU-Course-Homework | 计软智 | 计软智 | 保持原分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 机器学习 | TartyKisser/SEU-AI_Labwork | 计软智 | 计软智 | 保持原分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 机器学习专题实践 | Kamichanw/SEU-Course-Homework | 计软智 | 计软智 | 保持原分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 概率论 | ChangWinde/SouthEastUniversity | 计软智 | 数学 | 并入既有课程 | 与既有内部课程同名；并入既有课程目录，不新增站点卡片 |
| 模式识别 | Kamichanw/SEU-Course-Homework | 计软智 | 计软智 | 保持原分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 模式识别 | TartyKisser/SEU-AI_Labwork | 计软智 | 计软智 | 保持原分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| ChangWinde毕业设计 | ChangWinde/SouthEastUniversity | 计软智 | 计软智 | 未修正 | 归属不确定，保留原分类；未新建或合并目录 |
| 毛概 | ChangWinde/SouthEastUniversity | 计软智 | 马院 | 并入既有课程 | 与既有内部课程同名；并入既有课程目录，不新增站点卡片 |
| 毛概 | TartyKisser/SEU-AI_Labwork | 计软智 | 马院 | 并入既有课程 | 与既有内部课程同名；并入既有课程目录，不新增站点卡片 |
| 知识工程 | Kamichanw/SEU-Course-Homework | 计软智 | 计软智 | 保持原分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 知识工程 | TartyKisser/SEU-AI_Labwork | 计软智 | 计软智 | 保持原分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 知识工程专题实践 | Kamichanw/SEU-Course-Homework | 计软智 | 计软智 | 保持原分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 知识工程专题实践 | TartyKisser/SEU-AI_Labwork | 计软智 | 计软智 | 保持原分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 程序设计 | Kamichanw/SEU-Course-Homework | 计软智 | 计软智 | 保持原分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 算法设计与分析 | Kamichanw/SEU-Course-Homework | 计软智 | 计软智 | 保持原分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 编译原理 | ChangWinde/SouthEastUniversity | 计软智 | 计软智 | 保持原分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 编译原理 | Kamichanw/SEU-Course-Homework | 计软智 | 计软智 | 保持原分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 编译原理 | open-courseware-cn/seu-cs-courseware | 计软智 | 计软智 | 保持原分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 自动规划 | TartyKisser/SEU-AI_Labwork | 计软智 | 计软智 | 保持原分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 自然语言处理 | TartyKisser/SEU-AI_Labwork | 计软智 | 计软智 | 保持原分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 英语 | ChangWinde/SouthEastUniversity | 计软智 | 外国语 | 迁移到目标分类 | 课程名与内容属于英语课程 |
| 计算机IO系统 | open-courseware-cn/seu-cs-courseware | 计软智 | 计软智 | 保持原分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 计算机图形学 | KevinZhou6/Computer-Graphics | 计软智 | 计软智 | 保持原分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 计算机图形学 | z0gSh1u/typed-webgl | 计软智 | 计软智 | 保持原分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 计算机应用设计 | ChangWinde/SouthEastUniversity | 计软智 | 计软智 | 保持原分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 计算机系统导论-09J | Kamichanw/SEU-Course-Homework | 计软智 | 计软智 | 保持原分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 计算机组成原理 | ChangWinde/SouthEastUniversity | 计软智 | 计软智 | 并入既有课程 | 与既有内部课程同名；并入既有课程目录，不新增站点卡片 |
| 计算机组成原理 | Kamichanw/SEU-Course-Homework | 计软智 | 计软智 | 并入既有课程 | 与既有内部课程同名；并入既有课程目录，不新增站点卡片 |
| 计算机组成原理 | TartyKisser/SEU-AI_Labwork | 计软智 | 计软智 | 并入既有课程 | 与既有内部课程同名；并入既有课程目录，不新增站点卡片 |
| 计算机组成原理实践 | Kamichanw/SEU-Course-Homework | 计软智 | 计软智 | 保持原分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 计算机网络 | ChangWinde/SouthEastUniversity | 计软智 | 计软智 | 并入既有课程 | 与既有内部课程同名；并入既有课程目录，不新增站点卡片 |
| 计算机网络 | Kamichanw/SEU-Course-Homework | 计软智 | 计软智 | 并入既有课程 | 与既有内部课程同名；并入既有课程目录，不新增站点卡片 |
| 计算机网络 | open-courseware-cn/seu-cs-courseware | 计软智 | 计软智 | 并入既有课程 | 与既有内部课程同名；并入既有课程目录，不新增站点卡片 |
| 计算机网络及应用 | Kamichanw/SEU-Course-Homework | 计软智 | 计软智 | 保持原分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 计算机视觉 | Kamichanw/SEU-Course-Homework | 计软智 | 计软智 | 保持原分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 计算机视觉 | TartyKisser/SEU-AI_Labwork | 计软智 | 计软智 | 保持原分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 软件体系结构 | ChangWinde/SouthEastUniversity | 计软智 | 计软智 | 保持原分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 软件工程 | ChangWinde/SouthEastUniversity | 计软智 | 计软智 | 并入既有课程 | 与既有内部课程同名；并入既有课程目录，不新增站点卡片 |
| 软件工程导论 | open-courseware-cn/seu-cs-courseware | 计软智 | 计软智 | 保持原分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 软件测试 | ChangWinde/SouthEastUniversity | 计软智 | 计软智 | 保持原分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 软件测试 | open-courseware-cn/seu-cs-courseware | 计软智 | 计软智 | 保持原分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 软件系统设计 | open-courseware-cn/seu-cs-courseware | 计软智 | 计软智 | 保持原分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 软件项目管理与实践 | ChangWinde/SouthEastUniversity | 计软智 | 计软智 | 保持原分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 通信电子电路 | ChangWinde/SouthEastUniversity | 计软智 | 电子与信息 | 迁移到目标分类 | 课程名与内容属于电子、通信或信息类课程 |
| 项目管理 | open-courseware-cn/seu-cs-courseware | 计软智 | 计软智 | 保持原分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 领导力素养 | TartyKisser/SEU-AI_Labwork | 计软智 | 通识 | 迁移到目标分类 | 课程名/来源属于通识、就业、领导力或 MOOC 类课程 |
| 高等数学 | ChangWinde/SouthEastUniversity | 计软智 | 数学 | 并入既有课程 | 与既有内部课程同名；并入既有课程目录，不新增站点卡片 |
| 高级数据结构 | ChangWinde/SouthEastUniversity | 计软智 | 计软智 | 保持原分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 高级数据结构 | open-courseware-cn/seu-cs-courseware | 计软智 | 计软智 | 保持原分类 | 课程名与内容属于计算机、软件或人工智能课程 |
| 半导体器件物理 | taro3y6947/Integrated-Circuit-Academy-review-database | 集成电路 | 集成电路 | 保持原分类 | 课程名与内容属于集成电路类课程 |
| 射频集成电路设计 | taro3y6947/Integrated-Circuit-Academy-review-database | 集成电路 | 集成电路 | 保持原分类 | 课程名与内容属于集成电路类课程 |
| 嵌入式 | taro3y6947/Integrated-Circuit-Academy-review-database | 集成电路 | 电子与信息 | 迁移到目标分类 | 课程名与内容属于电子、通信或信息类课程 |
| 政治中特相关 | taro3y6947/Integrated-Circuit-Academy-review-database | 集成电路 | 马院 | 迁移到目标分类 | 课程名与内容属于思想政治理论课程 |
| 数值分析 | taro3y6947/Integrated-Circuit-Academy-review-database | 集成电路 | 数学 | 迁移到目标分类 | 课程名与内容属于数学基础课程（数学学院） |
| 数字集成电路EDA技术 | taro3y6947/Integrated-Circuit-Academy-review-database | 集成电路 | 集成电路 | 保持原分类 | 课程名与内容属于集成电路类课程 |
| 数字集成电路设计 | taro3y6947/Integrated-Circuit-Academy-review-database | 集成电路 | 电子与信息 | 并入既有课程 | 与既有内部课程同名；并入既有课程目录，不新增站点卡片 |
| 模拟集成电路EDA技术 | taro3y6947/Integrated-Circuit-Academy-review-database | 集成电路 | 集成电路 | 保持原分类 | 课程名与内容属于集成电路类课程 |
| 模拟集成电路设计 | taro3y6947/Integrated-Circuit-Academy-review-database | 集成电路 | 集成电路 | 保持原分类 | 课程名与内容属于集成电路类课程 |
| 移动互联网应用 | taro3y6947/Integrated-Circuit-Academy-review-database | 集成电路 | 电子与信息 | 迁移到目标分类 | 课程名与内容属于电子、通信或信息类课程 |
| 英语 | taro3y6947/Integrated-Circuit-Academy-review-database | 集成电路 | 外国语 | 迁移到目标分类 | 课程名与内容属于英语课程 |
| 集成电路工艺 | taro3y6947/Integrated-Circuit-Academy-review-database | 集成电路 | 集成电路 | 保持原分类 | 课程名与内容属于集成电路类课程 |

## 归属不确定、未修改的条目

| 课程名 | 来源项目 | 当前分类 | 说明 |
| --- | --- | --- | --- |
| 优化方法 | JimmyChenkk/Southeast-University-School-of-Automation-and-Control-Science-course-resource | 自动化 | 课程名不足以确定单一授课学院；保留原分类，未新建或合并目录 |
| IT新技术讲座 | ChangWinde/SouthEastUniversity | 计软智 | 课程名不足以确定单一授课学院；保留原分类，未新建或合并目录 |
| ChangWinde毕业设计 | ChangWinde/SouthEastUniversity | 计软智 | 课程名不足以确定单一授课学院；保留原分类，未新建或合并目录 |

## 数据与文件

- 外部课程元数据：按目标分类保留在 `Course-Sharing/<分类>/<来源项目>/<课程名>.md`；同名既有课程并入 `Course-Sharing/<分类>/<课程名>/<课程名>.md`。
- `site/data.json` 已由现有 `build_site.py` 重建，卡片字段结构和渲染逻辑未改。
- `site/index.html`、`site/app.js`、`site/styles.css`、`build_site.py`、Pages workflow 未改。
