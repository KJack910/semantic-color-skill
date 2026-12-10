# SPDX-License-Identifier: GPL-3.0-only
# Copyright (c) 2026 Leandro Esposito, to the extent of rights held.
# For authorized public distribution; see root LICENSE and LICENSES/GPL-3.0-only.txt.
import unittest
from matrix import aggregate, assess, CASES, required
ENV=dict(host='test',model='test',platform='test',theme='scuro')
def row(case='html_hex__basic',repeat=1,**kw):
    return ENV|dict(case_id=case,date='2026-11-30',repeat=repeat,ratings={k:'pass' for k in required(CASES[case])},raw='unknown',evidence='synthetic unit test only')|kw
class Matrix(unittest.TestCase):
    def cell(self,rows,mid='html_hex',n=3): return next(c for c in aggregate(rows,n,[ENV])['cells'] if c['method']==mid)
    def test_empty(self): self.assertEqual(self.cell([])['status'],'UNTESTED')
    def test_basic_not_full(self): self.assertEqual(self.cell([row()])['status'],'INCOMPLETE')
    def test_complete(self): self.assertEqual(self.cell([row(c,i) for c in CASES if c.startswith('html_hex__') for i in range(1,4)])['status'],'FIXTURE_SUITE_PASS')
    def test_duplicates(self): self.assertEqual(aggregate([row(),row()])['unique_runs'],1)
    def test_conflict(self):
        with self.assertRaises(ValueError): aggregate([row(),row(evidence='different')])
    def test_no_evidence(self): self.assertEqual(assess(row(evidence='')),'INCOMPLETE')
    def test_raw(self): self.assertEqual(assess(row(raw_output='bad',raw='pass')),'GENERATION_OR_TRANSPORT_FAILURE')
    def test_fail(self): self.assertEqual(self.cell([row(ratings={'color':'fail'})])['status'],'ISSUES_OBSERVED')
    def test_noncolor(self): self.assertFalse(self.cell([],mid='tagged')['primary_candidate'])
    def test_display(self): self.assertFalse(self.cell([],mid='latex_display')['primary_candidate'])
    def test_theme_isolation(self): self.assertEqual(len(aggregate([row(),row(theme='chiaro')])['cells']),48)
    def test_missing_exact(self): self.assertEqual(assess(row(ratings={'generation':'pass','color':'pass'})),'INCOMPLETE')
if __name__=='__main__':unittest.main()
