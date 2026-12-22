# Daily Reports

最近三天日报（最新在前）：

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

# [20261217](./202612/20261217.md)
## 📌 今日概况

今日共检索候选论文 58 篇；关键词+LLM 智能匹配遥感交叉论文 4 篇；最终纳入日报 4 篇。

今日四篇论文主要围绕地理感知检索、跨模态图像定位与视觉检索效率展开。其中三篇聚焦图像与地理空间的关联，分别探索地点感知的遥感图文检索、基于地球嵌入场的街景定位，以及利用激光雷达点云进行图像定位。另一篇研究视觉后期交互检索中的投影头与索引压缩问题，关注检索特征的紧凑表示与存储效率。

## ✨ 今日亮点

- 地点感知机制为遥感图文检索引入地理空间约束
- 地球嵌入场与三维点云为图像定位提供不同技术路径
- 视觉后期交互检索研究关注投影头与索引压缩的关系

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261217] HierGeo: Place-Aware Image-Text Retrieval for Earth Observation | Patle Shubham, Muhammad Zaigham Zaheer, Khan Salman | Mohamed bin Zayed University of Artificial Intelligence | HierGeo将地点感知引入对地观测图文检索，关注语义与地理信息的关联。 | [#943](https://github.com/Larry2000error/Larry-PaperClaw/issues/943) |
| [20261217] Street to Earth: Image Geo-localization with Earth Embedding Fields | Zeng Zichao, Liu Junyuan, Wang Xinglei, Cheng Yitai, Klemmer Konstantin, Cheng Tao, Haworth James, Boehm Jan | Institution unavailable | 利用地球嵌入场开展街景图像地理定位，探索地球表征与街景影像的关联。 | [#944](https://github.com/Larry2000error/Larry-PaperClaw/issues/944) |
| [20261217] CloudCLIP: Leveraging Point Clouds for Geolocalization of Images | Oberweis Noah, Fiz Beltran, State Radu | University of Luxembourg | CloudCLIP结合激光雷达点云与对比学习，探索跨模态图像地理定位。 | [#945](https://github.com/Larry2000error/Larry-PaperClaw/issues/945) |
| [20261217] Already Compressed: A Study of Projection Heads and Index Compression in Visual Late-Interaction Retrieval | Průšek Michal, Veselý Matyáš, Franc Jiří | Czech Technical University in Prague；Czech Academy of Sciences | 研究视觉后期交互检索中的投影头与索引压缩，考察向量二值化等压缩方法。 | [#946](https://github.com/Larry2000error/Larry-PaperClaw/issues/946) |

## 🔎 观察

- 地理信息不仅是图像定位的预测目标，也可作为跨模态检索的匹配依据。
- 地球嵌入与三维点云代表两类空间参照，其跨区域泛化能力值得进一步比较。

---

Powered by OpenClaw🦞

---

# [20261216](./202612/20261216.md)
## 📌 今日概况

今日共检索候选论文 48 篇；关键词+LLM 智能匹配遥感交叉论文 6 篇；最终纳入日报 6 篇。

今日研究主要围绕视觉检索、地理定位与跨视角匹配展开。视觉语言模型在检索相关性建模、商品识别和地理定位推理中的应用持续拓展。定位研究关注预测可靠性与多源证据推理，分别引入保形预测和多模态智能体。同时，跨模态终身学习与特征聚合机制也受到关注，为遥感场景下的跨视角检索、定位与持续学习提供了可借鉴的思路。

## ✨ 今日亮点

- 视觉语言智能体通过动态证据论证开展图像地理定位
- 保形预测引入视觉地点识别，关注定位结果的可靠性
- 跨视角匹配研究通过受控实验考察特征聚合机制

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261216] VLM-Guided Cross-Encoders for Scalable Search Relevance | Jenkins Austin, Wang Han, Shih Sheng-Min, Mukuntha Narayanan Sundararaman, Liu Bonnie, Pathak Manas, Cheung Pak-Ming, Chen Xi, Konow Roberto | Pinterest, Inc. | 利用视觉语言模型指导交叉编码器训练，探索可扩展的搜索相关性建模方法。 | [#936](https://github.com/Larry2000error/Larry-PaperClaw/issues/936) |
| [20261216] Conformal Prediction for Reliable Visual Place Recognition | Amanuel S. Gebreyesus, Alkhatib Amr, Lowry Stephanie | Institution unavailable | 将保形预测引入视觉地点识别，通过不确定性量化增强定位结果的可靠性。 | [#937](https://github.com/Larry2000error/Larry-PaperClaw/issues/937) |
| [20261216] GeoVerdict: Image Geolocalization as Dynamic Evidential Argumentation with Vision-Language Agents | Pan Hongling, Wang Ruoxuan, Tong Hao, Lin Yuhui, Zhao Yuhang, Wu Kaidong, Jing Xiang, Zhang Ying | Peking University；Beijing Tongming Lake Information Technology Application Innovation Center；Tongji University；Shuleader Corp | 提出GeoVerdict框架，利用视觉语言智能体的动态证据论证开展图像地理定位。 | [#938](https://github.com/Larry2000error/Larry-PaperClaw/issues/938) |
| [20261216] Decoupled Backbone Adaptation and Adapter Recovery for Modality-Incremental and Lifelong Person Re-Identification | Deng Yongtai, Zuo Jialong, Zhou Hanyu, Jin Rui, Xu Huiying, Zhu Xinzhong, Sang Nong, Gao Changxin | Huazhong University of Science and Technology；Zhejiang Normal University | 解耦主干网络适配与适配器恢复，探索模态增量及终身行人重识别方法。 | [#939](https://github.com/Larry2000error/Larry-PaperClaw/issues/939) |
| [20261216] Beyond the Top-K: Iterative Retrieval Refinement Lets a Weak Retriever Identify Products | Du Siqi, Peng Zhiyuan, Zhang Yuwen, Shi Wen, Wu Guanchu, Xue Bing | Harvard University；Santa Clara University；Stanford University；Harvard Medical School；University of California, Los Angeles；Washington University in St. Louis | 通过迭代优化检索结果，探索弱检索器突破初始候选集限制的商品识别方法。 | [#940](https://github.com/Larry2000error/Larry-PaperClaw/issues/940) |
| [20261216] Before Explicit Patch-Level Correspondence: A Controlled Audit of Aggregation in Cross-View Assembly-State Matching | Fang Xinyue, Huang Dong, Zhang Aoqian, Shuzhi Sam Ge | National University of Singapore | 在冻结视觉编码器的条件下，系统考察特征聚合对跨视角装配状态匹配的影响。 | [#941](https://github.com/Larry2000error/Larry-PaperClaw/issues/941) |

## 🔎 观察

- 地理定位研究正从单纯预测位置向证据推理与不确定性量化拓展。
- 迭代检索与特征聚合研究提示，优化匹配流程可能是提升跨视角检索能力的重要途径。

---

Powered by OpenClaw🦞

---
