# 06 · 需求和架构（1）｜哪些事实不能随代码一起重写？｜证据索引

[分段通读](guide.md) · [精读](README.md) · [能力卡](card.md) · [原片](https://www.bilibili.com/video/BV1Rch76WEfQ/) · [蒋炎岩讲义](https://jyywiki.cn/GSE/2026/lect6.md) · [幻灯片](https://jyywiki.cn/GSE/2026/slides6.html)

依据 NinZeige [全讲整理稿](https://github.com/NinZeige/NJU-2026-GSE-Captions/blob/44f2a0f5ce79/release/06-%E9%9C%80%E6%B1%82%E5%92%8C%E6%9E%B6%E6%9E%84%EF%BC%881%EF%BC%89/README.md) 与[校订记录](https://github.com/NinZeige/NJU-2026-GSE-Captions/blob/44f2a0f5ce79/tasks/06-%E9%9C%80%E6%B1%82%E5%92%8C%E6%9E%B6%E6%9E%84%EF%BC%881%EF%BC%89/work/proofread.toml)。本讲未标为人工校对。时间取校订片段的起点，向下取整到秒，供定位相邻讨论，非章节边界。文末“原片抽看”记录实际核对的画面，其他段落据口述和讲义改写。沿用 [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/)。

| 回看 | 内容和可核对的问题 |
|---|---|
| [00:01:15](https://www.bilibili.com/video/BV1Rch76WEfQ/?t=75) | 从 Royce 的返工问题看设计、实现和测试之间的依赖。 |
| [00:04:46](https://www.bilibili.com/video/BV1Rch76WEfQ/?t=286) | 输入规模因单个位改变，原有循环的假设失效。 |
| [00:09:53](https://www.bilibili.com/video/BV1Rch76WEfQ/?t=593) | 最小产品先走通最关键的功能，稍后再调视觉样式。 |
| [00:11:57](https://www.bilibili.com/video/BV1Rch76WEfQ/?t=717) | CLI 与客户端／服务端的选择如何扩展为两种工程结构。 |
| [00:16:35](https://www.bilibili.com/video/BV1Rch76WEfQ/?t=995) | 教务门户搜索照明问题，再查教师课表。关注身份上下文。 |
| [00:20:45](https://www.bilibili.com/video/BV1Rch76WEfQ/?t=1245) | 页面迟迟不响应与功能完全缺失，用户可能难以区分。 |
| [00:25:09](https://www.bilibili.com/video/BV1Rch76WEfQ/?t=1509) | 需求文档把角色、目标、编号连起来，留意学期切换的约束。 |
| [00:30:28](https://www.bilibili.com/video/BV1Rch76WEfQ/?t=1828) | 从文档重建仿制教务系统。能保存记录还要检查业务上限。 |
| [00:36:07](https://www.bilibili.com/video/BV1Rch76WEfQ/?t=2167) | 假设一门离散数学拆成两门，原有毕业条件要怎样表达？ |
| [00:41:53](https://www.bilibili.com/video/BV1Rch76WEfQ/?t=2513) | 旧系统负缺课数逸事与原型的上限问题分属两个系统。 |
| [00:44:07](https://www.bilibili.com/video/BV1Rch76WEfQ/?t=2647) | 上线以后，真实业务和历史让重做不再便宜。 |
| [00:47:34](https://www.bilibili.com/video/BV1Rch76WEfQ/?t=2854) | getopt 隔开参数写法与业务状态。 |
| [00:51:25](https://www.bilibili.com/video/BV1Rch76WEfQ/?t=3085) | 非递归汉诺塔，比较数学规律、任务栈和程序执行状态。 |
| [00:59:11](https://www.bilibili.com/video/BV1Rch76WEfQ/?t=3551) | 回到 Excel 二维码，需求看似确定，版本仍会改变设计。 |
| [01:08:32](https://www.bilibili.com/video/BV1Rch76WEfQ/?t=4112) | 表达式树可分别用于求值验证和生成公式。 |
| [01:14:02](https://www.bilibili.com/video/BV1Rch76WEfQ/?t=4442) | 查看仿制系统的单体结构，讨论乐观锁、审计等机制。 |
| [01:18:16](https://www.bilibili.com/video/BV1Rch76WEfQ/?t=4696) | 去重可以避免改名漏改，却未必保留当时的姓名。 |
| [01:24:01](https://www.bilibili.com/video/BV1Rch76WEfQ/?t=5041) | 院系更新与旧证明的时间冲突。 |
| [01:30:58](https://www.bilibili.com/video/BV1Rch76WEfQ/?t=5458) | 从共享树节点到保存操作、差量和快照。 |
| [01:33:09](https://www.bilibili.com/video/BV1Rch76WEfQ/?t=5589) | 退学与复学，重放可以取回过去的输入，无法代写新规则。 |
| [01:35:32](https://www.bilibili.com/video/BV1Rch76WEfQ/?t=5732) | 引出事件溯源，并区分读写模型分离。 |

## 重点回看

在 00:30:28 附近找学生名单与缺课输入框。再对照讲义“恢复历史与按新规则重算”，画出两条从同一组输入出发的路径，一条通向已签发决定，另一条通向新政策试算。后者属于讲义补充。

**原片抽看**　[25:00](https://www.bilibili.com/video/BV1Rch76WEfQ/?t=1500) 右屏需求目录同时列出角色、业务流程、验收等不同层次。[1:35:00](https://www.bilibili.com/video/BV1Rch76WEfQ/?t=5700) 右屏把当前状态与操作历史并列，左侧黑板画出了分叉的树。注意幻灯片还提示要考虑语义版本。
