# Daily Reports

最近三天日报（最新在前）：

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

# [20261215](./202612/20261215.md)
## 📌 今日概况

今日共检索候选论文 58 篇；关键词+LLM 智能匹配遥感交叉论文 11 篇；最终纳入日报 11 篇。

今日11篇候选论文中，无人机地理定位与跨视角行人重识别是主要研究方向。地理定位研究围绕空间频谱增强、旋转感知和零样本密集特征匹配展开，探索不同视角下的图像对应关系。行人重识别则关注空地特征对齐与多模态协同学习。此外，目标尺度、时空上下文及困难负样本引发的信息泄漏问题，也受到检索领域研究者的关注。

## ✨ 今日亮点

- 无人机与卫星跨视角定位探索频域增强和零样本匹配
- 空地行人重识别引入球面流匹配与多模态专家学习
- 跨模态检索研究关注困难负样本造成的信息泄漏风险

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261215] Composed Image Retrieval for Cultural Heritage Collections through Query Reformulation with Generative Multimodal Large Language Models | Xu Fan, Mathansingh Yahanaa, Luis A. Leiva | University of Luxembourg | 利用生成式多模态大语言模型重构查询，探索文化遗产藏品的组合图像检索。 | [#920](https://github.com/Larry2000error/Larry-PaperClaw/issues/920) |
| [20261215] SSP-DINO-Net: Spatial-Spectral and Polar-Frequency Enhanced DINOv3 Network for UAV-to-Satellite Cross-View Geo-Localization | Huang Weidong, Yang Zhou, Wang Pu, Nie Sheng, Xi Xiaohuan, Wang Zijia, Wang Cheng | Institution unavailable | 基于DINOv3引入空间频谱与极坐标频域增强，用于无人机与卫星跨视角定位。 | [#921](https://github.com/Larry2000error/Larry-PaperClaw/issues/921) |
| [20261215] Flow-ReID: Cross-View Spherical Flow Matching for Aerial-Ground Person Re-Identification | Zhang Pingping, Huo Yakun, Hao Shuai, Peng Yizhuang, Liu Yang | Dalian University of Technology；Inner Mongolia Normal University；Amazon | 提出跨视角球面流匹配方法，结合特征净化实现空地行人重识别。 | [#922](https://github.com/Larry2000error/Larry-PaperClaw/issues/922) |
| [20261215] Modality-View Collaborative Expert Learning for Multi-Modal Aerial Person Re-Identification: A New Benchmark | Wu Fuhu, He Zhixing, Wan Xixi, Wang Zi, Zheng Aihua, Geng Dong | Institution unavailable | 构建多模态航拍行人重识别新基准，并提出模态与视角协同专家学习方法。 | [#923](https://github.com/Larry2000error/Larry-PaperClaw/issues/923) |
| [20261215] Dual-Fovea Retrieval and the Role of Object Scale in Frozen Vision Encoders | Luo Binhan, Nie Wenhua, Ma Ching-Wen | National Yang Ming Chiao Tung University；National Taiwan University | 提出双焦点检索方法，研究目标尺度对冻结视觉编码器检索表现的影响。 | [#924](https://github.com/Larry2000error/Larry-PaperClaw/issues/924) |
| [20261215] Searching Places in Historical Photo Archives by Fusing Complementary Visual Features | Sebastian Ratan, Müller-Budack Eric, Hoppe Anett, Ewerth Ralph | TIB – Leibniz Information Centre for Science and Technology；L3S Research Center；Marburg University；hessian.AI | 融合互补视觉特征与倒数排名融合策略，探索历史照片档案中的地点检索。 | [#929](https://github.com/Larry2000error/Larry-PaperClaw/issues/929) |
| [20261215] Rotation-Aware UAV Thermal Geo-localization with Uncertainty-Guided Heading Search | Xiao Jiuhong, Zhang Ning, Bojko Adrian, Loianno Giuseppe | Institution unavailable | 结合旋转感知单应性估计与不确定性引导航向搜索，实现无人机热红外定位。 | [#930](https://github.com/Larry2000error/Larry-PaperClaw/issues/930) |
| [20261215] When HardNegatives Give Away the Answer in Cross-Modal Retrieval | Fang Menghao | Tianjin University | 研究跨模态检索中困难负样本的构造方式及其可能引发的候选库信息泄漏。 | [#931](https://github.com/Larry2000error/Larry-PaperClaw/issues/931) |
| [20261215] REEL: Learning a Video Retriever to Match Event Order and Local Content | Choi Seonwoo, Kim Dong-Hee, Ko Juyeon, Choi Youngju, Il Hyeon Mun, Hyunwoo J. Kim, Kim Donghyun | Korea University；KT；KAIST | 提出兼顾事件顺序辨别与局部内容匹配的视频检索方法，关注部分相关性检索。 | [#932](https://github.com/Larry2000error/Larry-PaperClaw/issues/932) |
| [20261215] When Does Surrounding Traffic Help Vehicle Re-Identification? | Kim Seungjin, Roger Figueroa Quintero, Katariya Vinit | University of Wyoming | 研究周边交通信息在车辆重识别中的适用条件，分析时空上下文的辅助作用。 | [#934](https://github.com/Larry2000error/Larry-PaperClaw/issues/934) |
| [20261215] TokenGeo: Dense Differential Token Matching for Zero-Shot UAV-Satellite Geo-Localization | Pan Cong, Tang Yueqiang, Li Wentong, Qin Jie | Nanjing University of Aeronautics and Astronautics | 提出基于密集差分视觉标记匹配的零样本无人机与卫星跨视角地理定位方法。 | [#935](https://github.com/Larry2000error/Larry-PaperClaw/issues/935) |

## 🔎 观察

- 跨视角定位研究呈现从全局特征匹配向局部对应关系与几何约束探索的趋势。
- 困难负样本的信息泄漏风险提示，跨模态检索评测还需关注候选库的构造偏差。

---

Powered by OpenClaw🦞

---
