# Daily Reports

最近三天日报（最新在前）：

# [20261130](./202611/20261130.md)
## 📌 今日概况

五个分类共检得 557 条记录；通过主题初筛 65 篇；最终纳入日报 4 篇。

四篇论文考察不同层级的匹配：地面图像与密集地图裁块、无人机与卫星描述子、跨视角建筑框，以及遥感局部文本与多幅影像。

## ✨ 今日亮点

- 密集索引改变了正样本应如何定义。
- 固定编码器也可单独评估后处理的检索增益。
- 建筑级定位与多目标检索都要求保留局部证据。

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261130] Match the Positive to the Index: Why Whole-Tile Training Limits Dense Cross-View Geo-Localization | Fabian Deuser, Tobias Hallmen, Jasmin Steinbrecher, Martin Werner, Norbert Oswald | University of the Bundeswehr Munich；University of Augsburg；Technical University of Munich | 地面图像检索航拍地图时，密集裁块让邻近参考图更相似，但整块正样本训练不要求区分它们。 | [#825](https://github.com/Larry2000error/Larry-PaperClaw/issues/825) |
| [20261130] Diagnose, Then Correct: Training-Free Post-Processing for Cross-View Geo-Localization | Yehong Jiang, Wilson Cao | Massachusetts Institute of Technology | GeoLIFT 固定无人机与卫星图像编码器，用特征白化、多视图融合及图库分数归一化改善检索。 | [#826](https://github.com/Larry2000error/Larry-PaperClaw/issues/826) |
| [20261130] Match Before You Merge: Region Evidence as a Spatial Inductive Bias for Cross-View Localization | Jialang Liu, Tianfang Tong, Le Zhou, Yingmei Wei, Yanming Guo | National University of Defense Technology；Changsha University of Science and Technology；Shanghai Jiao Tong University | 给定卫星图上的建筑框，先在无人机视图中匹配各局部区域，再汇总证据预测建筑框中心。 | [#827](https://github.com/Larry2000error/Larry-PaperClaw/issues/827) |
| [20261130] Remote Sensing Vision-Language Models for Zero-Shot Multi-Retrieval | Roy Hachnochi, Bolous Jaber, Vered Silverman, Yotam Gigi, George Leifman, Tomer Shekel, Genady Beryozkin | Google Research；QualityAI（相关工作在 Google 完成） | 一块卫星瓦片可包含多个对象，一个局部查询也可对应多个位置。 | [#828](https://github.com/Larry2000error/Larry-PaperClaw/issues/828) |

## 🔎 观察

- 复现实验时应先明确匹配单位是瓦片、局部框还是一组地理位置，再比较排名指标。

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
