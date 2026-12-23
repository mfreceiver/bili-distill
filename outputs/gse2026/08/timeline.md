# 08 · Agent-native 开发｜换一个执行者，项目还能继续吗？｜证据索引

[分段通读](guide.md) · [精读](README.md) · [能力卡](card.md) · [原片](https://www.bilibili.com/video/BV11LWw6VEHW/) · [蒋炎岩讲义](https://jyywiki.cn/GSE/2026/lect8.md) · [幻灯片](https://jyywiki.cn/GSE/2026/slides8.html)

依据 NinZeige [全讲整理稿](https://github.com/NinZeige/NJU-2026-GSE-Captions/blob/44f2a0f5ce79/release/08-Agent-Native%E5%BC%80%E5%8F%91/README.md) 与[校订记录](https://github.com/NinZeige/NJU-2026-GSE-Captions/blob/44f2a0f5ce79/tasks/08-Agent%20Native%20%E5%BC%80%E5%8F%91/work/proofread.toml)。本讲未标为人工校对。时间取校订片段的起点，向下取整到秒，供定位相邻讨论，非章节边界。文末“原片抽看”记录实际核对的画面，其他段落据口述和讲义改写。沿用 [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/)。

| 回看 | 内容和可核对的问题 |
|---|---|
| [00:00:03](https://www.bilibili.com/video/BV11LWw6VEHW/?t=3) | 从长任务和个人代理引入第二次实验。 |
| [00:03:42](https://www.bilibili.com/video/BV11LWw6VEHW/?t=222) | 搜索空间浅层的多个选择，如何在广度和深度间分配预算。 |
| [00:06:05](https://www.bilibili.com/video/BV11LWw6VEHW/?t=365) | 画出意图、规约和实现之间的一对多关系。 |
| [00:10:12](https://www.bilibili.com/video/BV11LWw6VEHW/?t=612) | 允许原型早期失败，以真实用例暴露预想之外的交互。 |
| [00:13:29](https://www.bilibili.com/video/BV11LWw6VEHW/?t=809) | ReAct 的工具反馈和快速结束任务的倾向。 |
| [00:16:45](https://www.bilibili.com/video/BV11LWw6VEHW/?t=1005) | 看命令执行函数与固定超时的局限。 |
| [00:19:05](https://www.bilibili.com/video/BV11LWw6VEHW/?t=1145) | 调用编号如何把工具结果送回对应请求，随后生成 HTML 卡片。 |
| [00:21:39](https://www.bilibili.com/video/BV11LWw6VEHW/?t=1299) | 从重复开浏览器等行为引出对模型行动的约束。 |
| [00:23:39](https://www.bilibili.com/video/BV11LWw6VEHW/?t=1419) | 同一任务反复运行，工作区在轮次间改变。 |
| [00:28:13](https://www.bilibili.com/video/BV11LWw6VEHW/?t=1693) | 以规约、提示和工作区为起点，每次只推进一个步骤。 |
| [00:31:37](https://www.bilibili.com/video/BV11LWw6VEHW/?t=1897) | 不同工作区可并行探索，合并仍需检查。 |
| [00:34:04](https://www.bilibili.com/video/BV11LWw6VEHW/?t=2044) | 完成信号由谁判定？关注模型自报完成的局限。 |
| [00:37:04](https://www.bilibili.com/video/BV11LWw6VEHW/?t=2224) | 两张名片对照，视觉完成度和事实准确性可能背离。 |
| [00:42:29](https://www.bilibili.com/video/BV11LWw6VEHW/?t=2549) | 从开发者自信过度引出每次改动后的检查。 |
| [00:47:42](https://www.bilibili.com/video/BV11LWw6VEHW/?t=2862) | 提交、推送、合并和发布分别可以触发哪些操作？ |
| [00:52:30](https://www.bilibili.com/video/BV11LWw6VEHW/?t=3150) | 长检查与即时反馈分层安排。 |
| [00:57:48](https://www.bilibili.com/video/BV11LWw6VEHW/?t=3468) | 文档长度是容易自动检验的一条约束。 |
| [01:01:41](https://www.bilibili.com/video/BV11LWw6VEHW/?t=3701) | 课堂分析公开仓库中的不同检查阶段，内部流程属于讲者推测。 |
| [01:05:20](https://www.bilibili.com/video/BV11LWw6VEHW/?t=3920) | 用架构图和任务记录协调多个执行者。 |
| [01:10:46](https://www.bilibili.com/video/BV11LWw6VEHW/?t=4246) | 双语文件和配对记录，比较变更范围。 |
| [01:20:17](https://www.bilibili.com/video/BV11LWw6VEHW/?t=4817) | 追踪术语与配对机制何时进入项目。 |
| [01:24:50](https://www.bilibili.com/video/BV11LWw6VEHW/?t=5090) | 本地检查、持续集成与人工评审各自的职责。 |
| [01:27:36](https://www.bilibili.com/video/BV11LWw6VEHW/?t=5256) | 对照文档类型和源码，减少接口漂移。 |
| [01:31:48](https://www.bilibili.com/video/BV11LWw6VEHW/?t=5508) | 练习机会、开源案例和教育风险，属于讲者的判断。 |
| [01:37:01](https://www.bilibili.com/video/BV11LWw6VEHW/?t=5821) | 以插件化的完整系统过渡到下一讲。 |

## 重点回看

比较 00:35:00 和 01:15:00 的工作界面，前者围绕任务怎样前进，后者围绕如何让不同执行者写出一致的文档。

**原片抽看**　[35:00](https://www.bilibili.com/video/BV11LWw6VEHW/?t=2100) 终端同时列出 agent.py、ralf-loop.sh 与两张 HTML 名片。[1:15:00](https://www.bilibili.com/video/BV11LWw6VEHW/?t=4500) 右侧打开风格样例，中央列出样例、术语表与翻译规则。三类材料各自约束什么，可以直接对照。
