# 12 · 软件质量保障（2） · 证据索引

[分段通读](guide.md) · [精读](README.md) · [能力卡](card.md) · [蒋炎岩原课](https://www.bilibili.com/video/BV1LaW36WErp/) · [讲义](https://jyywiki.cn/GSE/2026/lect12.md) · [课件](https://jyywiki.cn/GSE/2026/slides12.html)

按 NinZeige [社区整理稿](https://github.com/NinZeige/NJU-2026-GSE-Captions/blob/44f2a0f5ce79/release/12-%E8%BD%AF%E4%BB%B6%E8%B4%A8%E9%87%8F%E4%BF%9D%E9%9A%9C%EF%BC%882%EF%BC%89/README.md) 的口述顺序分段。回看点取自[字幕校对记录](https://github.com/NinZeige/NJU-2026-GSE-Captions/blob/44f2a0f5ce79/tasks/12-%E8%BD%AF%E4%BB%B6%E8%B4%A8%E9%87%8F%E4%BF%9D%E9%9A%9C%EF%BC%882%EF%BC%89/work/proofread.toml)，秒数向下取整，定位段内话题，起止边界可能有偏差。该讲未标为人工校对。页码按官网课件从 1 起计，供对照，不代表现场同步翻页。以下为改写，沿用 [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/)。

| 回看点 | 讨论与可检查的细节 | 对照页 |
| --- | --- | --- |
| [00:00:00](https://www.bilibili.com/video/BV1LaW36WErp/?t=0) | 复习缺陷、错误状态、外部失效之间的两道关口。 | 1 |
| [00:05:30](https://www.bilibili.com/video/BV1LaW36WErp/?t=330) | 游戏回放与观察者视角揭示同一底层状态可以驱动多种显示。可独立测试状态更新。 | 1 |
| [00:08:22](https://www.bilibili.com/video/BV1LaW36WErp/?t=502) | 将 Rust、前端和系统测试登记成表，让文档生成执行计划，再从仓库反查漏项。 | 2–4 |
| [00:12:40](https://www.bilibili.com/video/BV1LaW36WErp/?t=760) | 从有限测试转向机器检查证明，回望早期程序正确性问题。 | 5–6 |
| [00:17:11](https://www.bilibili.com/video/BV1LaW36WErp/?t=1031) | Hoare 三元组把执行前允许的状态和执行后应成立的性质联系起来。 | 7 |
| [00:22:36](https://www.bilibili.com/video/BV1LaW36WErp/?t=1356) | 树旋转后核对亲子指针，在数据结构刚被破坏时就发现异常。 | 8 |
| [00:25:00](https://www.bilibili.com/video/BV1LaW36WErp/?t=1500) | **原片画面复核**　“你需要一个好的 Invariant”把义务列成初始化、保持、退出三行。最后一行同时用到不变式和循环条件为假。 | 实拍 |
| [00:26:41](https://www.bilibili.com/video/BV1LaW36WErp/?t=1601) | 多数投票只留候选与计数。如何从丢掉历史的状态中解释最终结果？讲义补全抵消证明。 | 9 |
| [00:30:24](https://www.bilibili.com/video/BV1LaW36WErp/?t=1824) | 程序执行展开为可达状态图。讨论穷举断言和状态数膨胀的代价。 | 10–13 |
| [00:33:37](https://www.bilibili.com/video/BV1LaW36WErp/?t=2017) | 自动售货机压缩为有限状态，先在模型上检查投币、交付等动作。 | 14 |
| [00:35:00](https://www.bilibili.com/video/BV1LaW36WErp/?t=2100) | **原片画面复核**　投屏保留两阶段提交的三栏图，具体模型、抽象规范和检查结果并列。中栏关注提交与中止不能并存，左侧黑板另画了状态和转移。 | 实拍 |
| [00:39:43](https://www.bilibili.com/video/BV1LaW36WErp/?t=2383) | 用精化映射连接实现和模型，查清实现的每次变化对应哪一步抽象行为。 | 14 |
| [00:44:43](https://www.bilibili.com/video/BV1LaW36WErp/?t=2683) | 把分支变成路径条件，询问给定路径上是否存在违反断言的输入。 | 15 |
| [00:49:40](https://www.bilibili.com/video/BV1LaW36WErp/?t=2980) | 以 CompCert、seL4 讨论语义保持和证明工作量，留意证明对象的边界。 | 16 |
| [00:55:38](https://www.bilibili.com/video/BV1LaW36WErp/?t=3338) | 证明助手里的已知与目标。存在命题可交出见证，全称命题要覆盖任意对象。 | 17–20 |
| [01:01:19](https://www.bilibili.com/video/BV1LaW36WErp/?t=3679) | 命题与类型对应，蕴含可读作从一种证据构造另一种证据的函数，归纳与递归相连。 | 21–23 |
| [01:10:52](https://www.bilibili.com/video/BV1LaW36WErp/?t=4252) | 证明环境也能表达可执行程序，逐个完成证明目标曾经耗费大量人工。 | 24 |
| [01:15:41](https://www.bilibili.com/video/BV1LaW36WErp/?t=4541) | 讲者重访旧论文猜想，模型提出论证再交叉检查。个人经历不能推出所有证明都自动可靠。 | 25–26 |
| [01:21:21](https://www.bilibili.com/video/BV1LaW36WErp/?t=4881) | 即使检查器通过，定义写窄也可能只证明了问题的特例。 | 27 |
| [01:25:09](https://www.bilibili.com/video/BV1LaW36WErp/?t=5109) | 将证据和代码一起交付，使用者依据自己认可的性质检查。 | 28 |
| [01:30:30](https://www.bilibili.com/video/BV1LaW36WErp/?t=5430) | 自动形式化的难点转向需求，如折叠屏动画是否令人满意。 | 29–30 |
| [01:34:44](https://www.bilibili.com/video/BV1LaW36WErp/?t=5684) | 以人类判断的波动收尾，提出有关形式化与直觉差异的个人推测。 | 31 |
