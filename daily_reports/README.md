# Daily Reports

最近三天日报（最新在前）：

# [20261203](./202612/20261203.md)
## 📌 今日概况

今日共检索候选论文 55 篇；关键词+LLM 智能匹配遥感交叉论文 4 篇；最终纳入日报 4 篇。

今日论文集中于视觉定位、跨模态匹配与语义索引，研究对象覆盖地面照片、无人机斜视影像及合成全景。方法上，一类工作重新设计定位表征，以关键点地标或离散语义标识支撑识别；另一类工作利用二维地图、数字高程模型和视觉里程计处理姿态、视场角与连续地理定位。整体趋势是减少标定依赖，并增强复杂视角下的地图对齐与检索能力。

## ✨ 今日亮点

- 视觉重定位重新审视三维高斯地标，转向关键点表征。
- SIREN以离散语义标识压缩实例身份，服务开放式识别。
- 跨模态地图匹配覆盖相机姿态、视场角和无人机连续定位。

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261203] KeyLoc: Keypoints, Not Gaussians, as Landmarks for Visual Relocalization | Yang Wenlei, Mazzucchelli Alessio, Ricci Elisa, Costante Gabriele, Wang Yiming, Felicioni Simone | Politecnico di Milano；Fondazione Bruno Kessler；Universitat Politècnica de Catalunya；University of Trento；University of Perugia | KeyLoc以关键点而非三维高斯作为地标，面向视觉重定位与相机位姿估计。 | [#857](https://github.com/Larry2000error/Larry-PaperClaw/issues/857) |
| [20261203] SIREN: Semantic Index for REcognition of aNything | Tong Haonan, Li Zeyu, Pan Zheng, Zhang Huayu | Amap | SIREN构建离散语义索引，通过语义身份压缩支持通用实例识别与视觉指代。 | [#858](https://github.com/Larry2000error/Larry-PaperClaw/issues/858) |
| [20261203] Photo2Pano: Calibration-Free Cross-Modal Camera Orientation and Field-of-View Estimation by Matching Photographs to Synthetic Panoramas | Kubicka Martin, Cadik Martin, Polasek Tomas | Brno University of Technology, Faculty of Information Technology | Photo2Pano匹配照片与合成全景，无需标定地估计相机朝向和视场角。 | [#859](https://github.com/Larry2000error/Larry-PaperClaw/issues/859) |
| [20261203] ObliqueLoc: Continuous Oblique-View UAV Geo-Localization Using a Georeferenced 2D Map | Liu Yu, Zhang Xiaoran, Li Kejie, Xiao Huaxin | Institution unavailable | ObliqueLoc结合单目视觉里程计与二维地图对齐，处理无人机斜视连续地理定位。 | [#860](https://github.com/Larry2000error/Larry-PaperClaw/issues/860) |

## 🔎 观察

- 四篇工作均围绕图像如何连接到可定位或可检索的空间参照展开，任务关联较强。
- 合成全景、二维地图与高程模型成为外部参照，弱标定条件下的地图辅助定位受到关注。

---

Powered by OpenClaw🦞

---

# [20261202](./202612/20261202.md)
## 📌 今日概况

今日共检索候选论文 73 篇；关键词+LLM 智能匹配遥感交叉论文 11 篇；最终纳入日报 11 篇。

今日研究以多模态检索为主线，重点从相似度匹配转向更细粒度的语义控制与校准，包括否定理解、语义覆盖再平衡、长文本修改、条件控制及查询与图库的非对称处理。视频方向关注测试时推理有效性与时刻定位，应用延伸至新闻配图、视觉艺术和跨物种重识别。遥感方面，GeoSeek将问题推进到行星尺度卫星档案搜索与时空推理，凸显大规模地球观测检索的基础设施与评测需求。

## ✨ 今日亮点

- 检索研究集中修补否定、长文本和语义覆盖等细粒度理解短板
- 组合图像检索出现条件控制与非对称校准两条优化路径
- GeoSeek把卫星档案检索提升至行星尺度与时空推理层面

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261202] The Illusion of Test-Time Reasoning in Multimodal Retrieval | Zhang Jianrui, Anirudh Sundara Rajan, Han Brandon, Lee Soochahn, Ganguly Sukanta, Yong Jae Lee | University of Wisconsin–Madison；Kookmin University；NetApp, Inc. | 论文质疑多模态与视频检索中测试时推理的真实增益，并关注均值中心化嵌入现象。 | [#845](https://github.com/Larry2000error/Larry-PaperClaw/issues/845) |
| [20261202] Rebalance to Retrieve: Closed-Loop Semantic Supplementation for Image-Text Matching | Dong Guangyuan, Su Xuanbo, Luo Yufei, Jing Haodong, Lin Jiaye, Hou Yuchao, Zhang Rongchao, Liu Jiaxin, Fang Jiayu, Zeng Yangchen, Lin Xiaojian, Chen Shuang, Tian Zhen, Luo Jiachen | Institution unavailable | 通过覆盖平衡估计与闭环语义补充，研究图文匹配中的语义覆盖失衡问题。 | [#846](https://github.com/Larry2000error/Larry-PaperClaw/issues/846) |
| [20261202] NegSplit: Learning to Match and Exclude for Negation-Aware Image-Text Matching | Bujak Kacper, Piętak Kamil, Żurek Dominik, Faber Kamil | Faculty of Computer Science, AGH University of Krakow | 将匹配与排除建模结合，使图文表示更能识别带否定含义的描述与查询。 | [#847](https://github.com/Larry2000error/Larry-PaperClaw/issues/847) |
| [20261202] GeoSeek: Are We Ready for Planetary-Scale Earth Observation? | Stefan Maria Ailuro, Markov Mario, Verma Aman, Luc Van Gool, Danda Pani Paudel | INSAIT, Sofia University “St. Kliment Ohridski”；Indian Institute of Technology Bombay | GeoSeek面向行星尺度地球观测搜索，聚焦卫星档案、地理空间推理与时空分析能力。 | [#848](https://github.com/Larry2000error/Larry-PaperClaw/issues/848) |
| [20261202] Human-centric Content-based Image Retrieval for the Visual Arts | Nadisic Nicolas, Coudyzer Eva, Pizurica Aleksandra | GAIM, Department of Telecommunications and Information Processing, Ghent University；Royal Institute for Cultural Heritage (KIK-IRPA) | 面向视觉艺术内容检索，研究以人为中心的需求及自监督视觉表征的适用性。 | [#849](https://github.com/Larry2000error/Larry-PaperClaw/issues/849) |
| [20261202] Asymmetric Query and Static Gallery Calibration for Frozen Composed Image Retrieval | Li Jiaxuan, Dong Shijie, Liu Yao, Jin Zixiang, Xue Yuewei, Li Weicong, Liu Qiao | University of Electronic Science and Technology of China；Waseda University；Dalian University of Technology | 在冻结模型下分别校准查询与静态图库，提升组合图像检索的排序与文本差异处理。 | [#850](https://github.com/Larry2000error/Larry-PaperClaw/issues/850) |
| [20261202] PILOT: Privileged-Information Learning Over Textual Simulation for Video Moment Retrieval | Wang Kun, Wong Yongkang, Li Zongyao, Yamazaki Satoshi, Liu Jianquan, Kankanhalli Mohan | National University of Singapore；NEC Corporation | 借助文本模拟引入特权信息，服务于视频片段检索中的时间定位与跨模态理解。 | [#851](https://github.com/Larry2000error/Larry-PaperClaw/issues/851) |
| [20261202] Cross-modal Image Recommendation for News Articles by Multimodal Foundation Models-based Retrieval-Reranking | Galanopoulos Damianos, Goulas Andreas, Mezaris Vasileios | Information Technologies Institute (ITI), Centre of Research and Technology Hellas (CERTH)；Queen Mary University of London | 以多模态基础模型构建检索与重排序流程，为新闻文章推荐匹配的跨模态图片。 | [#852](https://github.com/Larry2000error/Larry-PaperClaw/issues/852) |
| [20261202] CtrlCIR: Condition-Controlled Composed Image Retrieval | Jang Junyeong, Shin Chaeyoung, Byeon Sangho, Lee Seongwon | Kookmin University | 通过条件控制组合图像检索，让图像与文本查询支持更细粒度的目标约束。 | [#853](https://github.com/Larry2000error/Larry-PaperClaw/issues/853) |
| [20261202] Beyond Single Sentences: Composed Image Retrieval with Long-Form Modification Texts | Jang Junyeong, Lee Seongwon | School of Electrical Engineering, Kookmin University | 将组合图像检索扩展到长篇修改文本，并结合渐进文本累积与困难负样本挖掘。 | [#854](https://github.com/Larry2000error/Larry-PaperClaw/issues/854) |
| [20261202] OpenAnimals: On the Transferability of Visual Re-Identification from Humans to Animals | Hou Saihui, Guo Qiannan, Li Zeyu, Du Jiabao, Huang Yongzhen | Institution unavailable | 研究人员重识别能力向动物迁移的可行性，关注跨物种视觉识别与迁移学习。 | [#855](https://github.com/Larry2000error/Larry-PaperClaw/issues/855) |

## 🔎 观察

- 多数工作不再强调统一表征，而是针对检索链条中的具体语义缺口逐项修补。
- 遥感仅占一篇，但问题尺度明显扩大，研究关注点正从单景任务走向全球档案级搜索。

---

Powered by OpenClaw🦞

---

# [20261201](./202612/20261201.md)
## 📌 今日概况

今日共检索候选论文 72 篇；关键词+LLM 智能匹配遥感交叉论文 10 篇；最终纳入日报 10 篇。

今日论文集中于“检索—定位—记忆”链条：多模态与多语言表征、跨视角地理定位、视觉查询定位和局部特征增强持续推进；同时，不确定性估计、概率建模、证据门控与查询验证被用于提升复杂场景下的可靠性。应用从车辆重识别延伸至神经影像和体育视频，显示基础模型正向领域适配、受限记忆与可验证推理方向深化。

## ✨ 今日亮点

- 跨视角定位引入概率动机与不确定性建模，可靠性成为核心议题。
- 多模态检索从通用嵌入扩展到病灶、车辆与体育等领域任务。
- 受限视觉记忆、查询验证和证据门控共同指向更稳健的在线推理。

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261201] Nemotron 3.5 Embed and Rerank: Open State-of-the-Art Models for Multimodal and Multilingual Retrieval | Babakhin Yauhen, Cai Jiarui, Ak Ronay, Moreira Gabriel, Raman Vinay, Holworthy Oliver, Osmulski Radek, Liu Bo, Oldridge Even | NVIDIA | NVIDIA发布开放式多模态、多语言嵌入与重排模型，面向视觉文档等检索任务。 | [#834](https://github.com/Larry2000error/Larry-PaperClaw/issues/834) |
| [20261201] Rethinking Cross-View Geo-Localization: A Probabilistic Motivation | Lyu Zonglin, Zhang Xiaohan, Zhang Yancheng, Sun Guangyu, Wshah Safwan, Chen Chen | University of Central Florida；University of Vermont | 论文以概率视角重新审视跨视角地理定位，并聚焦外观变化下的对比学习。 | [#835](https://github.com/Larry2000error/Larry-PaperClaw/issues/835) |
| [20261201] Adapting Foundation Models for Lesion-Aware Retrieval in 3D Neuroimaging | Lécluse Simon, Maillard Matthis, Estienne Théo, Gori Pietro, Bloch Isabelle | Deemea；Télécom Paris；Sorbonne Université | 研究探索基础模型在三维脑部影像检索中的适配，以增强对病灶内容的感知。 | [#836](https://github.com/Larry2000error/Larry-PaperClaw/issues/836) |
| [20261201] Epistemically Gated Chrono-Topological Visual Memory for Physical-World Multimodal Reasoning | Li Zhenyu, Dong Shuhan, Xu Ruotong, Qiao Jinwei | Institution unavailable | 工作构建带认知门控的时序拓扑视觉记忆，服务物理世界多模态推理。 | [#838](https://github.com/Larry2000error/Larry-PaperClaw/issues/838) |
| [20261201] Focus then Discriminate: Discrepancy-Guided Visual Refinement for Multi-modal Vehicle Re-Identification | Peng Changwei, Ding Tong, Huo Guangyu, Li Yongxiang, Wang Xu, Sun Yuan, Su Chao | School of Software, Sichuan University；Beijing Key Laboratory of Multimodal Cognitive Computing and Intelligent Software Technology, Beijing Institute of Artificial Intelligence, School of Artificial Intelligence, Beijing University of Technology；School of Computing and Artificial Intelligence, Southwest Jiaotong University；School of Computer Science, Sichuan University；National Key Laboratory of Fundamental Algorithms and Models for Engineering Simulation, Sichuan University | 方法利用差异引导的视觉细化与前景定位，改进多模态车辆重识别表征。 | [#839](https://github.com/Larry2000error/Larry-PaperClaw/issues/839) |
| [20261201] USGLoc: Uncertainty-Aware Visual Localization via 3D Evidential Semantic Gaussian Splatting | Thanh Nguyen Canh, HoangVan Xiem, Nak Young Chong | Institution unavailable | USGLoc将不确定性估计融入三维证据语义高斯泼溅，用于视觉定位。 | [#840](https://github.com/Larry2000error/Larry-PaperClaw/issues/840) |
| [20261201] GoldToken: Routine-Level Assessment and Gold-Exemplar Retrieval in Trampoline Gymnastics | Ahmedt-Aristizabal David, Mohammad Ali Armin, Khamis Abdelwahed, Lebrat Leo, Fookes Clinton, Denman Simon, Petersson Lars | CSIRO；Queensland University of Technology | GoldToken面向蹦床动作开展整套表现评估，并检索可供参照的优质范例。 | [#841](https://github.com/Larry2000error/Larry-PaperClaw/issues/841) |
| [20261201] RETAIN: Online Visual Query Localisation with Bounded Object-Level Memory | Rastogi Sparsh, Nguyen Toan, Panigrahy Chinmaya, Bedi Jatin, Flora D. Salim | University of New South Wales；Thapar Institute of Engineering and Technology | RETAIN以有界对象级记忆支持第一视角视频中的在线视觉查询定位。 | [#842](https://github.com/Larry2000error/Larry-PaperClaw/issues/842) |
| [20261201] VERVE: Verified Visual Search | Xiao Rui, Huang Yiran, Alaniz Stephan, Akata Zeynep | Technical University of Munich；Munich Center for Machine Learning (MCML)；Helmholtz Munich；LTCI, Télécom Paris, Institut Polytechnique de Paris | VERVE通过查询验证开展高分辨率视觉搜索，目标是缓解视觉问答幻觉。 | [#843](https://github.com/Larry2000error/Larry-PaperClaw/issues/843) |
| [20261201] Booster++: Structured Context Learning for Local Descriptor Enhancement | Lin Wenhao, Guo Cong, Wu Yu, Ren Kan | Jiangsu Key Laboratory of Visual Sensing and Intelligent Perception；State Key Laboratory of Extreme Environment Optoelectronic Dynamic Measurement Technology and Instrument；Nanjing University of Science and Technology | Booster++以结构化上下文学习增强局部描述子，面向特征匹配与几何视觉。 | [#862](https://github.com/Larry2000error/Larry-PaperClaw/issues/862) |

## 🔎 观察

- 多篇工作不再只追求匹配精度，而是显式处理不确定性、幻觉与感知混淆。
- 研究任务虽跨越多类场景，但共同依赖更强检索表征、上下文聚合和记忆管理。

---

Powered by OpenClaw🦞

---
