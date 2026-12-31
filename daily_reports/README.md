# Daily Reports

最近三天日报（最新在前）：

# [20261227](./202612/20261227.md)
## 📌 今日概况

今日共检索候选论文 21 篇；关键词+LLM 智能匹配遥感交叉论文 2 篇；最终纳入日报 2 篇。

12月27日的两篇候选论文分别关注跨模态相似度和跨视角地理配准。前者研究如何在图文相似度模型中协同擦除指定概念，关注模型在比较图像和文本时使用哪些信息；后者尝试用生成式视角合成缩小地面与航拍影像的视角差异，服务于跨视角匹配和相机位姿估计。两项工作都涉及信息对齐，但处理的是不同类型的差异。

## ✨ 今日亮点

- 协同概念擦除关注如何从图文相似度模型中移除指定概念。
- GeoBridge尝试用生成式视角合成连接地面与航拍影像。
- 跨视角地理配准涉及地空影像匹配与相机位姿估计。

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261227] Coordinated Concept Erasure for Multimodal Similarity Models | Cohen Saar, Michael J. Wooldridge | University of Oxford | 研究如何在多模态相似度模型中协同擦除指定概念，涉及零协方差与双线性相似度。 | [#973](https://github.com/Larry2000error/Larry-PaperClaw/issues/973) |
| [20261227] GeoBridge: Geo-Registration between Ground and Aerial Images via Generative View Bridging | Wang Luo, Liu Miaomiao, Yu Jingyi, Shi Yujiao | ShanghaiTech University；Australian National University | GeoBridge借助生成式视角合成，研究地面影像与航拍影像之间的地理配准。 | [#974](https://github.com/Larry2000error/Larry-PaperClaw/issues/974) |

## 🔎 观察

- 图文概念擦除与地空配准都涉及对齐，但前者关注语义信息，后者关注几何对应。
- 生成视角有望缩小地空影像差异，但能否改善配准仍需匹配和位姿误差的实验结果支持。

---

Powered by OpenClaw🦞

---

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
