import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class PrepareTest(unittest.TestCase):
    def test_coverage_and_reuse(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = shutil.copytree(ROOT/'examples/text', Path(tmp)/'source')
            shutil.copyfile(source/'01.md', source/'05.md')
            out = Path(tmp)/'output'
            cmd = [sys.executable, ROOT/'skills/creator-lens/scripts/prepare.py', source, out]
            subprocess.run(cmd, check=True)
            data = json.loads((out/'index.json').read_text(encoding='utf8'))
            self.assertEqual((data['items'],data['usable'],data['unavailable']), (5,3,1))
            rows = (out/'evidence.jsonl').read_text(encoding='utf8').splitlines()
            self.assertEqual(len(rows), 6)
            self.assertEqual(json.loads(rows[0])[1], '00:05')
            self.assertNotEqual(subprocess.run(cmd,capture_output=True).returncode,0)

if __name__ == '__main__':
    unittest.main()
