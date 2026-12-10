# SPDX-License-Identifier: GPL-3.0-only
# Copyright (c) 2026 Leandro Esposito, to the extent of rights held.
# For authorized public distribution; see root LICENSE and LICENSES/GPL-3.0-only.txt.
"""Distribution inventory check, not a rights clearance."""
import argparse,csv,hashlib,json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
NC='CC-BY-NC-SA-4.0'
def inventory():
    return {p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file() and not (set(p.relative_to(ROOT).parts)&{'.git','__pycache__','.venv','local','private'}) and p.name!='release-approval.json' and p.suffix!='.pyc'}
def check():
    with (ROOT/'licensing/file-map.csv').open(encoding='utf-8',newline='') as f: rows=list(csv.DictReader(f))
    mapped={r['path']:r for r in rows}; actual=inventory()
    assert len(mapped)==len(rows) and set(mapped)==actual,{'missing':sorted(actual-set(mapped)),'stale':sorted(set(mapped)-actual)}
    protected={p for p in actual if p=='SKILL.md' or p.startswith(('skills/','protocol/')) or p.startswith('benchmarks/pilot/') and not p.endswith('.py')}
    assert all(mapped[p]['license']==NC for p in protected)
    assert all(r['review_status']=='owner-attested' for r in rows)
    assert all(r['license'] in {NC,'CC-BY-SA-4.0','GPL-3.0-only','THIRD-PARTY','BRAND-RESERVED'} for r in rows)
    assert not any(p.endswith('.zip') or p.startswith(('benchmarks/regression/','benchmarks/review/','compatibility/SCS-Rendering-Lab/prompts/')) for p in actual)
    # Brand is reserved separately; this check does not authorize release.
    brand_expected=["assets/brand/readme-en.png","assets/brand/readme-it.png","assets/brand/scs-icon.png","assets/brand/scs-logo.svg","assets/brand/scs-logo.webp","assets/brand/social-preview.png"]
    assert {p for p in actual if p.startswith('assets/brand/')}==set(brand_expected)
    assert {r['path'] for r in rows if r['license']=='BRAND-RESERVED'}==set(brand_expected)
    assert all(mapped[p]['review_status']=='owner-attested' for p in brand_expected)
    internal_only = ["docs/rights-audit.md","docs/staging-github.md","docs/staging-status.md","docs/platform-terms.md","docs/licensing-activation.md","docs/release-approval.example.json","docs/release-checklist.md","docs/packaging-checks.json","docs/licensing-checks.json","licensing/ROOT-LICENSE-DRAFT.md","licensing/NOTICE-TEMPLATES.md","docs/provenance-register.md","licensing/provenance-register.csv"]
    assert not (actual & set(internal_only)), 'internal review documents must not be in the distribution snapshot'
    assert '.github/ISSUE_TEMPLATE/commercial.yml' not in actual
    assert all(mapped[p]['license']=='GPL-3.0-only' for p in actual if p.endswith('.py'))
    assert 'LICENSE' in actual
    assert mapped['LICENSE']['license']=='CC-BY-SA-4.0'
    assert 'upon authorized public distribution' in (ROOT/'LICENSE').read_text(encoding='utf-8')
    manifest={}
    for line in (ROOT/'MANIFEST.sha256').read_text(encoding='utf-8').splitlines():
        digest,path=line.split('  ',1)
        assert path not in manifest,path
        manifest[path]=digest
    assert set(manifest)==actual-{'MANIFEST.sha256'}
    assert all(hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h for p,h in manifest.items())
    assert 'compatibility/SCS-Rendering-Lab/Rendering-Lab.html' not in actual
    assert mapped['SKILL-NOTICE.md']['license']==NC
    counts={}
    for r in rows: counts[r['license']]=counts.get(r['license'],0)+1
    return {'status':'DISTRIBUTION_INVENTORY_CHECK_ONLY','reserved_brand_files':len(brand_expected),'mapped_files':len(rows),'license_counts':counts,'protected_paths_checked':len(protected),'owner_attested_rows':len(rows),'legal_clearance_not_tested':True,'publication_authorization_not_tested':True,'manifest_hashes_verified':len(manifest)}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--release',action='store_true');a=p.parse_args()
    if a.release:
        print('BLOCKED: this offline inventory check cannot grant or authorize publication; use the private exact-snapshot approval process.',file=sys.stderr);sys.exit(2)
    if not __debug__: raise SystemExit('Run checks without Python optimization')
    print(json.dumps(check(),indent=2))
