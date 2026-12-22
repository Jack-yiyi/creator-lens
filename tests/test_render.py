import json
import runpy
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / 'skills/creator-lens/scripts'
render = runpy.run_path(str(SCRIPTS / 'render.py'))['render']


class Guide(unittest.TestCase):
    def test_guide(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / 'demo'
            subprocess.run([sys.executable, SCRIPTS/'prepare.py', ROOT/'examples/text', folder], check=True)
            notes = folder / 'notes.json'
            cards = json.loads((ROOT/'examples/notes.json').read_text(encoding='utf8'))
            cards[0]['start'] = '99:59'
            notes.write_text(json.dumps(cards))
            with self.assertRaises(ValueError):
                render(folder, notes)
            cards[0].update(start='00:00:13,000', en='</script><script>bad')
            notes.write_text(json.dumps(cards))
            render(folder, notes)
            self.assertNotIn('</script><script>bad', (folder/'report.html').read_text(encoding='utf8'))
            with self.assertRaises(FileExistsError):
                render(folder)
