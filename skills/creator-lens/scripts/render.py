"""Build a self-contained private reading guide from prepare.py output."""
import argparse
import json
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parents[1] / 'assets' / 'guide.html'


def render(folder, notes=None, lang='zh'):
    index = json.loads((folder / 'index.json').read_text(encoding='utf8'))
    episodes = index['episodes']
    rows = {r['id']: r for r in episodes}
    for row in episodes:
        row['cues'] = []
    with (folder / 'evidence.jsonl').open(encoding='utf8') as source:
        for line in source:
            key, start, end, text = json.loads(line)
            rows[key]['cues'].append([start, end, text])
    for row in episodes:
        if row['status'] == '已收录' and len(row['cues']) != row['segments']:
            raise ValueError('Incomplete evidence: ' + row['id'])
    cards = json.loads(notes.read_text(encoding='utf8')) if notes else []
    if not isinstance(cards, list):
        raise ValueError('Expected a JSON array of reading notes')
    for card in cards:
        key = card['id']
        if key not in rows or not any(c[0] == card['start'] for c in rows[key]['cues']):
            raise ValueError('Unknown episode or timestamp: ' + str(card))
        for field in ('zh', 'en'):
            if not isinstance(card.get(field), str) or not card[field].strip():
                raise ValueError('Missing translation: ' + field)
    data = json.dumps([episodes, cards, lang], ensure_ascii=False).replace('<', r'\u003c')
    page = TEMPLATE.read_text(encoding='utf8').replace('@@DATA@@', data)
    with (folder / 'report.html').open('x', encoding='utf8') as out:
        out.write(page)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('folder', type=Path)
    cli.add_argument('--notes', type=Path)
    cli.add_argument('--lang', choices=['zh', 'en'], default='zh')
    args = cli.parse_args()
    render(args.folder, args.notes, args.lang)
