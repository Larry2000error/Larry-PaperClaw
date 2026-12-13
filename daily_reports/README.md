# Daily Reports

最近三天日报（最新在前）：

# [20261209](./202612/20261209.md)
## 📌 今日概况

今日共检索候选论文 60 篇；关键词+LLM 智能匹配遥感交叉论文 7 篇；最终纳入日报 7 篇。

今日研究呈现三条主线：一是跨视角地理定位从自监督训练、弱监督旋转框学习延伸到目标真实落地与捷径诊断；二是卫星影像地理配准强调深度特征匹配与传统几何模型结合；三是多模态表示研究关注超球面特征、视频理解评测及域适应中的数据价值重加权。整体趋势是同时推进方法设计、可靠性分析与实际定位能力验证。

## ✨ 今日亮点

- 跨视角定位同时覆盖自监督、弱监督检测与推理捷径诊断
- GeoRefiner探索无星历和姿态条件下的卫星影像地理配准
- 多模态表示研究从嵌入建模扩展到视频理解与检索评测

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261209] Sketch First, Details Later: Reliability-Guided Self-Supervised Cross-View Geo-Localization | Yin Hongrui, Zhang Hongyang, Wang Ziyi, Man On Pun | School of Science and Engineering, The Chinese University of Hong Kong (Shenzhen) | 以可靠性引导的自监督策略，探索先学习结构再补充细节的跨视角地理定位。 | [#891](https://github.com/Larry2000error/Larry-PaperClaw/issues/891) |
| [20261209] H2RBoxGeo: Weakly Supervised Rotated Box Learning for Cross-View Object Geo-Localization | Lv Bo, Wu Le, Xiao Xinwang, Wang Guoqi, Zhu Yingying | Institution unavailable | 面向跨视角目标地理定位，研究弱监督条件下的旋转框学习与定向目标检测。 | [#892](https://github.com/Larry2000error/Larry-PaperClaw/issues/892) |
| [20261209] vMF-CLIP: Learning Hyperspherical Concentrations through Feature Norms | Sato Shota, Kiyama Hajime, Hirasawa Tosho, Komachi Mamoru | Hitotsubashi University | 通过特征范数学习超球面嵌入的集中程度，用于跨模态检索与表示建模。 | [#893](https://github.com/Larry2000error/Larry-PaperClaw/issues/893) |
| [20261209] Are Cross-View Object Geo-Localization Models Really Grounding the Target? | Lv Bo, Zhang Qingwang, Wu Le, Wang Guoqi, Zhang Xiaohan, Zhu Yingying | Institution unavailable | 通过输入干预与捷径保留率，检验跨视角定位模型是否真正依据目标进行判断。 | [#895](https://github.com/Larry2000error/Larry-PaperClaw/issues/895) |
| [20261209] EpisodicBench: Do Multimodal Embedding Models Really Understand Videos? | Huang Yu, Yan Yibo, Zhang Jiejian, Huo Jiahao, Cao Yi, Ou Mingdong, Li Jungang, Li Hanqian, Hei Yonghua, Xiang Haowen, Hu Xuming | The Hong Kong University of Science and Technology (Guangzhou)；Alibaba Cloud Computing；The Hong Kong University of Science and Technology | 构建EpisodicBench，评估多模态嵌入模型的视频理解与部分相关视频检索能力。 | [#896](https://github.com/Larry2000error/Larry-PaperClaw/issues/896) |
| [20261209] Not All Source Data Transfer Equally: In-Run Target-Conditioned Source Data Valuation and Reweighting for UDA Person Re-Identification | Zhang Yujia, Zhang Yongfei, Ma Changxiao, Ma Yuzhuo, Xu Haoxuan, Yang Hangyuan | School of Computer Science and Engineering, Beihang University；State Key Laboratory of Virtual Reality Technology and Systems, Beihang University | 在无监督域适应行人重识别中，依据目标域动态评估并重加权不同源数据。 | [#897](https://github.com/Larry2000error/Larry-PaperClaw/issues/897) |
| [20261209] GeoRefiner: Ephemeris- and Attitude-Free Georeferencing of Satellite Imagery via Deep Feature Matching and Rational Function Models | Marini Luca, Timmermans Joris, Meoni Gabriele, Guo Jian | Faculty of Aerospace Engineering, Delft University of Technology；Φ-lab, ESRIN, European Space Agency (ESA)；Faculty of Civil Engineering and Geosciences, Delft University of Technology；Implementation Office, Technology Department, ESRIN, European Space Agency (ESA) | 结合深度特征匹配与有理函数模型，实现无需星历和姿态信息的卫星影像地理配准。 | [#898](https://github.com/Larry2000error/Larry-PaperClaw/issues/898) |

## 🔎 观察

- 跨视角地理定位正从提升匹配性能，转向监督成本、目标依据与模型可靠性的联合审视。
- 深度表征与几何模型的结合及更细粒度评测，显示研究更重视实际条件下的能力验证。

---

Powered by OpenClaw🦞

---

# [20261208](./202612/20261208.md)
## 📌 今日概况

今日共检索候选论文 48 篇；关键词+LLM 智能匹配遥感交叉论文 7 篇；最终纳入日报 7 篇。

今日研究呈现多模态、时空推理与跨域泛化并进的趋势。城市视频定位、自动驾驶重定位及零样本时刻检索强调复杂场景中的语义对齐；车辆与行人检索进一步关注精度、成本和合成数据。农业方向则覆盖牲畜长期跟踪、单木检测与树种识别，显示视觉智能正向更细粒度、更低标注依赖和更强实际适用性发展。

## ✨ 今日亮点

- 视频研究强化地点、活动与时间关系的组合推理能力
- 合成数据被用于降低行人检索与牲畜识别的数据成本
- 农业视觉从目标检测扩展至个体识别和物种判定

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261208] ALiBi-Bench: Activity-Linked Inter-location Benchmark for Compositional Geo-Temporal Grounding in Urban Scenes | Katsumata Kei, Kogure Hina, Sugiura Komei, Miyanishi Taiki | Keio University；The University of Tokyo | 构建城市活动关联基准，评估跨地点组合式地理时空定位能力。 | [#883](https://github.com/Larry2000error/Larry-PaperClaw/issues/883) |
| [20261208] VectorReLoc: Reliable Vectorized SD Map Visual Re-localization with Contrastive Feature Alignment | Liu Ziming, Xiang Quanjie, Wang Yun, Wang Yiting, Chao Wen, Xu Zhuanjian, Wang Leichen, Sun Hao, Gao Guangyu | Bosch Research；Bosch Cross-domain Computing Solutions(XC)；Beijing Institute of Technology | 通过对比特征对齐与位姿偏移估计，实现基于矢量地图的视觉重定位。 | [#884](https://github.com/Larry2000error/Larry-PaperClaw/issues/884) |
| [20261208] SPAN: Salient Point-Guided Supervision for Zero-Shot Video Moment Retrieval | Peng Wenjie, Ke Quhui, Li Yikai, Sun Lei, Huang Shuangping | South China University of Technology；Pazhou Lab | 利用显著点监督和点文本对齐，探索零样本视频时刻检索。 | [#885](https://github.com/Larry2000error/Larry-PaperClaw/issues/885) |
| [20261208] Useful Complementarity in Vehicle Re-Identification: Accuracy and Computational Cost | Wang Yu, Yang HongYu | Institution unavailable | 研究双编码器特征互补性，权衡车辆重识别精度与计算成本。 | [#886](https://github.com/Larry2000error/Larry-PaperClaw/issues/886) |
| [20261208] Fully Automated Text-Image Synthesis for Robust Text-Based Person Retrieval | Liu Delong, Li Haiwen, Hou Zhaohui, Chen Weishu, Su Fei, Zhao Zhicheng | School of Artificial Intelligence, Beijing University of Posts and Telecommunications；SenseTime；Beijing Key Laboratory of Network System and Network Culture；Key Laboratory of Interactive Technology and Experience System, Ministry of Culture and Tourism | 结合大语言模型与扩散模型，自动合成图文数据以增强行人检索。 | [#887](https://github.com/Larry2000error/Larry-PaperClaw/issues/887) |
| [20261208] Synthetic-to-Real Ear Tag Detection and Reading for Swine Re-Identification and Long-Term Tracking | Duong Dong, Bhujel Anil, Morris Daniel | Michigan State University | 以合成到真实迁移完成猪耳标检测读取，服务个体识别与长期跟踪。 | [#888](https://github.com/Larry2000error/Larry-PaperClaw/issues/888) |
| [20261208] Agroforestree: A Multimodal Dataset for Individual Tree Detection and Species Identification | Sachdeva Siddharth, Tadeparti Sidharth, Ingelsson Hugo, Lopez Isabel, Nalawade Aaditya, Salecha Aadesh, Biradar Chandrashekhar, David B Lobell | Institution unavailable | 发布面向农林复合系统的多模态数据集，支持单木检测与树种识别。 | [#889](https://github.com/Larry2000error/Larry-PaperClaw/issues/889) |

## 🔎 观察

- 多项工作依赖对比对齐或跨模态监督，表明语义对应仍是复杂检索任务的核心。
- 合成数据正从通用增强转向特定对象建模，但真实环境泛化仍是关键评价维度。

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
