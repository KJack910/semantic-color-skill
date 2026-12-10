# SPDX-License-Identifier: GPL-3.0-only
# Copyright (c) 2026 Leandro Esposito, to the extent of rights held.
# For authorized public distribution; see root LICENSE and LICENSES/GPL-3.0-only.txt.
import unittest, tempfile, subprocess, sys
from pathlib import Path
from case import blank
from matrix import CASES, aggregate
class FixtureCLI(unittest.TestCase):
    def test_blank_not_pass(self):
        b=blank('native__basic','h','m','p','dark',day='2026-12-01')
        c=next(x for x in aggregate(b['observations'])['cells'] if x['method']=='native')
        self.assertEqual(c['status'],'INCOMPLETE')
    def test_invalid_repeat(self):
        with self.assertRaises(ValueError): blank('native__basic','h','m','p','dark',0)
    def test_prompt_exact(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'prompt.txt'; cmd=[sys.executable,str(Path(__file__).with_name('case.py')),'prompt','native__basic','--out',str(p)]
            subprocess.run(cmd,check=True); self.assertEqual(p.read_bytes(),CASES['native__basic']['prompt'].encode())
            self.assertNotEqual(subprocess.run(cmd,capture_output=True).returncode,0)
            self.assertIn('CC BY-NC-SA 4.0', p.with_name(p.name+'.NOTICE.txt').read_text())
    def test_notice_collision(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'prompt.txt'; n=p.with_name(p.name+'.NOTICE.txt'); n.write_text('existing')
            cmd=[sys.executable,str(Path(__file__).with_name('case.py')),'prompt','native__basic','--out',str(p)]
            self.assertNotEqual(subprocess.run(cmd,capture_output=True).returncode,0)
            self.assertFalse(p.exists()); self.assertEqual(n.read_text(),'existing')
