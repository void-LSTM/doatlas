<p align="center">
  <img src="assets/logo-doatlas.png" alt="DoAtlas" height="120"/>
  &nbsp;&nbsp;&nbsp;&nbsp;
  <img src="assets/logo-mbzuai.png" alt="MBZUAI" height="64"/>
</p>

<h1 align="center">DoAtlas</h1>

<p align="center"><b>自我递归进化的生物基座</b><br/>以文献构建的基础因果网络为起点，DoAtlas 在深度表型人群队列中自主发现新的医学关系，并用这些发现逐轮更新网络。</p>

<p align="center">
  📃 <a href="https://arxiv.org/abs/2609.35107" target="_blank">技术报告（arXiv）</a> ·
  🤗 <a href="https://huggingface.co/datasets/DoAtlas/doatlas-literature-network" target="_blank">基础网络</a> ·
  🤗 <a href="https://huggingface.co/datasets/DoAtlas/doatlas-hpp-discoveries" target="_blank">发现结果</a> ·
  🗓️ <a href="discoveries/README_zh.md">每日发现</a> ·
  📊 <a href="docs/results_zh.md">按医学轴查看结果</a> ·
  🧭 <a href="docs/next-studies_zh.md">数据缺口与后续研究</a> ·
  📖 <a href="docs/manual_zh.md">用户手册</a> ·
  💻 <a href="examples/README_zh.md">示例</a>
</p>

<p align="center"><a href="./README.md">English</a></p>

<!-- generated:headline -->
<div align="center">
<table><tr><td align="center"><b>149,383</b><br/><sub>有向关系</sub></td><td align="center"><b>4,696,704</b><br/><sub>文献效应记录</sub></td><td align="center"><b>155,850</b><br/><sub>PubMed 文献</sub></td><td align="center"><b>34,215</b><br/><sub>已检验问题</sub></td><td align="center"><b>43</b><br/><sub>显著发现</sub></td></tr></table>
</div>
<!-- /generated:headline -->

## 📰 项目更新

<!-- generated:news -->
- **News** · `2026/12/21` · **[DoAtlas 识别出结直肠癌中的 ASCL2–E2F 候选调控网络](discoveries/ascl2-e2f1-e2f3-colorectal-cancer_zh.md)**  <br/>DoAtlas 在五组结直肠癌组织数据中发现，ASCL2、E2F1 和 ANKRD16 的表达两两呈正相关。在人结肠癌细胞系 LS174T 中，两组针对 ASCL2–WiNTRLINC1 反馈环的干预均伴随 E2F1 的 RNA 水平下降 45%–53%，E2F3 则上升 22%–39%。
- 🔥 **News**：`2026/12/07`：DoAtlas v1 发布：公开文献来源的基础因果网络，以及在 Human Phenotype Project（HPP）中迭代发现的部分医学结果；同时提供每日发现、按医学轴整理的结果，以及数据缺口与后续研究。
- **News**：`2026/12/07`：新模块：开启定向挖掘。现在开始挖掘调控网络和长链中介通路。
- **News**：`2026/12/06`：网络更新：队列检验更新了 1,840 个节点、2,489 条关系和 147 条通路；其中 843 条关系得到显著支持，472 条检验为阴性；发现 [41 个与已有结果不一致的问题](docs/inconsistent_zh.md)，将进一步展开分析并识别数据缺口。
- **News**：`2026/12/06`：进展汇总（截至 2026/12/06）：累计检验 34,215 个研究问题，得到 43 个显著发现，其中新颖医学发现 14 个。
- **News**：`2026/09/23`：基础因果网络（版本 1）定版，即纳入任何队列证据之前的文献基线。
<!-- /generated:news -->

## 🧬 今日发现

