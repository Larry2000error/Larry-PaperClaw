# Daily Reports

最近三天日报（最新在前）：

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

# [20261218](./202612/20261218.md)
## 📌 今日概况

今日共检索候选论文 42 篇；关键词+LLM 智能匹配遥感交叉论文 2 篇；最终纳入日报 2 篇。

今日两篇论文聚焦目标重识别，分别关注长期视频跟踪中的身份一致性，以及跨光谱、跨视角条件下的行人匹配。前者面向群养动物的长期监测，探索利用视觉基础模型与局部特征支持个体纵向分析；后者面向包括空地检索在内的多种场景，结合正交特征对齐与特定网络层的跨视角学习。两项研究的共同关注点是如何在观测条件变化时保持个体身份的可辨识性。

## ✨ 今日亮点

- 群养动物长期视频跟踪引入个体重识别机制
- 视觉基础模型与局部特征用于动物个体识别
- 空地行人检索结合跨光谱对齐与跨视角学习

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261218] A re-identification layer for long-term camera tracking of group-housed farm animals: towards longitudinal analysis | Yang Haiyu, Sharma Sumit, Liu Enhong, Hostens Miel | Cornell University | 结合DINOv3与局部特征构建重识别层，支持群养动物长期跟踪与纵向分析。 | [#948](https://github.com/Larry2000error/Larry-PaperClaw/issues/948) |
| [20261218] OSFAL: Orthogonal Cross-Spectral Feature Alignment and Layer-Localized Cross-View Learning for Any-Scenario Person Re-Identification | Zhao Yujian, Xu Haoxuan, Liu Hankun, Li Bo, Niu Guanglin | Institution unavailable | OSFAL结合正交跨光谱特征对齐与特定层跨视角学习，面向多场景行人重识别。 | [#949](https://github.com/Larry2000error/Larry-PaperClaw/issues/949) |

## 🔎 观察

- 长期跟踪与空地检索虽应用不同，但都需要提取跨观测条件稳定的身份特征。
- 跨光谱与跨视角差异可能同时影响空地检索，值得分别评估两类因素的影响。

---

Powered by OpenClaw🦞

---
