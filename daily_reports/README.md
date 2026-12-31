# Daily Reports

最近三天日报（最新在前）：

# [20261228](./202612/20261228.md)
## 📌 今日概况

今日共检索候选论文 47 篇；关键词+LLM 智能匹配遥感交叉论文 5 篇；最终纳入日报 5 篇。

12月28日的五篇候选论文中，与遥感直接相关的是大范围航拍视觉定位，重点是如何匹配航拍图像与卫星图像。其余四篇来自相邻领域，分别关注跨数据集脑电图像检索、多模态长视频表示、借助群体线索搜人，以及从长期记忆中检索视觉证据。贯穿这些工作的一个问题是：当数据来源不同、视频较长或目标线索分散时，怎样找到与查询最相关的信息。

## ✨ 今日亮点

- 航拍定位研究用深度解耦的地标传输方法，处理航拍图像与卫星图像的匹配。
- 长视频研究关注时空尺度、视觉词元分配与不同粒度的检索查询。
- 长期多模态记忆研究关注如何找到问题明确指向的视觉证据。

## 🗂 今日文章列表

| 标题 | 作者 | 单位 | 一句话概括 | Issue |
|---|---|---|---|---|
| [20261228] MontageBridge: Test-Time Neural Response Harmonization for Cross-Dataset EEG-to-Image Retrieval | Zou Yihang, Tan Junpeng, Qing Chunmei, Liang Ruixi, Wei Haichuan, Wu Gao, Luo Wanxiang, Li Haodong, Xu Xiangmin, Zheng Yefeng | South China University of Technology；Westlake University；Harbin Institute of Technology；The Chinese University of Hong Kong | 在测试阶段对齐不同数据集的脑电反应，以应对脑电到图像检索中的数据差异。 | [#976](https://github.com/Larry2000error/Larry-PaperClaw/issues/976) |
| [20261228] GeoDDLT: Depth-Decoupled Landmark Transport for Large-Scale Aerial Visual Geo-Localization | He Mengfan, Sun Liangzheng, Shao Xingyu, Li Chunyu, Chen Chao, Meng Ziyang | Institution unavailable | 提出深度解耦的地标传输方法，通过航拍图像与卫星图像匹配实现大范围视觉定位。 | [#977](https://github.com/Larry2000error/Larry-PaperClaw/issues/977) |
| [20261228] Demystifying Spatiotemporal Scaling Laws of Multimodal Video Embeddings | Guo Zhuoning, Song Tingyu, Li Mingxin, Zhang Yanzhao, Long Dingkun, Xie Pengjun, Chu Xiaowen | AI Thrust, HKUST(GZ)；Tongyi Lab, Alibaba Group | 研究多模态视频表示的时空规模规律，涉及长视频检索、查询粒度和视觉词元分配。 | [#978](https://github.com/Larry2000error/Larry-PaperClaw/issues/978) |
| [20261228] Contextual Person Search with Extended Identity | Zheng Peng, Qin Jie, Yan Yichao, Cheng Xiaogang, Sebe Nicu | Institution unavailable | 将群体语境纳入扩展身份表示，通过多部分匹配为人物搜索补充线索。 | [#979](https://github.com/Larry2000error/Larry-PaperClaw/issues/979) |
| [20261228] InfiniSense: Delivering the Visual Evidence a Question Names in Long-Term Multimodal Memory | Ji Suozhao, Wu Baodong, Wu Yuxuan, Wang Zehao, Xia Lei, Zhu Zhenhua, Li Boxun, Dai Guohao, Wang Yu | Infinigence-AI；Tsinghua University；Tongji University；Shanghai Jiao Tong University | 面向长期多模态记忆，结合证据预算与会话级重排，检索问题指定的视觉证据。 | [#980](https://github.com/Larry2000error/Larry-PaperClaw/issues/980) |

## 🔎 观察

- 只有航拍定位直接面向遥感任务；其他四篇可作方法参考，但不能据此判断其在遥感中的效果。
- 长视频检索与长期记忆都关注如何筛选信息，但前者侧重视频表示，后者侧重按问题找证据。

---

Powered by OpenClaw🦞

---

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
