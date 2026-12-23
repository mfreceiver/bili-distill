# 10 · 软件的演化｜怎样从一段提交历史读出设计理由？｜证据索引

[分段通读](guide.md) · [精读](README.md) · [能力卡](card.md) · [原片](https://www.bilibili.com/video/BV1Guxu6EERa/) · [蒋炎岩讲义](https://jyywiki.cn/GSE/2026/lect10.md) · [幻灯片](https://jyywiki.cn/GSE/2026/slides10.html)

依据 NinZeige [全讲整理稿](https://github.com/NinZeige/NJU-2026-GSE-Captions/blob/44f2a0f5ce79/release/10-%E8%BD%AF%E4%BB%B6%E7%9A%84%E6%BC%94%E5%8C%96/README.md) 与[校订记录](https://github.com/NinZeige/NJU-2026-GSE-Captions/blob/44f2a0f5ce79/tasks/10-%E8%BD%AF%E4%BB%B6%E7%9A%84%E6%BC%94%E5%8C%96/work/proofread.toml)。本讲未标为人工校对。时间取校订片段的起点，向下取整到秒，供定位相邻讨论，非章节边界。文末“原片抽看”记录实际核对的画面，其他段落据口述和讲义改写。沿用 [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/)。

| 回看 | 内容和可核对的问题 |
|---|---|
| [00:00:00](https://www.bilibili.com/video/BV1Guxu6EERa/?t=0) | 接续上一讲，开场讨论抽象模型的局限。临时新闻评论不作本篇结论。 |
| [00:04:54](https://www.bilibili.com/video/BV1Guxu6EERa/?t=294) | 用具体机器与步数预算对照粗粒度抽象。 |
| [00:10:24](https://www.bilibili.com/video/BV1Guxu6EERa/?t=624) | 设想用交互轨迹呈现学习与产出，哪些行动可以查证？ |
| [00:14:45](https://www.bilibili.com/video/BV1Guxu6EERa/?t=885) | 个人轨迹也会暴露偏好，讲者讨论收益与隐私的冲突。 |
| [00:20:03](https://www.bilibili.com/video/BV1Guxu6EERa/?t=1203) | 从操作系统接口回到插件生态，实时简历是设想中的一种应用。 |
| [00:24:08](https://www.bilibili.com/video/BV1Guxu6EERa/?t=1448) | 参观中途岛号，由内部设备引出人员分工与操作手册。 |
| [00:29:16](https://www.bilibili.com/video/BV1Guxu6EERa/?t=1756) | 从帆船到汽船，看变化怎样从既有结构继续。 |
| [00:31:33](https://www.bilibili.com/video/BV1Guxu6EERa/?t=1893) | 运煤船改为试验性航母，留意上层与下层的新联系。 |
| [00:33:50](https://www.bilibili.com/video/BV1Guxu6EERa/?t=2030) | 升降机把新的空间分工变成可操作流程。 |
| [00:36:51](https://www.bilibili.com/video/BV1Guxu6EERa/?t=2211) | 生成原型可以跨过不少中间步骤，后续仍要逐项验证。 |
| [00:40:18](https://www.bilibili.com/video/BV1Guxu6EERa/?t=2418) | 需求增长让早期架构承压，随后以 Python 语法变化为例。 |
| [00:44:16](https://www.bilibili.com/video/BV1Guxu6EERa/?t=2656) | 用早期 Linux 或 xv6 构造一个能想清的最小系统。 |
| [00:47:13](https://www.bilibili.com/video/BV1Guxu6EERa/?t=2833) | 把设想中的特性沿历史向后移动，停在发生交互的提交。 |
| [00:49:36](https://www.bilibili.com/video/BV1Guxu6EERa/?t=2976) | 从单一版本转向研究项目演化记录。 |
| [00:51:24](https://www.bilibili.com/video/BV1Guxu6EERa/?t=3084) | SWE-bench 如何用历史问题、补丁与测试形成局部任务。 |
| [00:56:23](https://www.bilibili.com/video/BV1Guxu6EERa/?t=3383) | 初始方向和大规模重构决策为何难以被局部测试覆盖？ |
| [01:03:39](https://www.bilibili.com/video/BV1Guxu6EERa/?t=3819) | 讨论风险、成本和目标，提出多维相对评估的设想。 |
| [01:07:27](https://www.bilibili.com/video/BV1Guxu6EERa/?t=4047) | 查早期提交如何引入 Cordis，再增加推理与循环。 |
| [01:09:30](https://www.bilibili.com/video/BV1Guxu6EERa/?t=4170) | 从会话回放、运行保护到浏览器界面，区分演示归纳与逐条史实。 |
| [01:11:45](https://www.bilibili.com/video/BV1Guxu6EERa/?t=4305) | RFC、ADR 和任务记录分别留下何种证据？ |
| [01:15:01](https://www.bilibili.com/video/BV1Guxu6EERa/?t=4501) | 会话中途改变系统提示，检验旧表示保留的信息是否充分。 |
| [01:19:16](https://www.bilibili.com/video/BV1Guxu6EERa/?t=4756) | 双语配对记录也带来额外文件和维护负担。 |
| [01:24:12](https://www.bilibili.com/video/BV1Guxu6EERa/?t=5052) | Lint、类型检查和项目专用依赖规则各能排除什么？ |
| [01:27:47](https://www.bilibili.com/video/BV1Guxu6EERa/?t=5267) | 在推送前和集成时安排不同成本的检查。 |
| [01:31:04](https://www.bilibili.com/video/BV1Guxu6EERa/?t=5464) | 判断轻重与通过机械检查之间的距离。 |
| [01:34:22](https://www.bilibili.com/video/BV1Guxu6EERa/?t=5662) | 反例可能只催生一个特判，无法唯一确定通用规则。 |
| [01:38:21](https://www.bilibili.com/video/BV1Guxu6EERa/?t=5901) | 用往来邮件检验写作准则，风格统计仍不能替本人做判断。 |
| [01:39:30](https://www.bilibili.com/video/BV1Guxu6EERa/?t=5970) | 以个人风格蒸馏未收敛的结果结束。 |

## 重点回看

**原片抽看**　[25:00](https://www.bilibili.com/video/BV1Guxu6EERa/?t=1500) 中途岛号的照片旁列出多部门协作。[31:35](https://www.bilibili.com/video/BV1Guxu6EERa/?t=1895) 画面对照 Jupiter 和 Langley。[1:15:01](https://www.bilibili.com/video/BV1Guxu6EERa/?t=4501) 中间是初始化提交，右侧在解读系统提示相关的提案。两栏属于不同时间的材料，不能当成同一提交。
