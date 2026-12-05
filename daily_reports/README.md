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

今日论文以多模态检索为主线，覆盖图文匹配、组合图像检索、视频时刻定位与跨物种重识别。研究重点集中于表示校准、语义补充、否定建模、条件控制和长文本理解，同时反思测试时推理的真实增益。遥感方向则检验行星尺度地球观测搜索与时空推理能力，显示大规模卫星档案检索正成为新的评测场景。

## ✨ 今日亮点

- 多篇工作围绕检索校准与语义补足，改善查询和候选库的匹配平衡。
- 组合图像检索扩展到条件控制、长文本修改和冻结模型适配。
- 行星尺度地球观测搜索受到关注，重点考察地理与时空推理。

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261202] The Illusion of Test-Time Reasoning in Multimodal Retrieval | Zhang Jianrui, Anirudh Sundara Rajan, Han Brandon, Lee Soochahn, Ganguly Sukanta, Yong Jae Lee | University of Wisconsin–Madison；Kookmin University；NetApp, Inc. | 研究质疑多模态检索中测试时推理的表面增益，并关注嵌入中心化影响。 | [#845](https://github.com/Larry2000error/Larry-PaperClaw/issues/845) |
| [20261202] Rebalance to Retrieve: Closed-Loop Semantic Supplementation for Image-Text Matching | Dong Guangyuan, Su Xuanbo, Luo Yufei, Jing Haodong, Lin Jiaye, Hou Yuchao, Zhang Rongchao, Liu Jiaxin, Fang Jiayu, Zeng Yangchen, Lin Xiaojian, Chen Shuang, Tian Zhen, Luo Jiachen | Institution unavailable | 提出闭环语义补充思路，针对图文匹配中的语义覆盖不均衡进行再平衡。 | [#846](https://github.com/Larry2000error/Larry-PaperClaw/issues/846) |
| [20261202] NegSplit: Learning to Match and Exclude for Negation-Aware Image-Text Matching | Bujak Kacper, Piętak Kamil, Żurek Dominik, Faber Kamil | Faculty of Computer Science, AGH University of Krakow | 通过同时学习匹配与排除关系，使图文模型更好理解否定表达。 | [#847](https://github.com/Larry2000error/Larry-PaperClaw/issues/847) |
| [20261202] GeoSeek: Are We Ready for Planetary-Scale Earth Observation? | Stefan Maria Ailuro, Markov Mario, Verma Aman, Luc Van Gool, Danda Pani Paudel | INSAIT, Sofia University “St. Kliment Ohridski”；Indian Institute of Technology Bombay | 面向行星尺度地球观测搜索，评估卫星档案中的地理与时空推理能力。 | [#848](https://github.com/Larry2000error/Larry-PaperClaw/issues/848) |
| [20261202] Human-centric Content-based Image Retrieval for the Visual Arts | Nadisic Nicolas, Coudyzer Eva, Pizurica Aleksandra | GAIM, Department of Telecommunications and Information Processing, Ghent University；Royal Institute for Cultural Heritage (KIK-IRPA) | 面向视觉艺术内容检索，引入以人为中心的视角与自监督视觉表示。 | [#849](https://github.com/Larry2000error/Larry-PaperClaw/issues/849) |
| [20261202] Asymmetric Query and Static Gallery Calibration for Frozen Composed Image Retrieval | Li Jiaxuan, Dong Shijie, Liu Yao, Jin Zixiang, Xue Yuewei, Li Weicong, Liu Qiao | University of Electronic Science and Technology of China；Waseda University；Dalian University of Technology | 在冻结组合图像检索中，分别校准动态查询与静态候选库的表示。 | [#850](https://github.com/Larry2000error/Larry-PaperClaw/issues/850) |
| [20261202] PILOT: Privileged-Information Learning Over Textual Simulation for Video Moment Retrieval | Wang Kun, Wong Yongkang, Li Zongyao, Yamazaki Satoshi, Liu Jianquan, Kankanhalli Mohan | National University of Singapore；NEC Corporation | 利用文本模拟提供特权信息，辅助视频片段检索与时间定位学习。 | [#851](https://github.com/Larry2000error/Larry-PaperClaw/issues/851) |
| [20261202] Cross-modal Image Recommendation for News Articles by Multimodal Foundation Models-based Retrieval-Reranking | Galanopoulos Damianos, Goulas Andreas, Mezaris Vasileios | Information Technologies Institute (ITI), Centre of Research and Technology Hellas (CERTH)；Queen Mary University of London | 以多模态基础模型构建检索重排流程，为新闻文章推荐匹配图片。 | [#852](https://github.com/Larry2000error/Larry-PaperClaw/issues/852) |
| [20261202] CtrlCIR: Condition-Controlled Composed Image Retrieval | Jang Junyeong, Shin Chaeyoung, Byeon Sangho, Lee Seongwon | Kookmin University | 通过条件控制组合图像检索，增强图像文本查询的细粒度可控性。 | [#853](https://github.com/Larry2000error/Larry-PaperClaw/issues/853) |
| [20261202] Beyond Single Sentences: Composed Image Retrieval with Long-Form Modification Texts | Jang Junyeong, Lee Seongwon | School of Electrical Engineering, Kookmin University | 研究长篇修改文本下的组合图像检索，并关注渐进文本累积与难负样本。 | [#854](https://github.com/Larry2000error/Larry-PaperClaw/issues/854) |
| [20261202] OpenAnimals: On the Transferability of Visual Re-Identification from Humans to Animals | Hou Saihui, Guo Qiannan, Li Zeyu, Du Jiabao, Huang Yongzhen | Institution unavailable | 探讨人类重识别能力向动物场景迁移，关注跨物种视觉识别的可迁移性。 | [#855](https://github.com/Larry2000error/Larry-PaperClaw/issues/855) |

## 🔎 观察

- 检索研究正由统一相似度学习转向对查询、候选和语义缺口的结构化处理。
- 遥感论文数量虽少，但行星尺度搜索表明评测正走向真实的大档案场景。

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