<!-- generated:discovery-of-the-day -->
> [!TIP]
> **🧬 第 45 天 · 结直肠癌**
>
> ### [结直肠癌 ASCL2 候选调控网络中，E2F1 与 E2F3 呈相反响应](discoveries/ascl2-e2f1-e2f3-colorectal-cancer_zh.md)
>
> DoAtlas 在五组结直肠癌组织数据中发现，ASCL2、E2F1 和 ANKRD16 的表达两两呈正相关。在人结肠癌细胞系 LS174T 中，针对 ASCL2–WiNTRLINC1 反馈环的两组干预呈现相同的分化模式。与各自的对照相比，E2F1 的 RNA 水平下降了 45%–53%，同一家族的 E2F3 则上升了 22%–39%。
>
> **E2F1 ↓ 45%–53% · E2F3 ↑ 22%–39%** · [查看全部每日发现 →](discoveries/README_zh.md)
<!-- /generated:discovery-of-the-day -->

## 📖 简介

### 基础因果网络

DoAtlas 因果网络是一张有向图（directed graph）：节点是生物医学领域的暴露与结局概念，每条关系都连接到从 PubMed 收录论文中提取的结构化证据。用户可以据此追溯证据来源、探索潜在机制，并识别文献中的证据空白与分歧。

**主要特点**

- 收录 149,383 条有向关系、98,182 个图节点、93,566 个规范概念节点，以及来自 155,850 个 PubMed ID 的 4,696,704 条效应记录（effect records）。证据索引覆盖 2,652,393 对暴露与结局概念，保留其方向。
- 每条效应记录均可通过 PubMed ID（`pmid`）追溯至原始论文。
- 研究设计（study design）涵盖随机对照试验（RCT）、队列研究（cohort study）、孟德尔随机化（Mendelian randomization, MR）和横断面研究（cross-sectional study）。
- 效应记录保留质量控制（QC）状态和标记，分别存于 `qc_status` 和 `qc_flags`。
- 图中共有 278,121 条链接，将有向关系与相应的效应记录相连。
- 数据按 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 许可发布。

<details>
<summary><b>基础网络的数据结构</b></summary>

```mermaid
flowchart LR
    C[Canonical concepts] -->|member IDs| N[Graph nodes]
    N -->|source and target| R[Directed relations]
    R -->|relation ID| L[Relation evidence links]
    L -->|evidence ID| E[Literature effect records]
    E -->|source and target IDs| P[Evidence pair index]
    R -.->|same directed pair when indexed| P
```

</details>

<div align="center"><img src="assets/evidence-by-design.svg" width="80%"/></div>

### 发现结果

<!-- generated:intro-results -->
DoAtlas 根据文献网络中的规律和证据空白提出问题，在 HPP 的安全研究环境中进行分析，只导出汇总结果，并与已有文献对照。本发布版覆盖 34,215 个已检验问题，包含来自 46 次汇总导出的 69,107 条分析记录：843 个显著，479 个提示性，4,061 个因数据缺口或其他原因无法估计。
<!-- /generated:intro-results -->

## 🌍 数据规模与分布

<!-- generated:data-scale -->
DoAtlas 的数据覆盖 **44** 个国家和地区，累计分析人数 **960,674**，涵盖 **26** 种数据模态和 **5** 个组学层。HPP 提供深度表型与多组学数据，公开数据集用于扩展与复现。

<p align="center"><a href="https://void-lstm.github.io/doatlas/data-map.html"><img src="assets/data-map_zh.svg" width="100%" alt="数据分布地图"/></a></p>

<p align="center"><a href="https://void-lstm.github.io/doatlas/data-map.html"><b>🌍 打开交互地图</b></a>：将鼠标移到国家上，查看该国的分析人数、数据模态和组学。</p>

