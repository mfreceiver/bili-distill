# 13 · 软件分析工具 · 证据索引

[分段通读](guide.md) · [精读](README.md) · [能力卡](card.md) · [蒋炎岩原课](https://www.bilibili.com/video/BV1wysu6hEkz/) · [讲义](https://jyywiki.cn/GSE/2026/lect13.md) · [课件](https://jyywiki.cn/GSE/2026/slides13.html)

按 NinZeige [社区整理稿](https://github.com/NinZeige/NJU-2026-GSE-Captions/blob/44f2a0f5ce79/release/13-%E8%BD%AF%E4%BB%B6%E5%88%86%E6%9E%90%E5%B7%A5%E5%85%B7/README.md) 的口述顺序分段。回看点取自[字幕校对记录](https://github.com/NinZeige/NJU-2026-GSE-Captions/blob/44f2a0f5ce79/tasks/13-%E8%BD%AF%E4%BB%B6%E5%88%86%E6%9E%90%E5%B7%A5%E5%85%B7/work/proofread.toml)，秒数向下取整，定位段内话题，起止边界可能有偏差。该讲未标为人工校对。页码按官网课件从 1 起计，供对照，不代表现场同步翻页。以下为改写，沿用 [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/)。

| 回看点 | 讨论与可检查的细节 | 对照页 |
| --- | --- | --- |
| [00:00:00](https://www.bilibili.com/video/BV1wysu6hEkz/?t=0) | 软件同时承载需求和实现，工程经验、流程、工具分别缓解失败。 | 1 |
| [00:04:17](https://www.bilibili.com/video/BV1wysu6hEkz/?t=257) | IDE、编译器与分析器让已有的软件生产经验反过来改善开发工具。 | 2 |
| [00:09:06](https://www.bilibili.com/video/BV1wysu6hEkz/?t=546) | 难以一次完成的任务可以先造一个工具，后续推理复用这一步成果。 | 3 |
| [00:14:02](https://www.bilibili.com/video/BV1wysu6hEkz/?t=842) | 用查询表达自己的代码约束，通用框架负责解析，具体项目定义规则。 | 4 |
| [00:19:46](https://www.bilibili.com/video/BV1wysu6hEkz/?t=1186) | 给语句定义状态变化，再用输入和预期检验某一次运行。 | 5–6 |
| [00:22:48](https://www.bilibili.com/video/BV1wysu6hEkz/?t=1368) | 覆盖率来自插桩记录，观察基本块经过与否，不能直接读出业务结论。 | 6 |
| [00:27:06](https://www.bilibili.com/video/BV1wysu6hEkz/?t=1626) | 多条路径的可能状态合并后更易计算，细节也随之丢失。 | 7 |
| [00:30:25](https://www.bilibili.com/video/BV1wysu6hEkz/?t=1825) | 讨论一般程序分析的理论边界。不能通判任意程序的一切语义性质，仍可解有约束的特例。 | 8–9 |
| [00:35:42](https://www.bilibili.com/video/BV1wysu6hEkz/?t=2142) | 将代码压缩成易比较的表示，思考这种近似适合回答什么问题。 | 10 |
| [00:40:26](https://www.bilibili.com/video/BV1wysu6hEkz/?t=2426) | 从隐式转换和类型推断看静态检查能提前排除哪些错误。 | 10–12 |
| [00:43:41](https://www.bilibili.com/video/BV1wysu6hEkz/?t=2621) | 项目可以用 lint 禁止语言允许却容易误用的写法，并限制嵌套复杂度。 | 10 |
| [00:46:08](https://www.bilibili.com/video/BV1wysu6hEkz/?t=2768) | 正确答案难算时，改检验不同输入间的关系。课堂以正弦的奇对称为例。 | 11 |
| [00:53:05](https://www.bilibili.com/video/BV1wysu6hEkz/?t=3185) | 类型、执行、证明留下不同反馈。把失败证据提供给 Agent，使下一次修改有方向。 | 13–16 |
| [00:57:38](https://www.bilibili.com/video/BV1wysu6hEkz/?t=3458) | 软件也是人写出来的文本，可从命名和相邻词元的统计规律提取信息。 | 17 |
| [01:01:42](https://www.bilibili.com/video/BV1wysu6hEkz/?t=3702) | 抹掉标识符后布尔判断仍然可运行，却很难猜测其业务含义。 | 18–20 |
| [01:05:00](https://www.bilibili.com/video/BV1wysu6hEkz/?t=3900) | **原片画面复核**　“让软件和人类世界重新对齐”页把笼统怀疑拆成具体输入、执行轨迹和违背的意图，标题下方明确写了 Informal Verification。 | 实拍 |
| [01:06:25](https://www.bilibili.com/video/BV1wysu6hEkz/?t=3985) | 设想把执行轨迹译成人类可读的动作，再与原始意图对照。这里讨论的是研究方向。 | 21–22 |
| [01:11:45](https://www.bilibili.com/video/BV1wysu6hEkz/?t=4305) | 以日志分析论文说明如何从运行输出恢复事件模式。 | 23 |
| [01:15:00](https://www.bilibili.com/video/BV1wysu6hEkz/?t=4500) | **原片画面复核**　右侧论文的 Figure 1 上半是两条日志，下半是产生它们的代码。文字输出可追到生成语句，不能单凭日志频率判对错。 | 实拍 |
| [01:16:21](https://www.bilibili.com/video/BV1wysu6hEkz/?t=4581) | 将罕见轨迹挑出来检查，注意异常并不自动等于错误。 | 23 |
| [01:19:00](https://www.bilibili.com/video/BV1wysu6hEkz/?t=4740) | 树遍历出错时，把指针关系画成树比读大量打印输出更容易暴露结构问题。 | 24 |
| [01:22:57](https://www.bilibili.com/video/BV1wysu6hEkz/?t=4977) | 大系统需要挑选投影，否则图本身也会过于复杂。 | 24 |
| [01:24:35](https://www.bilibili.com/video/BV1wysu6hEkz/?t=5075) | 讲者提出从实现生成不同粒度的说明，把设计动机等无法推导的部分单独保存。 | 25 |
| [01:26:36](https://www.bilibili.com/video/BV1wysu6hEkz/?t=5196) | 从语法、语义到意图，回顾各类工具能给出的反馈。 | 25–26 |
| [01:30:29](https://www.bilibili.com/video/BV1wysu6hEkz/?t=5429) | 如果局部修复都不奏效，还能回到需求、规格与架构重新设计。 | 27 |
