# Daily Reports

最近三天日报（最新在前）：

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
