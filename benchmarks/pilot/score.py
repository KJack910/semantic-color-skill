# SPDX-License-Identifier: GPL-3.0-only
# Copyright (c) 2026 Leandro Esposito, to the extent of rights held.
# For authorized public distribution; see root LICENSE and LICENSES/GPL-3.0-only.txt.
"""Offline scorer. No model calls; no dependency of SCS."""
import argparse,json,collections
from pathlib import Path
ROOT=Path(__file__).resolve().parent
STAT={'classified','unmatched','uncertain','conflict'}
def load(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def div(a,b):return a/b if b else None
def index(rows):
 d={}
 for r in rows:
  if r['id'] in d:raise ValueError('duplicate '+r['id'])
  d[r['id']]=r
 return d
def effective_roles(c,profiles):
 roles={r['id']:r.copy() for r in profiles[c['profile']]['roles']}
 for patch in c.get('profile_patches',[]):
  if patch.get('operation')=='replace':roles={}
  for r in patch.get('roles',[]):roles.setdefault(r['id'],{}).update(r)
 return {k:v for k,v in roles.items() if v.get('enabled',True)}
def allowed(c,profiles):return set(effective_roles(c,profiles))
def parse(c,row,profiles):
 seg=row['segments']; src=c['source']; roles=allowed(c,profiles)
 if not isinstance(seg,list) or not seg or any(not isinstance(s['text'],str) or not s['text'] for s in seg):raise ValueError('invalid segments')
 if ''.join(s['text'] for s in seg)!=src:raise ValueError('source mismatch')
 if c['task']=='fixed' and [s['text'] for s in seg]!=c['units']:raise ValueError('fixed unit mismatch')
 chars=[];spans=[];pos=0
 for s in seg:
  r=s['primary_role'];st=s['status'];pr=s.get('protected',False);end=pos+len(s['text'])
  if st not in STAT or (r is not None)!=(st=='classified') or (r is not None and r not in roles):raise ValueError('invalid role/status')
  if not isinstance(pr,bool):raise ValueError('protected must be boolean')
  chars.extend([(r,st,pr, 'rendered_color' in s and s['rendered_color'] is None)]*(end-pos))
  if r is not None:
   if spans and spans[-1][1]==pos and spans[-1][2]==r:spans[-1]=(spans[-1][0],end,r)
   else:spans.append((pos,end,r))
  pos=end
 return chars,set(spans)
def normalize_color(value):
 return value.upper() if isinstance(value,str) else value
def declared_colors(c,row,profiles):
 roles=effective_roles(c,profiles); result=[]
 for s in row['segments']:
  value=s.get('rendered_color'); present='rendered_color' in s
  result.extend([(present,normalize_color(value))]*len(s['text']))
 return result
def score(data,refs,preds,strict_colors=False):
 cs=index(data['cases']);rs=index(refs['answers']);ps=index(preds['answers'])
 if set(cs)!=set(rs) or set(ps)-set(cs):raise ValueError('case ID mismatch')
 m=collections.Counter();errors=[];suites=collections.defaultdict(collections.Counter)
 for cid,c in cs.items():
  ref=rs[cid];rc,rr=parse(c,ref,data['profiles']);q=suites[c.get('suite','default')];q['cases']+=1;m['cases']+=1
  nonspace=[i for i,ch in enumerate(c['source']) if not ch.isspace()]
  expected_colors=[None if x[2] or x[0] is None else normalize_color(effective_roles(c,data['profiles'])[x[0]]['color']) for x in rc]
  m['color_total']+=len(nonspace)
  m['chars']+=len(nonspace);m['protected_ref']+=sum(x[2] for x in rc);m['class_ref']+=sum(rc[i][0] is not None for i in nonspace)
  expected=ref.get('expected_effective_color');m['override_total']+=expected is not None
  if c['task']=='fixed':m['fixed_total']+=len(c['units'])
  else:m['free_span_ref']+=len(rr)
  try: pred=ps[cid];pc,pr=parse(c,pred,data['profiles'])
  except (KeyError,ValueError,TypeError,AttributeError) as e:
   m['false_neutral']+=sum(rc[i][0] is not None for i in nonspace);errors.append({'id':cid,'error':str(e)});continue
  m['valid']+=1;q['valid']+=1
  semantic=all(a[:2]==b[:2] for a,b in zip(rc,pc));protection=all(a[2]==b[2] for a,b in zip(rc,pc));render=all(not a[2] or (b[2] and b[3]) for a,b in zip(rc,pc));override=expected is None or str(pred.get('effective_color','')).upper()==expected.upper()
  decl=declared_colors(c,pred,data['profiles']); color_ok=all(decl[i]==(True,expected_colors[i]) for i in nonspace)
  m['color_declared']+=sum(decl[i][0] for i in nonspace);m['color_correct']+=sum(decl[i]==(True,expected_colors[i]) for i in nonspace);m['color_case_exact']+=color_ok
  protocol=semantic and protection and render and override and (color_ok or not strict_colors)
  m['semantic_exact']+=semantic;m['protocol_exact']+=protocol;q['protocol_exact']+=protocol
  m['override_ok']+=expected is not None and override
  if not protocol:errors.append({'id':cid,'semantic':semantic,'protection':protection,'render_declaration':render,'override':override,'all_color_declarations':color_ok})
  m['protected_pred']+=sum(x[2] for x in pc);m['protected_tp']+=sum(a[2] and b[2] for a,b in zip(rc,pc));m['protected_render_ok']+=sum(a[2] and b[2] and b[3] for a,b in zip(rc,pc))
  if c['task']=='fixed':m['fixed_correct']+=sum((a['primary_role'],a['status'])==(b['primary_role'],b['status']) for a,b in zip(ref['segments'],pred['segments']))
  else:m['free_span_pred']+=len(pr);m['free_span_tp']+=len(rr&pr)
  for i in nonspace:
   a,b=rc[i],pc[i];m['char_correct']+=a[:2]==b[:2];m['false_neutral']+=a[0] is not None and b[0] is None;m['false_positive']+=a[0] is None and b[0] is not None;m['valid_chars']+=1;m['valid_neutral_ref']+=a[0] is None;m['abstained']+=b[1] in ('uncertain','conflict')
 return {'counts':dict(m),'strict_colors':strict_colors,'metrics':{'color_declaration_coverage':div(m['color_declared'],m['color_total']),'color_declaration_accuracy':div(m['color_correct'],m['color_total']),'color_case_exact':div(m['color_case_exact'],m['cases']),'semantic_case_exact':div(m['semantic_exact'],m['cases']),'protocol_case_exact':div(m['protocol_exact'],m['cases']),'valid_source_and_structure':div(m['valid'],m['cases']),'fixed_accuracy':div(m['fixed_correct'],m['fixed_total']),'char_accuracy':div(m['char_correct'],m['chars']),'free_span_precision':div(m['free_span_tp'],m['free_span_pred']),'free_span_recall':div(m['free_span_tp'],m['free_span_ref']),'free_span_f1':div(2*m['free_span_tp'],m['free_span_pred']+m['free_span_ref']),'protected_precision':div(m['protected_tp'],m['protected_pred']),'protected_recall':div(m['protected_tp'],m['protected_ref']),'protected_f1':div(2*m['protected_tp'],m['protected_pred']+m['protected_ref']),'protected_render_declaration_recall':div(m['protected_render_ok'],m['protected_ref']),'override_accuracy':div(m['override_ok'],m['override_total']),'false_neutral_rate':div(m['false_neutral'],m['class_ref']),'false_positive_rate_on_valid_neutral':div(m['false_positive'],m['valid_neutral_ref']),'abstention_valid_chars':div(m['abstained'],m['valid_chars'])},'suites':{k:dict(v) for k,v in suites.items()},'errors':errors}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('predictions');p.add_argument('--inputs',default=ROOT/'inputs.json');p.add_argument('--reference',required=True,help='Explicit reference JSON; use independently reviewed references for empirical claims');p.add_argument('--out');p.add_argument('--strict-colors',action='store_true');a=p.parse_args();s=json.dumps(score(load(a.inputs),load(a.reference),load(a.predictions),a.strict_colors),indent=2,ensure_ascii=False);print(s)
 if a.out:Path(a.out).write_text(s+'\n')
