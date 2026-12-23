# 02 · 提示词工程｜全讲索引

[分段通读](guide.md) · [精读](README.md) · [能力卡](card.md) · [原片](https://www.bilibili.com/video/BV1CQt365EzW/) · [讲义](https://jyywiki.cn/GSE/2026/lect2.md) · [幻灯片](https://jyywiki.cn/GSE/2026/slides2.html)

依据蒋炎岩主讲的南京大学《生成式软件工程》（2026）和 NinZeige 等整理的 [社区口述稿](https://github.com/NinZeige/NJU-2026-GSE-Captions/blob/44f2a0f5ce79/release/02-%E6%8F%90%E7%A4%BA%E8%AF%8D%E5%B7%A5%E7%A8%8B/README.md)（未标注人工校对，术语以讲义为准）重编。[校对记录](https://github.com/NinZeige/NJU-2026-GSE-Captions/blob/44f2a0f5ce79/tasks/02-%E6%8F%90%E7%A4%BA%E8%AF%8D%E5%B7%A5%E7%A8%8B/work/proofread.toml)提供句级时间，向下取整到秒用于回看。时间指向段内线索，末段含后续收束。页码按官网幻灯片数据从 1 起计，供对读，未逐帧确认投屏同步。

| 原片锚点 | 口述内容与案例 | 对读页与观察点 |
|---|---|---|
| [00:00:38](https://www.bilibili.com/video/BV1CQt365EzW/?p=1&t=38) | 回顾用模型解释内联汇编，接着拆开系统提示、项目约定与对话。 | 3–5，列出本轮输入以外的上下文。 |
| [00:04:27](https://www.bilibili.com/video/BV1CQt365EzW/?p=1&t=267) | 截断与压缩会改变模型可见的内容。尝试成本降低后，可以用追问检验理解。 | 6–8，反向讲给模型听。 |
| [00:13:08](https://www.bilibili.com/video/BV1CQt365EzW/?p=1&t=788) | 终端操作的授权与工具边界，接着讨论搭建开发环境的门槛。 | 9，区分模型、执行器、操作系统。 |
| [00:17:48](https://www.bilibili.com/video/BV1CQt365EzW/?p=1&t=1068) | 当上下文里有一组相互制约的要求，模型靠什么判定任务完成？ | 10–12，从游戏需求辨认默认假设。 |
| [00:24:24](https://www.bilibili.com/video/BV1CQt365EzW/?p=1&t=1464) | 模糊的审美要求给默认风格留下空间，个人网页和终端渲染提供具体例子。 | 13–15，找出哪些偏好能给样例。 |
| [00:34:19](https://www.bilibili.com/video/BV1CQt365EzW/?p=1&t=2059) | 用逐步计算和外部书写解释有限单步如何完成长任务。 | 16，留意单步与累计工作的区别。 |
| [00:44:40](https://www.bilibili.com/video/BV1CQt365EzW/?p=1&t=2680) | 藏头、字数、偏旁可检查，故事质量仍需读者判断。 | 17–20，把形式约束和表达效果分列。 |
| [00:48:55](https://www.bilibili.com/video/BV1CQt365EzW/?p=1&t=2935) | 同时保留过多限制可能干扰任务，规则也会互相争夺注意力。 | 21–22，哪些规则可以改为完工检查？ |
| [00:55:02](https://www.bilibili.com/video/BV1CQt365EzW/?p=1&t=3302) | 以自己的论文试做审稿，区分材料核实、论证检查和研究价值。 | 23–25，跟踪三条评审路径。 |
| [01:00:42](https://www.bilibili.com/video/BV1CQt365EzW/?p=1&t=3642) | 检查具体细节可能很有效，也可能放过上游不成立的假设。 | 24–26，对照论文主张和实际贡献。 |
| [01:10:04](https://www.bilibili.com/video/BV1CQt365EzW/?p=1&t=4204) | 论文逻辑闭合与发现新知识的区别，讨论阅读、经验和方法沉淀。 | 25–27，自己提供什么判断依据？ |
| [01:17:17](https://www.bilibili.com/video/BV1CQt365EzW/?p=1&t=4637) | 从零做游戏与进入已有大型代码库，已有接口、测试和惯例可以缩小选择范围。 | 28–30，参考代码也可能带来错误类比。 |
| [01:26:12](https://www.bilibili.com/video/BV1CQt365EzW/?p=1&t=5172) | 符号执行优化研究在小样例上反复试探，未能解释真实任务的困难。 | 31，辨认证明想法和检验想法的差别。 |
| [01:28:10](https://www.bilibili.com/video/BV1CQt365EzW/?p=1&t=5290) | 回到真实工具，利用超时之前的搜索轨迹定位困难，再谈何时需要人介入。 | 31–33，判断何时等待、何时改方向。 |
| [01:33:09](https://www.bilibili.com/video/BV1CQt365EzW/?p=1&t=5589) | 开放搜索与候选验证的成本不同。命名等探索任务里，重复采样未必产生差异。 | 34–37，比对来源多样性与算力投入。 |

## 原片抽帧核验

- [00:45:00](https://www.bilibili.com/video/BV1CQt365EzW/?p=1&t=2700)　诗句旁的课件分为验证器能看见与看不见两块，形式要求和文学质量分开列出。
- [01:25:00](https://www.bilibili.com/video/BV1CQt365EzW/?p=1&t=5100)　黑板保留从意图到实现的箭头，右侧课件讨论使用者如何提供准确指令、监督运行和防止失控。

改编、归纳与练习按 [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) 分享。
