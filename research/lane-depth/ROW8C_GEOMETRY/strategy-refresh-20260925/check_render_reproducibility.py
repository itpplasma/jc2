"""Check repeatable rendering; this is not a mathematical or source-realization test."""
from pathlib import Path
import hashlib
import importlib
import json
import os
import platform
import subprocess
import sys

OUT=Path(__file__).resolve().parent

def hashes():
    return {p.name:hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted((OUT/'figures').glob('*')) if p.is_file()}

def main():
    before=hashes()
    env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
    for script in ['plot_structure.py','plot_ledgers.py']:
        subprocess.run([sys.executable,str(OUT/script)],check=True,timeout=120,env=env)
    after=hashes()
    changed=[p for p in set(before)|set(after) if before.get(p)!=after.get(p)]
    versions={k:importlib.import_module(k).__version__
              for k in ['matplotlib','numpy','sympy','PIL','yaml']}
    record=dict(python=platform.python_version(),libraries=versions,
        same_environment_second_render_identical=not changed,
        changed=sorted(changed),figure_hashes=after,
        limitation='Byte identity is checked in this environment; fonts/library versions can change rendering elsewhere.')
    (OUT/'reproducibility.json').write_text(json.dumps(record,indent=2)+'\n')
    if changed: raise SystemExit('Changed rendering: '+', '.join(changed))
    print(f'PASS: {len(after)} rendered files identical on a second run; environment recorded.')

if __name__=='__main__':
    main()
