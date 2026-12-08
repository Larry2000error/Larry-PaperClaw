# Daily Reports

最近三天日报（最新在前）：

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

# [20261203](./202612/20261203.md)
## 📌 今日概况

今日共检索候选论文 55 篇；关键词+LLM 智能匹配遥感交叉论文 4 篇；最终纳入日报 4 篇。

今日4篇工作集中于视觉定位、空间姿态估计与开放语义识别。研究一方面以关键点地标替代高斯表示，探索更适合重定位的场景表达；另一方面通过离散语义索引压缩实例身份。面向遥感与地理场景，方法还利用合成全景、数字高程模型和地理配准二维地图，处理免标定照片匹配、相机朝向与视场估计，以及斜视无人机连续地理定位，整体呈现几何约束与语义表征协同发展的趋势。

## ✨ 今日亮点

- 关键点地标成为视觉重定位场景表达的新选择
- 离散语义索引用于压缩并识别对象实例身份
- 合成全景与配准地图支撑免标定及斜视定位

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261203] KeyLoc: Keypoints, Not Gaussians, as Landmarks for Visual Relocalization | Yang Wenlei, Mazzucchelli Alessio, Ricci Elisa, Costante Gabriele, Wang Yiming, Felicioni Simone | Politecnico di Milano；Fondazione Bruno Kessler；Universitat Politècnica de Catalunya；University of Trento；University of Perugia | KeyLoc以关键点而非高斯作为地标，面向视觉重定位与相机位姿估计。 | [#857](https://github.com/Larry2000error/Larry-PaperClaw/issues/857) |
| [20261203] SIREN: Semantic Index for REcognition of aNything | Tong Haonan, Li Zeyu, Pan Zheng, Zhang Huayu | Amap | SIREN构建离散语义索引，用于压缩语义身份并支持对象实例识别。 | [#858](https://github.com/Larry2000error/Larry-PaperClaw/issues/858) |
| [20261203] Photo2Pano: Calibration-Free Cross-Modal Camera Orientation and Field-of-View Estimation by Matching Photographs to Synthetic Panoramas | Kubicka Martin, Cadik Martin, Polasek Tomas | Brno University of Technology, Faculty of Information Technology | Photo2Pano通过照片与合成全景匹配，联合估计相机朝向和视场范围。 | [#859](https://github.com/Larry2000error/Larry-PaperClaw/issues/859) |
| [20261203] ObliqueLoc: Continuous Oblique-View UAV Geo-Localization Using a Georeferenced 2D Map | Liu Yu, Zhang Xiaoran, Li Kejie, Xiao Huaxin | Institution unavailable | ObliqueLoc结合单目视觉里程计与地图对齐，面向斜视无人机连续地理定位。 | [#860](https://github.com/Larry2000error/Larry-PaperClaw/issues/860) |

## 🔎 观察

- 多篇工作弱化传统标定或三维场景表示依赖，转向更轻量的定位中间表示。
- 地理定位同时依赖跨模态匹配与地图先验，几何一致性仍是共同核心。

---

Powered by OpenClaw🦞

---
