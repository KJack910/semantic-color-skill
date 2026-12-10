# SPDX-License-Identifier: GPL-3.0-only
# Copyright (c) 2026 Leandro Esposito, to the extent of rights held.
# For authorized public distribution; see root LICENSE and LICENSES/GPL-3.0-only.txt.
"""Optional offline structural validator for SCS RC3. Not a semantic classifier."""
import argparse, json, re
from pathlib import Path
FIELDS=('text','primary_role','secondary_roles','status','protected','reason')
ID=re.compile(r'[A-Za-z0-9_.-]+\Z')
MARK=re.compile(r'\[\[role:|\[\[/role\]\]')
STATES={'classified','unmatched','uncertain','conflict'}

def require(ok,msg):
    if not ok: raise ValueError(msg)

def validate_tagged(body,source,ids=None):
    require(not MARK.search(source),'source contains reserved marker; use audit')
    out=[]; spans=[]; pos=0; length=0; active=None; start=0
    while (m:=MARK.search(body,pos)) is not None:
        chunk=body[pos:m.start()]; out.append(chunk); length+=len(chunk)
        if m.group()=='[[role:':
            require(active is None,'nested opening tag')
            end=body.find(']]',m.end()); require(end>=0,'unclosed opening tag')
            role=body[m.end():end]; require(ID.fullmatch(role) is not None,'invalid tagged ID')
            require(ids is None or role in ids,'unknown role')
            active=role; start=length; pos=end+2
        else:
            require(active is not None,'orphan closing tag'); require(length>start,'empty span')
            spans.append({'start':start,'end':length,'role':active}); active=None; pos=m.end()
    require(active is None,'unclosed span'); out.append(body[pos:])
    require(''.join(out)==source,'source mismatch')
    return spans

def unpack(a):
    require(isinstance(a,dict),'audit must be object')
    if 'rows' not in a: return a
    require('source' not in a and 'segments' not in a,'mixed audit formats')
    require(isinstance(a['rows'],list),'rows must be list'); segments=[]
    for row in a['rows']:
        require(isinstance(row,list) and len(row) in (6,7),'invalid row shape')
        s=dict(zip(FIELDS,row[:6]))
        if len(row)==7:
            require(isinstance(row[6],dict) and not set(row[6])&set(FIELDS),'invalid row extras')
            s.update(row[6])
        require(isinstance(s['text'],str),'invalid text'); segments.append(s)
    return {**{k:v for k,v in a.items() if k!='rows'},'source':''.join(s['text'] for s in segments),'segments':segments}

def pack(a):
    a=validate_audit(a,a['source'])
    return {**{k:v for k,v in a.items() if k not in ('source','segments')},'rows':[[s[k] for k in FIELDS]+([{k:v for k,v in s.items() if k not in FIELDS}] if set(s)-set(FIELDS) else []) for s in a['segments']]}

def validate_audit(raw,source,ids=None):
    a=unpack(raw)
    require(isinstance(a.get('source'),str) and a['source']==source,'source mismatch')
    require(isinstance(a.get('segments'),list),'segments must be list')
    def role(x): return isinstance(x,str) and bool(x) and (ids is None or x in ids)
    for s in a['segments']:
        require(isinstance(s,dict) and set(FIELDS)<=set(s),'missing required segment fields')
        require(isinstance(s['text'],str) and bool(s['text']),'empty/invalid segment')
        require(isinstance(s['status'],str) and s['status'] in STATES,'invalid status')
        primary=s['primary_role']; classified=s['status']=='classified'
        require(role(primary) if classified else primary is None,'primary/status mismatch')
        require(type(s['protected']) is bool,'protected must be boolean')
        require(isinstance(s['reason'],str) and bool(s['reason'].strip()),'missing reason')
        for key in ('secondary_roles','unresolved_roles'):
            v=s.get(key,[]); require(isinstance(v,list) and all(role(x) for x in v),'invalid '+key)
            require(len(v)==len(set(v)),'duplicate '+key)
        sec=s['secondary_roles']; unr=s.get('unresolved_roles',[])
        require(primary not in sec and not set(sec)&set(unr),'inconsistent membership lists')
        if 'local_override' in s: require(type(s['local_override']) is bool and (not s['local_override'] or classified),'invalid local override')
        if s.get('local_override') is True:
            require(s.get('primary_membership') in ('match','non-match','unresolved'),'missing interpreted primary membership')
            require(primary not in unr or s['primary_membership']=='unresolved','inconsistent overridden membership')
        require(primary not in unr or s.get('local_override') is True,'unresolved primary without override')
        require(s.get('rendered_color') is None,'audit must be colorless; use separate hypothetical projection')
    require(''.join(s['text'] for s in a['segments'])==source,'segment reconstruction mismatch')
    if 'relations' in a:
        require(isinstance(a['relations'],list),'relations must be list')
        for rel in a['relations']:
            require(isinstance(rel,dict),'invalid relation')
            for key in ('source','target'):
                v=rel.get(key); require(type(v) is int and 0<=v<len(a['segments']),'invalid relation index')
            require(isinstance(rel.get('relation'),str) and bool(rel['relation']),'missing relation name')
    return a

def read(p): return Path(p).read_bytes().decode('utf-8')
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('mode',choices=['tagged','audit']); p.add_argument('source'); p.add_argument('annotation'); p.add_argument('--ids',help='JSON array of allowed IDs'); args=p.parse_args()
    try:
        ids=json.loads(read(args.ids)) if args.ids else None
        require(ids is None or isinstance(ids,list) and all(isinstance(x,str) for x in ids),'IDs must be JSON string array')
        source=read(args.source); body=read(args.annotation)
        v=validate_tagged(body,source,ids) if args.mode=='tagged' else validate_audit(json.loads(body),source,ids)['segments']
        print(json.dumps({'valid':True,'segments_or_spans':len(v)},ensure_ascii=False))
    except (ValueError, OSError, TypeError) as e:
        p.exit(1, f'INVALID: {e}\n')
if __name__=='__main__': main()
