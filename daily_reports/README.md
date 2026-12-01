# Daily Reports

最近三天日报（最新在前）：

# [20261130](./202611/20261130.md)

## 检索概况

12 月 1 日复查：按 UTC 首次投稿日期，在 cs.CV、cs.IR、cs.AI、cs.LG、eess.IV 共检得 **557 条**，**65 篇通过主题初筛**。下列 4 篇为摘要核读精选，不是全部候选的全文评审。

## 值得关注的工作

- [Match the Positive to the Index: Why Whole-Tile Training Limits Dense Cross-View Geo-Localization](https://arxiv.org/abs/2611.40673v1)：地面图像检索航拍地图时，密集裁块让邻近参考图更相似，但整块正样本训练不要求区分它们。作者用最近裁块作正样本，邻近裁块作距离加权的软目标。

- [Diagnose, Then Correct: Training-Free Post-Processing for Cross-View Geo-Localization](https://arxiv.org/abs/2611.40191v1)：GeoLIFT 固定无人机与卫星图像编码器，用特征白化、多视图融合及图库分数归一化改善检索。

- [Match Before You Merge: Region Evidence as a Spatial Inductive Bias for Cross-View Localization](https://arxiv.org/abs/2611.40369v1)：给定卫星图上的建筑框，先在无人机视图中匹配各局部区域，再汇总证据预测建筑框中心。

- [Remote Sensing Vision-Language Models for Zero-Shot Multi-Retrieval](https://arxiv.org/abs/2611.41201v1)：一块卫星瓦片可包含多个对象，一个局部查询也可对应多个位置。论文据此构建遥感图文多目标检索评测，检验场景级对齐是否掩盖细粒度检索问题。


---

# [20261129](./202611/20261129.md)

## 检索概况

12 月 1 日复查：按 UTC 首次投稿日期，在 cs.CV、cs.IR、cs.AI、cs.LG、eess.IV 共检得 **347 条**，**33 篇通过主题初筛**。下列 1 篇为摘要核读精选，不是全部候选的全文评审。

## 值得关注的工作

- [Filtering Framework for Aircraft Localization During Taxiing Using Semantic Segmentation](https://arxiv.org/abs/2611.40163v1)：结合相机图像语义分割与贝叶斯滤波，估计滑行飞机在机场的位置及其不确定性。这是视觉定位的相邻工作，不是跨视角检索。


---

# [20261128](./202611/20261128.md)

## 检索概况

12 月 1 日复查：按 UTC 首次投稿日期，在 cs.CV、cs.IR、cs.AI、cs.LG、eess.IV 共检得 **291 条**，**27 篇通过主题初筛**。下列 1 篇为摘要核读精选，不是全部候选的全文评审。

## 值得关注的工作

- [ViCam3D: Geometry-Supervised Virtual Cameras for Text-3D Scene Retrieval](https://arxiv.org/abs/2611.38902v1)：ViCam3D 用几何覆盖率选择虚拟相机视角，将点云渲染成图像，再用冻结的图文编码器建立索引，支持文本与 3D 场景双向检索。
