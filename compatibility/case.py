# SPDX-License-Identifier: GPL-3.0-only
# Copyright (c) 2026 Leandro Esposito, to the extent of rights held.
# For authorized public distribution; see root LICENSE and LICENSES/GPL-3.0-only.txt.
"""Offline rendering fixture selection and blank observation export. No inference."""
import argparse, json
from datetime import date
from pathlib import Path
from matrix import CASES, required

def blank(case_id, host, model, platform, theme, repeat=1, day=None):
    if repeat < 1 or not all(x.strip() for x in (host, model, platform, theme)):
        raise ValueError('Specify actual environment and positive repeat')
    return {'schema':'scs-rendering-lab-1','observations':[dict(case_id=case_id, host=host, model=model, platform=platform, theme=theme, repeat=repeat, date=date.fromisoformat(day).isoformat() if day else date.today().isoformat(), ratings={k:'unknown' for k in sorted(required(CASES[case_id]))}, raw='unknown', evidence='')]}

def main():
    p=argparse.ArgumentParser(description=__doc__); sub=p.add_subparsers(dest='cmd',required=True)
    q=sub.add_parser('list'); q.add_argument('--fixture')
    q=sub.add_parser('prompt'); q.add_argument('case_id',choices=CASES); q.add_argument('--out',type=Path,required=True)
    q=sub.add_parser('blank'); q.add_argument('case_id',choices=CASES)
    for k in ('host','model','platform','theme'): q.add_argument('--'+k,required=True)
    q.add_argument('--repeat',type=int,default=1); q.add_argument('--date'); q.add_argument('--out',type=Path,required=True)
    a=p.parse_args()
    if a.cmd=='list':
        for c in CASES.values():
            if not a.fixture or c['fixture']==a.fixture: print(c['id'])
        return
    a.out.parent.mkdir(parents=True,exist_ok=True)
    # Write to disk rather than displaying potentially active ANSI controls.
    notice=a.out.with_name(a.out.name+'.NOTICE.txt')
    if a.out.exists() or notice.exists(): raise FileExistsError('Choose a new output and notice path')
    scope='CC BY-NC-SA 4.0' if a.cmd=='prompt' else 'CC BY-SA 4.0 (blank template only; user-supplied data not licensed by SCS)'
    with a.out.open('x',encoding='utf-8',newline='') as f:
        if a.cmd=='prompt': f.write(CASES[a.case_id]['prompt'])
        else: f.write(json.dumps(blank(a.case_id,a.host,a.model,a.platform,a.theme,a.repeat,a.date),ensure_ascii=False,indent=2)+'\n')
    with notice.open('x',encoding='utf-8') as f:
        f.write('License for authorized public distribution: '+scope+'. Copyright (c) 2026 Leandro Esposito, to the extent of rights held. See repository LICENSE and LICENSING.md for applicable legal codes. Project: https://github.com/KJack910/semantic-color-skill . Commercial permissions: KJack910@protonmail.com. Retain attribution and license information. Private candidate circulation does not authorize public release. Existing lawful rights unaffected.\n')
if __name__=='__main__': main()
