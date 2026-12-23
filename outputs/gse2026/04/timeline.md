# 04 · 软件仓库管理（续）｜全讲索引

[分段通读](guide.md) · [精读](README.md) · [能力卡](card.md) · [原片](https://www.bilibili.com/video/BV1Q6en6NEUo/) · [讲义](https://jyywiki.cn/GSE/2026/lect4.md) · [幻灯片](https://jyywiki.cn/GSE/2026/slides4.html)

依据蒋炎岩主讲的南京大学《生成式软件工程》（2026）和 NinZeige 等整理的 [社区口述稿](https://github.com/NinZeige/NJU-2026-GSE-Captions/blob/44f2a0f5ce79/release/04-%E8%BD%AF%E4%BB%B6%E4%BB%93%E5%BA%93%E7%AE%A1%E7%90%86%EF%BC%88%E7%BB%AD%EF%BC%89/README.md)（未标注人工校对，术语以讲义为准）重编。[校对记录](https://github.com/NinZeige/NJU-2026-GSE-Captions/blob/44f2a0f5ce79/tasks/04-%E8%BD%AF%E4%BB%B6%E4%BB%93%E5%BA%93%E7%AE%A1%E7%90%86%EF%BC%88%E7%BB%AD%EF%BC%89/work/proofread.toml)提供句级时间，向下取整到秒用于回看。时间指向段内线索，末段含后续收束。页码按官网幻灯片数据从 1 起计，供对读，未逐帧确认投屏同步。

| 原片锚点 | 口述内容与案例 | 对读页与观察点 |
|---|---|---|
| [00:00:41](https://www.bilibili.com/video/BV1Q6en6NEUo/?p=1&t=41) | 个人助手实验，鼓励先做能真正帮到自己的一项功能。 | 1，区分建议和必做项。 |
| [00:08:14](https://www.bilibili.com/video/BV1Q6en6NEUo/?p=1&t=494) | 链表换成树后，文档还可能描述旧结构。代码、测试和说明需要一起维护。 | 2–4，从目录之外找关联。 |
| [00:12:35](https://www.bilibili.com/video/BV1Q6en6NEUo/?p=1&t=755) | 讨论用结构化存储和任务视图替代逐文件翻阅。 | 3–4，文件工具生态带来哪些约束？ |
| [00:19:43](https://www.bilibili.com/video/BV1Q6en6NEUo/?p=1&t=1183) | 分叉后合并还是变基，取决于想保留什么历史和谁依赖这些版本。 | 5–7，对比父节点变化。 |
| [00:28:57](https://www.bilibili.com/video/BV1Q6en6NEUo/?p=1&t=1737) | 引入 Jujutsu，分开理解一次逻辑改动和它当前对应的提交。 | 8–10，未完成的工作怎样保留？ |
| [00:36:48](https://www.bilibili.com/video/BV1Q6en6NEUo/?p=1&t=2208) | 从单人工作切换到可以并行执行的多个助手，讨论任务隔离。 | 11–12，谁决定发布次序？ |
| [00:42:45](https://www.bilibili.com/video/BV1Q6en6NEUo/?p=1&t=2565) | 独立环境、远端仓库、主助手协调，各自解决不同问题。 | 13，比较共享和独立空间。 |
| [00:47:02](https://www.bilibili.com/video/BV1Q6en6NEUo/?p=1&t=2822) | 工作树让多个目录同时检出不同状态。演示目录中的 Git 元数据如何关联。 | 13，另看 49:44 的 gitdir 指向。 |
| [00:52:47](https://www.bilibili.com/video/BV1Q6en6NEUo/?p=1&t=3167) | 极小修改也形成历史，追问未来哪些信息仍值得保留。 | 14，复原、定位与问责的用途不同。 |
| [00:57:09](https://www.bilibili.com/video/BV1Q6en6NEUo/?p=1&t=3429) | 借数据库并发控制作类比，先独立修改，冲突时再协调。 | 15–16，冲突率影响返工。 |
| [01:00:35](https://www.bilibili.com/video/BV1Q6en6NEUo/?p=1&t=3635) | 另一种设计会事先限制同时修改，讨论锁的范围、代价和协作约定。 | 15–16，思考哪些资源会一起变化。 |
| [01:07:22](https://www.bilibili.com/video/BV1Q6en6NEUo/?p=1&t=4042) | 团队进度与沟通成本，任务数量增加后协调也会增加。 | 17–19，找出无法靠版本控制解决的问题。 |
| [01:12:04](https://www.bilibili.com/video/BV1Q6en6NEUo/?p=1&t=4324) | 汉诺塔教学，重点从题目答案转向学生的求解过程。 | 20–21，怎样保留失败分支？ |
| [01:15:50](https://www.bilibili.com/video/BV1Q6en6NEUo/?p=1&t=4550) | 把学生每次尝试看作历史，探索先用仓库验证回放和点评的设计。 | 21，对照专门的数据服务方案。 |
| [01:21:22](https://www.bilibili.com/video/BV1Q6en6NEUo/?p=1&t=4882) | 从实验说明直接生成个人助手，观察开放性建议如何被理解为固定功能。 | 22–23，列出实现之前应先确定的选择。 |
| [01:32:47](https://www.bilibili.com/video/BV1Q6en6NEUo/?p=1&t=5567) | 用最小可行产品验证真实需求，邮件流水线和现成数据库方案作比较。 | 24–25，最早确定的数据模型怎样约束下一轮修改？ |
| [01:36:53](https://www.bilibili.com/video/BV1Q6en6NEUo/?p=1&t=5813) | 检查生成项目的存储选择，讨论当前能跑与未来变更成本。 | 25，收尾回到早期指令。 |

## 原片抽帧核验

- [00:55:00](https://www.bilibili.com/video/BV1Q6en6NEUo/?p=1&t=3300)　右侧课件列出小步前进、bisect 和 blame，下半页追问当执行者变成 Agent 时，历史还能为恢复工作提供什么。黑板上保留多条分叉。

改编、归纳与练习按 [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) 分享。
