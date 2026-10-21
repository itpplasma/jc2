#!/usr/bin/env python3
"""Freeze local files only; no builds, network, or shared-state changes."""
from pathlib import Path
import hashlib
import json
import subprocess

HERE=Path(__file__).resolve().parent
checks=json.loads((HERE/'checks.json').read_text())
audit=json.loads((HERE/'archive-audit.json').read_text())
files={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(HERE.iterdir())
       if p.is_file() and p.name not in {'freeze.json','handoff.md'}}
out={
 'read_base':'d049f3e744e17f74bf5d9bbdcf51e023feeeb16d',
 'observed_head':subprocess.check_output(['git','rev-parse','HEAD'],cwd=HERE,text=True).strip(),
 'status':'OPEN; author reconstruction; counterexample class unchanged',
 'arithmetic':'SymPy exact rational arithmetic over Q; no finite search',
 'exact_checks':checks['checks'],
 'mutations_rejected':len(checks['mutations_rejected']),
 'archive_revision':audit['archive_revision'],
 'sha256':files,
 'hash_scope':'All local files except this manifest and the handoff that quotes its hash. Input hashes are in archive-audit.json.',
 'verification_limits':['No independent review','No hypothetical Keller source constructed','Primary read depth and RECALLED references in literature.md','Inherited Theta values and fixed-model JSON provenance explicitly identified'],
}
(HERE/'freeze.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'files_frozen':len(files),'exact_checks':checks['checks'],'mutations_rejected':len(checks['mutations_rejected'])}))
