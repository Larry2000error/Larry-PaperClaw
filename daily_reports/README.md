# Daily Reports

最近三天日报（最新在前）：

# [20261214](./202612/20261214.md)
## 📌 今日概况

今日共检索候选论文 49 篇；关键词+LLM 智能匹配遥感交叉论文 6 篇；最终纳入日报 6 篇。

今日六篇候选论文主要聚焦多模态检索、视频时序建模与跨模态行人重识别。视频检索研究关注细粒度交互、事件顺序约束及硬件资源适配，图像检索探索固定特征空间下的非对称编码。行人重识别则涉及智能体深度搜索与扩散模型先验。尽管本期未涉及直接面向遥感的研究，其时序对齐、跨模态匹配与资源受限检索方法仍值得遥感领域关注。

## ✨ 今日亮点

- 视频检索引入时序路径优化，关注多模态事件的顺序约束。
- 资源受限场景下的自适应检索兼顾硬件条件与检索策略。
- 跨模态行人重识别探索扩散先验与姿态引导机制。

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261214] FiGen: Fine-Grained Generation for Interaction-Enhanced Pre-Ranking in Short-Video Search | Qi Xiaohua, Li Zan, Jiang Xiaoze, Zhuo Jingwei, Zhan Kaiqiao, Li Xuanping | Kuaishou Technology | FiGen通过细粒度条件生成与对齐机制增强短视频搜索预排序中的特征交互。 | [#913](https://github.com/Larry2000error/Larry-PaperClaw/issues/913) |
| [20261214] TEMPO-P: Evidence-Aware Temporal Path Optimization for Ordered Multimodal Event Retrieval in Video | Tran Minh-Huy, Nguyen Minh-Khoi, Vo Van-Thinh, Nguyen-Tran Anh-Quan, Nguyen Duy-Tan, Loi Nguyen Khanh | HCMUT EE Machine Learning & IoT Lab；Ho Chi Minh City University of Technology；VNU-HCM | TEMPO-P结合证据感知与时序路径优化，研究有序多模态视频事件检索。 | [#914](https://github.com/Larry2000error/Larry-PaperClaw/issues/914) |
| [20261214] Adaptive Multimodal Video Retrieval under Resource Constraints for Known-Item Search | Son Q. D. Phan, Nguyen Hoang-Quan, Hong Phuc Nguyen Ho, Chu Minh-Nguyen, Tien Dung Nguyen, Vo Van-Thinh, Doan Nhat-Tan, Loi Nguyen Khanh | HCMUT EE Machine Learning & IoT Lab；Ho Chi Minh City University of Technology；VNU-HCM | 面向资源受限的视频目标检索，探索硬件自适应的稀疏与稠密检索策略。 | [#915](https://github.com/Larry2000error/Larry-PaperClaw/issues/915) |
| [20261214] ALiCE: Asymmetric Encoders for Composed Image Retrieval in Locked Spaces | Poirson Patrick, Huynh Chuong, Mahadev Rohan, Deng Rui, Xue David, Wu Hao-Yu, Kislyuk Dmitry | Pinterest Inc. | ALiCE采用非对称编码器，研究固定嵌入空间下的组合图像检索。 | [#916](https://github.com/Larry2000error/Larry-PaperClaw/issues/916) |
| [20261214] CLUE-ReID: Benchmarking Investigative Person Re-Identification with Agentic Deep Search | Yang Yutong, Wang Wenxuan, Liu Shuo, Hu Peng, Yang Mouxing, Peng Xi | Sichuan University；National Key Laboratory of Fundamental Algorithms and Models for Engineering Simulation | CLUE-ReID构建调查式行人重识别基准，关注智能体深度搜索与时空定位。 | [#917](https://github.com/Larry2000error/Larry-PaperClaw/issues/917) |
| [20261214] Rethinking Diffusion for VI-ReIDa: From Pixels to Priors | Li Qing, Xiao Jiesheng, Chen Junzhou, Yan Chuan, Peng Xiaojiang | Institution unavailable | 研究扩散先验与姿态引导条件在可见光与红外行人重识别中的应用。 | [#918](https://github.com/Larry2000error/Larry-PaperClaw/issues/918) |

## 🔎 观察

- 有序事件检索中的时序路径优化思路，或可为多时相遥感变化分析提供参考。
- 扩散先验与非对称编码具有跨模态遥感检索的迁移潜力，实际效果仍需验证。

---

Powered by OpenClaw🦞

---

# [20261213](./202612/20261213.md)
## 📌 今日概况

今日共检索候选论文 20 篇；关键词+LLM 智能匹配遥感交叉论文 3 篇；最终纳入日报 3 篇。

今日三篇候选论文均围绕视觉检索展开，主要涉及精确商品检索、图文匹配决策和文档图像退化下的检索鲁棒性。研究关注如何在保留既有图库的条件下优化查询、如何判断检索结果中的图文匹配关系，以及如何通过可控的退化程度评估模型稳定性。虽然三篇论文均未直接涉及遥感场景，但相关方法可为遥感影像检索与跨模态匹配研究提供参考。

## ✨ 今日亮点

- 保留原有商品图库，通过查询端适配优化精确商品检索
- 关注图文检索候选对的匹配决策与判定阈值问题
- 构建退化程度可控的视觉文档检索鲁棒性评测基准

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261213] Efficient Exact-Product Grocery Retrieval with Catalog-Preserving Query Adaptation | Snehal Singh Tomar, Maleky Ali, Karuturi Pradeep, Shishir Kumar Prasad | Stony Brook University；Instacart | 提出保留商品目录的查询适配方法，探索高效的精确商品图像检索。 | [#911](https://github.com/Larry2000error/Larry-PaperClaw/issues/911) |
| [20261213] Accuracy Is Not a Threshold: Image-Text Matching Decisions on Retrieved Pairs | Beňová Ivana, Gregor Michal, Kopčan Jaroslav, Šimko Marián | Brno University of Technology；Kempelen Institute of Intelligent Technologies | 研究检索候选图文对的匹配决策，探讨准确率与判定阈值之间的关系。 | [#925](https://github.com/Larry2000error/Larry-PaperClaw/issues/925) |
| [20261213] Degradis: A Severity-Controlled Corruption-Robustness Benchmark for Visual Document Retrieval | Lal Utkarsh, Hegde Anusha, Arjun Vinayak Chikkankod | Manipal Academy of Higher Education；Technological University Dublin | 提出Degradis基准，通过控制图像退化程度评估视觉文档检索的鲁棒性。 | [#926](https://github.com/Larry2000error/Larry-PaperClaw/issues/926) |

## 🔎 观察

- 查询端适配策略值得在大规模遥感影像库中验证，以评估其降低图库更新成本的潜力。
- 遥感跨模态检索评测可进一步关注匹配阈值选择及不同影像退化程度下的性能变化。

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
