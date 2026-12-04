# Daily Reports

最近三天日报（最新在前）：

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

# [20261130](./202611/20261130.md)
## 📌 今日概况

今日共检索候选论文 79 篇；关键词+LLM 智能匹配遥感交叉论文 8 篇；最终纳入日报 8 篇。

今日研究聚焦跨视角地理定位与多模态检索。前三项工作分别从密集训练样本匹配、免训练后处理和区域证据建模切入，反映定位研究正转向细粒度空间推理。同时，遥感视觉语言模型、城市概念学习及点云—图像融合持续拓展跨模态检索边界；通用嵌入模型与消费照片域差异研究，也为遥感模型的迁移和实际部署提供参考。

## ✨ 今日亮点

- 跨视角地理定位连续出现三项研究，重点转向空间证据与推理流程。
- 遥感视觉语言模型被用于零样本多重检索，凸显统一语义表示趋势。
- 城市分析开始结合掩膜定位与概念获取，增强视觉语义的可解释性。

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261130] Match the Positive to the Index: Why Whole-Tile Training Limits Dense Cross-View Geo-Localization | Fabian Deuser, Tobias Hallmen, Jasmin Steinbrecher, Martin Werner, Norbert Oswald | University of the Bundeswehr Munich；University of Augsburg；Technical University of Munich | 分析整幅瓦片训练对密集跨视角地理定位的限制，强调正样本与空间索引匹配。 | [#825](https://github.com/Larry2000error/Larry-PaperClaw/issues/825) |
| [20261130] Diagnose, Then Correct: Training-Free Post-Processing for Cross-View Geo-Localization | Yehong Jiang, Wilson Cao | Massachusetts Institute of Technology | 面向跨视角地理定位提出免训练后处理思路，通过先诊断再校正优化定位结果。 | [#826](https://github.com/Larry2000error/Larry-PaperClaw/issues/826) |
| [20261130] Match Before You Merge: Region Evidence as a Spatial Inductive Bias for Cross-View Localization | Jialang Liu, Tianfang Tong, Le Zhou, Yingmei Wei, Yanming Guo | National University of Defense Technology；Changsha University of Science and Technology；Shanghai Jiao Tong University | 在跨视角定位中先匹配区域证据再进行融合，以引入更明确的空间归纳偏置。 | [#827](https://github.com/Larry2000error/Larry-PaperClaw/issues/827) |
| [20261130] Remote Sensing Vision-Language Models for Zero-Shot Multi-Retrieval | Roy Hachnochi, Bolous Jaber, Vered Silverman, Yotam Gigi, George Leifman, Tomer Shekel, Genady Beryozkin | Google Research；QualityAI（相关工作在 Google 完成） | 探索遥感视觉语言模型的零样本多重检索能力，面向多种检索需求统一表示。 | [#828](https://github.com/Larry2000error/Larry-PaperClaw/issues/828) |
| [20261130] CityPedia: Mask-Grounded Concept Acquisition for Urban Visual Analysis | Zhang Ruixuan, Zhang Juexiao, Liu Zerun, Ozbay Kaan, Feng Chen | New York University | 以掩膜定位为基础学习城市视觉概念，服务于细粒度城市图像理解与分析。 | [#830](https://github.com/Larry2000error/Larry-PaperClaw/issues/830) |
| [20261130] The Photo Gap: How Much Retrieval Accuracy Consumer Photographs Cost Zero-Shot Fashion Encoders | Mohanty Reem | Glo AI Inc. (Bannabre) | 评估消费级照片带来的领域差异，分析其对零样本时尚图像检索准确率的影响。 | [#831](https://github.com/Larry2000error/Larry-PaperClaw/issues/831) |
| [20261130] PIF-3D: Segmentation-Free Point-Image Fusion for Fine-Grained Text-to-3D Retrieval | Sinha Sankalp, Stricker Didier, Muhammad Zeshan Afzal | German Research Center for Artificial Intelligence (DFKI)；RPTU Kaiserslautern-Landau | 无需预先分割即可融合点云与图像信息，用于细粒度文本到三维对象检索。 | [#832](https://github.com/Larry2000error/Larry-PaperClaw/issues/832) |
| [20261130] Clipstral: Image, Video, and Multilingual Text Embedder | Tomasini Umberto, Baldassarre Federico, Menneer Rupert, Futeral Matthieu, Josselin Somerville Roberts, André Matthieu, Thimonier Hugo, Cha Sean, Tep Kilian, Gottlob Emmanuel, Hodan Tomas, Vaze Sagar, Buhendwa Aaron, Bounhar Abdelaziz, Somani Abhijeet, Kabra Aditi, Valente Adrian, Petralia Adrien, Sadé Adrien, ..., Csákány Zsófia | Institution unavailable | 构建覆盖图像、视频和多语言文本的双编码嵌入模型，支持统一跨模态检索。 | [#833](https://github.com/Larry2000error/Larry-PaperClaw/issues/833) |

## 🔎 观察

- 跨视角定位的关注点正从全局特征匹配转向区域对应、误差诊断和细粒度监督。
- 遥感研究与通用多模态检索技术进一步交汇，但跨领域迁移仍需重视数据分布差异。

---

Powered by OpenClaw🦞

---

# [20261129](./202611/20261129.md)
## 📌 今日概况

今日共检索候选论文 34 篇；关键词+LLM 智能匹配遥感交叉论文 1 篇；最终纳入日报 1 篇。

今日候选研究聚焦多模态检索增强生成系统的安全风险，核心议题是仅通过图像实施检索投毒，并以保真度感知方式设计对抗扰动。论文关注向知识库注入受污染图像后，可能干扰后续检索与生成链路的问题，体现出多模态RAG安全研究正从文本侧威胁扩展到视觉侧，同时开始重视攻击效果与图像表观质量之间的平衡。

## ✨ 今日亮点

- 提出面向多模态RAG的纯图像检索投毒问题
- 以保真度感知设计协调扰动效果与图像质量
- 关注知识库污染对检索及下游生成链路的影响

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261129] FAIRP: Fidelity-Aware Image-Only Retrieval Poisoning in Multimodal RAG | Ju Shuo, Chen Huashan, Li Haotang, Peng Kebin, Liu Feng, He Sen, Xu Han | Institute of Information Engineering；University of the Chinese Academy of Sciences；University of Arizona；East Carolina University | FAIRP研究多模态RAG中的纯图像检索投毒，并强调攻击效果与视觉保真度的协调。 | [#829](https://github.com/Larry2000error/Larry-PaperClaw/issues/829) |

## 🔎 观察

- 视觉知识库正成为多模态RAG新的攻击入口，防护范围需超越文本内容审查。
- 保真度被纳入攻击设计，说明低可见扰动可能成为多模态系统安全评估的重要方向。

---

Powered by OpenClaw🦞

---
