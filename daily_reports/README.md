# Daily Reports

最近三天日报（最新在前）：

# [20261213](./202612/20261213.md)
## 📌 今日概况

今日共检索候选论文 2 篇；关键词+LLM 智能匹配遥感交叉论文 1 篇；最终纳入日报 1 篇。

今日候选列表仅收录一篇杂货商品图像检索论文，研究重点是在保持现有商品目录不变的条件下，通过查询端自适应实现高效、精确的商品匹配。研究涉及对比学习与困难负样本挖掘，关注细粒度图像检索中的相似目标区分问题。相关思路对遥感影像检索具有潜在参考价值，但尚缺乏遥感场景下的验证，现有样本不足以判断遥感智能研究的整体趋势。

## ✨ 今日亮点

- 保持商品目录不变，通过查询端自适应优化检索。
- 结合对比学习与困难负样本挖掘，关注精确商品匹配。
- 细粒度图像检索思路对遥感相似目标区分具有借鉴潜力。

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261213] Efficient Exact-Product Grocery Retrieval with Catalog-Preserving Query Adaptation | Snehal Singh Tomar, Maleky Ali, Karuturi Pradeep, Shishir Kumar Prasad | Stony Brook University；Instacart | 研究通过保持商品目录不变的查询端自适应方法，实现高效的精确商品图像检索。 | [#911](https://github.com/Larry2000error/Larry-PaperClaw/issues/911) |

## 🔎 观察

- 查询端自适应有望降低大规模遥感影像库更新带来的计算成本。
- 困难负样本挖掘或有助于区分外观相似的遥感目标，实际效果仍需验证。

---

Powered by OpenClaw🦞

---

# [20261212](./202612/20261212.md)
## 📌 今日概况

今日共检索候选论文 7 篇；关键词+LLM 智能匹配遥感交叉论文 1 篇；最终纳入日报 1 篇。

今日仅收录一篇论文，研究聚焦多任务学习中的生物特征隐私与身份信息泄露问题。该研究以人脸和人体嵌入特征为对象，关注不同任务输出中可能保留的身份信息，并探讨如何衡量个体被重新识别的风险。该方向对涉及人员感知的遥感视觉应用具有潜在参考价值，但现有候选信息尚不足以判断其在遥感场景中的适用性及整体研究趋势。

## ✨ 今日亮点

- 关注多任务模型输出中可能保留的个体身份信息
- 将人脸与人体嵌入特征纳入身份重识别风险研究
- 从生物特征隐私角度审视多任务学习的信息泄露风险

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261212] Identity Lives in the Task Outputs: Measuring Re-identification Risk in Multitask Face and Body Embeddings | Ornelas Ricardo, Ng Kianna, Greer Ross | University of California, Merced | 研究多任务人脸与人体嵌入特征中的身份信息泄露问题，评估个体重识别风险。 | [#909](https://github.com/Larry2000error/Larry-PaperClaw/issues/909) |

## 🔎 观察

- 多任务视觉模型的隐私评估应关注各项任务输出中潜在的身份信息。
- 相关研究对遥感人员感知具有潜在借鉴价值，实际适用性仍需专门验证。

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
