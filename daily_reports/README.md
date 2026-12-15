# Daily Reports

最近三天日报（最新在前）：

# [20261212](./202612/20261212.md)
## 📌 今日概况

今日共检索候选论文 7 篇；关键词+LLM 智能匹配遥感交叉论文 1 篇；最终纳入日报 1 篇。

今日仅收录一篇候选论文，聚焦多任务视觉模型中的生物特征隐私问题。研究围绕人脸与人体特征表示，探讨模型任务输出中可能存在的身份信息泄露，并关注如何衡量个体被重新识别的风险。该研究为涉及人员信息的遥感影像分析提供了隐私评估方面的参考，但现有信息尚不足以判断其在遥感场景中的适用性，也难以据此概括领域整体趋势。

## ✨ 今日亮点

- 关注多任务视觉模型输出中潜在的个人身份泄露风险。
- 将人脸与人体特征表示纳入生物特征隐私研究范围。
- 聚焦身份再识别风险的量化评估及其隐私意义。

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261212] Identity Lives in the Task Outputs: Measuring Re-identification Risk in Multitask Face and Body Embeddings | Ornelas Ricardo, Ng Kianna, Greer Ross | University of California, Merced | 研究多任务人脸与人体特征表示中的身份信息泄露及个体再识别风险。 | [#909](https://github.com/Larry2000error/Larry-PaperClaw/issues/909) |

## 🔎 观察

- 视觉模型的隐私评估值得进一步覆盖任务输出中可能保留的身份信息。
- 相关研究对遥感人员分析具有潜在参考价值，实际适用性仍需专门验证。

---

Powered by OpenClaw🦞

---

# [20261211](./202612/20261211.md)
## 📌 今日概况

今日共检索候选论文 38 篇；关键词+LLM 智能匹配遥感交叉论文 3 篇；最终纳入日报 3 篇。

今日三篇候选论文聚焦细粒度视觉检索，应用集中于机械零件与外观设计专利。两篇零件检索研究均涉及多视角渲染，分别探索开放图像编码器在免训练条件下的视觉相似性检索，以及基于CAD文件的精确几何匹配。另一篇研究以专利审查员的引证记录为依据，探索在先设计检索。整体来看，研究关注通用视觉表征与专业领域匹配标准的结合。

## ✨ 今日亮点

- 开放图像编码器的免训练零件检索能力成为评测重点
- 多视角渲染与精确几何匹配应用于机械零件检索
- 专利审查员引证记录为在先设计检索提供评价依据

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261211] Finding CAD Parts from Pictures: A Training-Free Benchmark of Open Image Encoders | Bhatnagar Vidit, Basak Jayanta, Guha Debashis | FutureCraft；SP Jain School of Global Management | 构建免训练评测基准，考察开放图像编码器从照片检索CAD零件的能力。 | [#905](https://github.com/Larry2000error/Larry-PaperClaw/issues/905) |
| [20261211] Exact-Geometry Retrieval of Mechanical Parts from B-rep CAD Files | Bhatnagar Vidit, Basak Jayanta, Guha Debashis | FutureCraft；SP Jain School of Global Management | 基于边界表示的CAD文件，探索机械零件精确几何匹配的零样本检索方法。 | [#906](https://github.com/Larry2000error/Larry-PaperClaw/issues/906) |
| [20261211] Design Patent Prior-Art Retrieval Grounded in Examiner Citations | Jung Youjin, Lee Noah, Min Hyun-seok, Choi Sungchul | Pukyong National University；Tomocube Inc. | 以专利审查员引证记录为依据，研究外观设计专利的细粒度在先设计检索。 | [#907](https://github.com/Larry2000error/Larry-PaperClaw/issues/907) |

## 🔎 观察

- 视觉相似性与几何一致性对应不同检索目标，评测标准需要区分两者。
- 三篇论文均未直接涉及遥感影像，多视角检索方法在遥感场景中的适用性仍待验证。

---

Powered by OpenClaw🦞

---

# [20261210](./202612/20261210.md)
## 📌 今日概况

今日共检索候选论文 48 篇；关键词+LLM 智能匹配遥感交叉论文 4 篇；最终纳入日报 4 篇。

今日研究聚焦图像地理定位与视觉语言模型的空间理解能力。两篇定位论文分别探索引入外部地理知识先验和空间感知对比学习，关注地理信息的利用与定位鲁棒性。另有研究从语言锚定和方向锚定角度分析细粒度视觉匹配中的模型失效问题。此外，视频基础模型在机器人手术相似案例检索中的应用，也为跨领域视觉检索提供了参考。

## ✨ 今日亮点

- 引入免训练地理知识先验，探索图像定位的新路径
- 空间感知对比学习面向大视觉语言模型定位鲁棒性
- 从语言与方向锚定角度诊断细粒度视觉匹配失效

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261210] Know Where Photos Don't: A Place-Knowledge Prior for Image Geolocation | Dissanayake Dinura, Vishal M. Patel | Johns Hopkins University | 结合GeoNames地名知识与CLIP，为图像地理定位引入免训练先验。 | [#900](https://github.com/Larry2000error/Larry-PaperClaw/issues/900) |
| [20261210] Spatially-Aware Contrastive Representation Learning for Robust LVLM-Based Image Geolocation | Liu Chun, Wei Hao, Huo Zhengxiang, Huang Gaoshuang, Zhu Linlin, Xu Tao, Ma Jie | Institution unavailable | 采用空间感知对比表征学习，旨在提高大视觉语言模型的图像定位鲁棒性。 | [#901](https://github.com/Larry2000error/Larry-PaperClaw/issues/901) |
| [20261210] Linguistic and Orientation Anchoring: Diagnosing VLM Failures in Fine-Grained Visual Matching | Feng Shuyue, Caremel Cedric, Shiba Shintaro, Kawahara Yoshihiro | The University of Tokyo | 分析语言锚定与方向锚定对视觉语言模型细粒度视觉匹配的影响。 | [#902](https://github.com/Larry2000error/Larry-PaperClaw/issues/902) |
| [20261210] Retrieving Surgical Experience: Video Foundation Models for Similar-Case Robotic Surgical Assistance | Fazzari Edoardo, Messina Nicola, Vignola Alberto, Morgantini Luca, Falchi Fabrizio, Crivellaro Simone, Stefanini Cesare | Institution unavailable | 利用视频基础模型构建免训练相似手术案例检索框架，辅助机器人手术。 | [#903](https://github.com/Larry2000error/Larry-PaperClaw/issues/903) |

## 🔎 观察

- 外部地理知识与空间表征学习具有互补潜力，值得探索两者的联合应用。
- 视觉匹配中的方向锚定问题提示，遥感跨视角定位评测可进一步关注方向偏差。

---

Powered by OpenClaw🦞

---
