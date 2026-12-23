# 14 · 软件发布与运维 · 证据索引

[分段通读](guide.md) · [精读](README.md) · [能力卡](card.md) · [蒋炎岩原课](https://www.bilibili.com/video/BV1pu1FzKEgk/) · [讲义](https://jyywiki.cn/GSE/2026/lect14.md) · [课件](https://jyywiki.cn/GSE/2026/slides14.html)

按 NinZeige [社区整理稿](https://github.com/NinZeige/NJU-2026-GSE-Captions/blob/44f2a0f5ce79/release/14-%E8%BD%AF%E4%BB%B6%E5%8F%91%E5%B8%83%E4%B8%8E%E8%BF%90%E7%BB%B4/README.md) 的口述顺序分段。回看点取自[字幕校对记录](https://github.com/NinZeige/NJU-2026-GSE-Captions/blob/44f2a0f5ce79/tasks/14-%E8%BD%AF%E4%BB%B6%E5%8F%91%E5%B8%83%E4%B8%8E%E8%BF%90%E7%BB%B4/work/proofread.toml)，秒数向下取整，定位段内话题，起止边界可能有偏差。该讲未标为人工校对。页码按官网课件从 1 起计，供对照，不代表现场同步翻页。以下为改写，沿用 [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/)。

| 回看点 | 讨论与可检查的细节 | 对照页 |
| --- | --- | --- |
| [00:00:00](https://www.bilibili.com/video/BV1pu1FzKEgk/?t=0) | 讲者从数学与 AI 的话题切入，讨论提出问题、生成候选和核验证据的分工。开场提到的研究新闻未在此独立核验。 | 1–4 |
| [00:10:28](https://www.bilibili.com/video/BV1pu1FzKEgk/?t=628) | 以伽罗瓦的假想情形追问，若答案容易生成，是否还有动力寻找能压缩经验的理论？ | 5–7 |
| [00:17:36](https://www.bilibili.com/video/BV1pu1FzKEgk/?t=1056) | 个人偏好实验留出独立评测集，检验描述能否迁移到未见过的任务。 | 8 |
| [00:23:03](https://www.bilibili.com/video/BV1pu1FzKEgk/?t=1383) | 讨论模型互评和人类举一反三，评价标准由谁决定。 | 8 |
| [00:27:03](https://www.bilibili.com/video/BV1pu1FzKEgk/?t=1623) | 以授课时推测听众反应为例，讨论判断他人需要的能力，随后转入发布。 | 8 |
| [00:33:00](https://www.bilibili.com/video/BV1pu1FzKEgk/?t=1980) | 游戏、纸上源码和软盘说明交付介质会改变用户要自己承担的工作。 | 9–11 |
| [00:37:05](https://www.bilibili.com/video/BV1pu1FzKEgk/?t=2225) | “支持 PC”细分到操作系统、处理器、动态库和外设。 | 12 |
| [00:40:19](https://www.bilibili.com/video/BV1pu1FzKEgk/?t=2419) | 以一次 Codex 版本发布的多种文件说明如何从构建矩阵走向发布流水线。 | 13 |
| [00:43:25](https://www.bilibili.com/video/BV1pu1FzKEgk/?t=2605) | 新增手机端时，触控方式、分发渠道和共享逻辑都要重新检查。 | 14 |
| [00:48:13](https://www.bilibili.com/video/BV1pu1FzKEgk/?t=2893) | localhost 指向访问者自己的机器。讨论让群友访问服务还差哪些部署环节。 | 15 |
| [00:52:13](https://www.bilibili.com/video/BV1pu1FzKEgk/?t=3133) | 托管平台可以收走部分部署工作，但仍需确定服务的可用范围。 | 16 |
| [00:56:55](https://www.bilibili.com/video/BV1pu1FzKEgk/?t=3415) | 从浏览器警告和证书维护讨论上线后持续发生的工作。 | 17–18 |
| [01:02:14](https://www.bilibili.com/video/BV1pu1FzKEgk/?t=3734) | 教务系统已有大量历史数据，第二个校区的需求不能靠从空库启动来验收。 | 19 |
| [01:04:53](https://www.bilibili.com/video/BV1pu1FzKEgk/?t=3893) | 讨论维护窗口对不同时区用户的影响，进而提出不停服升级。 | 20 |
| [01:05:00](https://www.bilibili.com/video/BV1pu1FzKEgk/?t=3900) | **原片画面复核**　投屏以 12306 购票时间和公告截图提出能否停机的问题。此页用来讨论维护窗口，不能据此查询当前购票时段。 | 实拍 |
| [01:06:31](https://www.bilibili.com/video/BV1pu1FzKEgk/?t=3991) | 先增加可空字段，逐批补旧数据，再上线认识校区的版本。留意旧写入仍可能产生空值。 | 21 |
| [01:08:57](https://www.bilibili.com/video/BV1pu1FzKEgk/?t=4137) | 事件溯源允许新模型在旁边重放，追平进度并校验后才考虑切换。 | 22 |
| [01:11:09](https://www.bilibili.com/video/BV1pu1FzKEgk/?t=4269) | 功能迁移成功后仍可能在选课高峰失效，需要单独验证容量。 | 23 |
| [01:14:22](https://www.bilibili.com/video/BV1pu1FzKEgk/?t=4462) | 从连接、进程和压缩等配置讨论吞吐与资源的取舍。 | 24 |
| [01:15:00](https://www.bilibili.com/video/BV1pu1FzKEgk/?t=4500) | **原片画面复核**　终端按进程数、单进程连接上限、接受连接方式分项列出配置，可见 worker_processes 和 worker_connections。此处是配置清单，尚无本机测速结论。 | 实拍 |
| [01:20:47](https://www.bilibili.com/video/BV1pu1FzKEgk/?t=4847) | 超时设短会把慢成功当失败，过长又可能让有限资源被等待占满。 | 24 |
| [01:22:35](https://www.bilibili.com/video/BV1pu1FzKEgk/?t=4955) | SRE 关注持续可用，也需要控制一次发布影响的范围。 | 25 |
| [01:27:38](https://www.bilibili.com/video/BV1pu1FzKEgk/?t=5258) | 按比例放量，比较语音后更正等用户反馈，并考虑多版本并存。 | 25 |
| [01:29:27](https://www.bilibili.com/video/BV1pu1FzKEgk/?t=5367) | 从室友等早期用户开始收反馈，规模扩大后再决定需要多少专职运维能力。 | 25 |
