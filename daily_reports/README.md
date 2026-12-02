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

五个分类共检得 347 条记录；通过主题初筛 33 篇；最终纳入日报 1 篇。

今天收录的是视觉定位的相邻工作：飞机滑行时，系统把相机图像分割为语义区域，再用贝叶斯滤波估计位置及不确定性。

## ✨ 今日亮点

- 将高维语义掩码压缩为滤波观测。
- 分别评估位置误差与预测区间的校准。

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261129] Filtering Framework for Aircraft Localization During Taxiing Using Semantic Segmentation | Eleanor J. Prince, Olivia B. Bruvik, Marc R. Schlichting, Sydney M. Katz, Caroline E. Cahilly, Alexandros Tzikas, Arec L. Jamgochian, Robert J. Moss, Mykel J. Kochenderfer | Stanford University | 结合相机图像语义分割与贝叶斯滤波，估计滑行飞机在机场的位置及其不确定性。 | [#824](https://github.com/Larry2000error/Larry-PaperClaw/issues/824) |

## 🔎 观察

- 定位误差低和置信区间可靠是两个问题；这项评估不能直接当作跨视角检索召回率。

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
