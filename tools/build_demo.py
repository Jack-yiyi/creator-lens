"""Generate the public site exclusively from the fictional fixtures."""
from pathlib import Path
import tempfile
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
scripts = root / 'skills/creator-lens/scripts'
with tempfile.TemporaryDirectory() as tmp:
    out = Path(tmp) / 'demo'
    for script, args in [('prepare', ['examples/text', out]),
                         ('render', [out, '--notes', 'examples/notes.json'])]:
        subprocess.run([sys.executable, scripts / (script + '.py'), *args],
                       cwd=root, check=True)
    page = (out / 'report.html').read_text(encoding='utf8')
(root / 'examples/demo.html').write_text(page, encoding='utf8')
page = page.replace('</style>', """
aside{margin:18px 0;padding:18px 22px;background:#e2eee8;border-radius:14px}
aside a{color:#005b53;font-weight:650}aside div{margin:8px 0}
section div{margin-top:12px;max-width:48em;color:#ceeee5}
footer{font-size:14px;margin-top:24px}footer a{color:#006859}
</style>""").replace('<strong></strong>', '<strong></strong><div id="intro"></div>')
page = page.replace('<article>', '<aside><small></small><div></div><a></a></aside><article>')
page = page.replace('<script>', '<footer><a href="https://github.com/Jack-yiyi/creator-lens">GitHub ↗ Jack-yiyi/creator-lens</a></footer><script>')
page = page.replace('function paint(){', """function paint(){
 $('#intro').textContent=tr('虚构教学频道 · 点击下方任一导读，核对原始字幕。页面不会上传你的资料。','Fictional tutorial channel · Select a note to check its source. Original cues remain in Chinese.');
 $('aside small').textContent=tr('跨集观察　/　开场顺序','Across episodes  /  Opening sequence');
 $('aside div').textContent=tr('摄影和烘焙都先让观众看结果，再讲条件。工具演示却先讲防护。试试搜索“先”，看三位讲述者分别把什么放在开头。','Photography and baking open with the result. The tool demo starts with a safety constraint. Search for 先 (“first”) to compare the three openings.');
 $('aside a').href='https://github.com/Jack-yiyi/creator-lens'+(en?'/blob/main/README_EN.md#install-the-skill':'#安装技能');
 $('aside a').textContent=tr('用自己的字幕试试 →','Try your own transcripts →');""")
page = page.replace("initial==='en'", "location.hash==='#en'||(location.hash!=='#zh'&&navigator.language.startsWith('en'))")
(root / 'docs/index.html').write_text(page, encoding='utf8')
