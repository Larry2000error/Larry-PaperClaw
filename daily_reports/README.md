# Daily Reports

最近三天日报（最新在前）：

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

# [20261128](./202611/20261128.md)
## 📌 今日概况

五个分类共检得 291 条记录；通过主题初筛 27 篇；最终纳入日报 1 篇。

ViCam3D 研究如何让图文编码器处理文本与三维场景的双向检索。关键不是增加任意视图，而是让有限的相机视角覆盖有区分度的表面。

## ✨ 今日亮点

- 用几何覆盖率选择虚拟相机视角。
- 渲染后建立可复用的场景视觉索引。

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261128] ViCam3D: Geometry-Supervised Virtual Cameras for Text-3D Scene Retrieval | Tengjia Kang, Fanghui Sun, Jilong Zhang, He Hao, Xingchen Chen, Bairui Luan, Ying Ma | Harbin Institute of Technology | ViCam3D 用几何覆盖率选择虚拟相机视角，将点云渲染成图像，再用冻结的图文编码器建立索引，支持文本与 3D 场景双向检索。 | [#823](https://github.com/Larry2000error/Larry-PaperClaw/issues/823) |

## 🔎 观察

- 比较视角选择方法时要固定渲染预算，否则难以区分收益来自几何覆盖还是更多输入。

---

Powered by OpenClaw🦞

---
