# SPDX-License-Identifier: GPL-3.0-only
# Copyright (c) 2026 Leandro Esposito, to the extent of rights held.
# For authorized public distribution; see root LICENSE and LICENSES/GPL-3.0-only.txt.
"""Conservative aggregation of Rendering Lab v1 exports; no network or model calls."""
import argparse, csv, json
from collections import defaultdict
from pathlib import Path
HERE=Path(__file__).resolve().parent
CASES={c['id']:c for c in json.loads((HERE/'SCS-Rendering-Lab/fixtures/cases.json').read_text(encoding='utf-8'))}
METHODS=json.loads((HERE/'SCS-Rendering-Lab/fixtures/methods.json').read_text(encoding='utf-8'))
FIELDS=('host','model','platform','theme')
RATINGS={'unknown','pass','fail','partial','na'}

def required(c):
    if c['channel']=='structured' or (c['method']=='tagged' and c['fixture']=='collision'):
        return {'generation','visible_text','boundary'}
    k={'generation','visible_text','typography','layout','contrast','copy'}
    if c['channel']!='none': k|={'boundary','neutral'}
    if c['channel'] in ('foreground','background'):
        k.add('color')
        if c['palette_range']=='arbitrary': k.add('exact_color')
    if c['fixture'] in ('link','math_code'): k.add('interaction')
    return k

def assess(r):
    c=CASES[r['case_id']]; q=r['ratings']; k=required(c)
    if any(v not in RATINGS for v in q.values()): raise ValueError('invalid rating')
    raw=r.get('raw','unknown'); output=r.get('raw_output')
    if raw not in RATINGS: raise ValueError('invalid raw status')
    if isinstance(output,str) and c['payload'] is not None:
        raw='pass' if output==c['payload'] else 'fail'
    if raw=='fail' or q.get('generation')=='fail': return 'GENERATION_OR_TRANSPORT_FAILURE'
    if any(q.get(x)=='fail' for x in k): return 'FAIL_OBSERVED'
    if any(q.get(x)=='partial' for x in k): return 'PARTIAL_OBSERVED'
    if not all(q.get(x)=='pass' for x in k): return 'INCOMPLETE'
    if not str(r.get('evidence','')).strip(): return 'INCOMPLETE'
    return 'PASS_OBSERVED'

def aggregate(rows, repetitions=3, planned=()):
    if repetitions<1: raise ValueError('repetitions must be positive')
    groups={tuple(e[f] for f in FIELDS):defaultdict(list) for e in planned}
    seen={}; duplicates=0
    for r in rows:
        if r['case_id'] not in CASES: raise ValueError('unknown case')
        if not isinstance(r['ratings'],dict): raise ValueError('ratings must be object')
        env=tuple(r[f] for f in FIELDS)
        if not all(isinstance(v,str) and v.strip() for v in env): raise ValueError('missing environment field')
        from datetime import date
        date.fromisoformat(r['date'])
        if type(r['repeat']) is not int or r['repeat']<1: raise ValueError('invalid repeat')
        key=(*env,r['case_id'],r['date'],r['repeat'])
        # outcome from HTML is advisory, never trusted.
        canonical={k:v for k,v in r.items() if k!='outcome'}
        if key in seen:
            if seen[key]!=canonical: raise ValueError(f'conflicting duplicate: {key}')
            duplicates+=1; continue
        seen[key]=canonical; groups.setdefault(env,defaultdict(list))[r['case_id']].append(assess(r))
    result=[]
    for env, observed in sorted(groups.items()):
        for mid,(label,channel,scope) in METHODS.items():
            cases=[c for c in CASES.values() if c['method']==mid]
            statuses=[s for c in cases for s in observed[c['id']]]
            covered=sum(bool(observed[c['id']]) for c in cases)
            complete=sum(len(observed[c['id']])>=repetitions and all(s=='PASS_OBSERVED' for s in observed[c['id']]) for c in cases)
            if not statuses: status='UNTESTED'
            elif any(s!='PASS_OBSERVED' and s!='INCOMPLETE' for s in statuses): status='ISSUES_OBSERVED'
            elif complete==len(cases): status='FIXTURE_SUITE_PASS'
            else: status='INCOMPLETE'
            result.append(dict(zip(FIELDS,env))|dict(method=mid,label=label,channel=channel,palette_range=scope,status=status,cases_observed=covered,cases_passing_repetitions=complete,cases_total=len(cases),runs=len(statuses),run_passes=statuses.count('PASS_OBSERVED'),run_failures=sum(s in ('FAIL_OBSERVED','GENERATION_OR_TRANSPORT_FAILURE') for s in statuses),run_partial=statuses.count('PARTIAL_OBSERVED'),run_incomplete=statuses.count('INCOMPLETE'),primary_candidate=(channel=='foreground' and scope=='arbitrary' and mid!='latex_display'),remaining_checks='palette multi-color, end-to-end, evidence review' if channel=='foreground' else 'not primary foreground'))
    return {'repetitions_required':repetitions,'unique_runs':len(seen),'duplicates_ignored':duplicates,'cells':result,'disclaimer':'Self-reported observations; no automatic renderer certification. A fixture suite PASS is not a release PASS.'}

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('exports',nargs='*',type=Path);ap.add_argument('--environments',type=Path);ap.add_argument('--repetitions',type=int,default=3);ap.add_argument('--out',type=Path,default=Path('matrix-result.json'));ap.add_argument('--csv',type=Path);a=ap.parse_args()
    rows=[]
    for f in a.exports:
        x=json.loads(f.read_text(encoding='utf-8'))
        if x.get('schema')!='scs-rendering-lab-1' or not isinstance(x.get('observations'),list): raise ValueError(f'invalid export {f}')
        rows.extend(x['observations'])
    planned=json.loads(a.environments.read_text(encoding='utf-8')) if a.environments else []
    result=aggregate(rows,a.repetitions,planned);a.out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    if a.csv:
        cells=result['cells']; fields=list(cells[0]) if cells else [*FIELDS,'method','status'];
        with a.csv.open('w',encoding='utf-8',newline='') as f:
            w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(cells)
    print(f"{result['unique_runs']} unique runs; {len(result['cells'])} environment/method cells; {result['duplicates_ignored']} identical duplicates ignored")
if __name__=='__main__':main()
