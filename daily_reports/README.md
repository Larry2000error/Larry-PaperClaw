# Daily Reports

最近三天日报（最新在前）：

# [20261230](./202612/20261230.md)
## 📌 今日概况

今日共检索候选论文 41 篇；关键词+LLM 智能匹配遥感交叉论文 6 篇；最终纳入日报 6 篇。

12月30日的六篇候选论文中，直接关联遥感的是有限视野下的地面到卫星定位，该研究利用不确定性引导候选重排，并纳入地理上下文证据。相邻研究关注事件相机如何在已有彩色图像地图中定位，以及冻结视觉模型的特征如何用于密集匹配。其余论文涉及视觉文档检索、电影镜头检索和第一人称视频中的身份识别。这批工作的共同点是处理输入受限、模态不同或风格变化时的匹配问题。

## ✨ 今日亮点

- 有限视野下的地面到卫星定位，利用不确定性和地理证据重排候选。
- 事件相机定位研究以已有彩色图像地图为参照，探索跨模态地点匹配。
- 密集匹配基准研究考察冻结视觉模型的特征在先中心化、再白化后的表现。

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261230] Center Then Whiten: Benchmarking Frozen ViTs on Dense Matching | Scharr Luca, Acuaviva Pablo, Favaro Paolo | Center Then Whiten: Benchmarking Frozen ViTs on Dense Matching；Raw cosine Center only 60 58.68 58.62；Center Then Whiten；Whiten only Center Then Whiten 45Dec Recall；the smaller angle to the query. In this example, only centering followed by whitening selects the true match over unrelated content at the | 以冻结视觉Transformer为对象，评测先中心化再白化对密集匹配的影响。 | [#988](https://github.com/Larry2000error/Larry-PaperClaw/issues/988) |
| [20261230] Uncertainty-Guided Geo-Evidence Agentic Reranking for Ground-to-Satellite Geo-Localization with Limited Field of View | Zhang Hongyang, Yin Hongrui, Wang Maonan, Wang Ziyi, Man On Pun | School of Science and Engineering, The Chinese University of Hong Kong (Shenzhen)；Department of Mechanical and Automation Engineering, The Chinese University of Hong Kong | 针对有限视野下的地面到卫星定位，以不确定性引导智能体利用地理证据重排候选。 | [#989](https://github.com/Larry2000error/Larry-PaperClaw/issues/989) |
| [20261230] Rethinking Visual Document Retrieval with Agentic Search using Learned Sparse Representations | Hsu Tz-Huan, Lin Jimmy | David R. Cheriton School of Computer Science；University of Waterloo | 将学习得到的稀疏表示与智能体搜索结合，用于检索视觉文档。 | [#990](https://github.com/Larry2000error/Larry-PaperClaw/issues/990) |
| [20261230] SCAR-Net: Style-agnostic Cinematic Action Recognition and Shot Retrieval via Augmented Stylization | Jose E. Lorenzo, Juan F. Quintero, Pedro R. Felix, Enrique D. Gallardo | University of Guadalajara | 通过风格化数据增强研究电影动作识别和镜头检索，目标是降低对画面风格的依赖。 | [#991](https://github.com/Larry2000error/Larry-PaperClaw/issues/991) |
| [20261230] From Events to Places: Learning to Localize with Events in RGB Maps | Shao Xingyu, He Mengfan, Chen Chao, Sun Liangzheng, Sun Yongzhao, Meng Ziyang | Tsinghua University；Beijing Information Science and Technology University | 利用地点监督学习局部区域匹配，将事件相机观测与彩色图像地图关联以实现定位。 | [#992](https://github.com/Larry2000error/Larry-PaperClaw/issues/992) |
| [20261230] EgoHID: Video-based Human Identification from an Egocentric Perspective | Cao Shiwen, Shen Chuanfu, Zhou Zirui, Li Lingfei, Manuel J. Marín-Jiménez, Yu Shiqi | Southern University of Science and Technology；University of Electronic Science and Technology of China；University of Córdoba | 研究如何从第一人称视角拍摄的视频中识别人物身份，涉及行人重识别与多人跟踪。 | [#993](https://github.com/Larry2000error/Larry-PaperClaw/issues/993) |

## 🔎 观察

- 两篇定位研究面对不同的难点：一篇处理地面图像视野有限，另一篇处理传感器与地图的模态差异。
- 重排和特征预处理都在基础表征之外调整匹配过程，但仅凭候选信息无法判断各自带来的收益。

---

Powered by OpenClaw🦞

---

# [20261229](./202612/20261229.md)
## 📌 今日概况

今日共检索候选论文 38 篇；关键词+LLM 智能匹配遥感交叉论文 5 篇；最终纳入日报 5 篇。

12月29日的五篇候选论文主要讨论如何让视觉表征适应新类别、新任务或受限的传输条件。研究方向包括适配基础模型以识别未见类别中的同一对象、从冻结的视频特征中提取行为信息，以及为医学图文匹配和UML时序图检索设计更贴合任务的匹配方法。另有研究关注带宽受限时应传递哪些特征。这些工作并非直接面向遥感，能否迁移仍需验证。

## ✨ 今日亮点

- 基础模型适配与冻结特征读取，提供了两种复用已有表征的路径。
- 医学图文匹配与时序图检索，分别从对比分数和结构信息入手。
- 窄带感知研究关注发送端缺少哪些信息，以及这如何影响传输内容。

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261229] AnyReID: Unlock Powerful Representations with Foundation Model Adaptation for Generalizable Re-Identification on Unseen Categories | Klepachevskyi Dmytro, Leshchyshyn Markiian, Wong Alexander, Ebadi Ashkan, Rambhatla Sirisha, Chen Yuhao | University of Waterloo；National Research Council Canada | AnyReID通过适配基础模型，研究如何在训练中未见的类别里识别同一对象。 | [#982](https://github.com/Larry2000error/Larry-PaperClaw/issues/982) |
| [20261229] GC-CLIP: Deriving the Contrastive Score from a Learned Gaussian Coupling for Medical Vision-Language Models | Md Rakibul Haque, KM Arefeen Sultan, Kataria Tushar, Elhabian Shireen | Kahlert School of Computing, University of Utah；Scientific Computing and Imaging Institute, University of Utah | GC-CLIP从学习得到的高斯耦合推导对比分数，用于医学图像与报告匹配。 | [#983](https://github.com/Larry2000error/Larry-PaperClaw/issues/983) |
| [20261229] Reading Behavior from Frozen Video Tokens via Structured Slot Readouts | Zhu Yiwen, Liu Shuo, Liu Jinyi, Ye Haonan, Liu Shuang, Yang Jing-Wen | Tencent Games GIGA Team；Tianjin University | 研究从冻结的视频特征中按结构化槽位读取行为信息，涉及手与物体交互。 | [#984](https://github.com/Larry2000error/Larry-PaperClaw/issues/984) |
| [20261229] Structure-Aware Retrieval of UML Sequence Diagrams via Family-Based Contrastive Fine-Tuning | Wang Chenyang, Jawariya Niyati, Isaac Joseph, Roychowdhury Sujoy | Ericsson R&D | 研究按图表家族进行对比微调，让UML时序图检索考虑图表结构。 | [#985](https://github.com/Larry2000error/Larry-PaperClaw/issues/985) |
| [20261229] What Must Cross a Narrow Perception Interface Depends on What the Sender Lacks | Xu Xin, Liu Jason, Liu Yang, Hyun Ki Cho | Carnegie Mellon University；San Francisco State University；Eragon Research | 研究在比特预算受限时，发送端缺少的信息如何影响属性检索所需的传输特征。 | [#986](https://github.com/Larry2000error/Larry-PaperClaw/issues/986) |

## 🔎 观察

- 候选工作分别调整表征、读取方式和匹配分数，现有信息不足以判断哪一环节更值得优先改进。
- 未见类别重识别可为遥感目标检索提供思路，但仍需在遥感影像上检验跨类别表现。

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
