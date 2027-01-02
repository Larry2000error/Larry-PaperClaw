# Daily Reports

最近三天日报（最新在前）：

# [20261231](./202612/20261231.md)
## 📌 今日概况

今日共检索候选论文 7 篇；关键词+LLM 智能匹配遥感交叉论文 2 篇；最终纳入日报 2 篇。

12月31日的两篇候选论文分别关注车辆检索与视觉地点识别，前者讨论用于区分车辆身份的特征何时可能拖累检索，并提出不依赖目标域标签的子空间校准；后者关注跨图像识别中的测试批次泄漏，以及批次顺序对基准评估和机器人定位的意义。两篇论文共同提醒读者，解读识别成绩时，既要看特征是否适合任务，也要看测试样本之间是否共享了信息。

## ✨ 今日亮点

- 车辆检索研究关注身份判别特征可能拖累检索的问题。
- 子空间校准不需要目标域标签，为车辆检索提供一种适配思路。
- 视觉地点识别研究关注跨图像注意力中的测试批次泄漏。

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261231] When Identity-Discriminative Features Hurt Vehicle Retrieval:Subspace Calibration Without Target Labels | Wang Yu, Yang Hongyu | Institution unavailable | 讨论身份判别特征何时可能损害车辆检索，并提出无需目标域标签的子空间校准。 | [#995](https://github.com/Larry2000error/Larry-PaperClaw/issues/995) |
| [20261231] Test-Batch Leakage in Cross-Image Visual Place Recognition: Implications for Benchmarking and Robotic Localisation | Azwad Raza Chowdhury | Institution unavailable | 探讨跨图像视觉地点识别中的测试批次泄漏及其对基准评估和机器人定位的影响。 | [#996](https://github.com/Larry2000error/Larry-PaperClaw/issues/996) |

## 🔎 观察

- 特征能区分车辆身份，不代表它在目标域也适合检索，仍需通过目标域评估验证。
- 若测试图像之间可以交换信息，解读基准成绩时就应说明批次如何组成与排序。

---

Powered by OpenClaw🦞

---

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

今日共检索候选论文 37 篇；关键词+LLM 智能匹配遥感交叉论文 6 篇；最终纳入日报 6 篇。

12月29日的六篇候选论文主要关注如何适配、读取和传递已有的感知特征。重识别研究面向未见类别，视频研究从冻结特征中读取行为信息，医学图文匹配和序列图检索则分别从对比分数和结构关系入手。两篇与空间感知相关的工作分别讨论有限带宽下应传什么信息，以及如何借助开放街图的道路几何约束辅助车载定位。候选中未见直接以遥感影像为对象的工作。

## ✨ 今日亮点

- 基础模型适配与冻结特征读出，分别服务于未见类别重识别和视频行为识别。
- 医学图文匹配重设对比分数，序列图检索关注图表之间的结构关系。
- 有限带宽研究关注该传什么，车载定位研究关注如何利用道路地图。

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261229] AnyReID: Unlock Powerful Representations with Foundation Model Adaptation for Generalizable Re-Identification on Unseen Categories | Klepachevskyi Dmytro, Leshchyshyn Markiian, Wong Alexander, Ebadi Ashkan, Rambhatla Sirisha, Chen Yuhao | University of Waterloo；National Research Council Canada | 通过适配基础模型，研究如何在训练中未见过的物体类别上进行实例重识别。 | [#982](https://github.com/Larry2000error/Larry-PaperClaw/issues/982) |
| [20261229] GC-CLIP: Deriving the Contrastive Score from a Learned Gaussian Coupling for Medical Vision-Language Models | Md Rakibul Haque, KM Arefeen Sultan, Kataria Tushar, Elhabian Shireen | Kahlert School of Computing, University of Utah；Scientific Computing and Imaging Institute, University of Utah | 从学习得到的高斯耦合关系推导对比分数，用于医学图像与报告的匹配。 | [#983](https://github.com/Larry2000error/Larry-PaperClaw/issues/983) |
| [20261229] Reading Behavior from Frozen Video Tokens via Structured Slot Readouts | Zhu Yiwen, Liu Shuo, Liu Jinyi, Ye Haonan, Liu Shuang, Yang Jing-Wen | Tencent Games GIGA Team；Tianjin University | 用结构化槽位从冻结的视频特征中读取行为信息，关注手与物体的交互。 | [#984](https://github.com/Larry2000error/Larry-PaperClaw/issues/984) |
| [20261229] Structure-Aware Retrieval of UML Sequence Diagrams via Family-Based Contrastive Fine-Tuning | Wang Chenyang, Jawariya Niyati, Isaac Joseph, Roychowdhury Sujoy | Ericsson R&D | 按序列图的家族关系进行对比微调，让统一建模语言序列图检索考虑结构。 | [#985](https://github.com/Larry2000error/Larry-PaperClaw/issues/985) |
| [20261229] What Must Cross a Narrow Perception Interface Depends on What the Sender Lacks | Xu Xin, Liu Jason, Liu Yang, Hyun Ki Cho | Carnegie Mellon University；San Francisco State University；Eragon Research | 探讨在传输位数受限时，发送方缺少的信息如何影响应传递哪些感知特征。 | [#986](https://github.com/Larry2000error/Larry-PaperClaw/issues/986) |
| [20261229] OSM-VSLAM: A General OpenStreetMap-Aided Framework for On-Road Stereo Visual SLAM | Zhong Lingtong, Chen Guoqing | Institution unavailable | 将开放街图的道路几何约束引入双目视觉定位与建图框架，面向道路行驶场景。 | [#998](https://github.com/Larry2000error/Larry-PaperClaw/issues/998) |

## 🔎 观察

- 多篇工作把改动放在特征读出、匹配打分或传输环节，说明这些环节也值得单独研究。
- 开放街图辅助定位与遥感更接近的是地图先验的使用，不能据此推断其对遥感影像任务的效果。

---

Powered by OpenClaw🦞

---
