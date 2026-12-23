# 11 · 软件质量保障（1） · 证据索引

[分段通读](guide.md) · [精读](README.md) · [能力卡](card.md) · [蒋炎岩原课](https://www.bilibili.com/video/BV1ej4g6xESc/) · [讲义](https://jyywiki.cn/GSE/2026/lect11.md) · [课件](https://jyywiki.cn/GSE/2026/slides11.html)

按 NinZeige [社区整理稿](https://github.com/NinZeige/NJU-2026-GSE-Captions/blob/44f2a0f5ce79/release/11-%E8%BD%AF%E4%BB%B6%E8%B4%A8%E9%87%8F%E4%BF%9D%E9%9A%9C%EF%BC%881%EF%BC%89/README.md) 的口述顺序分段。回看点取自[字幕校对记录](https://github.com/NinZeige/NJU-2026-GSE-Captions/blob/44f2a0f5ce79/tasks/11-%E8%BD%AF%E4%BB%B6%E8%B4%A8%E9%87%8F%E4%BF%9D%E9%9A%9C%EF%BC%881%EF%BC%89/work/proofread.toml)，秒数向下取整，定位段内话题，起止边界可能有偏差。该讲未标为人工校对。页码按官网课件从 1 起计，供对照，不代表现场同步翻页。以下为改写，沿用 [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/)。

| 回看点 | 讨论与可检查的细节 | 对照页 |
| --- | --- | --- |
| [00:00:00](https://www.bilibili.com/video/BV1ej4g6xESc/?t=0) | 从独木舟到航母，沿历史找出某项需求何时才有意义。 | 1–2 |
| [00:04:59](https://www.bilibili.com/video/BV1ej4g6xESc/?t=299) | 以前能逐笔回看的提交，变成一次生成上万行，审查能力跟不上产量。 | 2 |
| [00:10:00](https://www.bilibili.com/video/BV1ej4g6xESc/?t=600) | 从命令拼写失误到程序员的短时记忆限制，解释人也会系统性犯错。 | 3–4 |
| [00:12:27](https://www.bilibili.com/video/BV1ej4g6xESc/?t=747) | 双重循环的内层误增外层变量。先在纸面圈出错误，再推演第一步状态。 | 5 |
| [00:17:52](https://www.bilibili.com/video/BV1ej4g6xESc/?t=1072) | 状态偏离规格后，错误值可能被覆盖，外部仍看起来正常。 | 5 |
| [00:21:22](https://www.bilibili.com/video/BV1ej4g6xESc/?t=1282) | 接着看 Ariane 501 案例。主备执行同一套逻辑，面对相同越界条件可能一起失效。 | 6 |
| [00:25:36](https://www.bilibili.com/video/BV1ej4g6xESc/?t=1536) | 语言和运行时能消除一整类手动内存管理失误。对照每条退出路径都要考虑的释放责任。 | 7 |
| [00:34:28](https://www.bilibili.com/video/BV1ej4g6xESc/?t=2068) | 触发异常状态和检测它需要分别设计。能生成随机输入，未必知道动态规划答案应是多少。 | 7–8 |
| [00:39:10](https://www.bilibili.com/video/BV1ej4g6xESc/?t=2350) | 字节序、第三方库、线程交错和时间都构成输入。相同样例在另一环境未必代表相同执行。 | 9–10 |
| [00:46:57](https://www.bilibili.com/video/BV1ej4g6xESc/?t=2817) | 测试的局限与实用价值并存。典型输入增强信心，边界仍需专门设计。 | 10–11 |
| [00:51:38](https://www.bilibili.com/video/BV1ej4g6xESc/?t=3098) | 失败收窄了排查范围。沿执行回看最后正确状态和首次错误状态，再把反馈交给 Agent。 | 11 |
| [00:55:35](https://www.bilibili.com/video/BV1ej4g6xESc/?t=3335) | 从单元、集成到验收，在最便宜且能观察目标行为的层次检验。 | 12–13 |
| [00:59:02](https://www.bilibili.com/video/BV1ej4g6xESc/?t=3542) | 执行行号只能回答覆盖了哪里。酒吧点单测遍异常值，仍遗漏顾客问路的另一类行为。 | 14–15 |
| [01:04:39](https://www.bilibili.com/video/BV1ej4g6xESc/?t=3879) | 用替身控制摄像头等外部依赖，保留真设备验收。 | 16 |
| [01:08:19](https://www.bilibili.com/video/BV1ej4g6xESc/?t=4099) | 游戏生成轨迹里有大量截图与修补，实际试玩仍看到悬浮物和可穿越的栏杆。 | 17–18 |
| [01:15:00](https://www.bilibili.com/video/BV1ej4g6xESc/?t=4500) | **原片画面复核**　投屏中部可见沙色地图的俯视图，左侧为讲稿源码，右侧打开 Agent 终端。这一帧能确认场景展示，无法单凭静态图判断碰撞。 | 实拍 |
| [01:16:03](https://www.bilibili.com/video/BV1ej4g6xESc/?t=4563) | 检查渲染与碰撞的规则归属。硬编码的对象很容易只被某个子系统识别。 | 19–20 |
| [01:21:00](https://www.bilibili.com/video/BV1ej4g6xESc/?t=4860) | 用显式输入与纯函数减少测试依赖的全局状态，同时讨论组合成本。 | 20 |
| [01:25:00](https://www.bilibili.com/video/BV1ej4g6xESc/?t=5100) | **原片画面复核**　“灵光一闪”页并列游戏、冷却与超时、支付重试三个例子。注意时钟也能像按键一样成为可控输入。 | 实拍 |
| [01:27:31](https://www.bilibili.com/video/BV1ej4g6xESc/?t=5251) | NEMU 和 QEMU 对齐后逐步比较，把最终程序出错缩短到某次状态更新不一致。 | 21–23 |
| [01:33:24](https://www.bilibili.com/video/BV1ej4g6xESc/?t=5604) | 以新覆盖作为输入选择反馈。覆盖描述探索进度，仍需规则检查结果。 | 24 |
| [01:36:16](https://www.bilibili.com/video/BV1ej4g6xESc/?t=5776) | 安卓团队以物理装置反复插拔 SD 卡，将真设备动作变为可重复实验。 | 25 |
| [01:36:54](https://www.bilibili.com/video/BV1ej4g6xESc/?t=5814) | 收尾的光栅画把同样思路带到实物设计，先有可描述的机制，再请工具实现。 | 25 |
