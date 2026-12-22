"""Guard against accidental publication of private transcript data."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class PublicDemo(unittest.TestCase):
    def test_public_fixtures(self):
        site = ROOT / 'docs'
        self.assertEqual({f.name for f in site.iterdir() if not f.name.startswith('.')},
                         {'zh.png', 'en.png', 'index.html'})
        for path in [site/'index.html', ROOT/'examples/demo.html']:
            with self.subTest(page=path.name):
                html = path.read_text(encoding='utf8')
                (rows, cards, _), _ = json.JSONDecoder().raw_decode(
                    html.split('const [rows,cards,initial]=', 1)[1])
                self.assertEqual([r['title'] for r in rows],
                                 ['01.md', '02.srt', '03.vtt', '04.md'])
                self.assertEqual(cards, json.loads(
                    (ROOT/'examples/notes.json').read_text(encoding='utf8')))
                for row in rows:
                    source = (ROOT/'examples/text'/row['title']).read_text(encoding='utf8')
                    for start, end, text in row['cues']:
                        self.assertIn(text, source)
                self.assertNotRegex(html, r'/Users/|BV[A-Za-z0-9]{10}')
