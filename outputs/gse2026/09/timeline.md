# 09 · DeepSeek Harness（1）｜插件之间究竟该约定什么？｜证据索引

[分段通读](guide.md) · [精读](README.md) · [能力卡](card.md) · [原片](https://www.bilibili.com/video/BV144nc6KEA4/) · [蒋炎岩讲义](https://jyywiki.cn/GSE/2026/lect9.md) · [幻灯片](https://jyywiki.cn/GSE/2026/slides9.html)

依据 NinZeige [全讲整理稿](https://github.com/NinZeige/NJU-2026-GSE-Captions/blob/44f2a0f5ce79/release/09-DeepSeek-Harness/README.md) 与[校订记录](https://github.com/NinZeige/NJU-2026-GSE-Captions/blob/44f2a0f5ce79/tasks/09-DeepSeek-Harness/work/proofread.toml)。本讲未标为人工校对。时间取校订片段的起点，向下取整到秒，供定位相邻讨论，非章节边界。文末“原片抽看”记录实际核对的画面，其他段落据口述和讲义改写。沿用 [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/)。

| 回看 | 内容和可核对的问题 |
|---|---|
| [00:00:17](https://www.bilibili.com/video/BV144nc6KEA4/?t=17) | 从多人并行任务谈版本控制与冲突检测。 |
| [00:03:27](https://www.bilibili.com/video/BV144nc6KEA4/?t=207) | 选择 DeepSeek Harness，从小原型追问产品需要增加什么。 |
| [00:07:56](https://www.bilibili.com/video/BV144nc6KEA4/?t=476) | 校园建模案例，图书馆轮廓和其他建筑的高度应分别核查。 |
| [00:10:48](https://www.bilibili.com/video/BV144nc6KEA4/?t=648) | 网络中断暴露会话保存、恢复和重试的缺失。 |
| [00:12:12](https://www.bilibili.com/video/BV144nc6KEA4/?t=732) | 退避策略解决重试节奏，随后以订单解释结果未知。 |
| [00:16:57](https://www.bilibili.com/video/BV144nc6KEA4/?t=1017) | 办公场景中的工具、权限、外部材料和预算。 |
| [00:20:06](https://www.bilibili.com/video/BV144nc6KEA4/?t=1206) | 从项目面板转向机器人群聊，哪些产品假设会失效？ |
| [00:24:24](https://www.bilibili.com/video/BV144nc6KEA4/?t=1464) | 依需求提炼工作区、会话与工具等对象。 |
| [00:26:53](https://www.bilibili.com/video/BV144nc6KEA4/?t=1613) | 如果只规定相互发消息，还缺哪些协作约束？ |
| [00:29:50](https://www.bilibili.com/video/BV144nc6KEA4/?t=1790) | 追加历史的收益与代价，包括例外也要记录。 |
| [00:33:36](https://www.bilibili.com/video/BV144nc6KEA4/?t=2016) | 介绍 MapReduce，关注受限的计算形式如何带来容错。 |
| [00:38:06](https://www.bilibili.com/video/BV144nc6KEA4/?t=2286) | 实时处理需求改变了对计算框架的要求。 |
| [00:40:26](https://www.bilibili.com/video/BV144nc6KEA4/?t=2426) | Cordis 如何管理服务依赖和插件生命周期。 |
| [00:42:53](https://www.bilibili.com/video/BV144nc6KEA4/?t=2573) | 会话事件与派生消息。随后区分流式显示和已提交历史。 |
| [00:46:21](https://www.bilibili.com/video/BV144nc6KEA4/?t=2781) | 用量统计只观察事件即可更新自身界面。 |
| [00:50:09](https://www.bilibili.com/video/BV144nc6KEA4/?t=3009) | 比较聊天和执行轨迹，追问新消息应何时加入。 |
| [00:51:45](https://www.bilibili.com/video/BV144nc6KEA4/?t=3105) | 何时需要在一步执行前补充信息？ |
| [00:55:08](https://www.bilibili.com/video/BV144nc6KEA4/?t=3308) | 终端界面与 PDF 工具各依赖哪些宿主能力？ |
| [00:58:16](https://www.bilibili.com/video/BV144nc6KEA4/?t=3496) | Creator Mode 允许动态装配插件，能力和权限随之改变。 |
| [01:04:08](https://www.bilibili.com/video/BV144nc6KEA4/?t=3848) | 多次压缩、先检查还是先改写、停止与继续的冲突。 |
| [01:07:54](https://www.bilibili.com/video/BV144nc6KEA4/?t=4074) | 把应用的局部对象交给模型，保留原编辑器。 |
| [01:11:33](https://www.bilibili.com/video/BV144nc6KEA4/?t=4293) | 在 Excalidraw 中继续编辑生成的图形。 |
| [01:15:30](https://www.bilibili.com/video/BV144nc6KEA4/?t=4530) | 成语接龙把点击带回对话，演示按轮生成新卡片。 |
| [01:17:28](https://www.bilibili.com/video/BV144nc6KEA4/?t=4648) | 五子棋演示揭示显示和规则仍需核验。 |
| [01:20:30](https://www.bilibili.com/video/BV144nc6KEA4/?t=4830) | 回查画布插件，工具结果先暂存，再由任务提交。 |
| [01:24:32](https://www.bilibili.com/video/BV144nc6KEA4/?t=5072) | 观察流事件时还要过滤所属对象与会话。 |
| [01:26:52](https://www.bilibili.com/video/BV144nc6KEA4/?t=5212) | 将个人数据库接入应用的设想，属于可能的用途。 |

## 重点回看

**原片抽看**　[25:00](https://www.bilibili.com/video/BV144nc6KEA4/?t=1500) 投屏用进程、语言、LAMP 和事件溯源说明各自的限制。[1:11:33](https://www.bilibili.com/video/BV144nc6KEA4/?t=4293) 绿色乌龟上有选框，画布上方的 Hello! 和菱形仍在。[1:15:00](https://www.bilibili.com/video/BV144nc6KEA4/?t=4500) 聊天区出现成语接龙卡片和多枚候选按钮。锁定和暂存的机制依据后续口述，静态画面本身无法证明。
