# 05 · 软件工程的来龙去脉｜全讲索引

[分段通读](guide.md) · [精读](README.md) · [能力卡](card.md) · [原片](https://www.bilibili.com/video/BV1Nyeq6qEt8/) · [讲义](https://jyywiki.cn/GSE/2026/lect5.md) · [幻灯片](https://jyywiki.cn/GSE/2026/slides5.html)

依据蒋炎岩主讲的南京大学《生成式软件工程》（2026）和 NinZeige 等整理的 [社区口述稿](https://github.com/NinZeige/NJU-2026-GSE-Captions/blob/44f2a0f5ce79/release/05-%E8%BD%AF%E4%BB%B6%E5%B7%A5%E7%A8%8B%E7%9A%84%E6%9D%A5%E9%BE%99%E5%8E%BB%E8%84%89/README.md)（未标注人工校对，术语以讲义为准）重编。[校对记录](https://github.com/NinZeige/NJU-2026-GSE-Captions/blob/44f2a0f5ce79/tasks/05-%E8%BD%AF%E4%BB%B6%E5%B7%A5%E7%A8%8B%E7%9A%84%E6%9D%A5%E9%BE%99%E5%8E%BB%E8%84%89/work/proofread.toml)提供句级时间，向下取整到秒用于回看。时间指向段内线索，末段含后续收束。页码按官网幻灯片数据从 1 起计，供对读，未逐帧确认投屏同步。

| 原片锚点 | 口述内容与案例 | 对读页与观察点 |
|---|---|---|
| [00:00:25](https://www.bilibili.com/video/BV1Nyeq6qEt8/?p=1&t=25) | 从新模型与特定任务工具谈工作内容的变化。 | 1–2，哪些能力会移动到工具一侧？ |
| [00:08:05](https://www.bilibili.com/video/BV1Nyeq6qEt8/?p=1&t=485) | 借访谈讨论模型参与产生新训练任务的设想。 | 3–5，区分讲者预测和已验证的工程事实。 |
| [00:17:24](https://www.bilibili.com/video/BV1Nyeq6qEt8/?p=1&t=1044) | 回顾项目记录与个人助手原型，观察需求留白由谁补上。 | 6–7，寻找默认设计选择。 |
| [00:21:33](https://www.bilibili.com/video/BV1Nyeq6qEt8/?p=1&t=1293) | 扫描仪、打印机等设备由各自软件控制，讲者改用面向任务的接口组合。 | 7–8，区分通用设备接口和用户动作。 |
| [00:29:37](https://www.bilibili.com/video/BV1Nyeq6qEt8/?p=1&t=1777) | 电子墨水屏等案例，过渡到计算资源和开发人力都昂贵的早期环境。 | 8–10，回到当时的技术条件。 |
| [00:35:42](https://www.bilibili.com/video/BV1Nyeq6qEt8/?p=1&t=2142) | 以过去对未来学校的想象切入软件定制，讨论进度、成本和质量为何一起失控。 | 10–13，找出难以照搬的经验。 |
| [00:44:20](https://www.bilibili.com/video/BV1Nyeq6qEt8/?p=1&t=2660) | 阿波罗任务的工程案例，局部故障时关键工作仍要继续。 | 14–15，区分故障发生和任务失败。 |
| [00:48:54](https://www.bilibili.com/video/BV1Nyeq6qEt8/?p=1&t=2934) | 在线判题与开放工程题的差别，现实里连目标和条件也可能变化。 | 15–16，标注题目默认前提。 |
| [00:52:32](https://www.bilibili.com/video/BV1Nyeq6qEt8/?p=1&t=3152) | 重读 Royce 的原文，区分流程示意图与作者对顺序开发的疑虑。 | 17–19，找出何时首次遇到真实性能限制。 |
| [00:58:39](https://www.bilibili.com/video/BV1Nyeq6qEt8/?p=1&t=3519) | 先导版本如何提前检验关键设计，讨论读原典与读教材各自的损失。 | 20，比较先导尝试和最终交付。 |
| [01:05:39](https://www.bilibili.com/video/BV1Nyeq6qEt8/?p=1&t=3939) | 以算法做到最后才发现思路错误为例，对照先写测试与迭代开发。 | 20–22，哪些检查原本可以前移？ |
| [01:11:31](https://www.bilibili.com/video/BV1Nyeq6qEt8/?p=1&t=4291) | 讲者用产物依赖解释返工，先打通一条完整路径，再铺开其他需求。 | 21–23，比较同一个错误影响多少下游工作。 |
| [01:17:08](https://www.bilibili.com/video/BV1Nyeq6qEt8/?p=1&t=4628) | 不同阶段有各自的检查工具，代码表面的异常只是调查线索。 | 24–25，区分启发式检查和确定规则。 |
| [01:24:15](https://www.bilibili.com/video/BV1Nyeq6qEt8/?p=1&t=5055) | 性质测试、静态检查与证明提供不同证据，回到需求与实现能否互相定位。 | 25–26，哪些规则可独立检查？ |
| [01:28:26](https://www.bilibili.com/video/BV1Nyeq6qEt8/?p=1&t=5306) | 用前置条件、后置条件表达调用双方的义务，再讨论双向链表性质。 | 26–27，检查谁负责满足条件。 |
| [01:32:35](https://www.bilibili.com/video/BV1Nyeq6qEt8/?p=1&t=5555) | 模型图试图消除歧义，类与时序表达不同的关系。 | 28–31，看清哪些决定仍可改变。 |
| [01:37:10](https://www.bilibili.com/video/BV1Nyeq6qEt8/?p=1&t=5830) | 用多助手分段阅读 UML 规范，反思资料处理成本，以明确约束和有意留白收尾。 | 32–39 是课件延伸，口述未逐条讲解。 |

## 原片抽帧核验

- [01:15:00](https://www.bilibili.com/video/BV1Nyeq6qEt8/?p=1&t=4500)　右侧课件提示重读 Royce 时把硬件约束、多人协作和必须运行后才暴露的问题分开。这里能看到讲者怎样筛选经典文献里仍可迁移的判断。

改编、归纳与练习按 [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) 分享。
