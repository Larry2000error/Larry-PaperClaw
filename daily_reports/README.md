# Daily Reports

最近三天日报（最新在前）：

# [20261207](./202612/20261207.md)
## 📌 今日概况

今日共检索候选论文 64 篇；关键词+LLM 智能匹配遥感交叉论文 6 篇；最终纳入日报 6 篇。

今日论文集中于“表征—检索—部署—评测”链条：一方面探索通用对比监督、跨视角场景结构与多模态大模型文本修正，提升复杂语义和结构信息的表达；另一方面关注视觉文档检索、开放世界视频查询的效率与边云协同。同时，研究开始审视检索增益中的噪声、误差条和查询依赖，显示该领域正从单纯追求指标提升，转向兼顾可靠性、可扩展性与真实应用约束。

## ✨ 今日亮点

- 通用对比监督与结构一致性成为提升跨模态检索的重要路径
- 检索系统设计更重视边云协同、端侧索引与低传输开销
- 统计显著性与查询依赖被纳入检索增益的可信度审视

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261207] AnyContrast: Representing Anything with General-Purpose Contrastive Supervision | Cui Xuanming, Shlok Kumar Mishra, Bao Wentao, Singh Aashu, Wang Zihao, Fan Xiangjun, Xiao Jun, Lim Ser-Nam, Cheng Jianpeng | AI at Meta；University of Central Florida | AnyContrast探索以通用对比监督构建统一多模态表征，面向指令跟随与双编码检索。 | [#876](https://github.com/Larry2000error/Larry-PaperClaw/issues/876) |
| [20261207] StructGeo: Beyond Element Similarity via Scene Structure Consistency for UAV-Satellite Geo-Localization | Chen Xuhao, Wei Zhiwei, Zhang Yuanben, Peng Mugen, Xu Wenjia | State Key Laboratory of Networking and Switching Technology, Beijing University of Posts and Telecommunications；Beijing Key Laboratory of Convergent Communications and Networking Technologies in LEO Satellite Systems；School of Geographic Sciences, Hunan Normal University；Aerospace Information Research Institute, Chinese Academy of Sciences | StructGeo以场景结构一致性超越元素相似度，服务无人机与卫星跨视角地理定位。 | [#877](https://github.com/Larry2000error/Larry-PaperClaw/issues/877) |
| [20261207] Refining Noisy Textual Modifiers for Cultural Heritage Composed Image Retrieval with Multimodal Large Language Models | Xu Fan, Luis A. Leiva | University of Luxembourg | 该研究借助多模态大模型修正文化遗产组合图像检索中的噪声文本修饰语。 | [#878](https://github.com/Larry2000error/Larry-PaperClaw/issues/878) |
| [20261207] Efficient yet Effective: Visual Document Retrieval via Plug-and-Play Reconstructive Late Interaction | Pan Song-Liang, Yang Chun, Dong Chao, Wang Da-Han, Zhu Xiaobin, Yin Xu-Cheng | University of Science and Technology Beijing；Xiamen University of Technology | 该工作通过可插拔的重构式后期交互，兼顾视觉文档多向量检索的效率与效果。 | [#879](https://github.com/Larry2000error/Larry-PaperClaw/issues/879) |
| [20261207] Aperture: A Zero-Streaming Edge-Cloud System for Open-World Video Queries | Zhang Miao, Zhang Ruixiao, Zhu Yifei, Wu Guanzhen, Shen Linfeng, Liu Jiangchuan | Simon Fraser University；University of Illinois Urbana-Champaign；Shanghai Jiao Tong University | Aperture提出零流式边云架构，以端侧索引支持开放世界视频查询。 | [#880](https://github.com/Larry2000error/Larry-PaperClaw/issues/880) |
| [20261207] How Much of a Retrieval Gain Is Noise? | Kachroo Raghav | University of California San Diego | 该研究追问检索性能增益中有多少源于噪声，强调误差条、显著性与查询依赖。 | [#881](https://github.com/Larry2000error/Larry-PaperClaw/issues/881) |

## 🔎 观察

- 研究重点正由单一表征精度扩展到结构建模、系统效率和评测可信度的协同优化。
- 多篇工作围绕检索展开，说明统一表示与低成本搜索仍是遥感及相邻视觉任务的共同瓶颈。

---

Powered by OpenClaw🦞

---

# [20261206](./202612/20261206.md)
## 📌 今日概况

今日共检索候选论文 28 篇；关键词+LLM 智能匹配遥感交叉论文 4 篇；最终纳入日报 3 篇。

今日研究聚焦可信检索与统一表征。空地行人重识别引入置信度校准与拒识机制，关注风险和覆盖率的平衡；Omni2Vec探索从全模态语言模型构建统一嵌入，以支持跨模态表示与检索；视觉地点识别则通过精度加权的视觉语言融合开展重排序评估。整体趋势显示，研究重点正从单纯提升匹配能力，转向统一表示、可靠决策与可控不确定性。

## ✨ 今日亮点

- 校准引导的拒识机制提升空地行人检索决策的可信度
- 全模态语言模型被用于构建统一跨模态嵌入空间
- 视觉语言融合以精度加权方式支持地点识别重排序

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261206] Calibration-Guided Abstention for Aerial-Ground Person Re-Identification | Mohammad Sabbir Hossain, Rashidunnabi Md, Meer Shariful Haque, Mohammad Nurul Hassan, Rashik Sadman, Kailash A. Hambarde | University of Beira Interior；Instituto de Telecomunicações；Instituto Superior de Engenharia do Porto；Polytechnic of Porto；Iscte—Instituto Universitário de Lisboa | 该研究面向空地行人重识别，引入置信度校准与拒识以权衡风险和覆盖率。 | [#872](https://github.com/Larry2000error/Larry-PaperClaw/issues/872) |
| [20261206] Omni2Vec: From Omni-Modal Language Models to Unified Embeddings | Lu Xuan, Huang Haohang, Li Qiang, Lin Weixiong, Zhao Anhao, Tong Junlong, Zhang Yuxuan, Meng Rui, Shen Xiaoyu | Eastern Institute of Technology, Ningbo；Shanghai Jiao Tong University；Google AI Research；Tongji University；Independent Researcher；University of British Columbia | Omni2Vec探索将全模态语言模型转化为统一嵌入，用于跨模态表示与检索。 | [#873](https://github.com/Larry2000error/Larry-PaperClaw/issues/873) |
| [20261206] Precision-Weighted Visual-Language Reranking for Visual Place Recognition: A Controlled Evaluation | Azwad Raza Chowdhury | Victorian Institute of Technology | 该研究在视觉地点识别中评估精度加权的视觉语言融合与重排序方案。 | [#874](https://github.com/Larry2000error/Larry-PaperClaw/issues/874) |

## 🔎 观察

- 三项工作均围绕检索链路展开，但分别侧重拒识可靠性、表示统一性与排序融合。
- 置信度校准同时出现在识别与重排序语境中，反映可靠决策正成为重要研究关注点。

---

Powered by OpenClaw🦞

---

# [20261205](./202612/20261205.md)
## 📌 今日概况

今日共检索候选论文 8 篇；关键词+LLM 智能匹配遥感交叉论文 2 篇；最终纳入日报 2 篇。

今日两项工作均聚焦多模态图像检索，但切入点不同：一项面向组合图像检索，通过“解绑定—编辑—重绑定”思路处理细粒度组件与自适应编辑；另一项关注多模态检索增强生成中的长尾图像搜索，以查询感知嵌入改善弱关键词查询与检索公平性。整体趋势显示，研究正从统一表征转向更细粒度、查询条件化且兼顾长尾分布的检索机制。

## ✨ 今日亮点

- 组合图像检索开始强调组件解耦与自适应编辑能力。
- 查询感知嵌入成为改善长尾图像搜索的重要方向。
- 检索研究同时关注细粒度匹配、弱查询和公平性。

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261205] Unbind, Edit, Then Rebind: On Adaptive Editing for Composed Image Retrieval | Lou Xuhang, Li Jun, Tang Haomiao, Xia Shu-Tao, Wang Jinpeng | Tsinghua Shenzhen International Graduate School, Tsinghua University；Peng Cheng Laboratory；Harbin Institute of Technology, Shenzhen；Tencent Inc. | 该研究以解绑定、编辑和重绑定流程探索组合图像检索中的细粒度自适应编辑。 | [#869](https://github.com/Larry2000error/Larry-PaperClaw/issues/869) |
| [20261205] LongShot: Query-Aware Embedding Spaces for Long-Tailed Image Search in Multimodal Retrieval-Augmented Generation | Serna-Aguilera Manuel, Truong Thanh-Dat, Irungu Mercy, Hudson Neal Trice, Dobbs Page, Luu Khoa | Department of Electrical Engineering and Computer Science, University of Arkansas；Fay W. Boozman College of Public Health, University of Arkansas for Medical Sciences；CVIU Lab, University of Arkansas | LongShot面向多模态检索增强生成，以查询感知嵌入处理长尾图像与弱关键词查询。 | [#870](https://github.com/Larry2000error/Larry-PaperClaw/issues/870) |

## 🔎 观察

- 两项工作均在突破固定全局表征，转向由组件或查询动态调节检索空间。
- 长尾与公平性被纳入检索设计，反映研究目标正从平均性能扩展至困难样本。

---

Powered by OpenClaw🦞

---
