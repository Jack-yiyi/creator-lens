"""Prepare private timed evidence for CreatorLens. Python 3.9+."""
import argparse
import collections
import hashlib
import html
import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path
from urllib.parse import urlsplit

CLOCK = r'(?:\d+:)?\d{1,2}:\d{2}(?:[.,]\d+)?'
STAMP = re.compile(r'^\s*(?:[-*] )?(?:\*\*|\[)?('+CLOCK+r')\s*(?:-->|–|—|-)\s*('+CLOCK+r')(?:\*\*|\])?\s*(.*)$')
FORMATS = {'.srt', '.md', '.vtt'}
MARKERS = ['为什么','怎么','如何','如果','但是','比如','举个例子','结果','首先','最后','我发现','?','？','why ','how ','but ','for example']

def segments(text):
    lines = text.splitlines()
    for i, line in enumerate(lines):
        match = STAMP.match(line)
        if not match:
            continue
        start, end, body = match.groups()
        if '-->' in line:
            parts = []
            j = i + 1
            while j < len(lines) and lines[j].strip() and '-->' not in lines[j]:
                parts.append(lines[j].strip())
                j += 1
            body = html.unescape(re.sub('<[^>]*>', '', ' '.join(parts)))
        if body.strip():
            yield [start, end, body.strip()]

def local(folder, out):
    for f in sorted(folder.rglob('*')):
        if f.suffix.lower() not in FORMATS or not f.is_file() or f.is_symlink() or out in f.resolve().parents:
            continue
        title = str(f.relative_to(folder))
        try:
            text = f.read_text(encoding='utf-8-sig')
        except (OSError, UnicodeError):
            yield title, '', [], '无法读取或非 UTF-8'
            continue
        link = re.search(r'https://(?:www\.bilibili\.com/video/BV[a-zA-Z0-9]+|www\.youtube\.com/watch\?v=[\w-]+)',text)
        yield title, link[0] if link else '', list(segments(text)), '未识别带时间段的正文'

def online(url, lang, limit):
    parsed = urlsplit(url)
    if parsed.scheme != 'https' or parsed.netloc not in {'space.bilibili.com','www.youtube.com','youtube.com'}:
        raise SystemExit('请提供 B 站空间或 YouTube 频道的 https 地址')
    exe = shutil.which('yt-dlp')
    if not exe:
        raise SystemExit('在线模式需安装 yt-dlp，或改用本地目录')
    cmd = [exe,'--ignore-config','--no-cache-dir','--skip-download','--no-progress','--quiet','--socket-timeout','15','--retries','1']
    listing = subprocess.run(cmd+['--flat-playlist','--dump-json']+(['--playlist-end',str(limit)] if limit else [])+['--',url],capture_output=True,text=True,timeout=300)
    if listing.returncode:
        raise SystemExit('目录获取失败，不能确认覆盖范围。请核对主页、平台访问或改用本地字幕。')
    for line in listing.stdout.splitlines():
        entry = json.loads(line)
        title, vid = entry.get('title') or '未命名', str(entry.get('id',''))
        target = ''
        if parsed.netloc == 'space.bilibili.com':
            match = re.search('BV[a-zA-Z0-9]{10}',str(entry.get('url'))+' '+vid)
            if match:
                target = 'https://www.bilibili.com/video/'+match[0]
        elif re.fullmatch(r'[\w-]{11}',vid):
            target = 'https://www.youtube.com/watch?v='+vid
        if not target:
            yield title, '', [], '目录条目缺可识别视频 ID'
            continue
        with tempfile.TemporaryDirectory() as tmp:
            try:
                result = subprocess.run(cmd+['--no-playlist','--write-subs','--write-auto-subs','--sub-langs',lang,'--sub-format','vtt/srt','-P',tmp,'-o','%(id)s.%(ext)s','--',target],capture_output=True,timeout=100)
            except subprocess.TimeoutExpired:
                yield title,target,[],'字幕请求超时'
                continue
            tracks = sorted(f for f in Path(tmp).rglob('*') if f.suffix.lower() in FORMATS)
            cues = []
            for f in tracks:
                cues = list(segments(f.read_text(encoding='utf-8-sig',errors='replace')))
                if cues:
                    title += ' ['+f.name+']'
                    break
            yield title,target,cues,'请求失败或需要权限' if result.returncode else '没有可读的匹配字幕轨'

def build(items, out, scope):
    out.mkdir(parents=True,exist_ok=False)
    index,seen,counts = [],{},collections.Counter()
    with (out/'evidence.jsonl').open('w',encoding='utf8') as fp:
        for n,(title,url,cues,why) in enumerate(items,1):
            key = 'E%04d'%n
            rec = dict(id=key,title=title,url=url,segments=len(cues))
            index.append(rec)
            if not cues:
                rec['status']=why
                continue
            digest = hashlib.sha256(json.dumps(cues,ensure_ascii=False).encode()).hexdigest()
            if digest in seen:
                rec['status']='重复 '+seen[digest]
                continue
            seen[digest]=key
            rec.update(status='已收录',first=cues[0][0],last=cues[-1][1],sha256=digest)
            words=' '.join(c[2] for c in cues).lower()
            counts.update(k for k in MARKERS if k in words)
            for start,end,body in cues:
                fp.write(json.dumps([key,start,end,body],ensure_ascii=False)+'\n')
    manifest=dict(scope=scope,items=len(index),usable=len(seen),unavailable=sum(not r['segments'] for r in index),markers=dict(counts),episodes=index)
    (out/'index.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf8')
    report=['# 内容初览 · 自动抽取，非语义总结',scope,f'目录 {len(index)} 项，去除完全重复后可读 {len(seen)} 项。','## 表达词出现的作品数（不区分说话人）',' · '.join(f'{k} {n}' for k,n in counts.most_common()),'## 作品覆盖']
    report.extend(f"- {r['id']} {r['title']} · {r['status']} · {r['segments']} 段" for r in index)
    (out/'overview.md').write_text('\n\n'.join(report),encoding='utf8')
    print(report[2])
    if not seen:
        raise SystemExit('没有可分析的字幕，查看 index.json。')

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('source')
    p.add_argument('out',type=Path)
    p.add_argument('--lang',default='ai-zh,zh-Hans,zh-CN,zh,en')
    p.add_argument('--limit',type=int,default=0)
    a=p.parse_args()
    out=a.out.resolve()
    if out.exists():
        p.error('请为本次研究选择新目录，以免覆盖旧笔记')
    if a.source.startswith('https://'):
        build(online(a.source,a.lang,a.limit),out,'平台本次返回范围。'+('限前 %d 条。'%a.limit if a.limit else '未设数量上限。')+'每条读取首个可解析轨，可能缺少分P、短片或其他栏目。')
    elif Path(a.source).is_dir():
        build(local(Path(a.source).resolve(),out),out,'仅本地所选文件，不代表完整账号。')
    else:
        p.error('需要本地文件夹或已确认的主页链接')
