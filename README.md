# CreatorLens · 创作者研究室

**关注了一个有几百条视频的博主，先看哪三条？** 从可用字幕出发，研究他反复讲什么、如何选题、如何表达，给出能回到原文的导读。

[读真实样本的跨集观察](examples/interview-study.md) · [看一份两分钟示范报告](examples/report.md) · [查看分析规则](skills/creator-lens/SKILL.md)

## 172 份字幕的本地试跑

[下载后打开四页图文摘要](examples/field-notes.html) · [方法与观察](examples/interview-study.md)

历史目录 176 条，4 条缺稿。用本地脚本重读其余 172 份 Markdown，修复超过 99 分钟的时码后，9,143 段字幕与旧研究档案的正文及起止时间一致。跨集解读复用了既有研究，AI 辅助归纳。仓库不提供这批原始材料或私人全文报告生成器。

## 两种入口

**有能执行 Python 的 AI 助手**　下载仓库并在助手中打开，发下面这句话。也可以将整个 skills/creator-lens 目录放入兼容助手的个人技能目录后重新加载。

> 请按 skills/creator-lens/SKILL.md 分析 examples/text 中的所有可用作品。我想先了解他讲什么、选题和表达有什么规律、哪些例外值得留意。给我三集观看清单，附时码，结果写入独立的私人目录。

换成自己的字幕文件夹或明确的 B站空间、YouTube 频道地址即可换研究对象。只给昵称时，需要助手有搜索能力且能确认账号。已安装技能后可以直接说“用 $creator-lens 分析这个博主”。

**只有浏览器**　下载后双击 index.html，使用三个虚构示例或选择本机文本，跨集找证据、标注说话人、导出笔记。页面离线运行，刷新前请导出。浏览器版是人工研究工具，语义总结由上面的 AI 助手完成。

## 本地运行

Python 3.9+，本地整理无需第三方库。从仓库根目录运行，输出路径需不存在。

```sh
python3 skills/creator-lens/scripts/prepare.py examples/text ../creator-study-demo
```

得到 overview.md、index.json 和 evidence.jsonl。前三份示例可读，第四份刻意缺稿。脚本只准备材料，AI 按技能指令生成 report.md。不要将私人研究结果提交到公共仓库。使用云端 AI 会将提供给它的内容交给对应服务处理，并可能产生费用。

## 在线入口 · 实验性

另需自行安装 [yt-dlp](https://github.com/yt-dlp/yt-dlp) 并加入 PATH。只对你有权处理且平台允许访问的内容使用。

```sh
python3 skills/creator-lens/scripts/prepare.py "https://space.bilibili.com/替换为UID/video" ../creator-pilot --limit 3
```

只请求目录与现成字幕，不保存音视频。默认先尝试中英文，选择第一条可解析的 VTT 或 SRT 轨，可用 --lang 指定语言。移除 --limit 可尝试平台本次列出的全部条目。网络获取未做真实频道端到端验证。权限、接口变化、语言、分P和平台栏目会影响结果，缺稿请改用本地文本。本版没有登录、语音转写和自动同步功能。

## 研究边界

- 支持 UTF-8 SRT、VTT 和每段一行的 Markdown，见 examples/text。默认将一个文件视为一集，仅完全相同的时码与正文自动去重。
- 选题频率不能说明观众喜好。字幕不能证明画面风格。访谈嘉宾的发言不应自动算作主持人观点。
- 字幕样例均为虚构，另附一份历史研究的汇总导读。不要公开他人完整字幕或私人资料。
