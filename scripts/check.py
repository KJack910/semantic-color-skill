# SPDX-License-Identifier: GPL-3.0-only
# Copyright (c) 2026 Leandro Esposito, to the extent of rights held.
# For authorized public distribution; see root LICENSE and LICENSES/GPL-3.0-only.txt.
"""Offline RC5 distribution and frozen RC4 lineage checks. No model calls."""
import hashlib,json,re,subprocess,sys,runpy
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def check():
    report={}
    for name,folder in [('structural','tests/structural'),('matrix','compatibility')]:
        p=subprocess.run([sys.executable,'-m','unittest','discover','-v'],cwd=ROOT/folder,capture_output=True,text=True)
        print(p.stdout+p.stderr); assert p.returncode==0,name
        report[name]=int(re.search(r'Ran (\d+) tests?',p.stderr).group(1))
    hashes={'skills/rc4/standalone/semantic-color/SKILL.md':'e278233c91deb0206e80c7b52c5108911ec3c04c30be985b79dffe49e728a110','skills/rc4/modular/semantic-color/SKILL.md':'42d0c8cc6d70cb5c5e50a65ebc5f64f6dd1019f8f30b56eb96cea01c8a67d1c9'}
    staged_metadata="metadata:\n  author: \"Leandro Esposito\"\n  version: \"2.0.0-rc.4\"\n  proposed-license: \"CC-BY-NC-SA-4.0\"\n  license-status: \"final-form-review-not-activated\"\n"
    public_metadata=staged_metadata.replace('  proposed-license: "CC-BY-NC-SA-4.0"\n  license-status: "final-form-review-not-activated"\n','  license: "CC-BY-NC-SA-4.0"\n')
    for path,expected in hashes.items():
        raw=(ROOT/path).read_bytes()
        block=public_metadata.encode('utf-8')
        assert raw.count(block)==1 and raw.split(b'\n---\n',1)[0].endswith(block.rstrip(b'\n')),path
        assert hashlib.sha256(raw.replace(block,b'',1)).hexdigest()==expected,path
    standalone=(ROOT/'skills/rc4/standalone/semantic-color/SKILL.md').read_bytes().decode('utf-8')
    modular=(ROOT/'skills/rc4/modular/semantic-color/SKILL.md').read_bytes().decode('utf-8')
    refs=ROOT/'skills/rc4/modular/semantic-color/references'
    default=(refs/'default-profile.md').read_bytes().decode('utf-8')
    audit=(refs/'audit.md').read_bytes().decode('utf-8').removeprefix('## Audit formats\n')
    body=standalone[standalone.index('## 1. Scope'):].split('## 6. Evaluation',1)[0].rstrip()
    rebuilt=modular[modular.index('## 1. Scope'):].replace('## 5. Representation',default+'## 5. Representation').rstrip()+'\n'+audit.rstrip()
    assert body==rebuilt, 'standalone/modular operational body mismatch'
    dev=standalone.replace(public_metadata,staged_metadata,1).replace('final-form-review-not-activated','staged-not-activated').replace('2.0.0-rc.4"', '2.0.0-rc.4-dev.1"').replace('# SCS 2.0 RC4 — Programmable Semantic Interface','# SCS 2.0 RC4-dev.1 — Programmable Semantic Interface (experimental)')
    assert hashlib.sha256(dev.encode()).hexdigest()=='53e05ab8bfb0cb6f0f771c259000a0e01c381e08e652876b0dd4751f2f6b6c09'
    report['modular_text_alignment']=True
    report['rc4_dev1_lineage']=True
    assert (ROOT/'SKILL.md').read_bytes()==(ROOT/'skills/rc5/standalone/semantic-color/SKILL.md').read_bytes()
    assert (ROOT/'skills/modular/semantic-color/SKILL.md').read_bytes()==(ROOT/'skills/rc5/modular/semantic-color/SKILL.md').read_bytes()
    for name in ('default-profile.md','audit.md'):
        assert (ROOT/'skills/modular/semantic-color/references'/name).read_bytes()==(ROOT/'skills/rc5/modular/semantic-color/references'/name).read_bytes()
    report['rc5_primary_entrypoints']=True
    lab=ROOT/'compatibility/SCS-Rendering-Lab'
    cases=json.loads((lab/'fixtures/cases.json').read_text(encoding='utf-8'))
    assert len(cases)==len({c['id'] for c in cases})==288
    assert all(''.join(r[1] for r in c['runs'])==c['source'] for c in cases)
    assert not (lab/'Rendering-Lab.html').exists()  # withheld pending review
    assert all(isinstance(c['prompt'],str) and c['prompt'] for c in cases)
    pilot=ROOT/'benchmarks/pilot'; a,b=runpy.run_path(str(pilot/'prepare.py'))['prepare']()
    assert all(x['messages'][0]['content']==standalone for x in b), 'historical RC4 pilot source'
    assert len(a)==len(b)==24 and all(x['id']==y['id'] and x['messages']==y['messages'][1:] for x,y in zip(a,b))
    data=json.loads((pilot/'inputs.json').read_text(encoding='utf-8')); refs=json.loads((pilot/'provisional-reference.json').read_text(encoding='utf-8'))
    assert {r['id'] for r in a}=={c['id'] for c in data['cases']}
    scorer=runpy.run_path(str(pilot/'score.py'))['score']; echo=scorer(data,refs,refs)
    assert echo['counts']['valid']==24 and echo['counts']['semantic_exact']==24
    cmd=[sys.executable,str(pilot/'score.py'),str(pilot/'provisional-reference.json')]
    missing=subprocess.run(cmd,capture_output=True,text=True)
    assert missing.returncode==2 and '--reference' in missing.stderr, 'reference must be explicit'
    explicit=subprocess.run(cmd+['--reference',str(pilot/'provisional-reference.json')],capture_output=True,text=True)
    assert explicit.returncode==0,explicit.stderr
    assert json.loads(explicit.stdout)['counts']['semantic_exact']==24, 'CLI reference echo'
    report.update(rendering_cases=len(cases),dashboard_excluded=True,pilot_cases=24,generated_requests=48,reference_echo_valid=24,frozen_skill_hashes_verified=len(hashes),independent_model_runs=0,external_observations=0,token_measurement=None)
    print(json.dumps(report,indent=2)); return report
if __name__=='__main__':
    r=check()
    if len(sys.argv)==3 and sys.argv[1]=='--report': Path(sys.argv[2]).write_text(json.dumps(r,indent=2)+'\n',encoding='utf-8')
