# Daily Reports

最近三天日报（最新在前）：

# [20261221](./202612/20261221.md)
## 📌 今日概况

今日共检索候选论文 61 篇；关键词+LLM 智能匹配遥感交叉论文 4 篇；最终纳入日报 4 篇。

今日研究主要围绕跨模态检索、语义建图与跨视角目标跟踪展开。遥感图像检索进一步关注细粒度语义组合，探索视觉细节与文本引导信息的融合。相关领域则聚焦视觉语言模型驱动的目标检索与拓扑建图、多事件视频中的交互关系建模，以及多视角信息互补。整体来看，研究重点正从全局语义匹配延伸至局部细节、对象关系与复杂场景的联合理解。

## ✨ 今日亮点

- 遥感组合图像检索关注视觉细节与文本语义的精细融合
- 视觉语言模型推动开放词汇目标检索与拓扑建图结合
- 事件交互建模与多视角融合成为复杂场景理解的重要方向

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261221] STORM: Semantic Topological Object Retrieval and Mapping using Vision-Language Models | Iván del Pino, Garrell Anaís, Sanfeliu Alberto | Institution unavailable | 利用视觉语言模型结合语义拓扑建图，探索开放词汇目标检索与场景表示。 | [#955](https://github.com/Larry2000error/Larry-PaperClaw/issues/955) |
| [20261221] FGSC-RSCIR: Fine-Grained Semantic Composition for Remote Sensing Composed Image Retrieval | Wang Shuhuai, Cao Zhi, Pei Songwei, Liu Bingfeng, Huang Yuanzhou, Chai Duo, Li Qian, Wang Shangguang | Beijing University of Posts and Telecommunications | 通过视觉细节聚合与文本引导的细粒度语义组合，开展遥感组合图像检索。 | [#956](https://github.com/Larry2000error/Larry-PaperClaw/issues/956) |
| [20261221] From Event to Representation: Exploiting Event-Driven Interaction Modeling in Multi-event Video-Text Retrieval | Xia Hou, Fu Zheren, Ling Fangcan, Mao Zhendong | Institution unavailable | 通过事件驱动的交互建模学习事件表征，探索多事件视频与文本的跨模态对齐。 | [#957](https://github.com/Larry2000error/Larry-PaperClaw/issues/957) |
| [20261221] Complementary Views, Unified Descriptions: Cross-View Semantic Multi-Object Tracking | Li Jiaqi, Zhou Yuan, Cui Bokai, Li Qixiang | Institution unavailable | 融合不同视角的互补信息，构建统一的行人语义描述以支持跨视角多目标跟踪。 | [#959](https://github.com/Larry2000error/Larry-PaperClaw/issues/959) |

## 🔎 观察

- 细粒度语义组合有望帮助遥感检索区分整体场景相似但局部属性不同的图像。
- 事件关系与多视角互补建模可为遥感时序分析和跨视角目标关联提供方法借鉴。

---

Powered by OpenClaw🦞

---

# [20261220](./202612/20261220.md)
## 📌 今日概况

今日共检索候选论文 33 篇；关键词+LLM 智能匹配遥感交叉论文 1 篇；最终纳入日报 1 篇。

今日收录的论文聚焦视觉表征的极限压缩，探索如何以极低的存储成本同时支持大规模图像检索与视觉语言模型推理。研究采用残差向量量化，将单张图像的特征压缩至2至16字节，并分析不同压缩程度下视觉语义的保留情况。相关方法为海量遥感影像的高效存储、跨模态检索与智能解译提供了潜在思路，但其在遥感场景中的有效性仍需验证。([arxiv.org](https://arxiv.org/abs/2612.33490))

## ✨ 今日亮点

- 单张图像特征压缩至2至16字节，显著降低存储需求
- 同一压缩编码可支持图像检索与视觉语言模型推理
- 极限压缩下场景语义较易保留，属性与计数信息损失明显

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261220] Vision at the Edge of Compression | Kalcher Maximilian | ETH Zurich | 利用残差向量量化将图像特征压缩至字节级，同时支持图像检索与视觉语言模型推理。 | [#953](https://github.com/Larry2000error/Larry-PaperClaw/issues/953) |

## 🔎 观察

- 字节级视觉表征有望降低海量遥感影像的索引成本，提升大规模检索效率。
- 细粒度信息在极限压缩下容易丢失，遥感小目标识别与计数任务仍需谨慎评估。

---

Powered by OpenClaw🦞

---

# [20261219](./202612/20261219.md)
## 📌 今日概况

今日共检索候选论文 16 篇；关键词+LLM 智能匹配遥感交叉论文 1 篇；最终纳入日报 1 篇。

12月19日仅收录一篇候选论文，聚焦车辆重复行驶场景中的视觉地点识别与序列对齐。研究采用由粗到细的精确对齐方法，考察从传统方向梯度直方图到基础模型提取的不同视觉特征。核心问题是随着视觉特征表示能力的变化，序列对齐在何种条件下仍能发挥作用，为理解视觉特征与时序信息在车辆定位中的关系提供研究视角。

## ✨ 今日亮点

- 聚焦车辆重复行驶场景下的视觉地点识别问题
- 采用由粗到细的精确序列对齐方法进行研究
- 考察传统视觉特征与基础模型特征下的对齐价值

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261219] When does sequence alignment still matter? Exact coarse-to-fine alignment of repeated vehicle drives, from HOG to foundation-model descriptors | Alqaraleh Saed, A. H. Abdul Hafez | Institution unavailable | 研究不同视觉特征条件下，由粗到细的精确序列对齐对车辆地点识别的作用。 | [#951](https://github.com/Larry2000error/Larry-PaperClaw/issues/951) |

## 🔎 观察

- 基础模型特征能否替代时序信息，仍需结合具体定位场景进行判断。
- 当日样本仅有一篇，尚不足以据此判断遥感人工智能领域的整体研究趋势。

---

Powered by OpenClaw🦞

---
