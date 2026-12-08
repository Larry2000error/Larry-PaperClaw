# Daily Reports

最近三天日报（最新在前）：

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

# [20261202](./202612/20261202.md)
## 📌 今日概况

今日共检索候选论文 73 篇；关键词+LLM 智能匹配遥感交叉论文 11 篇；最终纳入日报 11 篇。

今日研究集中于多模态检索的可靠性、可控性与复杂语义建模。多篇工作围绕图文匹配中的语义覆盖失衡、否定表达、长文本修改和条件控制展开，并探索冻结模型的校准策略。视频方向关注时刻定位与测试时推理有效性；遥感研究则将检索尺度扩展至行星级地球观测档案，强调地理空间推理和时空分析能力。

## ✨ 今日亮点

- 多项图文检索工作转向否定、长文本与条件控制等细粒度语义。
- GeoSeek聚焦行星尺度地球观测搜索，连接卫星档案与时空推理。
- 测试时推理与冻结模型校准受到审视，检索增益来源更受关注。

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261202] The Illusion of Test-Time Reasoning in Multimodal Retrieval | Zhang Jianrui, Anirudh Sundara Rajan, Han Brandon, Lee Soochahn, Ganguly Sukanta, Yong Jae Lee | University of Wisconsin–Madison；Kookmin University；NetApp, Inc. | 该研究审视多模态与视频检索中的测试时推理，并关注嵌入中心化的作用。 | [#845](https://github.com/Larry2000error/Larry-PaperClaw/issues/845) |
| [20261202] Rebalance to Retrieve: Closed-Loop Semantic Supplementation for Image-Text Matching | Dong Guangyuan, Su Xuanbo, Luo Yufei, Jing Haodong, Lin Jiaye, Hou Yuchao, Zhang Rongchao, Liu Jiaxin, Fang Jiayu, Zeng Yangchen, Lin Xiaojian, Chen Shuang, Tian Zhen, Luo Jiachen | Institution unavailable | 该工作以闭环语义补充缓解图文匹配的覆盖失衡，并引入覆盖平衡估计。 | [#846](https://github.com/Larry2000error/Larry-PaperClaw/issues/846) |
| [20261202] NegSplit: Learning to Match and Exclude for Negation-Aware Image-Text Matching | Bujak Kacper, Piętak Kamil, Żurek Dominik, Faber Kamil | Faculty of Computer Science, AGH University of Krakow | NegSplit通过同时学习匹配与排除，增强模型对图文否定语义的识别能力。 | [#847](https://github.com/Larry2000error/Larry-PaperClaw/issues/847) |
| [20261202] GeoSeek: Are We Ready for Planetary-Scale Earth Observation? | Stefan Maria Ailuro, Markov Mario, Verma Aman, Luc Van Gool, Danda Pani Paudel | INSAIT, Sofia University “St. Kliment Ohridski”；Indian Institute of Technology Bombay | GeoSeek面向行星尺度地球观测搜索，考察地理空间推理与时空分析能力。 | [#848](https://github.com/Larry2000error/Larry-PaperClaw/issues/848) |
| [20261202] Human-centric Content-based Image Retrieval for the Visual Arts | Nadisic Nicolas, Coudyzer Eva, Pizurica Aleksandra | GAIM, Department of Telecommunications and Information Processing, Ghent University；Royal Institute for Cultural Heritage (KIK-IRPA) | 该研究以人为中心探索视觉艺术内容检索，结合视觉Transformer与自监督学习。 | [#849](https://github.com/Larry2000error/Larry-PaperClaw/issues/849) |
| [20261202] Asymmetric Query and Static Gallery Calibration for Frozen Composed Image Retrieval | Li Jiaxuan, Dong Shijie, Liu Yao, Jin Zixiang, Xue Yuewei, Li Weicong, Liu Qiao | University of Electronic Science and Technology of China；Waseda University；Dalian University of Technology | 该方法面向冻结式组合图像检索，分别校准查询侧与静态图库以改善排序。 | [#850](https://github.com/Larry2000error/Larry-PaperClaw/issues/850) |
| [20261202] PILOT: Privileged-Information Learning Over Textual Simulation for Video Moment Retrieval | Wang Kun, Wong Yongkang, Li Zongyao, Yamazaki Satoshi, Liu Jianquan, Kankanhalli Mohan | National University of Singapore；NEC Corporation | PILOT利用文本模拟中的特权信息，服务于视频时刻检索和时间定位。 | [#851](https://github.com/Larry2000error/Larry-PaperClaw/issues/851) |
| [20261202] Cross-modal Image Recommendation for News Articles by Multimodal Foundation Models-based Retrieval-Reranking | Galanopoulos Damianos, Goulas Andreas, Mezaris Vasileios | Information Technologies Institute (ITI), Centre of Research and Technology Hellas (CERTH)；Queen Mary University of London | 该工作以多模态基础模型构建检索重排流程，为新闻文章推荐跨模态图像。 | [#852](https://github.com/Larry2000error/Larry-PaperClaw/issues/852) |
| [20261202] CtrlCIR: Condition-Controlled Composed Image Retrieval | Jang Junyeong, Shin Chaeyoung, Byeon Sangho, Lee Seongwon | Kookmin University | CtrlCIR通过条件控制处理图文组合查询，面向更细粒度的组合图像检索。 | [#853](https://github.com/Larry2000error/Larry-PaperClaw/issues/853) |
| [20261202] Beyond Single Sentences: Composed Image Retrieval with Long-Form Modification Texts | Jang Junyeong, Lee Seongwon | School of Electrical Engineering, Kookmin University | 该研究将组合图像检索扩展至长篇修改文本，并引入渐进累积与困难负样本。 | [#854](https://github.com/Larry2000error/Larry-PaperClaw/issues/854) |
| [20261202] OpenAnimals: On the Transferability of Visual Re-Identification from Humans to Animals | Hou Saihui, Guo Qiannan, Li Zeyu, Du Jiabao, Huang Yongzhen | Institution unavailable | OpenAnimals研究视觉重识别从人类向动物迁移，关注跨物种识别的可迁移性。 | [#855](https://github.com/Larry2000error/Larry-PaperClaw/issues/855) |

## 🔎 观察

- 检索研究正从整体相似度走向语义缺失、否定和条件约束等可诊断问题。
- 遥感议题虽仅一篇，但行星级搜索显示评测正在向真实海量档案延伸。

---

Powered by OpenClaw🦞

---
