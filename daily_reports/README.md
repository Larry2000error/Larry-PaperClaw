# Daily Reports

最近三天日报（最新在前）：

# [20261230](./202612/20261230.md)
## 📌 今日概况

今日共检索候选论文 41 篇；关键词+LLM 智能匹配遥感交叉论文 6 篇；最终纳入日报 6 篇。

12月30日的六篇候选论文集中在视觉匹配、检索与识别。与遥感定位直接相关的是有限视野下的地面到卫星定位，研究利用不确定性与地理证据重排候选结果；另一项定位研究尝试将事件相机数据与彩色地图匹配。其余论文考察冻结视觉模型的特征处理、视觉文档的稀疏检索、电影镜头检索及第一人称视频中的人员识别，为比较不同场景下的视觉匹配思路提供了参考。

## ✨ 今日亮点

- 地面到卫星定位从候选重排入手，应对地面图像视野有限的问题。
- 事件相机定位研究尝试把事件数据与已有彩色地图对齐。
- 冻结视觉模型的稠密匹配基准比较了特征中心化与白化。

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261230] Center Then Whiten: Benchmarking Frozen ViTs on Dense Matching | Scharr Luca, Acuaviva Pablo, Favaro Paolo | Center Then Whiten: Benchmarking Frozen ViTs on Dense Matching；Raw cosine Center only 60 58.68 58.62；Center Then Whiten；Whiten only Center Then Whiten 45Dec Recall；the smaller angle to the query. In this example, only centering followed by whitening selects the true match over unrelated content at the | 以冻结的视觉Transformer为对象，比较先中心化再白化等特征处理方式在稠密匹配中的表现。 | [#988](https://github.com/Larry2000error/Larry-PaperClaw/issues/988) |
| [20261230] Uncertainty-Guided Geo-Evidence Agentic Reranking for Ground-to-Satellite Geo-Localization with Limited Field of View | Zhang Hongyang, Yin Hongrui, Wang Maonan, Wang Ziyi, Man On Pun | School of Science and Engineering, The Chinese University of Hong Kong (Shenzhen)；Department of Mechanical and Automation Engineering, The Chinese University of Hong Kong | 针对有限视野下的地面到卫星定位，利用不确定性引导智能体结合地理证据重排候选结果。 | [#989](https://github.com/Larry2000error/Larry-PaperClaw/issues/989) |
| [20261230] Rethinking Visual Document Retrieval with Agentic Search using Learned Sparse Representations | Hsu Tz-Huan, Lin Jimmy | David R. Cheriton School of Computer Science；University of Waterloo | 将学习得到的稀疏表示与智能体搜索结合，探索利用倒排索引检索视觉文档。 | [#990](https://github.com/Larry2000error/Larry-PaperClaw/issues/990) |
| [20261230] SCAR-Net: Style-agnostic Cinematic Action Recognition and Shot Retrieval via Augmented Stylization | Jose E. Lorenzo, Juan F. Quintero, Pedro R. Felix, Enrique D. Gallardo | University of Guadalajara | 通过风格化数据增强，研究如何降低视觉风格差异对电影动作识别和镜头检索的影响。 | [#991](https://github.com/Larry2000error/Larry-PaperClaw/issues/991) |
| [20261230] From Events to Places: Learning to Localize with Events in RGB Maps | Shao Xingyu, He Mengfan, Chen Chao, Sun Liangzheng, Sun Yongzhao, Meng Ziyang | Tsinghua University；Beijing Information Science and Technology University | 利用场所监督学习局部图块匹配，研究如何用事件相机数据在彩色地图中定位。 | [#992](https://github.com/Larry2000error/Larry-PaperClaw/issues/992) |
| [20261230] EgoHID: Video-based Human Identification from an Egocentric Perspective | Cao Shiwen, Shen Chuanfu, Zhou Zirui, Li Lingfei, Manuel J. Marín-Jiménez, Yu Shiqi | Southern University of Science and Technology；University of Electronic Science and Technology of China；University of Córdoba | 研究如何从第一人称视角拍摄的视频中识别人员身份，涉及人员检索与多人跟踪。 | [#993](https://github.com/Larry2000error/Larry-PaperClaw/issues/993) |

## 🔎 观察

- 两项定位研究面对的难点不同：地面到卫星定位面临视角和视野差异，事件相机定位则需跨模态匹配。
- 稠密匹配基准与候选重排分别关注特征处理和结果排序，不能仅凭题目判断哪一环节更能改善定位。

---

Powered by OpenClaw🦞

---

# [20261229](./202612/20261229.md)
## 📌 今日概况

今日共检索候选论文 38 篇；关键词+LLM 智能匹配遥感交叉论文 5 篇；最终纳入日报 5 篇。

12月29日的五篇候选论文主要关注如何适配、读取和传递已有的视觉或多模态表征。研究覆盖未见类别的实例重识别、医学图像与报告匹配、视频行为识别、软件时序图检索，以及传输受限时的属性检索。几篇论文分别从对比评分、结构化读取和特征选择入手，讨论如何为具体任务保留有用信息。这批候选没有直接研究遥感应用。

## ✨ 今日亮点

- 基础模型适配聚焦未见类别，关注实例重识别能否跨类别泛化。
- 医学图文匹配和软件时序图检索分别从评分与结构入手。
- 视频行为识别与受限传输分别关注如何读取和传递已有特征。

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261229] AnyReID: Unlock Powerful Representations with Foundation Model Adaptation for Generalizable Re-Identification on Unseen Categories | Klepachevskyi Dmytro, Leshchyshyn Markiian, Wong Alexander, Ebadi Ashkan, Rambhatla Sirisha, Chen Yuhao | University of Waterloo；National Research Council Canada | 通过适配基础模型，探索如何将实例重识别推广到训练时未见过的类别。 | [#982](https://github.com/Larry2000error/Larry-PaperClaw/issues/982) |
| [20261229] GC-CLIP: Deriving the Contrastive Score from a Learned Gaussian Coupling for Medical Vision-Language Models | Md Rakibul Haque, KM Arefeen Sultan, Kataria Tushar, Elhabian Shireen | Kahlert School of Computing, University of Utah；Scientific Computing and Imaging Institute, University of Utah | 从学习得到的高斯耦合中推导对比评分，用于医学图像与报告的匹配。 | [#983](https://github.com/Larry2000error/Larry-PaperClaw/issues/983) |
| [20261229] Reading Behavior from Frozen Video Tokens via Structured Slot Readouts | Zhu Yiwen, Liu Shuo, Liu Jinyi, Ye Haonan, Liu Shuang, Yang Jing-Wen | Tencent Games GIGA Team；Tianjin University | 从冻结的视频标记中以结构化槽位读取信息，用于识别手与物体的交互等行为。 | [#984](https://github.com/Larry2000error/Larry-PaperClaw/issues/984) |
| [20261229] Structure-Aware Retrieval of UML Sequence Diagrams via Family-Based Contrastive Fine-Tuning | Wang Chenyang, Jawariya Niyati, Isaac Joseph, Roychowdhury Sujoy | Ericsson R&D | 采用基于图族的对比微调，让统一建模语言时序图的检索考虑图的结构。 | [#985](https://github.com/Larry2000error/Larry-PaperClaw/issues/985) |
| [20261229] What Must Cross a Narrow Perception Interface Depends on What the Sender Lacks | Xu Xin, Liu Jason, Liu Yang, Hyun Ki Cho | Carnegie Mellon University；San Francisco State University；Eragon Research | 研究属性检索中，发送端缺少哪些信息会影响有限传输预算下应传递的特征。 | [#986](https://github.com/Larry2000error/Larry-PaperClaw/issues/986) |

## 🔎 观察

- 几篇论文都利用已有表征，但分别调整适配、评分或读取方式，不能把这些改动视为同一种方法。
- 未见类别泛化与受限特征传输值得遥感任务借鉴，但是否有效仍需在遥感数据上验证。

---

Powered by OpenClaw🦞

---

# [20261228](./202612/20261228.md)
## 📌 今日概况

今日共检索候选论文 47 篇；关键词+LLM 智能匹配遥感交叉论文 4 篇；最终纳入日报 4 篇。

本期四篇论文分属航空视觉地理定位、视频检索、行人搜索和多模态记忆。与遥感直接相关的是航空影像与卫星影像的匹配，研究面向大范围地理定位，采用深度解耦的地标传输方法。其余三篇分别关注长视频中视觉词元如何分配、如何利用群体上下文搜索行人，以及如何从长期记忆中找回问题所指的视觉证据。四篇虽应用不同，但都涉及从大量视觉信息中找出与任务相关的线索。

## ✨ 今日亮点

- 航空地理定位研究用深度解耦的地标传输方法匹配航空与卫星影像。
- 长视频检索研究关注时空尺度变化与视觉词元分配。
- 行人搜索利用群体上下文，多模态记忆按问题查找视觉证据。

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261228] GeoDDLT: Depth-Decoupled Landmark Transport for Large-Scale Aerial Visual Geo-Localization | He Mengfan, Sun Liangzheng, Shao Xingyu, Li Chunyu, Chen Chao, Meng Ziyang | Institution unavailable | 提出深度解耦的地标传输方法，面向大范围航空视觉地理定位中的航空与卫星影像匹配。 | [#977](https://github.com/Larry2000error/Larry-PaperClaw/issues/977) |
| [20261228] Demystifying Spatiotemporal Scaling Laws of Multimodal Video Embeddings | Guo Zhuoning, Song Tingyu, Li Mingxin, Zhang Yanzhao, Long Dingkun, Xie Pengjun, Chu Xiaowen | AI Thrust, HKUST(GZ)；Tongyi Lab, Alibaba Group | 研究多模态视频嵌入的时空缩放规律，关注视觉词元分配和不同粒度的长视频检索查询。 | [#978](https://github.com/Larry2000error/Larry-PaperClaw/issues/978) |
| [20261228] Contextual Person Search with Extended Identity | Zheng Peng, Qin Jie, Yan Yichao, Cheng Xiaogang, Sebe Nicu | Institution unavailable | 将群体上下文纳入行人身份描述，并通过多部分匹配开展行人搜索。 | [#979](https://github.com/Larry2000error/Larry-PaperClaw/issues/979) |
| [20261228] InfiniSense: Delivering the Visual Evidence a Question Names in Long-Term Multimodal Memory | Ji Suozhao, Wu Baodong, Wu Yuxuan, Wang Zehao, Xia Lei, Zhu Zhenhua, Li Boxun, Dai Guohao, Wang Yu | Infinigence-AI；Tsinghua University；Tongji University；Shanghai Jiao Tong University | 面向长期多模态记忆，研究如何按问题检索相应的视觉证据，并在会话层面重新排序。 | [#980](https://github.com/Larry2000error/Larry-PaperClaw/issues/980) |

## 🔎 观察

- 四篇中仅航空地理定位直接面向遥感，其余工作可作方法参考，但不能据此判断遥感应用效果。
- 长视频检索关注如何分配视觉词元，长期记忆关注如何找回证据，两者处理的是信息筛选的不同环节。

---

Powered by OpenClaw🦞

---
