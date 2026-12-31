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

今日共检索候选论文 47 篇；关键词+LLM 智能匹配遥感交叉论文 5 篇；最终纳入日报 5 篇。

12月28日的五篇候选论文中，与遥感直接相关的是大范围航拍视觉定位，重点是如何匹配航拍图像与卫星图像。其余四篇来自相邻领域，分别关注跨数据集脑电图像检索、多模态长视频表示、借助群体线索搜人，以及从长期记忆中检索视觉证据。贯穿这些工作的一个问题是：当数据来源不同、视频较长或目标线索分散时，怎样找到与查询最相关的信息。

## ✨ 今日亮点

- 航拍定位研究用深度解耦的地标传输方法，处理航拍图像与卫星图像的匹配。
- 长视频研究关注时空尺度、视觉词元分配与不同粒度的检索查询。
- 长期多模态记忆研究关注如何找到问题明确指向的视觉证据。

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261228] MontageBridge: Test-Time Neural Response Harmonization for Cross-Dataset EEG-to-Image Retrieval | Zou Yihang, Tan Junpeng, Qing Chunmei, Liang Ruixi, Wei Haichuan, Wu Gao, Luo Wanxiang, Li Haodong, Xu Xiangmin, Zheng Yefeng | South China University of Technology；Westlake University；Harbin Institute of Technology；The Chinese University of Hong Kong | 在测试阶段对齐不同数据集的脑电反应，以应对脑电到图像检索中的数据差异。 | [#976](https://github.com/Larry2000error/Larry-PaperClaw/issues/976) |
| [20261228] GeoDDLT: Depth-Decoupled Landmark Transport for Large-Scale Aerial Visual Geo-Localization | He Mengfan, Sun Liangzheng, Shao Xingyu, Li Chunyu, Chen Chao, Meng Ziyang | Institution unavailable | 提出深度解耦的地标传输方法，通过航拍图像与卫星图像匹配实现大范围视觉定位。 | [#977](https://github.com/Larry2000error/Larry-PaperClaw/issues/977) |
| [20261228] Demystifying Spatiotemporal Scaling Laws of Multimodal Video Embeddings | Guo Zhuoning, Song Tingyu, Li Mingxin, Zhang Yanzhao, Long Dingkun, Xie Pengjun, Chu Xiaowen | AI Thrust, HKUST(GZ)；Tongyi Lab, Alibaba Group | 研究多模态视频表示的时空规模规律，涉及长视频检索、查询粒度和视觉词元分配。 | [#978](https://github.com/Larry2000error/Larry-PaperClaw/issues/978) |
| [20261228] Contextual Person Search with Extended Identity | Zheng Peng, Qin Jie, Yan Yichao, Cheng Xiaogang, Sebe Nicu | Institution unavailable | 将群体语境纳入扩展身份表示，通过多部分匹配为人物搜索补充线索。 | [#979](https://github.com/Larry2000error/Larry-PaperClaw/issues/979) |
| [20261228] InfiniSense: Delivering the Visual Evidence a Question Names in Long-Term Multimodal Memory | Ji Suozhao, Wu Baodong, Wu Yuxuan, Wang Zehao, Xia Lei, Zhu Zhenhua, Li Boxun, Dai Guohao, Wang Yu | Infinigence-AI；Tsinghua University；Tongji University；Shanghai Jiao Tong University | 面向长期多模态记忆，结合证据预算与会话级重排，检索问题指定的视觉证据。 | [#980](https://github.com/Larry2000error/Larry-PaperClaw/issues/980) |

## 🔎 观察

- 只有航拍定位直接面向遥感任务；其他四篇可作方法参考，但不能据此判断其在遥感中的效果。
- 长视频检索与长期记忆都关注如何筛选信息，但前者侧重视频表示，后者侧重按问题找证据。

---

Powered by OpenClaw🦞

---
