# Daily Reports

最近三天日报（最新在前）：

# [20261221](./202612/20261221.md)
## 📌 今日概况

今日共检索候选论文 61 篇；关键词+LLM 智能匹配遥感交叉论文 3 篇；最终纳入日报 3 篇。

今日候选论文聚焦多模态检索与语义表示学习，研究涵盖遥感图像组合检索、开放词汇目标检索与拓扑建图，以及多事件视频文本检索。其中，遥感方向关注视觉细节与文本引导信息的细粒度融合，其他研究则分别探索空间拓扑关系和事件间交互的建模方法。整体来看，如何利用结构化语义信息改善跨模态匹配，是本期研究的共同关注点。

## ✨ 今日亮点

- 遥感组合图像检索聚焦视觉细节与文本语义的精细融合
- 视觉语言模型结合拓扑建图，探索开放词汇目标检索
- 多事件视频文本检索引入事件驱动的交互建模机制

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261221] STORM: Semantic Topological Object Retrieval and Mapping using Vision-Language Models | Iván del Pino, Garrell Anaís, Sanfeliu Alberto | Institution unavailable | 利用视觉语言模型开展开放词汇目标检索与语义拓扑建图研究。 | [#955](https://github.com/Larry2000error/Larry-PaperClaw/issues/955) |
| [20261221] FGSC-RSCIR: Fine-Grained Semantic Composition for Remote Sensing Composed Image Retrieval | Wang Shuhuai, Cao Zhi, Pei Songwei, Liu Bingfeng, Huang Yuanzhou, Chai Duo, Li Qian, Wang Shangguang | Beijing University of Posts and Telecommunications | 通过视觉细节聚合与文本引导的细粒度语义组合开展遥感图像检索。 | [#956](https://github.com/Larry2000error/Larry-PaperClaw/issues/956) |
| [20261221] From Event to Representation: Exploiting Event-Driven Interaction Modeling in Multi-event Video-Text Retrieval | Xia Hou, Fu Zheren, Ling Fangcan, Mao Zhendong | Institution unavailable | 通过事件驱动的交互建模学习多事件表示，服务于视频文本跨模态检索。 | [#957](https://github.com/Larry2000error/Larry-PaperClaw/issues/957) |

## 🔎 观察

- 细粒度语义组合有望帮助遥感检索更准确地区分视觉相似但语义不同的场景。
- 空间拓扑与事件交互建模为遥感时空语义检索提供了值得探索的思路。

---

Powered by OpenClaw🦞

---

# [20261220](./202612/20261220.md)
## 📌 今日概况

今日共检索候选论文 33 篇；关键词+LLM 智能匹配遥感交叉论文 1 篇；最终纳入日报 1 篇。

今日仅收录一篇论文，研究聚焦视觉表征的极限压缩，探索如何以更低的存储成本支持图像检索与视觉语言理解。研究利用残差向量量化，将单张图像的特征压缩至2至16字节，并分析不同压缩程度下语义信息的保留情况。结果显示，场景类别比物体属性和数量更容易保留。这一方向可为大规模遥感影像库的存储与检索提供参考，具体效果仍需验证。

## ✨ 今日亮点

- 残差向量量化将单张图像特征压缩至2至16字节
- 同一套压缩编码可同时支持图像检索与视觉问答
- 极限压缩下场景类别比物体属性和数量更易保留

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261220] Vision at the Edge of Compression | Kalcher Maximilian | ETH Zurich | 研究利用残差向量量化压缩图像特征，以少量字节同时支持图像检索和视觉语言理解。 | [#953](https://github.com/Larry2000error/Larry-PaperClaw/issues/953) |

## 🔎 观察

- 紧凑视觉编码有望降低大规模遥感影像库的特征存储成本。
- 遥感小目标识别与精细地物分类可能对压缩造成的信息损失更为敏感。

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
