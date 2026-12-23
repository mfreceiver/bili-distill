# 07 · 需求和架构（2）｜一个更正该传到哪里？｜证据索引

[分段通读](guide.md) · [精读](README.md) · [能力卡](card.md) · [原片](https://www.bilibili.com/video/BV1JGap6LE74/) · [蒋炎岩讲义](https://jyywiki.cn/GSE/2026/lect7.md) · [幻灯片](https://jyywiki.cn/GSE/2026/slides7.html)

依据 NinZeige [全讲整理稿](https://github.com/NinZeige/NJU-2026-GSE-Captions/blob/44f2a0f5ce79/release/07-%E9%9C%80%E6%B1%82%E5%92%8C%E6%9E%B6%E6%9E%84%EF%BC%882%EF%BC%89/README.md) 与[校订记录](https://github.com/NinZeige/NJU-2026-GSE-Captions/blob/44f2a0f5ce79/tasks/07-%E9%9C%80%E6%B1%82%E5%92%8C%E6%9E%B6%E6%9E%84%EF%BC%882%EF%BC%89/work/proofread.toml)。本讲未标为人工校对。时间取校订片段的起点，向下取整到秒，供定位相邻讨论，非章节边界。文末“原片抽看”记录实际核对的画面，其他段落据口述和讲义改写。沿用 [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/)。

| 回看 | 内容和可核对的问题 |
|---|---|
| [00:00:28](https://www.bilibili.com/video/BV1JGap6LE74/?t=28) | 回顾原型与早期决策对未来维护的影响。 |
| [00:03:23](https://www.bilibili.com/video/BV1JGap6LE74/?t=203) | 选课容量与先修限制，对比存储和事务选择带来的成本。 |
| [00:05:59](https://www.bilibili.com/video/BV1JGap6LE74/?t=359) | 用 grill-me 追问登录方案，密码找回和第三方接入各带来哪些责任？ |
| [00:13:59](https://www.bilibili.com/video/BV1JGap6LE74/?t=839) | 需求逐步明确意图，架构继续约束实现空间。 |
| [00:15:41](https://www.bilibili.com/video/BV1JGap6LE74/?t=941) | 读结构化程序设计原著，讨论流程图和结构化控制。 |
| [00:20:59](https://www.bilibili.com/video/BV1JGap6LE74/?t=1259) | 枚举、归纳、抽象如何帮助人分层理解。 |
| [00:28:31](https://www.bilibili.com/video/BV1JGap6LE74/?t=1711) | 动态规划的数组下标隐藏了状态的业务含义。 |
| [00:30:58](https://www.bilibili.com/video/BV1JGap6LE74/?t=1858) | 看协程模拟的动作词，状态与调度如何分离。 |
| [00:34:51](https://www.bilibili.com/video/BV1JGap6LE74/?t=2091) | Steele 在 OOPSLA 的演讲，限制起始词汇后如何定义新概念。 |
| [00:40:28](https://www.bilibili.com/video/BV1JGap6LE74/?t=2428) | C 的通用排序接口把哪些信息留给调用者？ |
| [00:46:19](https://www.bilibili.com/video/BV1JGap6LE74/?t=2779) | 从一次性题解到可组合的扩展机制。 |
| [00:49:42](https://www.bilibili.com/video/BV1JGap6LE74/?t=2982) | UNIX 文本流，随后用编辑器和文件选择演示组合。 |
| [00:55:53](https://www.bilibili.com/video/BV1JGap6LE74/?t=3353) | Codd 的关系模型与存储独立性。 |
| [00:59:45](https://www.bilibili.com/video/BV1JGap6LE74/?t=3585) | 以 RFC 1958 讨论稳定的连接服务与持续变化的应用。 |
| [01:05:11](https://www.bilibili.com/video/BV1JGap6LE74/?t=3911) | 页面、事务和模板构成早期信息系统的开发单元。 |
| [01:10:53](https://www.bilibili.com/video/BV1JGap6LE74/?t=4253) | MVC 分离知识、展示和用户操作。 |
| [01:14:37](https://www.bilibili.com/video/BV1JGap6LE74/?t=4477) | 从搜索与悬停看界面自己的状态，随后比较 React 与 Vue。 |
| [01:20:29](https://www.bilibili.com/video/BV1JGap6LE74/?t=4829) | 订单长流程为何很难被一个进度字段解释？ |
| [01:23:43](https://www.bilibili.com/video/BV1JGap6LE74/?t=5023) | 复式记账提供了哪些交叉校验？ |
| [01:27:29](https://www.bilibili.com/video/BV1JGap6LE74/?t=5249) | 流水经翻译形成操作，重放后生成报表。 |
| [01:31:33](https://www.bilibili.com/video/BV1JGap6LE74/?t=5493) | 查卷改分情境引出后续资格与学分的连锁变化。 |
| [01:36:09](https://www.bilibili.com/video/BV1JGap6LE74/?t=5769) | 事实、视图、预期以及例外审批的差别。 |
| [01:39:20](https://www.bilibili.com/video/BV1JGap6LE74/?t=5960) | 收束到派生状态与数据依赖的显式表达。 |

## 重点回看

在 00:53:33 附近关注哪个工具负责挑文件、哪个负责编辑。在讲义“从状态一致性问题，转向计算正确性问题”里核对对 SQL 的限定，避免把跨系统依赖的问题归结为数据库不能创建视图。另见 [Lab 2](https://jyywiki.cn/GSE/2026/lab2.md)。

**原片抽看**　[35:00](https://www.bilibili.com/video/BV1JGap6LE74/?t=2100) 投屏给出 Guy L. Steele Jr. 与演讲题名 Growing a Language。[1:25:00](https://www.bilibili.com/video/BV1JGap6LE74/?t=5100) 右侧示例表两侧合计均为 300。这个等式只能验证总额，不能确认每笔分类。
