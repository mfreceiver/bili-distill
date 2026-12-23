# 第一讲试读 · 怎样用 AI 读 B 站

[欢迎来到未来](https://www.bilibili.com/video/BV1pb8o6yE8f/) 长约 100 分钟。本次精读 **45:00–47:00**。主讲人展示了如何把长视频变成可浏览的文档，再按读者已掌握的知识压缩阅读量。最有用的设计是把完整记录和精简版分开，让读者有办法检查模型删掉了什么。

| 回看 | 观察与取舍 |
|---|---|
| [45:00](https://www.bilibili.com/video/BV1pb8o6yE8f/?t=2700) | 投屏还是读书、读论文的例子。可用作上下文，精简版可以省略。 |
| [45:40](https://www.bilibili.com/video/BV1pb8o6yE8f/?t=2740) | **保留封面**。右侧文档显示《应用视角的操作系统》、时长和 BV 号。这是被拿来演示的另一门课。只看 OCR 容易把它误当成本讲主题。 |
| [46:01](https://www.bilibili.com/video/BV1pb8o6yE8f/?t=2761) | 开始说明图文时间轴。转写模型把术语听成“图纹的时间中”，结合上下文、画面和社区校对稿可以纠正。 |
| [46:25](https://www.bilibili.com/video/BV1pb8o6yE8f/?t=2785) | **保留内页**。正文之间嵌着板书和程序运行画面，展示了文字与图如何互补。口述提到实际截图更密，没有给出可复现的具体阈值。 |
| [46:42](https://www.bilibili.com/video/BV1pb8o6yE8f/?t=2802) | 利用读者已有知识过滤熟悉的部分。这里是讲者的使用经验，片段没有测量知识保留率。 |

## 实验记录

未登录探测只列出弹幕，提示字幕需登录。用 yt-dlp 获取第一讲音视频并合并，ffprobe 测得约 5999.3 秒。对样本运行 faster-whisper base、CPU int8、中文、VAD，每 5 秒抽一帧，共 24 张。上表为结合原片画面和社区校对稿整理的阅读示例，采样间隔是本次实验参数。另用合成 SRT 检查了绝对时间回跳。

## 后续精读入口

以下来自 B 站章节元数据，尚未逐段精读。

[00:00 课程简介](https://www.bilibili.com/video/BV1pb8o6yE8f/?t=0) · [29:44 实操一](https://www.bilibili.com/video/BV1pb8o6yE8f/?t=1784) · [48:34 视频恢复与实操二](https://www.bilibili.com/video/BV1pb8o6yE8f/?t=2914) · [65:10 实操三](https://www.bilibili.com/video/BV1pb8o6yE8f/?t=3910) · [74:40 软件工程](https://www.bilibili.com/video/BV1pb8o6yE8f/?t=4480)

原课程由南京大学蒋炎岩主讲，[讲义](https://jyywiki.cn/GSE/2026/lect1.md)与[幻灯片](https://jyywiki.cn/GSE/2026/slides1.html)可辅助核对。参考 [NinZeige 社区校对稿](https://github.com/NinZeige/NJU-2026-GSE-Captions/tree/44f2a0f5ce79)校正术语。本页对片段重新选点、概括并加入实验点评，按 [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) 分享。
