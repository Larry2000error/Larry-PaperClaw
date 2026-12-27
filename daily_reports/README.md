# Daily Reports

最近三天日报（最新在前）：

# [20261223](./202612/20261223.md)
## 📌 今日概况

今日共检索候选论文 51 篇；关键词+LLM 智能匹配遥感交叉论文 4 篇；最终纳入日报 4 篇。

12月23日的四篇候选论文聚焦三维定位、视觉语言组合建模和组合图像检索。其中，两篇检索论文分别关注文档图像中需要修改的局部区域，以及如何按用户意图组织检索技能；另两篇分别探索如何用统一匹配在多视角图像中定位物体，以及如何用句法关系指导视觉语言模型学习组合语义。候选信息未说明这些方法是否在遥感数据上验证。

## ✨ 今日亮点

- 三维定位研究结合多视角彩色图像和点提示，通过统一匹配定位物体实例。
- 视觉语言研究借助句法依存关系指导子空间蒸馏，聚焦组合语义。
- 两篇组合检索论文分别关注文档局部编辑和无需训练的意图导向检索。

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261223] ALBUM: Asset Localization By Unified Matching | Gao Huachen, Zhang Xin, Zhang Youjia, Wu Sibo, Zhou Wending, Liu Bingbing, Chen Anpei | Westlake University；Zhejiang University；HUST；Huawei Noah’s Ark Lab | 通过统一匹配处理多视角彩色图像和点提示，开展物体实例定位与三维重建。 | [#967](https://github.com/Larry2000error/Larry-PaperClaw/issues/967) |
| [20261223] S3D-CLIP: Syntactically-Steered Subspace Distillation for Compositional Vision-Language Models | Luo Siqi, Zhou Yuanjun, Yan Zhenglin, Cao Zhuohao, Ouyang Chun | College of Intelligent Robotics and Advanced Manufacturing, Fudan University | 利用句法依存关系指导子空间蒸馏，面向视觉语言模型的组合语义学习。 | [#968](https://github.com/Larry2000error/Larry-PaperClaw/issues/968) |
| [20261223] Composed Document Image Retrieval via Edit-Localized Patch Prediction | Rawlekar Samyak, Wu Yuanwei, Ruan Zhiyuan, Regmi Paribesh, Patel Pallav, Wang Hongcheng, Ahuja Narendra | University of Illinois at Urbana-Champaign；Amazon | 通过预测文档图像中需要编辑的局部图块，开展结合参考图像与编辑要求的检索。 | [#969](https://github.com/Larry2000error/Larry-PaperClaw/issues/969) |
| [20261223] SkillCIR: Intent-Guided Skill Composition for Training-Free Composed Image Retrieval | Tang Yuanmin, Li Lin, Du Yang, Gao Yuan, Mancini Massimiliano, Song Jun, Gou Gaopeng, Xiong Gang, Qiu Meikang, Yu Cheng, Zheng Bo | Institute of Information Engineering, Chinese Academy of Sciences；Alibaba Group；University of Trento；Augusta University | 借助多模态大模型，按用户意图组织检索技能和约束，无需额外训练即可执行组合图像检索。 | [#970](https://github.com/Larry2000error/Larry-PaperClaw/issues/970) |

## 🔎 观察

- 两篇检索工作着力点不同：一篇要找准改哪里，另一篇要把检索意图拆成可执行的约束。
- 这些方法可为遥感目标定位和图像检索提供思路，但能否迁移仍需用遥感数据验证。

---

Powered by OpenClaw🦞

---

# [20261222](./202612/20261222.md)
## 📌 今日概况

今日共检索候选论文 54 篇；关键词+LLM 智能匹配遥感交叉论文 7 篇；最终纳入日报 6 篇。

今日六篇论文主要围绕视觉定位、视觉检索与多模态重识别展开。视觉定位方面，研究分别探索基于三维高斯表示的查询条件点预测，以及融合栅格与射线几何的无人机对地图定位。检索与重识别方面，最优传输、语言引导的特征融合和反事实稀疏匹配成为研究切入点，重点关注几何结构保持与分布偏移下的鲁棒性。此外，动物视频重识别基准进一步关注视频帧数与个体识别之间的关系。

## ✨ 今日亮点

- 栅格与射线几何相结合，探索无人机对地图的前馈式定位
- 查询条件点预测为三维高斯视觉定位提供新的匹配思路
- 语言引导的多模态融合兼顾语义信息与几何结构保持

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261222] Wasserstein-Barycenter Parts for Robust Visual Retrieval | Dao Sy Duy Minh, Tran Chi Nguyen, Huynh Trung-Kiet, Pham Phu-Hoa, Phu Quy Nguyen Lam, Tran-Thanh Long | University of Science, Vietnam National University, Ho Chi Minh City；University of Warwick | 基于最优传输与瓦瑟斯坦重心构建局部特征表示，旨在增强视觉检索鲁棒性。 | [#960](https://github.com/Larry2000error/Larry-PaperClaw/issues/960) |
| [20261222] Matched, but Where? Query-Conditioned Point Prediction for 3DGS-based Visual Localization | Li Zizhuo, Lu Yifan, Le Jiajun, Jiang Xingyu, Tang Linfeng, Zhang Hao, Ma Jiayi | Wuhan University；Suzhou Institute of Wuhan University；Huazhong University of Science and Technology | 引入查询条件点预测，探索三维高斯视觉定位中的二维与三维匹配问题。 | [#961](https://github.com/Larry2000error/Larry-PaperClaw/issues/961) |
| [20261222] LAMP: Language-Modulated Geometric Preservation for Multi-Modal Object Re-Identification | Li Shuying, Su Chao, Li Yongxiang, Hu Peng, Peng Dezhong, Sun Yuan | Sichuan University；Southwest Jiaotong University | 通过语言调制动态路由与几何原型对齐，探索多模态目标重识别的自适应融合。 | [#962](https://github.com/Larry2000error/Larry-PaperClaw/issues/962) |
| [20261222] How Many Frames Does It Take? A Multimodal Benchmark for Animal Video Re-Identification | Petermann Jan, Jonas Leo Mueller, Deyerler Julian, Süskind Jonas, Brehm Ingrid, Simon Ralph, Clapham Melanie, Beery Sara, Eskofier Bjoern, Zuerl Matthias | LMU Hospital；Munich Center for Machine Learning (MCML)；FAU Erlangen-Nürnberg；Nuremberg Zoo；BearID Project；MIT；LMU Munich；Helmholtz Zentrum München | 构建多模态动物视频重识别基准，考察视频帧数对个体识别的影响。 | [#963](https://github.com/Larry2000error/Larry-PaperClaw/issues/963) |
| [20261222] R2Loc: Raster-and-Ray Geometry for Feed-Forward UAV-to-Map Localization | Ye Yibin, Teng Xichao, Chen Shuo, Song Xiaokai, Yu Qifeng, Li Zhang | Institution unavailable | 结合栅格与射线几何表示，通过前馈式位姿回归实现无人机对地图定位。 | [#964](https://github.com/Larry2000error/Larry-PaperClaw/issues/964) |
| [20261222] Counterfactual Sparse Matching for Shift-Robust Retrieval in Camera Networks | Dong Guangyuan, Zhang Jiaxin, Li Zihao, Shen Fei, Dhahbi Sami, Dammak Bouthaina, Wang Yu, Liu Lei, Chen Zepeng, Zhou Xuehao, Tian Zhen, Li Yizhen, Liu Bingchen, Wang Zhengshan, Sai Han | Institution unavailable | 将反事实学习与稀疏匹配结合，旨在增强相机网络检索对分布偏移的鲁棒性。 | [#965](https://github.com/Larry2000error/Larry-PaperClaw/issues/965) |

## 🔎 观察

- 两项定位研究均强调几何信息的显式建模，为跨视角遥感定位提供了可借鉴的思路。
- 检索与重识别研究对结构保持和分布偏移的关注，体现出面向复杂应用环境的研究取向。

---

Powered by OpenClaw🦞

---

# [20261221](./202612/20261221.md)
## 📌 今日概况

今日共检索候选论文 61 篇；关键词+LLM 智能匹配遥感交叉论文 4 篇；最终纳入日报 4 篇。

今日研究主要围绕跨模态检索、语义建图与跨视角目标跟踪展开。遥感图像检索进一步关注细粒度语义组合，探索视觉细节与文本引导信息的融合。相关领域则聚焦视觉语言模型驱动的目标检索与拓扑建图、多事件视频中的交互关系建模，以及多视角信息互补。整体来看，研究重点正从全局语义匹配延伸至局部细节、对象关系与复杂场景的联合理解。

## ✨ 今日亮点

- 遥感组合图像检索关注视觉细节与文本语义的精细融合
- 视觉语言模型推动开放词汇目标检索与拓扑建图结合
- 事件交互建模与多视角融合成为复杂场景理解的重要方向

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261221] STORM: Semantic Topological Object Retrieval and Mapping using Vision-Language Models | Iván del Pino, Garrell Anaís, Sanfeliu Alberto | Institution unavailable | 利用视觉语言模型结合语义拓扑建图，探索开放词汇目标检索与场景表示。 | [#955](https://github.com/Larry2000error/Larry-PaperClaw/issues/955) |
| [20261221] FGSC-RSCIR: Fine-Grained Semantic Composition for Remote Sensing Composed Image Retrieval | Wang Shuhuai, Cao Zhi, Pei Songwei, Liu Bingfeng, Huang Yuanzhou, Chai Duo, Li Qian, Wang Shangguang | Beijing University of Posts and Telecommunications | 通过视觉细节聚合与文本引导的细粒度语义组合，开展遥感组合图像检索。 | [#956](https://github.com/Larry2000error/Larry-PaperClaw/issues/956) |
| [20261221] From Event to Representation: Exploiting Event-Driven Interaction Modeling in Multi-event Video-Text Retrieval | Xia Hou, Fu Zheren, Ling Fangcan, Mao Zhendong | Institution unavailable | 通过事件驱动的交互建模学习事件表征，探索多事件视频与文本的跨模态对齐。 | [#957](https://github.com/Larry2000error/Larry-PaperClaw/issues/957) |
| [20261221] Complementary Views, Unified Descriptions: Cross-View Semantic Multi-Object Tracking | Li Jiaqi, Zhou Yuan, Cui Bokai, Li Qixiang | Institution unavailable | 融合不同视角的互补信息，构建统一的行人语义描述以支持跨视角多目标跟踪。 | [#959](https://github.com/Larry2000error/Larry-PaperClaw/issues/959) |

## 🔎 观察

- 细粒度语义组合有望帮助遥感检索区分整体场景相似但局部属性不同的图像。
- 事件关系与多视角互补建模可为遥感时序分析和跨视角目标关联提供方法借鉴。

---

Powered by OpenClaw🦞

---
