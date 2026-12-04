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

今日论文集中于多模态检索、视觉定位与场景记忆。研究一方面通过开放嵌入与重排模型、智能体搜索基准和查询验证，提升跨语言、跨模态检索的可用性与可信度；另一方面引入概率建模、不确定性估计及受限记忆，应对跨视角外观变化、感知混淆和在线定位难题。应用覆盖脑影像病灶、车辆重识别、运动质量评估与第一视角视频，体现基础模型向专业任务适配的趋势。

## ✨ 今日亮点

- 检索研究从相似度匹配扩展到推理、验证与多语言统一建模。
- 概率建模和不确定性表达成为视觉定位可靠性的重要抓手。
- 专业场景强调基础模型适配、细粒度目标感知与有限记忆。

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261201] Nemotron 3.5 Embed and Rerank: Open State-of-the-Art Models for Multimodal and Multilingual Retrieval | Babakhin Yauhen, Cai Jiarui, Ak Ronay, Moreira Gabriel, Raman Vinay, Holworthy Oliver, Osmulski Radek, Liu Bo, Oldridge Even | NVIDIA | Nemotron 3.5以开放嵌入和重排模型支持多模态、多语言及视觉文档检索。 | [#834](https://github.com/Larry2000error/Larry-PaperClaw/issues/834) |
| [20261201] Rethinking Cross-View Geo-Localization: A Probabilistic Motivation | Lyu Zonglin, Zhang Xiaohan, Zhang Yancheng, Sun Guangyu, Wshah Safwan, Chen Chen | University of Central Florida；University of Vermont | 该研究以概率视角重审跨视角地理定位，并用ProbInfoNCE应对外观变化。 | [#835](https://github.com/Larry2000error/Larry-PaperClaw/issues/835) |
| [20261201] Adapting Foundation Models for Lesion-Aware Retrieval in 3D Neuroimaging | Lécluse Simon, Maillard Matthis, Estienne Théo, Gori Pietro, Bloch Isabelle | Deemea；Télécom Paris；Sorbonne Université | 研究将基础模型适配于三维脑影像检索，突出对病灶内容的感知能力。 | [#836](https://github.com/Larry2000error/Larry-PaperClaw/issues/836) |
| [20261201] CruxSearch: Benchmarking Reasoning-Intensive Multimodal Agentic Search | Sun Minhao, Tao Eric, Huang Li, Liu Liyan, Wu Zhijing, Yu Xiaohan, Mei Lang, Feng Chao, Ma Jinchao, Kang Sichen, Mo Siyu, Ma Ziao, Wang Ying, Chen Chong | Beijing Institute of Technology；Huawei | CruxSearch构建高推理强度的多模态智能体搜索基准，关注视觉证据核验。 | [#837](https://github.com/Larry2000error/Larry-PaperClaw/issues/837) |
| [20261201] Epistemically Gated Chrono-Topological Visual Memory for Physical-World Multimodal Reasoning | Li Zhenyu, Dong Shuhan, Xu Ruotong, Qiao Jinwei | Institution unavailable | 该工作提出带认知门控的时序拓扑视觉记忆，用于物理世界多模态推理。 | [#838](https://github.com/Larry2000error/Larry-PaperClaw/issues/838) |
| [20261201] Focus then Discriminate: Discrepancy-Guided Visual Refinement for Multi-modal Vehicle Re-Identification | Peng Changwei, Ding Tong, Huo Guangyu, Li Yongxiang, Wang Xu, Sun Yuan, Su Chao | School of Software, Sichuan University；Beijing Key Laboratory of Multimodal Cognitive Computing and Intelligent Software Technology, Beijing Institute of Artificial Intelligence, School of Artificial Intelligence, Beijing University of Technology；School of Computing and Artificial Intelligence, Southwest Jiaotong University；School of Computer Science, Sichuan University；National Key Laboratory of Fundamental Algorithms and Models for Engineering Simulation, Sichuan University | 方法先聚焦再判别，以差异引导视觉细化提升多模态车辆重识别。 | [#839](https://github.com/Larry2000error/Larry-PaperClaw/issues/839) |
| [20261201] USGLoc: Uncertainty-Aware Visual Localization via 3D Evidential Semantic Gaussian Splatting | Thanh Nguyen Canh, HoangVan Xiem, Nak Young Chong | Institution unavailable | USGLoc结合三维语义高斯泼溅与证据不确定性建模开展视觉定位。 | [#840](https://github.com/Larry2000error/Larry-PaperClaw/issues/840) |
| [20261201] GoldToken: Routine-Level Assessment and Gold-Exemplar Retrieval in Trampoline Gymnastics | Ahmedt-Aristizabal David, Mohammad Ali Armin, Khamis Abdelwahed, Lebrat Leo, Fookes Clinton, Denman Simon, Petersson Lars | CSIRO；Queensland University of Technology | GoldToken面向蹦床成套动作，联合进行视频分段、质量评估与金标准样例检索。 | [#841](https://github.com/Larry2000error/Larry-PaperClaw/issues/841) |
| [20261201] RETAIN: Online Visual Query Localisation with Bounded Object-Level Memory | Rastogi Sparsh, Nguyen Toan, Panigrahy Chinmaya, Bedi Jatin, Flora D. Salim | University of New South Wales；Thapar Institute of Engineering and Technology | RETAIN以容量受限的目标级记忆，实现第一视角视频中的在线视觉查询定位。 | [#842](https://github.com/Larry2000error/Larry-PaperClaw/issues/842) |
| [20261201] VERVE: Verified Visual Search | Xiao Rui, Huang Yiran, Alaniz Stephan, Akata Zeynep | Technical University of Munich；Munich Center for Machine Learning (MCML)；Helmholtz Munich；LTCI, Télécom Paris, Institut Polytechnique de Paris | VERVE通过查询验证开展高分辨率视觉搜索，重点降低视觉问答幻觉。 | [#843](https://github.com/Larry2000error/Larry-PaperClaw/issues/843) |

## 🔎 观察

- 多篇工作把可信度纳入模型设计，说明检索与定位正由精度竞争转向可验证性竞争。
- 记忆、概率和证据建模频繁出现，反映复杂开放场景下的稳健性已成为共同瓶颈。

---

Powered by OpenClaw🦞

---
