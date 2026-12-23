# 15 · 开源软件生态 · 证据索引

[分段通读](guide.md) · [精读](README.md) · [能力卡](card.md) · [蒋炎岩原课](https://www.bilibili.com/video/BV1RA1YzEE9f/) · [讲义](https://jyywiki.cn/GSE/2026/lect15.md) · [课件](https://jyywiki.cn/GSE/2026/slides15.html)

按 NinZeige [社区整理稿](https://github.com/NinZeige/NJU-2026-GSE-Captions/blob/44f2a0f5ce79/release/15-%E5%BC%80%E6%BA%90%E8%BD%AF%E4%BB%B6%E7%94%9F%E6%80%81/README.md) 的口述顺序分段。回看点取自[字幕校对记录](https://github.com/NinZeige/NJU-2026-GSE-Captions/blob/44f2a0f5ce79/tasks/15-%E5%BC%80%E6%BA%90%E8%BD%AF%E4%BB%B6%E7%94%9F%E6%80%81/work/proofread.toml)，秒数向下取整，定位段内话题，起止边界可能有偏差。该讲未标为人工校对。页码按官网课件从 1 起计，供对照，不代表现场同步翻页。以下为改写，沿用 [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/)。

| 回看点 | 讨论与可检查的细节 | 对照页 |
| --- | --- | --- |
| [00:00:00](https://www.bilibili.com/video/BV1RA1YzEE9f/?t=0) | 以 AI 时代能直接借用的基础设施引入开源生态。 | 1–2 |
| [00:02:24](https://www.bilibili.com/video/BV1RA1YzEE9f/?t=144) | 讲者从早期电脑和光盘市场说起，回忆普通用户获取软件的成本。 | 3–4 |
| [00:08:49](https://www.bilibili.com/video/BV1RA1YzEE9f/?t=529) | 复制后原件仍在，开发维护的投入却没有消失。以 Gates 公开信引出分发争论。 | 5–6 |
| [00:12:51](https://www.bilibili.com/video/BV1RA1YzEE9f/?t=771) | GNU 项目尝试组织一套能共同使用和修改的基础软件。 | 7 |
| [00:15:39](https://www.bilibili.com/video/BV1RA1YzEE9f/?t=939) | 讨论 copyleft 的共享理念，使用具体项目须另读所选版本的许可证。 | 7 |
| [00:18:52](https://www.bilibili.com/video/BV1RA1YzEE9f/?t=1132) | 从 Linux 早期公告看，已有工具和愿意尝试的用户如何帮助新内核启动。 | 7 |
| [00:21:07](https://www.bilibili.com/video/BV1RA1YzEE9f/?t=1267) | Debian 的例子把焦点从单个项目移到集成、分发和社区治理。 | 7 |
| [00:24:44](https://www.bilibili.com/video/BV1RA1YzEE9f/?t=1484) | 从 HTTP 服务程序到 Apache，协作组织开始长期维护公共基础设施。 | 8 |
| [00:28:33](https://www.bilibili.com/video/BV1RA1YzEE9f/?t=1713) | 浏览器逐渐承载更多运行环境能力，应用可跨不同底层系统分发。 | 8–9 |
| [00:31:31](https://www.bilibili.com/video/BV1RA1YzEE9f/?t=1891) | 讨论网络应用和创业，基础设施改变小团队可承担的工作。 | 9 |
| [00:36:01](https://www.bilibili.com/video/BV1RA1YzEE9f/?t=2161) | 浏览器里的修改反馈很快，缩短了新人第一次贡献的路径。 | 10 |
| [00:39:12](https://www.bilibili.com/video/BV1RA1YzEE9f/?t=2352) | jQuery 封装反复出现的元素操作和兼容问题。 | 10 |
| [00:43:44](https://www.bilibili.com/video/BV1RA1YzEE9f/?t=2624) | 前端框架进一步处理状态同步。讨论 Agent 应用是否也会出现相似抽象。 | 11–12 |
| [00:45:00](https://www.bilibili.com/video/BV1RA1YzEE9f/?t=2700) | **原片画面复核**　“Agent 时代的应用范式”把修复失败测试拆到编辑器、CI、编排工具，底部提出哪种框架会承担类似 React 或 Vue 的角色。 | 实拍 |
| [00:48:12](https://www.bilibili.com/video/BV1RA1YzEE9f/?t=2892) | 从社区流程、许可到贡献约定，说明下游接入一个库前要核查什么。 | 13–14 |
| [00:50:36](https://www.bilibili.com/video/BV1RA1YzEE9f/?t=3036) | 版本号、变更日志和提交说明向下游传达变更影响。 | 14 |
| [00:55:56](https://www.bilibili.com/video/BV1RA1YzEE9f/?t=3356) | 以 Python 安装包和 JavaScript 的依赖组织说明包管理器替人做的选择。 | 15–16 |
| [00:58:24](https://www.bilibili.com/video/BV1RA1YzEE9f/?t=3504) | 贡献计数一旦成为考核目标，提交行为就会随之改变。 | 17–18 |
| [01:01:11](https://www.bilibili.com/video/BV1RA1YzEE9f/?t=3671) | 为论文凑案例而回移无关补丁，与生产中真正触发问题后的修复形成对照。 | 18–19 |
| [01:02:50](https://www.bilibili.com/video/BV1RA1YzEE9f/?t=3770) | 按讲者的经验，贡献还包括解释问题、参与评审和为后续效果负责。 | 19 |
| [01:05:00](https://www.bilibili.com/video/BV1RA1YzEE9f/?t=3900) | **原片画面复核**　右侧展示一段经遮挡处理的聊天截图，末条消息提到 PR 已成功合入。图中没有补丁内容，无法据此判断贡献价值。 | 实拍 |
| [01:05:44](https://www.bilibili.com/video/BV1RA1YzEE9f/?t=3944) | 面试可以追问提交动机与处理过程，验证贡献者是否理解自己的改动。 | 18–19 |
| [01:09:26](https://www.bilibili.com/video/BV1RA1YzEE9f/?t=4166) | XZ 事件中一次登录时间异常引起关注，由此讨论维护权与信任。 | 20–21 |
| [01:12:26](https://www.bilibili.com/video/BV1RA1YzEE9f/?t=4346) | 企业服务、平台和托管等模式说明公开基础设施与收费服务如何共存。 | 22 |
| [01:16:16](https://www.bilibili.com/video/BV1RA1YzEE9f/?t=4576) | 电子阅读器案例从屏幕刷新、旋转到开箱引导，区分可运行底座与完整体验。 | 23 |
| [01:21:56](https://www.bilibili.com/video/BV1RA1YzEE9f/?t=4916) | 游戏、竞赛机房管理的例子讨论小团队今天能够组合出的产品。 | 24 |
| [01:23:34](https://www.bilibili.com/video/BV1RA1YzEE9f/?t=5014) | Wish Coding Lab 以语音创建项目，背后复用桌面容器、模型服务和存储。 | 24–26 |
| [01:25:56](https://www.bilibili.com/video/BV1RA1YzEE9f/?t=5156) | Vibe Fab 把设计延伸到实物制作，实际制造条件重新进入约束。 | 27 |
| [01:26:50](https://www.bilibili.com/video/BV1RA1YzEE9f/?t=5210) | 用技术门槛变化反思哪些手工经验会贬值。 | 28 |
| [01:33:26](https://www.bilibili.com/video/BV1RA1YzEE9f/?t=5606) | 从批量采购到个人定制，讨论单人需求为什么也可能值得开发。 | 28 |
| [01:35:07](https://www.bilibili.com/video/BV1RA1YzEE9f/?t=5707) | 结尾把能力评价落回亲身做过什么、如何把想法变成可用物件。 | 28 |
