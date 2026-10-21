#!/usr/bin/env python3
"""Prepare ignored replay files inside the owned directory; no shared-env writes."""
from pathlib import Path
import hashlib, os, subprocess, sys, zipfile
ROOT=Path(__file__).resolve().parent
REPO=Path('/Users/ert/proj/jc2')
SRC=REPO/'literature/external/helali-intake-c530fe4'
REV='c530fe44e5f53b17840110931803e7c7c5a24cde'
ZIP_SHA='232204bdb598cc2ea0368e154c8573e18bbfdc69fa631c8878de4b884b38bb18'
def main():
    if not SRC.exists():
        subprocess.run(['git','clone','https://github.com/bilLkarkariy/jc2-72-108-exact-certificates.git',str(SRC)],check=True)
    actual=subprocess.check_output(['git','-C',str(SRC),'rev-parse','HEAD'],text=True).strip()
    if actual!=REV:raise RuntimeError('external clone differs from pinned revision; no checkout/reset attempted')
    archive=SRC/'release_bundle/jc2_72_108_exact_replay_v1.0.1.zip'
    assert hashlib.sha256(archive.read_bytes()).hexdigest()==ZIP_SHA
    runtime=ROOT/'runtime';runtime.mkdir(exist_ok=True)
    with zipfile.ZipFile(archive) as z:
        for name in z.namelist():
            assert not Path(name).is_absolute() and '..' not in Path(name).parts
        z.extractall(runtime)
    env=os.environ.copy();env['UV_CACHE_DIR']=str(runtime/'uv-cache')
    subprocess.run(['uv','pip','install','--python',sys.executable,'--target',str(runtime/'deps'),
                    'gmpy2==2.3.2','python-flint==0.9.0'],check=True,env=env)
    print('PINNED_REPLAY_PREPARED')
if __name__=='__main__':main()