| 身体系统 | 数据模态 |
| --- | --- |
| **心血管** | 🩺 血压<sup>HPP · 公开数据</sup>　💓 心电图<sup>HPP · 公开数据</sup>　〰️ 动脉硬化与脉搏波速度<sup>HPP · 公开数据</sup>　👁️ 视网膜微血管<sup>HPP · 公开数据</sup>　🫀 心脏结构与心脏事件<sup>公开数据</sup> |
| **代谢** | 📈 连续血糖监测<sup>HPP · 公开数据</sup>　🍬 血糖与胰岛素<sup>HPP · 公开数据</sup>　🧈 血脂<sup>HPP · 公开数据</sup> |
| **组学** | 🧬 基因组<sup>HPP</sup>　⚗️ NMR 代谢组<sup>HPP</sup>　🧪 血清脂质组<sup>HPP</sup>　🦠 肠道菌群<sup>HPP</sup>　😁 口腔菌群<sup>HPP</sup> |
| **肝脏** | 🔊 肝脏超声<sup>HPP · 公开数据</sup>　🧫 肝功能<sup>HPP · 公开数据</sup> |
| **体成分与运动** | 📏 人体测量<sup>HPP · 公开数据</sup>　🦴 DXA 体成分与骨密度<sup>HPP · 公开数据</sup>　💪 握力与体能<sup>HPP · 公开数据</sup> |
| **血液、肾脏与内分泌** | 🩸 血常规<sup>HPP · 公开数据</sup>　🔥 炎症标志物<sup>HPP · 公开数据</sup>　🫘 肾功能<sup>HPP · 公开数据</sup>　⚖️ 激素<sup>HPP · 公开数据</sup> |
| **睡眠、生活方式与病史** | 😴 家庭睡眠监测<sup>HPP · 公开数据</sup>　🥗 饮食与生活方式<sup>HPP · 公开数据</sup>　💊 用药<sup>HPP · 公开数据</sup>　📋 疾病诊断与病史<sup>HPP · 公开数据</sup> |
| **公开数据中的其他系统** | 🫁 肺功能与呼吸<sup>公开数据</sup>　🧠 认知与精神健康<sup>公开数据</sup>　🤰 妊娠与生殖<sup>公开数据</sup>　🎗️ 肿瘤<sup>公开数据</sup>　⏳ 随访与死亡<sup>公开数据</sup> |

台湾、香港和澳门计入中国；分析人数为各数据集最大分析人数之和，同一人可能被重复计入。
<!-- /generated:data-scale -->

## 📊 按医学轴查看结果

