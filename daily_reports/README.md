# Daily Reports

最近三天日报（最新在前）：

# [20261208](./202612/20261208.md)
## 📌 今日概况

今日共检索候选论文 48 篇；关键词+LLM 智能匹配遥感交叉论文 7 篇；最终纳入日报 7 篇。

今日研究聚焦跨模态检索、时空定位与目标重识别，强调复杂场景中的语义对齐和空间时间推理。多项工作通过对比特征、显著点监督、双编码器及文本图像合成提升定位或检索能力；合成到真实迁移也被用于降低动物标识数据采集成本。同时，面向城市活动理解、自动驾驶、畜牧跟踪和农林监测的新基准与多模态数据集，显示研究正进一步走向真实应用场景。

## ✨ 今日亮点

- 城市活动基准强化跨地点、跨时间的组合式场景理解能力
- 合成数据与跨模态对齐成为缓解标注不足的重要技术路线
- 研究更加关注检索准确率、计算成本与实际部署之间的平衡

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261208] ALiBi-Bench: Activity-Linked Inter-location Benchmark for Compositional Geo-Temporal Grounding in Urban Scenes | Katsumata Kei, Kogure Hina, Sugiura Komei, Miyanishi Taiki | Keio University；The University of Tokyo | ALiBi-Bench面向城市场景，评测活动关联的跨地点组合式地理时序定位能力。 | [#883](https://github.com/Larry2000error/Larry-PaperClaw/issues/883) |
| [20261208] VectorReLoc: Reliable Vectorized SD Map Visual Re-localization with Contrastive Feature Alignment | Liu Ziming, Xiang Quanjie, Wang Yun, Wang Yiting, Chao Wen, Xu Zhuanjian, Wang Leichen, Sun Hao, Gao Guangyu | Bosch Research；Bosch Cross-domain Computing Solutions(XC)；Beijing Institute of Technology | VectorReLoc通过对比特征对齐和位姿偏移估计，研究矢量化标准地图视觉重定位。 | [#884](https://github.com/Larry2000error/Larry-PaperClaw/issues/884) |
| [20261208] SPAN: Salient Point-Guided Supervision for Zero-Shot Video Moment Retrieval | Peng Wenjie, Ke Quhui, Li Yikai, Sun Lei, Huang Shuangping | South China University of Technology；Pazhou Lab | SPAN利用显著时间点监督与点描述对齐，探索零样本视频时刻检索方法。 | [#885](https://github.com/Larry2000error/Larry-PaperClaw/issues/885) |
| [20261208] Useful Complementarity in Vehicle Re-Identification: Accuracy and Computational Cost | Wang Yu, Yang HongYu | Institution unavailable | 该研究分析双编码器特征互补性，兼顾车辆重识别准确率与计算成本。 | [#886](https://github.com/Larry2000error/Larry-PaperClaw/issues/886) |
| [20261208] Fully Automated Text-Image Synthesis for Robust Text-Based Person Retrieval | Liu Delong, Li Haiwen, Hou Zhaohui, Chen Weishu, Su Fei, Zhao Zhicheng | School of Artificial Intelligence, Beijing University of Posts and Telecommunications；SenseTime；Beijing Key Laboratory of Network System and Network Culture；Key Laboratory of Interactive Technology and Experience System, Ministry of Culture and Tourism | 该方法结合大语言模型与扩散模型，自动合成文本图像数据以增强行人检索。 | [#887](https://github.com/Larry2000error/Larry-PaperClaw/issues/887) |
| [20261208] Synthetic-to-Real Ear Tag Detection and Reading for Swine Re-Identification and Long-Term Tracking | Duong Dong, Bhujel Anil, Morris Daniel | Michigan State University | 该研究以合成到真实迁移实现猪耳标检测和识读，支持长期个体跟踪。 | [#888](https://github.com/Larry2000error/Larry-PaperClaw/issues/888) |
| [20261208] Agroforestree: A Multimodal Dataset for Individual Tree Detection and Species Identification | Sachdeva Siddharth, Tadeparti Sidharth, Ingelsson Hugo, Lopez Isabel, Nalawade Aaditya, Salecha Aadesh, Biradar Chandrashekhar, David B Lobell | Institution unavailable | Agroforestree提供面向农林系统的多模态数据，支持单木检测与树种识别。 | [#889](https://github.com/Larry2000error/Larry-PaperClaw/issues/889) |

## 🔎 观察

- 从基准构建到合成数据生成，数据供给方式正成为模型能力提升的重要变量。
- 任务覆盖交通、城市、畜牧和农林，表明视觉定位与识别技术正加速面向行业场景细化。

---

Powered by OpenClaw🦞

---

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
