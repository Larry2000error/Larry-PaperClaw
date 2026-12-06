# Daily Reports

最近三天日报（最新在前）：

# [20261203](./202612/20261203.md)
## 📌 今日概况

今日共检索候选论文 55 篇；关键词+LLM 智能匹配遥感交叉论文 4 篇；最终纳入日报 4 篇。

今日论文集中在视觉定位与语义识别，覆盖关键点地标重定位、离散语义索引、照片与合成全景匹配，以及无人机斜视地理定位。整体趋势是减少对传统标定或复杂三维表示的依赖，转向更紧凑的语义表征、跨模态匹配与二维地图对齐，以提升开放场景中的定位和识别能力。

## ✨ 今日亮点

- KeyLoc以关键点而非高斯作为地标，探索视觉重定位的新表示路径
- SIREN通过离散令牌压缩构建语义索引，面向通用实例识别
- Photo2Pano与ObliqueLoc分别推进免标定相机估计和斜视无人机定位

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261203] KeyLoc: Keypoints, Not Gaussians, as Landmarks for Visual Relocalization | Yang Wenlei, Mazzucchelli Alessio, Ricci Elisa, Costante Gabriele, Wang Yiming, Felicioni Simone | Politecnico di Milano；Fondazione Bruno Kessler；Universitat Politècnica de Catalunya；University of Trento；University of Perugia | KeyLoc以关键点地标替代高斯表示，用于特征匹配与相机位姿驱动的视觉重定位。 | [#857](https://github.com/Larry2000error/Larry-PaperClaw/issues/857) |
| [20261203] SIREN: Semantic Index for REcognition of aNything | Tong Haonan, Li Zeyu, Pan Zheng, Zhang Huayu | Amap | SIREN面向广泛对象识别，以离散令牌压缩和语义身份构建可检索的语义索引。 | [#858](https://github.com/Larry2000error/Larry-PaperClaw/issues/858) |
| [20261203] Photo2Pano: Calibration-Free Cross-Modal Camera Orientation and Field-of-View Estimation by Matching Photographs to Synthetic Panoramas | Kubicka Martin, Cadik Martin, Polasek Tomas | Brno University of Technology, Faculty of Information Technology | Photo2Pano将照片与合成全景进行跨模态匹配，同时估计相机朝向和视场角。 | [#859](https://github.com/Larry2000error/Larry-PaperClaw/issues/859) |
| [20261203] ObliqueLoc: Continuous Oblique-View UAV Geo-Localization Using a Georeferenced 2D Map | Liu Yu, Zhang Xiaoran, Li Kejie, Xiao Huaxin | Institution unavailable | ObliqueLoc结合单目视觉里程计与地图对齐，面向连续斜视无人机地理定位。 | [#860](https://github.com/Larry2000error/Larry-PaperClaw/issues/860) |

## 🔎 观察

- 四篇工作中三篇直接涉及空间定位，显示定位仍是遥感与具身视觉交叉的重要议题。
- 多项研究借助合成全景、二维地图或离散索引作为中间表征，反映紧凑先验正受重视。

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
