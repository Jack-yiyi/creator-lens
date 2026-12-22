# CreatorLens · 创作者研究室

[**在线体验 ↗**](https://jack-yiyi.github.io/creator-lens/#zh)　　·　　**中文**　/　[English](README_EN.md)　　·　　[试用包 ↓](https://github.com/Jack-yiyi/creator-lens/archive/refs/heads/main.zip)　　·　　[安装技能](#安装技能)　　·　　[研究实例](examples/interview-study.md)

**一个博主有几百条视频，先看哪三条？** 把带时间码的字幕交给 AI 助手，得到一份有观看顺序、推荐理由和原文定位的导读。

`AI Agent Skill`　`Python 3.9+`　`本地文件优先`　`早期预览`

**[真实研究 01 · 生意观察志 ↗](https://jack-yiyi.github.io/business-fieldnotes/#zh)**　我们研究了 172 份作品。按经营问题找案例，按时码回到原片。研究沿用已有笔记并经编辑整理，区别于下方虚构样例。

[![真实示例界面，点击导读卡可以定位原话](docs/zh.png)](https://jack-yiyi.github.io/creator-lens/#zh)

## 先看效果

[打开在线演示](https://jack-yiyi.github.io/creator-lens/#zh)，点导读卡回查对应原话。无需登录、安装或提供自己的文件。

**离线体验**

[下载并解压项目](https://github.com/Jack-yiyi/creator-lens/archive/refs/heads/main.zip)，双击 **examples/demo.html**。点摄影卡片跳到第 13 秒，切换 English，再点“缺稿与重复”查看只有标题的作品。无需安装、联网或 API Key。示例使用虚构字幕和预写导读，原字幕保持中文。

[查看文字版示例](examples/report.md) · [查看示例导读数据](examples/notes.json) · [查看技能规则](skills/creator-lens/SKILL.md)

## 第一次用 AI，复制这段话

在 Codex 桌面端打开解压后的项目文件夹，新建聊天并发送以下内容。首次试跑无需安装技能。助手需要能读写本地文件并执行 Python。

```text
请按 skills/creator-lens/SKILL.md 分析 examples/text。
只使用本地示例，不联网。告诉我哪几集先展示结果，哪一集是反例。
推荐三集并附真实时间码，写出双语 notes.json。
在仓库外的私人新目录生成 report.md 和 report.html，返回文件链接。
```

**成功标志**　4 份文件中有 3 份可读、6 段字幕、1 份缺稿。点击推荐应跳到原文。AI 的用词可以不同。脚本负责整理与渲染，阅读和归纳由你的 AI 助手完成，可能消耗模型额度。

## 安装技能

### 一条命令安装到当前 Codex 项目

先查看[技能内容](skills/creator-lens/SKILL.md)，在可信项目根目录执行。需要 Node.js、npm 和 Git。命令会下载第三方安装器，`-y` 自动接受默认项。已有同名自定义技能时请先换空目录测试。

```sh
npx --yes skills add Jack-yiyi/creator-lens --skill creator-lens -a codex -y
```

已在 macOS、Node 22 上验证。安装位置是**当前项目**下的 `.agents/skills/creator-lens`。用 Codex 打开这个项目，在新聊天中发送下面的指令。运行还需 Python 3.9+ 和本地字幕，完整 ZIP 才包含示例文件夹。

```text
$creator-lens 请离线检查我的字幕目录「替换为路径」。
先选三份，给出带时码的推荐，并生成中文 report.html。
```

### 另一种方式 · 手动安装到所有项目

想在其他项目中使用，在解压后的仓库根目录执行以下命令。只复制技能目录，目标存在时停止。参考 [Codex 技能说明](https://developers.openai.com/codex/skills/)。

**macOS / Linux**

```sh
dest="$HOME/.agents/skills/creator-lens"
mkdir -p "$HOME/.agents/skills" && mkdir "$dest" && cp -R skills/creator-lens/. "$dest/"
```

**Windows PowerShell**（未在 Windows 实机验证）

```powershell
$dest = Join-Path $HOME '.agents/skills/creator-lens'
if (Test-Path $dest) { throw 'CreatorLens already exists' }
New-Item -ItemType Directory -Path $dest -Force | Out-Null
Copy-Item -Path './skills/creator-lens/*' -Destination $dest -Recurse
```

在 Codex 新聊天输入 `$creator-lens` 检查能否找到技能。找不到时检查个人技能目录中是否直接包含 creator-lens/SKILL.md，必要时重启 Codex。当前提供的是技能包，未附独立插件。

### 换成自己的素材

```text
$creator-lens 分析我指定的字幕文件夹「替换为实际路径」。
先列出覆盖和缺失，抽查三集，估算全量阅读成本。
重点比较选题、开场和例外。区分主持人与嘉宾，给我可回查的 HTML 导读。
```

## 只用命令行

从项目根目录运行。Windows 可将 python3 换成 py -3。输出目录必须是新目录。

```sh
python3 skills/creator-lens/scripts/prepare.py examples/text ../lens-demo
python3 skills/creator-lens/scripts/render.py ../lens-demo --notes examples/notes.json --lang zh
```

打开 `../lens-demo/report.html`。换自己的 UTF-8 Markdown、SRT 或 VTT 时，将 examples/text 替换为字幕目录，**去掉 --notes examples/notes.json**，即可生成全文检索页。要加入导读，按[数据格式](examples/notes.json)提供自己的 JSON，起点必须与 evidence.jsonl 完全一致。程序会拒绝不存在的时间码和覆盖已有报告。

## 能力边界

| 入口 | 可以做什么 | 限制 |
|---|---|---|
| AI Skill | 让助手分批阅读、比较观点、写导读 | 依赖助手权限与上下文，尚未验证全自动续跑 |
| 本地脚本 | 整理字幕、去重、检索、生成双语网页 | 不调用模型，不会自己推断观点 |
| 根目录 index.html | 离线手动标注和导出笔记 | 旧版中文工具，与双语报告分开 |
| B 站 / YouTube | 实验性目录与现成字幕获取 | 未完成真实频道端到端验证，无登录和语音转写 |

在线试验需另装 [yt-dlp](https://github.com/yt-dlp/yt-dlp)，仅处理允许访问和使用的内容。先试三条，不保存音视频。

```sh
python3 skills/creator-lens/scripts/prepare.py "https://space.bilibili.com/替换为UID/video" ../lens-pilot --limit 3
```

**隐私**　HTML 内含可查字幕全文。将输出留在私人目录，使用云端助手前确认可分享的范围。文字不能证明画面、语气或受众反应。

**真实试跑**　176 条目录中 172 份字幕可用，9,143 段与旧研究档案一致。跨集结论复用已有研究，仓库仅提供[汇总观察](examples/interview-study.md)和[四页中文摘要](examples/field-notes.html)。通用报告不包含定制行业地图。

[反馈问题](https://github.com/Jack-yiyi/creator-lens/issues)时请附操作系统、Python 版本和脱敏报错，勿附私人字幕或凭据。
