# CreatorLens

[**Try the live demo ↗**](https://jack-yiyi.github.io/creator-lens/#en)　　·　　[中文](README.md)　/　**English**　　·　　[Download ZIP](https://github.com/Jack-yiyi/creator-lens/archive/refs/heads/main.zip)　　·　　[Install the skill](#install-the-skill)　　·　　[Example notes](examples/notes.json)

**Hundreds of videos. Which three should you watch first?** Ask your AI assistant to build a reading guide from timed transcripts. Click a recommendation to check the exact passage.

`AI agent skill`　`Python 3.9+`　`Local files first`　`Early preview`

**[Field study 01 · Business Fieldnotes ↗](https://jack-yiyi.github.io/business-fieldnotes/#en)**　Explore 172 works by business question and check the original timestamps. This curated study reuses prior notes. The tutorial below uses fictional data.

[![A reading guide with three recommendations linked to their source passages](docs/en.png)](https://jack-yiyi.github.io/creator-lens/#en)

## Try the result first

[Open the interactive demo](https://jack-yiyi.github.io/creator-lens/#en). Click any reading note to see its source. No login or installation required.

**Offline option**

[Download and unzip the repository](https://github.com/Jack-yiyi/creator-lens/archive/refs/heads/main.zip). Open **examples/demo.html** in a browser and click **English**. Click Photography to jump to 00:13, then Gaps & duplicates to find a title with no transcript. The sample uses fictional Chinese transcripts with prewritten bilingual notes. Switching languages preserves the original evidence. No account or API key required.

## Ask your AI assistant

Open the extracted folder in Codex and paste this into a new chat. No skill installation required for this trial. The assistant needs local file access and Python execution.

```text
Follow skills/creator-lens/SKILL.md and analyze examples/text offline.
Which episodes open with a result? Find a counterexample.
Recommend three episodes with exact timestamps. Write bilingual notes.json.
Create report.md in English and report.html with --lang en in a new
private folder outside the repository. Link both files.
```

Expect four files, three readable works, six cues and one gap. Click a recommendation to verify the evidence. The assistant supplies the analysis and may use paid model credits. The scripts only prepare and render data.

## Install the skill

### One command for Codex

In a trusted project, with Node.js, npm and Git available, run the following command. Review the skill first. The installer downloads third-party code and `-y` accepts its defaults. Use a fresh folder if you have an existing local customization.

```sh
npx --yes skills add Jack-yiyi/creator-lens --skill creator-lens -a codex -y
```

Tested with Node 22 on macOS. This installs into **the current project** under `.agents/skills/creator-lens`. Open that project in Codex. Supply your own timed transcripts and Python 3.9+. The sample folder is only included in the full ZIP.

```text
$creator-lens Inspect my local transcript folder "<path>". Work offline.
Start with three files, cite exact timestamps and build report.html in English.
```

### Alternative · manual installation for all projects

Run one block from the repository root. Both stop if the destination already exists. See [Codex skills](https://developers.openai.com/codex/skills/).

**macOS / Linux**

```sh
dest="$HOME/.agents/skills/creator-lens"
mkdir -p "$HOME/.agents/skills" && mkdir "$dest" && cp -R skills/creator-lens/. "$dest/"
```

**Windows PowerShell** (not tested on Windows)

```powershell
$dest = Join-Path $HOME '.agents/skills/creator-lens'
if (Test-Path $dest) { throw 'CreatorLens already exists' }
New-Item -ItemType Directory -Path $dest -Force | Out-Null
Copy-Item -Path './skills/creator-lens/*' -Destination $dest -Recurse
```

Type `$creator-lens` in a new Codex chat. If missing, check that creator-lens/SKILL.md is directly under the user skills directory and restart Codex. This distribution is an agent skill, with no standalone plugin.

```text
$creator-lens Analyze the transcripts in "<replace with folder path>".
Report gaps and sample three works before estimating the full workload.
Compare topics, openings and exceptions. Separate host and guest claims.
Build an English HTML guide with timestamped evidence.
```

## Command line

Use a new output folder. On Windows substitute py -3 for python3.

```sh
python3 skills/creator-lens/scripts/prepare.py examples/text ../lens-demo
python3 skills/creator-lens/scripts/render.py ../lens-demo --notes examples/notes.json --lang en
```

Open `../lens-demo/report.html`. For your own UTF-8 timed Markdown, SRT or VTT folder, replace examples/text and **omit --notes examples/notes.json** for a searchable transcript explorer. To add interpretations, use [your own notes](examples/notes.json) with IDs and exact start strings from evidence.jsonl. The renderer rejects unknown references and refuses to overwrite a report.

## Scope and privacy

- **Skill** — Guides an assistant through batches, comparisons and writing. Automatic resumption is unverified.
- **Scripts** — Local preparation, deduplication, search and bilingual HTML. No model calls. The separate index.html manual annotation tool is in Chinese.
- **Experimental Bilibili and YouTube support** — Install [yt-dlp](https://github.com/yt-dlp/yt-dlp) separately. Only use permitted sources. Existing captions only, no saved audio or video, sign-in flow or speech recognition. Full channel acquisition remains unverified.

```sh
python3 skills/creator-lens/scripts/prepare.py "https://www.youtube.com/@REPLACE_ME/videos" ../lens-pilot --limit 3
```

Reports embed transcript text. Keep them private and review what you share with cloud assistants. Text alone cannot establish visual style, vocal delivery or audience response.

**Field trial** — We matched 9,143 timed passages across 172 available transcripts against an earlier archive. Four of 176 entries lacked usable text. The interpretation reused prior research. The [Chinese study](examples/interview-study.md) shares aggregate findings only. The general renderer does not reproduce the custom business dashboard.

[Report an issue](https://github.com/Jack-yiyi/creator-lens/issues) with your OS, Python version and a sanitized error. Leave out transcripts and credentials.
