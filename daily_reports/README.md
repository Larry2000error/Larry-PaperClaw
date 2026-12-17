# Daily Reports

最近三天日报（最新在前）：

# [20261214](./202612/20261214.md)
## 📌 今日概况

今日共检索候选论文 57 篇；关键词+LLM 智能匹配遥感交叉论文 8 篇；最终纳入日报 8 篇。

今日候选论文主要聚焦多模态检索、视频搜索与跨模态行人重识别，研究重点包括细粒度生成对齐、时序路径优化、资源受限条件下的自适应检索，以及固定嵌入空间中的组合图像检索。部分工作进一步探索智能体搜索、扩散先验和可解释概念在检索中的应用。今日暂无直接面向遥感场景的论文，但相关方法对遥感影像检索与跨模态匹配具有潜在参考价值。

## ✨ 今日亮点

- 视频检索研究关注事件时序关系与硬件资源约束下的自适应策略
- 智能体深度搜索与扩散先验为跨模态目标重识别提供新思路
- 非对称编码与可解释概念建模拓展多模态检索方法

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261214] FiGen: Fine-Grained Generation for Interaction-Enhanced Pre-Ranking in Short-Video Search | Qi Xiaohua, Li Zan, Jiang Xiaoze, Zhuo Jingwei, Zhan Kaiqiao, Li Xuanping | Kuaishou Technology | FiGen引入细粒度生成对齐机制，增强短视频搜索预排序中的特征交互。 | [#913](https://github.com/Larry2000error/Larry-PaperClaw/issues/913) |
| [20261214] TEMPO-P: Evidence-Aware Temporal Path Optimization for Ordered Multimodal Event Retrieval in Video | Tran Minh-Huy, Nguyen Minh-Khoi, Vo Van-Thinh, Nguyen-Tran Anh-Quan, Nguyen Duy-Tan, Loi Nguyen Khanh | HCMUT EE Machine Learning & IoT Lab；Ho Chi Minh City University of Technology；VNU-HCM | TEMPO-P通过感知证据的时序路径优化，实现视频中有序多模态事件的检索。 | [#914](https://github.com/Larry2000error/Larry-PaperClaw/issues/914) |
| [20261214] Adaptive Multimodal Video Retrieval under Resource Constraints for Known-Item Search | Son Q. D. Phan, Nguyen Hoang-Quan, Hong Phuc Nguyen Ho, Chu Minh-Nguyen, Tien Dung Nguyen, Vo Van-Thinh, Doan Nhat-Tan, Loi Nguyen Khanh | HCMUT EE Machine Learning & IoT Lab；Ho Chi Minh City University of Technology；VNU-HCM | 针对资源受限环境，研究结合硬件自适应策略与稀疏稠密检索的多模态视频搜索方法。 | [#915](https://github.com/Larry2000error/Larry-PaperClaw/issues/915) |
| [20261214] ALiCE: Asymmetric Encoders for Composed Image Retrieval in Locked Spaces | Poirson Patrick, Huynh Chuong, Mahadev Rohan, Deng Rui, Xue David, Wu Hao-Yu, Kislyuk Dmitry | Pinterest Inc. | ALiCE采用非对称编码器，在固定嵌入空间中开展组合图像检索。 | [#916](https://github.com/Larry2000error/Larry-PaperClaw/issues/916) |
| [20261214] CLUE-ReID: Benchmarking Investigative Person Re-Identification with Agentic Deep Search | Yang Yutong, Wang Wenxuan, Liu Shuo, Hu Peng, Yang Mouxing, Peng Xi | Sichuan University；National Key Laboratory of Fundamental Algorithms and Models for Engineering Simulation | CLUE-ReID构建调查式行人重识别基准，探索智能体深度搜索与多摄像头时空定位。 | [#917](https://github.com/Larry2000error/Larry-PaperClaw/issues/917) |
| [20261214] Rethinking Diffusion for VI-ReIDa: From Pixels to Priors | Li Qing, Xiao Jiesheng, Chen Junzhou, Yan Chuan, Peng Xiaojiang | Institution unavailable | 研究将扩散模型的应用重点从像素生成转向先验利用，服务于可见光与红外行人重识别。 | [#918](https://github.com/Larry2000error/Larry-PaperClaw/issues/918) |
| [20261214] BRUSH: Bottleneck Retrieval Using Stain-level Human-interpretable concepts | Musiał Sebastian, Szymocha Michał, Zeppelzauer Matthias, Zieliński Bartosz, Danel Tomasz, Rymarczyk Dawid | Jagiellonian University；AGH University of Krakow；University of Applied Sciences St. Pölten；Ardigen SA | BRUSH利用染色层面的可解释概念构建概念瓶颈，开展细胞图像与化学结构跨模态检索。 | [#927](https://github.com/Larry2000error/Larry-PaperClaw/issues/927) |
| [20261214] FlourishFinder: Expert-Guided Similarity Search for Medieval Pen Flourishing | Kibler Florian, Huber Jakob, Miloradović Aleksandar, Müller Tiffany, San-Diego Franz-Steven, Schmidt Raphael, Wu Christina, Chegini Mohammad, Babic Andreas, Seidl Markus, Zeppelzauer Matthias, Slijepčević Djordje | University of Applied Sciences St. Pölten | FlourishFinder结合专家指导与度量学习，开展中世纪手稿装饰笔迹相似性检索。 | [#928](https://github.com/Larry2000error/Larry-PaperClaw/issues/928) |

## 🔎 观察

- 时序路径优化可为多时相遥感影像中的有序变化事件检索提供方法参考。
- 固定嵌入空间与资源自适应检索值得关注，其在大规模遥感影像库中的适用性仍待验证。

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