<!-- generated:axis-summary -->
| 医学轴 | 显著 | 提示性 | 与已有结果不一致 | 阴性 | 已检验 |
| --- | ---: | ---: | ---: | ---: | ---: |
| [菌群–宿主轴](docs/results_zh.md#axis-microbiome-host) | 36 | 16 | 1 | 70 | 3,750 |
| [睡眠–心血管代谢轴](docs/results_zh.md#axis-sleep-cardiometabolic) | 57 | 19 | 1 | 66 | 3,472 |
| [代谢–肝脏轴](docs/results_zh.md#axis-metabolic-liver) | 699 | 124 | 7 | 330 | 3,955 |
| [心血管–代谢轴](docs/results_zh.md#axis-cardiometabolic-vascular) | 14 | 121 | 10 | 1 | 4,072 |
| [脂质–血糖轴](docs/results_zh.md#axis-lipid-glucose) | 22 | 79 | 2 | 1 | 1,661 |
| [血糖调控](docs/results_zh.md#axis-glucose-regulation) | 5 | 11 | 3 | 0 | 1,867 |
| [体成分、骨骼与肌肉](docs/results_zh.md#axis-body-composition) | 8 | 58 | 13 | 4 | 4,428 |
| [脂质代谢](docs/results_zh.md#axis-lipid-metabolism) | 1 | 30 | 3 | 0 | 2,389 |
| [血液与炎症](docs/results_zh.md#axis-blood-inflammation) | 1 | 13 | 1 | 0 | 3,680 |
| [肾脏与内分泌](docs/results_zh.md#axis-kidney-hormones) | 0 | 4 | 0 | 0 | 1,417 |
| [疾病诊断](docs/results_zh.md#axis-diagnosed-conditions) | 0 | 4 | 0 | 0 | 2,420 |
| [其他](docs/results_zh.md#axis-other) | 0 | 0 | 0 | 0 | 1,104 |
| **合计** | **843** | **479** | **41** | **472** | **34,215** |

所有结果均为观察性数据中的校正关联。时序设计能增强证据，但不能证明因果关系。 各类别的定义、全部显著、提示性、不一致和阴性结果见[按医学轴查看结果](docs/results_zh.md)。
<!-- /generated:axis-summary -->

## 🗓️ 每日发现

<!-- generated:daily-list -->
| 日期 | 发现 | 医学轴 | 关键结果 |
| --- | --- | --- | --- |
| **第 45 天** | [结直肠癌 ASCL2 候选调控网络中，E2F1 与 E2F3 呈相反响应](discoveries/ascl2-e2f1-e2f3-colorectal-cancer_zh.md) | 结直肠癌 | E2F1 ↓ 45%–53% · E2F3 ↑ 22%–39% |
| **第 44 天** | [DoAtlas 识别出结直肠癌间质中的 TMEM200B 四基因共表达模块](discoveries/tmem200b-colorectal-stroma_zh.md) | 肿瘤间质 | 5 组肿瘤组织数据 · 3 组单细胞数据 |
| **第 43 天** | [DoAtlas 识别出乳腺癌中与 MKL1 活性相关的三基因模块](discoveries/mkl1-adirf-emp2-gamt-breast-cancer_zh.md) | 乳腺癌 | RNA ↓ 52%–70% · 核糖体足迹 ↓ 62%–88% |
| **第 42 天** | [三种血清脂质与血糖波动、肝脂肪呈现两种相反的关联模式](discoveries/lipids-glucose-excursions-and-liver-fat_zh.md) | 脂质、血糖与肝脏 | 4 对正相关，2 对负相关 |
| **第 41 天** | [腹型区域和内脏脂肪较多者 CGM 血糖变异性（MODD、SD）略大](discoveries/more-android-and-visceral-fat-goes-with-slightly-greater-cgm_zh.md) | 血糖调控 | 偏相关系数 0.06548（q = 0.00155） |
| **第 40 天** | [降压药、贝特类药物和降尿酸药使用者超声肝脏脂肪略多，补充剂使用者略少](discoveries/users-of-antihypertensives-fibrates-and-urate-lowering-drugs_zh.md) | 代谢–肝脏轴 | 偏相关系数 0.05135（q = 3.8e-4） |
| **第 39 天** | [血清磷脂酰丝氨酸 44:7 和 39:1 较高者 BMI 较低，主要见于脂质与 BMI 测量时间接近时](discoveries/higher-serum-phosphatidylserine-44-7-and-39-1-go-with-lower_zh.md) | 体成分、骨骼与肌肉 | 偏相关系数 -0.1116（q = 2.236e-6） |
| **第 38 天** | [心电图（ECG）电轴左偏、QTc 和 P 波延长、QT 缩短与超声肝脏脂肪增多相关](discoveries/leftward-ecg-axes-longer-qtc-and-p-wave-and-shorter-qt-go_zh.md) | 代谢–肝脏轴 | 偏相关系数 -0.09698（q = 1.375e-11） |
| **第 37 天** | [NMR 测定的富含甘油三酯脂蛋白与略高的 CGM 平均血糖相关](discoveries/nmr-triglyceride-rich-lipoproteins-go-with-slightly-higher_zh.md) | 脂质–血糖轴 | 偏相关系数 0.1044（q = 0.004882） |
| **第 36 天** | [劳力性症状和腹部症状与超声肝脏脂肪较多相关，兴趣丧失期与肝脏脂肪较少相关](discoveries/exertional-and-abdominal-symptoms-go-with-more-liver-fat-on_zh.md) | 代谢–肝脏轴 | 偏相关系数 0.07302（q = 5.455e-6） |
| **第 35 天** | [体脂较多、体重较高者大腿–踝部脉搏波速度较高](discoveries/more-body-fat-and-higher-weight-go-with-higher-thigh-ankle_zh.md) | 心血管–代谢轴 | 偏相关系数 0.1579（q = 1.548e-5） |
| **第 34 天** | [碱性磷酸酶较高和白蛋白较低与肝脏超声衰减系数较高相关](discoveries/higher-alkaline-phosphatase-and-lower-albumin-go-with-a_zh.md) | 代谢–肝脏轴 | 偏相关系数 0.1058（q = 5.548e-10） |
| **第 33 天** | [血清 TG 51:3 较高者红细胞计数略高](discoveries/higher-serum-tg-51-3-goes-with-a-slightly-higher-red-blood_zh.md) | 血液与炎症 | 偏相关系数 0.1492（q = 4.817e-8） |
| **第 32 天** | [VLDL 颗粒较大及 HDL、LDL 脂质组成改变与超声所示肝脏脂肪较多相关](discoveries/larger-vldl-and-shifts-in-hdl-and-ldl-lipid-composition-go_zh.md) | 代谢–肝脏轴 | 偏相关系数 0.2545（q = 5.499e-15） |

[查看全部 18 个每日发现 →](discoveries/README_zh.md)

另有 26 个显著发现重现了已确立的生物学，见[已知生物学的重现](discoveries/README_zh.md#known-biology-recovered)；3 个与已发表研究方向不一致或相反，见[每日发现](discoveries/README_zh.md)。
<!-- /generated:daily-list -->

## 🤝 开放课题：邀请共同证实

<!-- generated:open-problems -->
以下关联已显示出意义，但参与分析的人数不足以证实。我们把它们作为开放课题提出，邀请拥有相关队列或数据的研究者一起证实。“证实所需人数”是在双侧 α = 0.001、80% 把握度下，根据观察到的偏相关系数粗略估算的样本量。

| 课题 | 医学轴 | 现有证据 | 证实所需人数 |
| --- | --- | --- | ---: |
| 糖蛋白乙酰基信号（GlycA，NMR 代谢组学） → 血尿素 | 肾脏与内分泌 | 偏相关系数 0.4829，p = 7.757e-4，n = 47 | 67 |
| 大型低密度脂蛋白（LDL）颗粒浓度（NMR 代谢组学） → 糖化血红蛋白 | 脂质–血糖轴 | 偏相关系数 0.4467，p = 6.309e-4，n = 57 | 79 |
| 超大型高密度脂蛋白（HDL）中的游离胆固醇（NMR 代谢组学） → 血细胞比容（HCT） | 血液与炎症 | 偏相关系数 -0.4179，p = 0.008111，n = 41 | 92 |
| 高密度脂蛋白（HDL）平均颗粒直径（NMR 代谢组学） → 血小板计数（PLT） | 血液与炎症 | 偏相关系数 -0.4174，p = 0.001119，n = 60 | 92 |
| 血清尿酸 → 大腿–踝部脉搏波速度（PWV） | 心血管–代谢轴 | 偏相关系数 -0.377，p = 0.02891，n = 54 | 128 |
| 静息心电图（ECG）心率 → 丙氨酸氨基转移酶（ALT） | 代谢–肝脏轴 | 偏相关系数 0.3055，p = 0.03038，n = 73 | 192 |
| 磷脂酰胆碱醚（PC-O）34:0（血清脂质组学） → 高密度脂蛋白胆固醇（HDL-C） | 脂质代谢 | 偏相关系数 0.3053，p = 1.883e-4，n = 147 | 177 |
| 二酰甘油（DAG）36:2（血清脂质组学） → 高密度脂蛋白胆固醇（HDL-C） | 脂质代谢 | 偏相关系数 -0.3042，p = 5.492e-5，n = 172 | 178 |

全部 479 个提示性结果及所需数据见[数据缺口与后续研究](docs/next-studies_zh.md#suggestive)。愿意合作请提交 [Issue](https://github.com/void-LSTM/doatlas/issues) 或联系我们。
<!-- /generated:open-problems -->

## 🧭 数据缺口与后续研究

<!-- generated:gaps-short -->
| 缺口 | 问题数 | 如何弥补 |
| --- | ---: | --- |
| 数据缺口：同一批参与者未同时测量这两项 | 228 | 在同一批参与者中同时测量两项，或寻找同时测量了两项的队列。 |
| 数据缺口：变异或病例过少 | 3,094 | 扩大样本或采用富集样本，如疾病队列或病例–对照队列。 |
| 数据缺口：样本量不足以支撑校正模型 | 107 | 增加参与者，或缩小校正变量集合。 |
| 数据缺口：缺少测量时间或随访 | 56 | 有日期记录的重复访视与随访。 |
| 数据缺口：估计值所依据的参与者少于 10 人，按披露规则未导出 | 465 | 扩大样本或采用富集样本，如疾病队列或病例–对照队列。 |
| 未返回可用结果 | 111 | 重新运行分析。 |
| **合计** | **4,061** |  |

缺少同时测量的组合、提示性结果所需的样本量和候选验证队列见[数据缺口与后续研究](docs/next-studies_zh.md)。
<!-- /generated:gaps-short -->

## 📦 数据下载

<!-- generated:downloads -->
| 版本 | 内容 | 下载 | 大小 | 许可证 |
| --- | --- | --- | ---: | --- |
| v1 | 文献来源的基础因果网络 | [Hugging Face](https://huggingface.co/datasets/DoAtlas/doatlas-literature-network) | 1,026.4 MB | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| v2 | HPP 汇总分析结果和发现 | [Hugging Face](https://huggingface.co/datasets/DoAtlas/doatlas-hpp-discoveries) | 10.3 MB | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
<!-- /generated:downloads -->

文件大小以十进制 MB 计，发布版总大小包含文档和元数据。

<details>
<summary><b>基础因果网络文件</b></summary>

| 文件 | 每行对应 | 行数 | 大小 |
| --- | --- | ---: | ---: |
| `relations.parquet` | 一条有向图关系 | 149,383 | 30.4 MB |
| `nodes.parquet` | 一个图节点 | 98,182 | 3.2 MB |
| `canonical_nodes.parquet` | 一个规范概念节点 | 93,566 | 4.4 MB |
| `evidence.parquet` | 一条文献效应记录 | 4,696,704 | 740.6 MB |
| `evidence_pairs.parquet` | 一对有向的暴露与结局概念 | 2,652,393 | 242.0 MB |
| `relation_evidence.parquet` | 一条从图关系指向效应记录的链接 | 278,121 | 5.8 MB |

</details>

<details>
<summary><b>发现结果文件</b></summary>

<!-- generated:results-files -->
| 文件 | 每行对应 | 行数 | 大小 |
| --- | --- | ---: | ---: |
| `significant.parquet` | 显著结果及其主要估计值 | 843 | 0.1 MB |
| `questions.parquet` | 已检验问题，及其结果类别和主要估计值 | 34,215 | 2.7 MB |
| `findings.parquet` | 归纳相关问题的发现 | 773 | <0.1 MB |
| `analyses.parquet` | 对一个问题的分析（主分析或敏感性分析） | 69,107 | 3.3 MB |
| `estimates.parquet` | 分析中的一个估计值 | 82,028 | 3.2 MB |
| `concepts.parquet` | 测量概念 | 2,531 | 0.1 MB |
<!-- /generated:results-files -->

</details>

## 🚀 快速开始

克隆仓库后，在仓库根目录运行其余命令。下载命令会输出发布文件的缓存路径。如果本地已有 Parquet 文件，请将 `DOATLAS_NETWORK_DIR` 设为这些文件所在的目录。

```sh
git clone https://github.com/void-LSTM/doatlas
cd doatlas
python -m pip install -r examples/requirements.txt
export DOATLAS_NETWORK_DIR="$(hf download DoAtlas/doatlas-literature-network --repo-type dataset --include '*.parquet')"
```

按节点 ID 查询由年龄指向全因死亡的有向关系。

```python
import pyarrow.parquet as pq
from examples._load import network_dir

root = network_dir()
filters = [("source_node_id", "=", "concept:age"),
           ("target_node_id", "=", "concept:all cause mortality")]
columns = ["source_label", "target_label", "relation_id", "equation_type",
           "effect_record_count", "pair_paper_count"]
rows = pq.read_table(root / "relations.parquet", columns=columns, filters=filters)
print(rows.to_pandas().to_string(index=False))
```

```text
source_label        target_label     relation_id equation_type  effect_record_count  pair_paper_count
         age all cause mortality ie_0577a1fd812a            E2                    1               637
         age all cause mortality ie_a19890f943c0            E2                    1               637
         age all cause mortality ie_a95eeba10e9c            E2                    1               637
         age all cause mortality ie_aa72d6a7d94b            E2                    2               637
```

同一概念对可以对应多条图关系，每条关系由独立的 `relation_id` 标识。效应记录数按关系统计，论文数按概念对汇总，因此同一概念对的多行结果会显示相同的论文数。

## 🧩 应用场景

| 应用 | 可回答的问题 | 指南 |
| --- | --- | --- |
| 文献证据检索 | 哪些论文和效应估计支持某一暴露与结局之间的关系？ | [指南](docs/applications_zh.md#look-up-evidence-for-a-pair) |
| 概念邻域 | 哪些概念指向当前概念，当前概念又指向哪些概念？ | [指南](docs/applications_zh.md#browse-a-concept-neighbourhood) |
| 候选中介路径 | 哪些中间概念可能连接暴露与结局？ | [指南](docs/applications_zh.md#find-candidate-mediating-pathways) |
| 候选混杂因素 | 哪些概念可能是暴露与结局的共同原因？ | [指南](docs/applications_zh.md#find-candidate-confounders) |
| 证据空白与冲突 | 哪些文献报告的效应方向存在分歧？哪些关系仅有横断面研究支持？ | [指南](docs/applications_zh.md#find-evidence-gaps-and-conflicts) |
| 队列结果的三角互证（triangulation） | 在测量方式和研究人群相近的情况下，本队列的效应估计与已发表结果有何异同？ | [指南](docs/applications_zh.md#triangulate-your-cohorts-results) |
| 面向机器学习的知识图谱 | 如何导出并划分边列表，减少数据泄漏？ | [指南](docs/applications_zh.md#build-a-knowledge-graph-for-machine-learning) |

## 📚 文档

- [每日发现](discoveries/README_zh.md)
- [按医学轴查看结果](docs/results_zh.md)
- [数据缺口与后续研究](docs/next-studies_zh.md)
- [用户手册](docs/manual_zh.md)
- [应用指南](docs/applications_zh.md)
- [可运行示例](examples/README_zh.md)
- [`CITATION.cff`（英文）](CITATION.cff)

## 🔓 开放范围

开放内容包括文献来源的基础因果网络、HPP 发现结果的汇总数据、文档和示例代码。DoAtlas 发现引擎未开源。

## 🙏 致谢

感谢 Human Phenotype Project（HPP）团队，感谢 Eran Segal 教授和 Hagai Rossman 教授为本工作提供 HPP 数据基础与数据指导。

## 📝 引用

请引用技术报告和所用数据集。使用文献中的效应估计时，请按 PMID 引用原始论文。

```bibtex
@misc{li2026doatlas,
  title={{DoAtlas-2}: A Foundation for Self-Evolving Causal Biomedical Discovery},
  author={Li, Yulong and Xia, Rong and Zhang, Yuxuan and Chen, Jianxu and Liu, Xiwei and Xue, Haochen and Li, Maosheng and Liu, Yuhang and Yuan, Yibo and Xie, Yutong and Li, Chong and Su, Jionglong and Rossman, Hagai and Segal, Eran and Razzak, Imran},
  year={2026},
  archivePrefix={arXiv},
  eprint={2609.35107},
  doi={10.48550/arXiv.2609.35107}
}

@misc{doatlas2026network,
  title={DoAtlas literature-derived base causal network (version 1)},
  author={Li, Yulong and Xia, Rong and Zhang, Yuxuan and Chen, Jianxu and Liu, Xiwei and Xue, Haochen and Li, Maosheng and Liu, Yuhang and Yuan, Yibo and Xie, Yutong and Li, Chong and Su, Jionglong and Rossman, Hagai and Segal, Eran and Razzak, Imran},
  year={2026},
  url={https://huggingface.co/datasets/DoAtlas/doatlas-literature-network}
}

@misc{doatlas2026hppresults,
  title={DoAtlas HPP discovery results (version 1)},
  author={Li, Yulong and Xia, Rong and Zhang, Yuxuan and Chen, Jianxu and Liu, Xiwei and Xue, Haochen and Li, Maosheng and Liu, Yuhang and Yuan, Yibo and Xie, Yutong and Li, Chong and Su, Jionglong and Rossman, Hagai and Segal, Eran and Razzak, Imran},
  year={2026},
  url={https://huggingface.co/datasets/DoAtlas/doatlas-hpp-discoveries}
}
```

## ⚖️ 许可证

示例代码采用 [MIT 许可证（英文）](LICENSE)。两个数据集均按 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 许可发布。

## ✉️ 联系我们

CONTACT
