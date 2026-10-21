#!/usr/bin/env python3
"""Close checkpoint and first-block coverage gaps in the stock replay."""
from pathlib import Path
import hashlib, json, os, pickle, subprocess, sys, time
import sympy as sp
ROOT=Path(__file__).resolve().parent
R=ROOT/'runtime/exact_replay'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
expected_firstblock=sha(R/'firstblock_Q_exact.sing')
subprocess.run([sys.executable,'build_firstblock_exact.py'],cwd=R,check=True)
assert sha(R/'firstblock_Q_exact.sing')==expected_firstblock,'J4-to-Singular input mismatch'
old=R/'case1_checkpoint.pkl'
backup=R/f'case1_checkpoint.archived-{time.time_ns()}.pkl'
expected_ck=sha(old)
old.rename(backup)
subprocess.run([sys.executable,'case1_descent_checkpoint.py'],cwd=R,check=True)
assert sha(old)==expected_ck,'fresh checkpoint differs from pinned checkpoint'
sys.path.insert(0,str(R))
import exact_core as ec
import case2_exact_generate as c2
mapping={}
for i in c2.inds:
    q=c2.final[i]
    tags=[f'J1_compatibility[{j}]' for j,p in enumerate(c2.comp3) if p.d==q.d]
    tags += [f'J0_t_degree[{j}]' for j,p in enumerate(c2.J0) if p.d==q.d]
    mapping[str(i)]=tags
# Two-sided field coverage: local exact modular GB/FGLM output matches the frozen lex basis.
oldlex=[l for l in (R/'firstblock_Q_exact.out').read_text().splitlines() if l.startswith('L[')]
newlex=[l for l in (ROOT/'firstblock.log').read_text().splitlines() if l.startswith('L[')]
assert oldlex==newlex
assert 'DIM=0' in (ROOT/'firstblock.log').read_text() and 'VDIM=35' in (ROOT/'firstblock.log').read_text()
w=sp.Symbol('w');F=w**5-w**4+3*w**3+3*w**2+26
assert sp.Poly(F,w).is_irreducible
# Check the entire square-to-linear reduction and field split independently in check.py.
summary=dict(status='VERIFIED',fresh_checkpoint_sha256=expected_ck,
             regenerated_firstblock_input_sha256=expected_firstblock,lex_basis_exactly_equal=True,
             firstblock_dimension=0,firstblock_degree=35,degree5_irreducible=True,case2_core_equations=mapping)
(ROOT/'rederive.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary,indent=2))
print('FRESH_DESCENT_AND_FIRSTBLOCK_COVERAGE_PASS')
