# 03 · 软件仓库管理｜全讲索引

[分段通读](guide.md) · [精读](README.md) · [能力卡](card.md) · [原片](https://www.bilibili.com/video/BV1kybV6DE47/) · [讲义](https://jyywiki.cn/GSE/2026/lect3.md) · [幻灯片](https://jyywiki.cn/GSE/2026/slides3.html)

依据蒋炎岩主讲的南京大学《生成式软件工程》（2026）和 NinZeige 等整理的 [社区口述稿](https://github.com/NinZeige/NJU-2026-GSE-Captions/blob/44f2a0f5ce79/release/03-%E8%BD%AF%E4%BB%B6%E4%BB%93%E5%BA%93%E7%AE%A1%E7%90%86/README.md)（未标注人工校对，术语以讲义为准）重编。[校对记录](https://github.com/NinZeige/NJU-2026-GSE-Captions/blob/44f2a0f5ce79/tasks/03-%E8%BD%AF%E4%BB%B6%E4%BB%93%E5%BA%93%E7%AE%A1%E7%90%86/work/proofread.toml)提供句级时间，向下取整到秒用于回看。时间指向段内线索，末段含后续收束。页码按官网幻灯片数据从 1 起计，供对读，未逐帧确认投屏同步。

| 原片锚点 | 口述内容与案例 | 对读页与观察点 |
|---|---|---|
| [00:00:38](https://www.bilibili.com/video/BV1kybV6DE47/?p=1&t=38) | 从模型更新和设计缺陷谈起，用课堂演示讨论能力边界。 | 1–4，对照一次生成与可用设计。 |
| [00:10:55](https://www.bilibili.com/video/BV1kybV6DE47/?p=1&t=655) | 展示项目在本地运行，引出一个目录里应留下哪些材料。 | 5，找出交付物与它的生成依据。 |
| [00:13:45](https://www.bilibili.com/video/BV1kybV6DE47/?p=1&t=825) | U 盘损坏丢失作业的经历，推动对备份、历史、协作的区分。 | 6–7，单一副本会失去什么？ |
| [00:20:57](https://www.bilibili.com/video/BV1kybV6DE47/?p=1&t=1257) | 从项目说明和别人维护的软件里学习细节，读实现前先想自己的方案。 | 8–9，用差异定位知识空白。 |
| [00:28:24](https://www.bilibili.com/video/BV1kybV6DE47/?p=1&t=1704) | 从解决冲突的经验回推撤销、比较、并行尝试等基本需求。 | 10–13，画一条可回溯的项目历史。 |
| [00:35:04](https://www.bilibili.com/video/BV1kybV6DE47/?p=1&t=2104) | 从空目录开始，初始化、选择文件、提交，将工作区与已经保存的版本分开。 | 14–16，观察每个操作改变的状态。 |
| [00:39:01](https://www.bilibili.com/video/BV1kybV6DE47/?p=1&t=2341) | 请助手审查故意粗糙的提交。空提交、含糊标题与混杂内容分别讨论。 | 17，试着只读历史说明改了什么。 |
| [00:46:53](https://www.bilibili.com/video/BV1kybV6DE47/?p=1&t=2813) | 编译产物和忽略规则，修改既有历史前要先判断是否已被他人依赖。 | 18、25–26，观察可恢复性。 |
| [00:55:05](https://www.bilibili.com/video/BV1kybV6DE47/?p=1&t=3305) | 项目指令、密钥、系统文件、锁文件与生成头文件各自有不同保留理由。 | 18，能否在目标环境复建？ |
| [01:00:43](https://www.bilibili.com/video/BV1kybV6DE47/?p=1&t=3643) | 提交前检查及命名约定，把容易忘记的判断变成工具反馈。 | 19–20，固定标记和可变内容怎样区分？ |
| [01:10:42](https://www.bilibili.com/video/BV1kybV6DE47/?p=1&t=4242) | 从分支教学工具转到实仓可视化，沿原始字节理解对象关系。 | 21–22，找出文件内容和目录名称的归属。 |
| [01:15:11](https://www.bilibili.com/video/BV1kybV6DE47/?p=1&t=4511) | 分支引用与三方合并，定位公共基础和两边各自的修改。 | 22，对照合并冲突的三个版本。 |
| [01:18:47](https://www.bilibili.com/video/BV1kybV6DE47/?p=1&t=4727) | 编程教学环境演示，如何把递归等内部变化暴露给学习者。 | 23，工具怎样让人观察到原本看不到的细节？ |
| [01:27:38](https://www.bilibili.com/video/BV1kybV6DE47/?p=1&t=5258) | 提交的类型、解释和粒度，频繁留存进度与发布前整理可以兼容。 | 24–26，检查能否单独撤销。 |
| [01:32:07](https://www.bilibili.com/video/BV1kybV6DE47/?p=1&t=5527) | 议题、评审和讨论并不都随仓库克隆。恢复项目还需要这些外部信息。 | 27–29，讲义另列 Astropy 修复实例。 |
| [01:33:39](https://www.bilibili.com/video/BV1kybV6DE47/?p=1&t=5619) | 按可理解的变化推进项目，讨论回退、二分和跨分支移植。 | 30，快照之间每条边代表什么？ |
| [01:38:46](https://www.bilibili.com/video/BV1kybV6DE47/?p=1&t=5926) | 教学工具先约定接口、收拢共享状态，再让多个助手分别实现组件。以产能激增的问题收尾。 | 31–35，后几页是延伸讨论。 |

## 原片抽帧核验

- [01:05:00](https://www.bilibili.com/video/BV1kybV6DE47/?p=1&t=3900)　右侧课件提到用直观方式呈现关键细节。左侧黑板上排是一串版本，下排从节点向树与文件内容展开。
- [01:15:00](https://www.bilibili.com/video/BV1kybV6DE47/?p=1&t=4500)　右侧终端并列 A、B 两个分支修改 main 的记录，浏览器用连线画出对象关系。可沿分支回查共同版本。

改编、归纳与练习按 [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) 分享。
