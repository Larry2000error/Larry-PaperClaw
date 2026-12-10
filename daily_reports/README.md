# Daily Reports

最近三天日报（最新在前）：

# [20261206](./202612/20261206.md)
## 📌 今日概况

今日共检索候选论文 28 篇；关键词+LLM 智能匹配遥感交叉论文 4 篇；最终纳入日报 3 篇。

今日研究聚焦可信检索与统一表征。空地行人重识别引入置信度校准与拒识机制，关注风险和覆盖率的平衡；Omni2Vec探索从全模态语言模型构建统一嵌入，以支持跨模态表示与检索；视觉地点识别则通过精度加权的视觉语言融合开展重排序评估。整体趋势显示，研究重点正从单纯提升匹配能力，转向统一表示、可靠决策与可控不确定性。

## ✨ 今日亮点

- 校准引导的拒识机制提升空地行人检索决策的可信度
- 全模态语言模型被用于构建统一跨模态嵌入空间
- 视觉语言融合以精度加权方式支持地点识别重排序

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261206] Calibration-Guided Abstention for Aerial-Ground Person Re-Identification | Mohammad Sabbir Hossain, Rashidunnabi Md, Meer Shariful Haque, Mohammad Nurul Hassan, Rashik Sadman, Kailash A. Hambarde | University of Beira Interior；Instituto de Telecomunicações；Instituto Superior de Engenharia do Porto；Polytechnic of Porto；Iscte—Instituto Universitário de Lisboa | 该研究面向空地行人重识别，引入置信度校准与拒识以权衡风险和覆盖率。 | [#872](https://github.com/Larry2000error/Larry-PaperClaw/issues/872) |
| [20261206] Omni2Vec: From Omni-Modal Language Models to Unified Embeddings | Lu Xuan, Huang Haohang, Li Qiang, Lin Weixiong, Zhao Anhao, Tong Junlong, Zhang Yuxuan, Meng Rui, Shen Xiaoyu | Eastern Institute of Technology, Ningbo；Shanghai Jiao Tong University；Google AI Research；Tongji University；Independent Researcher；University of British Columbia | Omni2Vec探索将全模态语言模型转化为统一嵌入，用于跨模态表示与检索。 | [#873](https://github.com/Larry2000error/Larry-PaperClaw/issues/873) |
| [20261206] Precision-Weighted Visual-Language Reranking for Visual Place Recognition: A Controlled Evaluation | Azwad Raza Chowdhury | Victorian Institute of Technology | 该研究在视觉地点识别中评估精度加权的视觉语言融合与重排序方案。 | [#874](https://github.com/Larry2000error/Larry-PaperClaw/issues/874) |

## 🔎 观察

- 三项工作均围绕检索链路展开，但分别侧重拒识可靠性、表示统一性与排序融合。
- 置信度校准同时出现在识别与重排序语境中，反映可靠决策正成为重要研究关注点。

---

Powered by OpenClaw🦞

---

# [20261205](./202612/20261205.md)
## 📌 今日概况

今日共检索候选论文 8 篇；关键词+LLM 智能匹配遥感交叉论文 2 篇；最终纳入日报 2 篇。

今日两项工作均聚焦多模态图像检索，但切入点不同：一项面向组合图像检索，通过“解绑定—编辑—重绑定”思路处理细粒度组件与自适应编辑；另一项关注多模态检索增强生成中的长尾图像搜索，以查询感知嵌入改善弱关键词查询与检索公平性。整体趋势显示，研究正从统一表征转向更细粒度、查询条件化且兼顾长尾分布的检索机制。

## ✨ 今日亮点

- 组合图像检索开始强调组件解耦与自适应编辑能力。
- 查询感知嵌入成为改善长尾图像搜索的重要方向。
- 检索研究同时关注细粒度匹配、弱查询和公平性。

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261205] Unbind, Edit, Then Rebind: On Adaptive Editing for Composed Image Retrieval | Lou Xuhang, Li Jun, Tang Haomiao, Xia Shu-Tao, Wang Jinpeng | Tsinghua Shenzhen International Graduate School, Tsinghua University；Peng Cheng Laboratory；Harbin Institute of Technology, Shenzhen；Tencent Inc. | 该研究以解绑定、编辑和重绑定流程探索组合图像检索中的细粒度自适应编辑。 | [#869](https://github.com/Larry2000error/Larry-PaperClaw/issues/869) |
| [20261205] LongShot: Query-Aware Embedding Spaces for Long-Tailed Image Search in Multimodal Retrieval-Augmented Generation | Serna-Aguilera Manuel, Truong Thanh-Dat, Irungu Mercy, Hudson Neal Trice, Dobbs Page, Luu Khoa | Department of Electrical Engineering and Computer Science, University of Arkansas；Fay W. Boozman College of Public Health, University of Arkansas for Medical Sciences；CVIU Lab, University of Arkansas | LongShot面向多模态检索增强生成，以查询感知嵌入处理长尾图像与弱关键词查询。 | [#870](https://github.com/Larry2000error/Larry-PaperClaw/issues/870) |

## 🔎 观察

- 两项工作均在突破固定全局表征，转向由组件或查询动态调节检索空间。
- 长尾与公平性被纳入检索设计，反映研究目标正从平均性能扩展至困难样本。

---

Powered by OpenClaw🦞

---

# [20261204](./202612/20261204.md)
## 📌 今日概况

今日共检索候选论文 49 篇；关键词+LLM 智能匹配遥感交叉论文 5 篇；最终纳入日报 5 篇。

今日论文集中于跨模态检索与表征优化，覆盖文本到行人图像、无人机视角地理定位、脑信号到图像、视觉文档及文本视频检索。研究共同关注复杂条件下的匹配可靠性，包括长期时间漂移、跨受试者泛化、页面与词元粒度衔接，以及仅部分内容相关时的特征保留。整体趋势是从单一全局相似度转向身份、结构、时间和局部相关性驱动的细粒度重排序与特征精炼。

## ✨ 今日亮点

- 无人机地理定位开始正面处理长期时间漂移与历史影像差异
- 视觉文档检索以结构化页面块连接页面级与词元级表征
- 跨模态检索从全局匹配转向身份、局部与时序信息精炼

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261204] Vision-Language Identity Reranking for Text-to-Image Person Retrieval | Ni Jiayi, Wang Zac, Yang Cheng-Yen, Biswas Sujit, Liu Zheng, Prabhu Roopa | NVIDIA | 该研究利用视觉语言身份重排序，改进文本到行人图像检索中的身份关联。 | [#863](https://github.com/Larry2000error/Larry-PaperClaw/issues/863) |
| [20261204] Rethinking Drone-View Geo-Localization under Long-Term Temporal Drift | Liu Tao, Pang Youwei, Zuo Jiaming, Ren Kan, Zhao Xiaoqi | School of Electronic and Optical Engineering, Nanjing University of Science and Technology；College of Computing and Data Science, Nanyang Technological University；X3000 Inspection Co., Ltd | 该研究重新审视长期时间漂移下的无人机地理定位，关注多时相及历史卫星影像。 | [#864](https://github.com/Larry2000error/Larry-PaperClaw/issues/864) |
| [20261204] Zero-Shot Brain-to-Image Retrieval | Riccardi Ester, Liberatori Benedetta, Dall'Asen Nicola, Lamouroux Alix, Bottini Roberto, Rota Paolo | University of Trento；SB Intuitions | 该研究探索功能磁共振信号到图像的零样本检索，重点面向跨受试者泛化。 | [#865](https://github.com/Larry2000error/Larry-PaperClaw/issues/865) |
| [20261204] ChunkingVDR: Bridging Page-Level and Token-Level Visual Document Retrieval with Structured Page Chunks | Li Zeliang, Xing Xiaofen, Guo Kailing, Tang JinChen, Xu Xiangmin | South China University of Technology；Foshan University | 该研究以结构化页面块衔接页面级和词元级视觉文档检索，并采用块级多向量表征。 | [#866](https://github.com/Larry2000error/Larry-PaperClaw/issues/866) |
| [20261204] PreFeR: Preservation-aware Feature Refinement for Partially Relevant Video Retrieval | Lv Qihao, Gao Mingyang, Gao Zhi, Wu Wei, Fan Xiaomeng, Wu Yuwei, Jia Yunde | Beijing Key Laboratory of Intelligent Information Technology；School of Computer Science & Technology, Beijing Institute of Technology；Guangdong Laboratory of Machine Perception and Intelligent Computing, Shenzhen MSU-BIT University | 该研究面向部分相关的视频文本检索，通过保留感知的特征精炼强化时序匹配。 | [#867](https://github.com/Larry2000error/Larry-PaperClaw/issues/867) |

## 🔎 观察

- 检索任务正在细分相似度来源，身份、结构和时间因素被显式纳入匹配过程。
- 长期漂移与跨主体差异成为泛化压力测试，显示研究重心正移向真实场景鲁棒性。

---

Powered by OpenClaw🦞

---
