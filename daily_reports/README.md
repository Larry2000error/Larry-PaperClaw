# Daily Reports

最近三天日报（最新在前）：

# [20261215](./202612/20261215.md)
## 📌 今日概况

今日共检索候选论文 47 篇；关键词+LLM 智能匹配遥感交叉论文 9 篇；最终纳入日报 9 篇。

今日九篇候选论文主要围绕跨视角地理定位、行人重识别与多模态检索展开。遥感方向重点关注无人机与卫星影像匹配、空地视角差异及热红外影像定位，探索空间光谱增强、球面流匹配和不确定性引导航向搜索等方法。通用检索方向则涉及生成式查询改写、目标尺度适配、视觉特征融合与视频事件顺序建模，同时关注困难负样本引发的评测信息泄漏问题。

## ✨ 今日亮点

- 无人机跨视角定位引入空间光谱与极坐标频域增强方法
- 空地行人重识别探索球面流匹配与多模态专家协同学习
- 热红外无人机定位结合旋转感知与不确定性引导航向搜索

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261215] Composed Image Retrieval for Cultural Heritage Collections through Query Reformulation with Generative Multimodal Large Language Models | Xu Fan, Mathansingh Yahanaa, Luis A. Leiva | University of Luxembourg | 利用生成式多模态大模型改写查询，探索文化遗产馆藏的组合图像检索。 | [#920](https://github.com/Larry2000error/Larry-PaperClaw/issues/920) |
| [20261215] SSP-DINO-Net: Spatial-Spectral and Polar-Frequency Enhanced DINOv3 Network for UAV-to-Satellite Cross-View Geo-Localization | Huang Weidong, Yang Zhou, Wang Pu, Nie Sheng, Xi Xiaohuan, Wang Zijia, Wang Cheng | Institution unavailable | 基于DINOv3融合空间光谱与极坐标频域增强，实现无人机与卫星影像匹配。 | [#921](https://github.com/Larry2000error/Larry-PaperClaw/issues/921) |
| [20261215] Flow-ReID: Cross-View Spherical Flow Matching for Aerial-Ground Person Re-Identification | Zhang Pingping, Huo Yakun, Hao Shuai, Peng Yizhuang, Liu Yang | Dalian University of Technology；Inner Mongolia Normal University；Amazon | 通过球面流匹配对齐空地跨视角特征，探索行人重识别方法。 | [#922](https://github.com/Larry2000error/Larry-PaperClaw/issues/922) |
| [20261215] Modality-View Collaborative Expert Learning for Multi-Modal Aerial Person Re-Identification: A New Benchmark | Wu Fuhu, He Zhixing, Wan Xixi, Wang Zi, Zheng Aihua, Geng Dong | Institution unavailable | 提出模态与视角协同的专家学习方法，并构建多模态航拍行人重识别基准。 | [#923](https://github.com/Larry2000error/Larry-PaperClaw/issues/923) |
| [20261215] Dual-Fovea Retrieval and the Role of Object Scale in Frozen Vision Encoders | Luo Binhan, Nie Wenhua, Ma Ching-Wen | National Yang Ming Chiao Tung University；National Taiwan University | 研究目标尺度对冻结视觉编码器的影响，并探索双焦点自适应裁剪检索。 | [#924](https://github.com/Larry2000error/Larry-PaperClaw/issues/924) |
| [20261215] Searching Places in Historical Photo Archives by Fusing Complementary Visual Features | Sebastian Ratan, Müller-Budack Eric, Hoppe Anett, Ewerth Ralph | TIB – Leibniz Information Centre for Science and Technology；L3S Research Center；Marburg University；hessian.AI | 融合互补视觉特征与倒数排名融合方法，开展历史照片档案中的地点检索。 | [#929](https://github.com/Larry2000error/Larry-PaperClaw/issues/929) |
| [20261215] Rotation-Aware UAV Thermal Geo-localization with Uncertainty-Guided Heading Search | Xiao Jiuhong, Zhang Ning, Bojko Adrian, Loianno Giuseppe | Institution unavailable | 结合旋转感知单应性估计与不确定性引导航向搜索，开展无人机热成像定位。 | [#930](https://github.com/Larry2000error/Larry-PaperClaw/issues/930) |
| [20261215] When HardNegatives Give Away the Answer in Cross-Modal Retrieval | Fang Menghao | Tianjin University | 分析跨模态检索中困难负样本可能引发的候选库信息泄漏问题。 | [#931](https://github.com/Larry2000error/Larry-PaperClaw/issues/931) |
| [20261215] REEL: Learning a Video Retriever to Match Event Order and Local Content | Choi Seonwoo, Kim Dong-Hee, Ko Juyeon, Choi Youngju, Il Hyeon Mun, Hyunwoo J. Kim, Kim Donghyun | Korea University；KT；KAIST | 提出兼顾事件顺序判别与局部内容匹配的视频检索学习方法。 | [#932](https://github.com/Larry2000error/Larry-PaperClaw/issues/932) |

## 🔎 观察

- 跨视角定位与重识别均关注视角差异，几何约束与特征对齐可能形成互补。
- 困难负样本可能引入额外信息，遥感检索评测也值得审查候选库构建方式。

---

Powered by OpenClaw🦞

---

# [20261214](./202612/20261214.md)
## 📌 今日概况

今日共检索候选论文 57 篇；关键词+LLM 智能匹配遥感交叉论文 8 篇；最终纳入日报 8 篇。

今日候选论文主要聚焦多模态检索、视频搜索与跨模态行人重识别，研究重点包括细粒度生成对齐、时序路径优化、资源受限条件下的自适应检索，以及固定嵌入空间中的组合图像检索。部分工作进一步探索智能体搜索、扩散先验和可解释概念在检索中的应用。今日暂无直接面向遥感场景的论文，但相关方法对遥感影像检索与跨模态匹配具有潜在参考价值。

## ✨ 今日亮点

- 视频检索研究关注事件时序关系与硬件资源约束下的自适应策略
- 智能体深度搜索与扩散先验为跨模态目标重识别提供新思路
- 非对称编码与可解释概念建模拓展多模态检索方法

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261214] FiGen: Fine-Grained Generation for Interaction-Enhanced Pre-Ranking in Short-Video Search | Qi Xiaohua, Li Zan, Jiang Xiaoze, Zhuo Jingwei, Zhan Kaiqiao, Li Xuanping | Kuaishou Technology | FiGen引入细粒度生成对齐机制，增强短视频搜索预排序中的特征交互。 | [#913](https://github.com/Larry2000error/Larry-PaperClaw/issues/913) |
| [20261214] TEMPO-P: Evidence-Aware Temporal Path Optimization for Ordered Multimodal Event Retrieval in Video | Tran Minh-Huy, Nguyen Minh-Khoi, Vo Van-Thinh, Nguyen-Tran Anh-Quan, Nguyen Duy-Tan, Loi Nguyen Khanh | HCMUT EE Machine Learning & IoT Lab；Ho Chi Minh City University of Technology；VNU-HCM | TEMPO-P通过感知证据的时序路径优化，实现视频中有序多模态事件的检索。 | [#914](https://github.com/Larry2000error/Larry-PaperClaw/issues/914) |
| [20261214] Adaptive Multimodal Video Retrieval under Resource Constraints for Known-Item Search | Son Q. D. Phan, Nguyen Hoang-Quan, Hong Phuc Nguyen Ho, Chu Minh-Nguyen, Tien Dung Nguyen, Vo Van-Thinh, Doan Nhat-Tan, Loi Nguyen Khanh | HCMUT EE Machine Learning & IoT Lab；Ho Chi Minh City University of Technology；VNU-HCM | 针对资源受限环境，研究结合硬件自适应策略与稀疏稠密检索的多模态视频搜索方法。 | [#915](https://github.com/Larry2000error/Larry-PaperClaw/issues/915) |
| [20261214] ALiCE: Asymmetric Encoders for Composed Image Retrieval in Locked Spaces | Poirson Patrick, Huynh Chuong, Mahadev Rohan, Deng Rui, Xue David, Wu Hao-Yu, Kislyuk Dmitry | Pinterest Inc. | ALiCE采用非对称编码器，在固定嵌入空间中开展组合图像检索。 | [#916](https://github.com/Larry2000error/Larry-PaperClaw/issues/916) |
| [20261214] CLUE-ReID: Benchmarking Investigative Person Re-Identification with Agentic Deep Search | Yang Yutong, Wang Wenxuan, Liu Shuo, Hu Peng, Yang Mouxing, Peng Xi | Sichuan University；National Key Laboratory of Fundamental Algorithms and Models for Engineering Simulation | CLUE-ReID构建调查式行人重识别基准，探索智能体深度搜索与多摄像头时空定位。 | [#917](https://github.com/Larry2000error/Larry-PaperClaw/issues/917) |
| [20261214] Rethinking Diffusion for VI-ReIDa: From Pixels to Priors | Li Qing, Xiao Jiesheng, Chen Junzhou, Yan Chuan, Peng Xiaojiang | Institution unavailable | 研究将扩散模型的应用重点从像素生成转向先验利用，服务于可见光与红外行人重识别。 | [#918](https://github.com/Larry2000error/Larry-PaperClaw/issues/918) |
| [20261214] BRUSH: Bottleneck Retrieval Using Stain-level Human-interpretable concepts | Musiał Sebastian, Szymocha Michał, Zeppelzauer Matthias, Zieliński Bartosz, Danel Tomasz, Rymarczyk Dawid | Jagiellonian University；AGH University of Krakow；University of Applied Sciences St. Pölten；Ardigen SA | BRUSH利用染色层面的可解释概念构建概念瓶颈，开展细胞图像与化学结构跨模态检索。 | [#927](https://github.com/Larry2000error/Larry-PaperClaw/issues/927) |
| [20261214] FlourishFinder: Expert-Guided Similarity Search for Medieval Pen Flourishing | Kibler Florian, Huber Jakob, Miloradović Aleksandar, Müller Tiffany, San-Diego Franz-Steven, Schmidt Raphael, Wu Christina, Chegini Mohammad, Babic Andreas, Seidl Markus, Zeppelzauer Matthias, Slijepčević Djordje | University of Applied Sciences St. Pölten | FlourishFinder结合专家指导与度量学习，开展中世纪手稿装饰笔迹相似性检索。 | [#928](https://github.com/Larry2000error/Larry-PaperClaw/issues/928) |

## 🔎 观察

- 时序路径优化可为多时相遥感影像中的有序变化事件检索提供方法参考。
- 固定嵌入空间与资源自适应检索值得关注，其在大规模遥感影像库中的适用性仍待验证。

---

Powered by OpenClaw🦞

---

# [20261213](./202612/20261213.md)
## 📌 今日概况

今日共检索候选论文 20 篇；关键词+LLM 智能匹配遥感交叉论文 3 篇；最终纳入日报 3 篇。

今日三篇候选论文均围绕视觉检索展开，主要涉及精确商品检索、图文匹配决策和文档图像退化下的检索鲁棒性。研究关注如何在保留既有图库的条件下优化查询、如何判断检索结果中的图文匹配关系，以及如何通过可控的退化程度评估模型稳定性。虽然三篇论文均未直接涉及遥感场景，但相关方法可为遥感影像检索与跨模态匹配研究提供参考。

## ✨ 今日亮点

- 保留原有商品图库，通过查询端适配优化精确商品检索
- 关注图文检索候选对的匹配决策与判定阈值问题
- 构建退化程度可控的视觉文档检索鲁棒性评测基准

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261213] Efficient Exact-Product Grocery Retrieval with Catalog-Preserving Query Adaptation | Snehal Singh Tomar, Maleky Ali, Karuturi Pradeep, Shishir Kumar Prasad | Stony Brook University；Instacart | 提出保留商品目录的查询适配方法，探索高效的精确商品图像检索。 | [#911](https://github.com/Larry2000error/Larry-PaperClaw/issues/911) |
| [20261213] Accuracy Is Not a Threshold: Image-Text Matching Decisions on Retrieved Pairs | Beňová Ivana, Gregor Michal, Kopčan Jaroslav, Šimko Marián | Brno University of Technology；Kempelen Institute of Intelligent Technologies | 研究检索候选图文对的匹配决策，探讨准确率与判定阈值之间的关系。 | [#925](https://github.com/Larry2000error/Larry-PaperClaw/issues/925) |
| [20261213] Degradis: A Severity-Controlled Corruption-Robustness Benchmark for Visual Document Retrieval | Lal Utkarsh, Hegde Anusha, Arjun Vinayak Chikkankod | Manipal Academy of Higher Education；Technological University Dublin | 提出Degradis基准，通过控制图像退化程度评估视觉文档检索的鲁棒性。 | [#926](https://github.com/Larry2000error/Larry-PaperClaw/issues/926) |

## 🔎 观察

- 查询端适配策略值得在大规模遥感影像库中验证，以评估其降低图库更新成本的潜力。
- 遥感跨模态检索评测可进一步关注匹配阈值选择及不同影像退化程度下的性能变化。

---

Powered by OpenClaw🦞

---
