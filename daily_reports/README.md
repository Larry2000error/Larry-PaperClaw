# Daily Reports

最近三天日报（最新在前）：

# [20261231](./202612/20261231.md)
## 📌 今日概况

今日共检索候选论文 36 篇；关键词+LLM 智能匹配遥感交叉论文 6 篇；最终纳入日报 6 篇。

12月31日的六篇候选论文聚焦视觉检索、定位与多模态表征。车辆检索关注如何在没有目标域标签的情况下校准特征，视觉地点识别则审视测试批次泄漏对基准评估的影响。定位相关研究还涉及全景图像的球面关键点匹配，以及基于场景变化的回环检测。多模态方向分别从特征层压缩视觉信息、用连续时间表示定位视频片段，呈现出对信息取舍和表示方式的共同关注。

## ✨ 今日亮点

- 车辆检索探索无目标域标签的校准，地点识别关注测试批次泄漏。
- 全景匹配重新审视球面特征，回环检测将场景变化纳入判断。
- 多模态研究分别关注特征层视觉压缩与视频片段的连续时间建模。

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261231] When Identity-Discriminative Features Hurt Vehicle Retrieval:Subspace Calibration Without Target Labels | Wang Yu, Yang Hongyu | Institution unavailable | 研究身份判别特征何时会妨碍车辆检索，并探索无需目标域标签的子空间校准。 | [#995](https://github.com/Larry2000error/Larry-PaperClaw/issues/995) |
| [20261231] Test-Batch Leakage in Cross-Image Visual Place Recognition: Implications for Benchmarking and Robotic Localisation | Azwad Raza Chowdhury | Institution unavailable | 考察跨图像视觉地点识别中的测试批次泄漏，以及它对基准评估和机器人定位的影响。 | [#996](https://github.com/Larry2000error/Larry-PaperClaw/issues/996) |
| [20261231] From Pixels to Features: Rethinking Visual Compression for Multimodal Embeddings | Wen Hongli, Xie Zhinan, Lan Xing, Hu Qinghao, Cheng Jian, Wang Peisong | Institute of Automation, Chinese Academy of Sciences；University of Chinese Academy of Sciences；Northeastern University | 从像素转向特征层审视多模态嵌入中的视觉压缩，关注自适应分辨率与局部特征聚合。 | [#1001](https://github.com/Larry2000error/Larry-PaperClaw/issues/1001) |
| [20261231] Revisiting spherical SIFT | Ishikawa Kei | Independent researcher | 重新审视球面尺度不变特征变换，关注局部切平面与全景畸变在关键点匹配中的作用。 | [#1002](https://github.com/Larry2000error/Larry-PaperClaw/issues/1002) |
| [20261231] Adaptive Scene Change-Based Loop Closure Detection via a Pyramid- and Heap-Based Dual-Codebook | Chung Kuo-Liang, Huang Li-Hsun | Institution unavailable | 将自适应场景变化检测与基于金字塔和堆的双码本结合，用于识别是否回到曾到过的地点。 | [#1003](https://github.com/Larry2000error/Larry-PaperClaw/issues/1003) |
| [20261231] Continuous Time Modeling for Video Moment Retrieval based on Multimodal Large Language Model | Imamura Takehiro, Komatsu Tatsuya, Munakata Hokuto, Toda Tomoki | Nagoya University；LY Corporation | 在多模态大语言模型中引入连续时间编解码，用于定位视频中与查询对应的片段。 | [#1004](https://github.com/Larry2000error/Larry-PaperClaw/issues/1004) |

## 🔎 观察

- 无标签适配与测试批次泄漏都涉及测试阶段，比较结果时应先核对各方法允许使用哪些目标域信息。
- 视觉压缩关心保留哪些空间细节，连续时间建模关心如何表达片段边界，两者需要分别评估。

---

Powered by OpenClaw🦞

---

# [20261230](./202612/20261230.md)
## 📌 今日概况

今日共检索候选论文 45 篇；关键词+LLM 智能匹配遥感交叉论文 7 篇；最终纳入日报 7 篇。

12月30日的七篇候选论文中，与遥感直接相关的是有限视野下的地面到卫星定位；另一篇定位研究则尝试用事件相机数据在彩色地图中找位置。检索是贯穿多个任务的线索：地理定位关注候选重排，文档检索结合智能体搜索和稀疏表示，长视频研究关注何时、何处取帧。其余论文涉及影视动作识别、第一视角视频中的人员识别，以及未配对图文对齐。

## ✨ 今日亮点

- 有限视野地理定位引入不确定性和地理证据，辅助候选重排。
- 事件相机定位研究尝试将事件数据与彩色地图中的位置对应起来。
- 文档检索采用学习得到的稀疏表示，长视频理解关注自适应取帧。

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261230] Uncertainty-Guided Geo-Evidence Agentic Reranking for Ground-to-Satellite Geo-Localization with Limited Field of View | Zhang Hongyang, Yin Hongrui, Wang Maonan, Wang Ziyi, Man On Pun | School of Science and Engineering, The Chinese University of Hong Kong (Shenzhen)；Department of Mechanical and Automation Engineering, The Chinese University of Hong Kong | 面向有限视野下的地面到卫星定位，以不确定性引导智能体利用地理证据重排候选。 | [#989](https://github.com/Larry2000error/Larry-PaperClaw/issues/989) |
| [20261230] Rethinking Visual Document Retrieval with Agentic Search using Learned Sparse Representations | Hsu Tz-Huan, Lin Jimmy | David R. Cheriton School of Computer Science；University of Waterloo | 将学习得到的稀疏表示与智能体搜索结合，重新审视视觉文档检索。 | [#990](https://github.com/Larry2000error/Larry-PaperClaw/issues/990) |
| [20261230] SCAR-Net: Style-agnostic Cinematic Action Recognition and Shot Retrieval via Augmented Stylization | Jose E. Lorenzo, Juan F. Quintero, Pedro R. Felix, Enrique D. Gallardo | University of Guadalajara | 通过风格化数据增强，研究如何降低影视动作识别和镜头检索对画面风格的依赖。 | [#991](https://github.com/Larry2000error/Larry-PaperClaw/issues/991) |
| [20261230] From Events to Places: Learning to Localize with Events in RGB Maps | Shao Xingyu, He Mengfan, Chen Chao, Sun Liangzheng, Sun Yongzhao, Meng Ziyang | Tsinghua University；Beijing Information Science and Technology University | 利用地点监督的图像块匹配，研究如何用事件相机数据在彩色地图中定位。 | [#992](https://github.com/Larry2000error/Larry-PaperClaw/issues/992) |
| [20261230] EgoHID: Video-based Human Identification from an Egocentric Perspective | Cao Shiwen, Shen Chuanfu, Zhou Zirui, Li Lingfei, Manuel J. Marín-Jiménez, Yu Shiqi | Southern University of Science and Technology；University of Electronic Science and Technology of China；University of Córdoba | 研究如何利用第一视角视频中的连续画面识别人员身份，涉及人员重识别与搜索。 | [#993](https://github.com/Larry2000error/Larry-PaperClaw/issues/993) |
| [20261230] Teaching Video Agents When and Where to Look with Counterfactual Information Gain | Ding Yijie, Qu Yuxiao, Dhanuka Gunjan, Bisk Yonatan, Mathur Leena | Carnegie Mellon University | 通过反事实信息增益训练长视频智能体，让它学习何时取帧、该看哪里。 | [#999](https://github.com/Larry2000error/Larry-PaperClaw/issues/999) |
| [20261230] SinkSieve: Finding a Good Start for Unpaired Image-Text Alignment | Rob van Gastel | Institution unavailable | 通过簇匹配和候选旋转筛选，为缺少配对样本的图像与文本对齐寻找合适起点。 | [#1000](https://github.com/Larry2000error/Larry-PaperClaw/issues/1000) |

## 🔎 观察

- 两篇定位论文的难点不同：一篇受可见范围限制，另一篇要匹配不同传感方式产生的数据。
- 重排、搜索和取帧都涉及证据筛选，但发生在不同环节，仅凭题名和标签无法判断各自的实际收益。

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
