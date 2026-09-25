#!/usr/bin/env python3
"""Freeze this uncommitted advisory package; default verifies existing freeze."""
import argparse
import hashlib
import json
import subprocess
from datetime import datetime,timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
DEST=HERE/'package-freeze.json'

def files():
    # The live exact kappa-membership experiment is a separate result packet
    # with its own freeze, not part of this already-rendered visual audit.
    return sorted(p for p in HERE.rglob('*') if p.is_file() and p!=DEST and
                  '__pycache__' not in p.parts and 'kappa-radical-test' not in p.relative_to(HERE).parts)

def patch_digest(paths):
    digest=hashlib.sha256();size=0
    for path in paths:
        args=['git','diff','--no-index','--binary','--no-ext-diff','--no-textconv','--src-prefix=a/','--dst-prefix=b/','--','/dev/null',str(path.relative_to(ROOT))]
        with subprocess.Popen(args,cwd=ROOT,stdout=subprocess.PIPE,stderr=subprocess.PIPE) as process:
            for chunk in iter(lambda:process.stdout.read(1024*1024),b''):
                digest.update(chunk);size+=len(chunk)
            error=process.stderr.read().decode();code=process.wait()
            assert code in [0,1],(path,error)
    return digest.hexdigest(),size

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--capture',action='store_true');args=parser.parse_args()
    paths=files();records=[dict(path=str(p.relative_to(HERE)),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in paths]
    digest,size=patch_digest(paths)
    if args.capture:
        source=json.loads((HERE/'source-manifest.json').read_text())
        out=dict(base_commit=source['base'],frozen_utc=datetime.now(timezone.utc).isoformat(),
            scope='Advisory visual audit and exact fixed-carrier criterion; no authoritative promotion.',
            source_manifest_sha256=hashlib.sha256((HERE/'source-manifest.json').read_bytes()).hexdigest(),
            worktree_patch_sha256=digest,worktree_patch_bytes=size,
            patch_convention='Concatenate new-file git diff --no-index --binary --no-ext-diff --no-textconv --src-prefix=a/ --dst-prefix=b/ -- /dev/null RELATIVE_FILE, from repo root, sorted by package-relative path; exclude __pycache__ and package-freeze.json.',
            files=records)
        DEST.write_text(json.dumps(out,indent=2)+'\n')
    else:
        out=json.loads(DEST.read_text());assert records==out['files'],'package bytes changed'
        assert digest==out['worktree_patch_sha256'] and size==out['worktree_patch_bytes']
    print(json.dumps(dict(files=len(paths),worktree_patch_sha256=digest,worktree_patch_bytes=size)))

if __name__=='__main__':main()
