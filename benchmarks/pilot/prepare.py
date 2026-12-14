# SPDX-License-Identifier: GPL-3.0-only
# Copyright (c) 2026 Leandro Esposito, to the extent of rights held.
# For authorized public distribution; see root LICENSE and LICENSES/GPL-3.0-only.txt.
"""Prepare paired local requests; no network or model calls. Output contains reserved core material."""
import argparse, json
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
def prepare():
    control=json.loads((HERE/'requests/control-no-scs.json').read_text(encoding='utf-8'))
    skill=(ROOT/'skills/rc4/standalone/semantic-color/SKILL.md').read_text(encoding='utf-8')
    arm=[{'id':r['id'],'messages':[{'role':'system','content':skill},*r['messages']]} for r in control]
    return control,arm
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args()
    if a.out.exists(): raise SystemExit('Choose a new local output directory')
    a.out.mkdir(parents=True)
    for name,rows in zip(('control-no-scs','rc-2.0-rc4-standalone'),prepare()):
        (a.out/(name+'.json')).write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    (a.out/'NOTICE.txt').write_text('Contains SCS core material from the RC4 distribution. License for authorized public distribution: CC BY-NC-SA 4.0. Copyright (c) 2026 Leandro Esposito, to the extent of rights held. Legal code: https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode.en . Project: https://github.com/KJack910/semantic-color-skill . Commercial permissions: KJack910@protonmail.com. Retain attribution and the license information; private candidate circulation does not authorize public release. Existing rights unaffected.\n',encoding='utf-8')
