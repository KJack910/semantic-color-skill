# SPDX-License-Identifier: GPL-3.0-only
# Copyright (c) 2026 Leandro Esposito, to the extent of rights held.
# For authorized public distribution; see root LICENSE and LICENSES/GPL-3.0-only.txt.
"""Read-only preflight and disposable clean-root simulation; never pushes or publishes."""
import csv, hashlib, io, json, os, re, subprocess, tarfile, tempfile
from pathlib import Path, PurePosixPath
ROOT=Path(__file__).resolve().parents[1]
def git(root,*args,env=None):
    return subprocess.check_output(['git',*args],cwd=root,env=env)
def main():
    if not __debug__: raise SystemExit('Run without Python optimization')
    with (ROOT/'licensing/file-map.csv').open(encoding='utf-8',newline='') as f:
        rows=list(csv.DictReader(f))
    expected={r['path'] for r in rows}
    assert len(expected)==len(rows)
    tracked=git(ROOT,'ls-files','-s','-z').decode().split('\0')
    actual={}
    for line in filter(None,tracked):
        meta,p=line.split('\t',1); mode,blob,stage=meta.split()
        assert mode=='100644' and stage=='0',p
        actual[p]=blob
    assert set(actual)==expected
    for p in actual:
        assert not ({'.git','local','private','__pycache__'} & set(PurePosixPath(p).parts)),p
        assert not p.endswith(('.zip','.pem','.key','.ttf','.otf','.woff','.woff2')),p
    # Pattern scan, not a proof of absence of secrets. Only report paths.
    patterns=[r'gh[pousr]_[A-Za-z0-9]{20,}',r'github_pat_[A-Za-z0-9_]{20,}',
              r'sk-ant-[A-Za-z0-9_-]{20,}',r'sk-[A-Za-z0-9_-]{30,}',
              r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----',
              r'chatgpt\.com/(?:g/[^ ]+/c/|c/)[0-9a-f-]{20,}',
              r'/mnt/data/[^\s]+',r'#issuecomment-\d{5,}']
    issues=[]; links=[]; text_count=0; markdown_count=0
    for p in sorted(actual):
        raw=(ROOT/p).read_bytes()
        if p.endswith(('.png','.webp')): continue
        s=raw.decode('utf-8'); text_count+=1
        # The scanner itself declares patterns, not credentials.
        if p!='scripts/check_release_snapshot.py' and any(re.search(pat,s) for pat in patterns): issues.append(p)
        if p.endswith('.md'):
            markdown_count+=1
            for match in re.finditer(r'\]\(([^)\s]+)\)',s):
                dest=match[1].split('#',1)[0]
                if not dest or re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:',dest):continue
                resolved=(ROOT/Path(p).parent/dest).resolve()
                if not resolved.is_relative_to(ROOT) or not resolved.exists():links.append([p,dest])
    assert not issues, {'pattern_matches':issues}
    assert not links, {'broken_relative_targets':links}
    # Rebuild exact tree in a disposable repository, not a fork or a push.
    archive=git(ROOT,'archive','--format=tar','HEAD')
    with tempfile.TemporaryDirectory(prefix='scs-root-check-') as td:
        dst=Path(td); exported=set()
        with tarfile.open(fileobj=io.BytesIO(archive),mode='r:') as tar:
            for item in tar.getmembers():
                name=PurePosixPath(item.name)
                assert not name.is_absolute() and '..' not in name.parts
                if item.isdir():continue
                assert item.isfile() and item.name in expected,item.name
                raw=tar.extractfile(item).read()
                assert raw==(ROOT/item.name).read_bytes(),item.name
                target=dst/item.name;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(raw)
                exported.add(item.name)
        assert exported==expected
        env={**os.environ,'GIT_CONFIG_NOSYSTEM':'1','GIT_CONFIG_GLOBAL':os.devnull,
             'GIT_AUTHOR_NAME':'SCS disposable check','GIT_AUTHOR_EMAIL':'check@example.invalid',
             'GIT_COMMITTER_NAME':'SCS disposable check','GIT_COMMITTER_EMAIL':'check@example.invalid'}
        for key in ('GIT_DIR','GIT_WORK_TREE','GIT_INDEX_FILE','GIT_OBJECT_DIRECTORY','GIT_ALTERNATE_OBJECT_DIRECTORIES'):
            env.pop(key,None)
        git(dst,'init','-q',env=env)
        git(dst,'config','core.autocrlf','false',env=env)
        git(dst,'add','-f','--','.',env=env)
        rebuilt=git(dst,'write-tree',env=env).strip()
        assert rebuilt==git(ROOT,'rev-parse','HEAD^{tree}').strip()
        root=git(dst,'commit-tree',rebuilt.decode(),'-m','Disposable root check; not a release',env=env).strip()
        obj=git(dst,'cat-file','-p',root.decode(),env=env).decode()
        assert not any(line.startswith('parent ') for line in obj.split('\n\n',1)[0].splitlines())
        assert not git(dst,'remote',env=env).strip()
    print(json.dumps({'status':'OFFLINE_SNAPSHOT_CHECK_ONLY','tracked_files':len(expected),
       'utf8_files_screened':text_count,'markdown_files_checked':markdown_count,
       'pattern_matches':issues,'broken_relative_targets':links,
       'clean_root_tree_equal':True,'clean_root_parent_count':0,
       'reserved_assets':sum(r['license']=='BRAND-RESERVED' for r in rows),
       'legal_clearance_not_tested':True,'publication_authorization_not_tested':True},indent=2))
if __name__=='__main__':main()
