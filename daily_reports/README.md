# Daily Reports

最近三天日报（最新在前）：

# [20261209](./202612/20261209.md)
## 📌 今日概况

今日共检索候选论文 58 篇；关键词+LLM 智能匹配遥感交叉论文 7 篇；最终纳入日报 7 篇。

今日候选研究呈现两条主线：一是跨视角地理定位从自监督结构学习、弱监督旋转框建模，延伸到对模型是否真正锁定目标的诊断；二是多模态表征关注特征置信度、视频理解与迁移数据价值。与此同时，卫星影像配准开始探索摆脱星历与姿态信息，结合深度特征匹配和有理函数模型实现地理参考。

## ✨ 今日亮点

- 跨视角定位研究同时推进训练方法、目标检测与可靠性诊断。
- 多模态研究开始细分表征置信度、视频情节理解等能力边界。
- 数据价值评估与无外部姿态信息配准体现更强任务适应性。

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261209] Sketch First, Details Later: Reliability-Guided Self-Supervised Cross-View Geo-Localization | Yin Hongrui, Zhang Hongyang, Wang Ziyi, Man On Pun | School of Science and Engineering, The Chinese University of Hong Kong (Shenzhen) | 以可靠性引导的自监督学习先建模跨视角结构，再逐步关注细节。 | [#891](https://github.com/Larry2000error/Larry-PaperClaw/issues/891) |
| [20261209] H2RBoxGeo: Weakly Supervised Rotated Box Learning for Cross-View Object Geo-Localization | Lv Bo, Wu Le, Xiao Xinwang, Wang Guoqi, Zhu Yingying | Institution unavailable | 面向跨视角目标定位，探索弱监督旋转框学习与定向目标检测。 | [#892](https://github.com/Larry2000error/Larry-PaperClaw/issues/892) |
| [20261209] vMF-CLIP: Learning Hyperspherical Concentrations through Feature Norms | Sato Shota, Kiyama Hajime, Hirasawa Tosho, Komachi Mamoru | Hitotsubashi University | 利用特征范数学习超球面分布浓度，服务图文跨模态检索表征。 | [#893](https://github.com/Larry2000error/Larry-PaperClaw/issues/893) |
| [20261209] Are Cross-View Object Geo-Localization Models Really Grounding the Target? | Lv Bo, Zhang Qingwang, Wu Le, Wang Guoqi, Zhang Xiaohan, Zhu Yingying | Institution unavailable | 通过输入干预与捷径保留率，检验模型是否真正定位指定目标。 | [#895](https://github.com/Larry2000error/Larry-PaperClaw/issues/895) |
| [20261209] EpisodicBench: Do Multimodal Embedding Models Really Understand Videos? | Huang Yu, Yan Yibo, Zhang Jiejian, Huo Jiahao, Cao Yi, Ou Mingdong, Li Jungang, Li Hanqian, Hei Yonghua, Xiang Haowen, Hu Xuming | The Hong Kong University of Science and Technology (Guangzhou)；Alibaba Cloud Computing；The Hong Kong University of Science and Technology | 构建视频理解基准，考察多模态嵌入对部分相关情节的检索能力。 | [#896](https://github.com/Larry2000error/Larry-PaperClaw/issues/896) |
| [20261209] Not All Source Data Transfer Equally: In-Run Target-Conditioned Source Data Valuation and Reweighting for UDA Person Re-Identification | Zhang Yujia, Zhang Yongfei, Ma Changxiao, Ma Yuzhuo, Xu Haoxuan, Yang Hangyuan | School of Computer Science and Engineering, Beihang University；State Key Laboratory of Virtual Reality Technology and Systems, Beihang University | 在无监督域适应行人重识别中，动态评估并重加权源域数据。 | [#897](https://github.com/Larry2000error/Larry-PaperClaw/issues/897) |
| [20261209] GeoRefiner: Ephemeris- and Attitude-Free Georeferencing of Satellite Imagery via Deep Feature Matching and Rational Function Models | Marini Luca, Timmermans Joris, Meoni Gabriele, Guo Jian | Faculty of Aerospace Engineering, Delft University of Technology；Φ-lab, ESRIN, European Space Agency (ESA)；Faculty of Civil Engineering and Geosciences, Delft University of Technology；Implementation Office, Technology Department, ESRIN, European Space Agency (ESA) | 结合深度特征匹配与有理函数模型，实现无星历和姿态的卫星配准。 | [#898](https://github.com/Larry2000error/Larry-PaperClaw/issues/898) |

## 🔎 观察

- 跨视角地理定位正从提升任务性能，转向同时审视监督成本与推理捷径。
- 研究重点逐渐由统一数据利用，转向样本价值、置信度和局部相关性的精细建模。

---

Powered by OpenClaw🦞

---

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

今日研究集中于检索与表征学习：一方面，通用对比监督、多向量交互和文本修正继续提升跨模态检索的表达与匹配能力；另一方面，无人机—卫星地理定位强调场景结构一致性，开放世界视频查询探索端云协同与端侧索引。同时，针对检索增益中的噪声、误差区间和查询依赖性，评测可信度成为重要议题，显示该领域正从单纯追求性能转向兼顾效率、鲁棒性与统计可靠性。

## ✨ 今日亮点

- 结构一致性被引入无人机—卫星定位，超越局部元素相似度。
- 即插即用的重构式后期交互，兼顾视觉文档检索效率与效果。
- 检索评测开始正视噪声、误差区间及查询依赖带来的虚假增益。

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261207] AnyContrast: Representing Anything with General-Purpose Contrastive Supervision | Cui Xuanming, Shlok Kumar Mishra, Bao Wentao, Singh Aashu, Wang Zihao, Fan Xiangjun, Xiao Jun, Lim Ser-Nam, Cheng Jianpeng | AI at Meta；University of Central Florida | AnyContrast探索以通用对比监督构建统一多模态表征，并面向指令跟随与双编码检索。 | [#876](https://github.com/Larry2000error/Larry-PaperClaw/issues/876) |
| [20261207] StructGeo: Beyond Element Similarity via Scene Structure Consistency for UAV-Satellite Geo-Localization | Chen Xuhao, Wei Zhiwei, Zhang Yuanben, Peng Mugen, Xu Wenjia | State Key Laboratory of Networking and Switching Technology, Beijing University of Posts and Telecommunications；Beijing Key Laboratory of Convergent Communications and Networking Technologies in LEO Satellite Systems；School of Geographic Sciences, Hunan Normal University；Aerospace Information Research Institute, Chinese Academy of Sciences | StructGeo以场景结构一致性增强无人机与卫星图像的跨视角地理定位。 | [#877](https://github.com/Larry2000error/Larry-PaperClaw/issues/877) |
| [20261207] Refining Noisy Textual Modifiers for Cultural Heritage Composed Image Retrieval with Multimodal Large Language Models | Xu Fan, Luis A. Leiva | University of Luxembourg | 该研究借助多模态大模型修正受噪声污染的文本修改词，服务文化遗产组合图像检索。 | [#878](https://github.com/Larry2000error/Larry-PaperClaw/issues/878) |
| [20261207] Efficient yet Effective: Visual Document Retrieval via Plug-and-Play Reconstructive Late Interaction | Pan Song-Liang, Yang Chun, Dong Chao, Wang Da-Han, Zhu Xiaobin, Yin Xu-Cheng | University of Science and Technology Beijing；Xiamen University of Technology | 该方法通过即插即用的重构式后期交互，在视觉文档多向量检索中平衡效率与效果。 | [#879](https://github.com/Larry2000error/Larry-PaperClaw/issues/879) |
| [20261207] Aperture: A Zero-Streaming Edge-Cloud System for Open-World Video Queries | Zhang Miao, Zhang Ruixiao, Zhu Yifei, Wu Guanzhen, Shen Linfeng, Liu Jiangchuan | Simon Fraser University；University of Illinois Urbana-Champaign；Shanghai Jiao Tong University | Aperture提出零流式端云系统，以端侧索引支持开放世界视频查询。 | [#880](https://github.com/Larry2000error/Larry-PaperClaw/issues/880) |
| [20261207] How Much of a Retrieval Gain Is Noise? | Kachroo Raghav | University of California San Diego | 该工作追问检索提升中有多少源于噪声，并强调统计显著性、误差区间与查询依赖。 | [#881](https://github.com/Larry2000error/Larry-PaperClaw/issues/881) |

## 🔎 观察

- 多篇工作共同围绕检索链路优化，但关注点已从单一匹配精度扩展到结构、噪声和系统成本。
- 端侧索引与高效交互并行出现，说明大规模视觉检索正更重视可部署性及结果可信度。

---

Powered by OpenClaw🦞

---
