#!/usr/bin/env python3
"""Exact guards and documentation checks for BP24; NOT a JC2 proof verifier.

Run from a checkout root with:
    python3 research/strategy-20260921-bp24/check_controls.py
Requires SymPy. The output is a reproducible check report, not topology,
source coverage, a literature proof audit, or a Lean/repository gate.
"""
from __future__ import annotations
import hashlib
import json
from math import gcd
from pathlib import Path
import platform
import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
DOCS = ('AGENTS.md','PLAN.md','docs/idea-triage.md',
        'docs/unorthodox-ideas.md','docs/agent/research-workflow.md',
        'docs/strategy-review-20260921-bp24.md')
results: dict[str, int] = {}

def check(group: str, condition: bool) -> None:
    if not condition:
        raise AssertionError(f'Failed group: {group}')
    results[group] = results.get(group, 0) + 1

x,y,z = sp.symbols('x y z')
t = 1+x*y
F = sp.Matrix([t**3*z+y**2*t*(4+3*x*y),
               y+3*x*t**2*z+3*x*y**2*(4+3*x*y),
               2*x-3*x**2*y-x**3*z])
check('dimensional_control', sp.expand(F.jacobian([x,y,z]).det()) == -2)
pts=((0,0,-sp.Rational(1,4)),(1,-sp.Rational(3,2),sp.Rational(13,2)),
     (-1,sp.Rational(3,2),sp.Rational(13,2)))
check('dimensional_control',len(set(pts))==3)
for pt in pts:
    image=F.subs(dict(zip((x,y,z),pt)))
    check('dimensional_control', image == sp.Matrix([-sp.Rational(1,4),0,0]))

# This only checks a scalar consequence when the source-to-trace premises hold.
for a in range(2,13):
    for b in range(a+1,13):
        if gcd(a,b)!=1: continue
        g=(a-1)*(b-1)//2
        n=1-a*b
        c=2*a*b-a-b-2
        check('trace_arithmetic',n+c==2*g-2)
        check('trace_arithmetic',n+c > -2*g)
        check('trace_mutation_guards',n+c <= 2*g)  # mirror sign matters
        check('trace_mutation_guards',n <= -2*g)  # primitive Chern pairing matters

# A valid Keller automorphism refutes the overstrong adjacent-order equality.
s,t=sp.symbols('s t')
xc=1/(s**2*t**2*(s**2*t-1)); yc=1/(s*t)
Pc=sp.cancel(xc+yc**2); Qc=sp.cancel(yc+Pc**2)
P=x+y**2; Q=y+P**2
check('E2_guard',sp.expand(sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x))==1)
def order_at_zero(expr: sp.Expr, var: sp.Symbol) -> int:
    num,den=sp.fraction(sp.cancel(expr))
    return min(m[0] for m in sp.Poly(num,var).monoms())-min(m[0] for m in sp.Poly(den,var).monoms())
check('E2_guard',order_at_zero(Qc,s)==-1)
check('E2_guard',order_at_zero(Qc,t)==-2)

# A leading fibre derivation changes a nonresonant pole order by n, not one.
t=sp.symbols('t')
for n in range(1,6):
    hp=-t**(n+1)/n
    check('pole_order_guard',sp.simplify(hp*sp.diff(t**(-n),t))==1)
    for m in range(n+1,n+4):
        check('pole_order_guard',sp.expand(hp*sp.diff(t**(-m),t)) == sp.Rational(m,n)*t**(n-m))

# Reconstruct only the resultant arithmetic, not chart normalization or RL's adapter.
Z,u,X,Y,k,v,g0=sp.symbols('Z u X Y k v g0')
A=Z**3+u*Z+g0
B=Z**4+(4*u+k)*Z**2/3+sp.Rational(2,9)*u**2+sp.Rational(2,9)*k*u+v
R=sp.Poly(sp.resultant(A-X,B-Y,Z),u)
check('chart34_arithmetic',R.degree()==6)
check('chart34_arithmetic',R.LC()==sp.Rational(2,729))
check('chart34_arithmetic',sp.expand(sp.diff(A,Z)*sp.diff(B,u)-sp.diff(A,u)*sp.diff(B,Z)-2*u*(2*u+k)/9)==0)

hashes={}
for name in DOCS:
    p=ROOT/name; raw=p.read_bytes(); text=raw.decode('utf-8')
    check('documents', text.endswith('\n'))
    check('documents', not any(line.rstrip()!=line for line in text.splitlines()))
    check('documents', sum(line.startswith('```') for line in text.splitlines())%2==0)
    check('documents', not any(line.startswith(('<<<<<<<','=======','>>>>>>>')) for line in text.splitlines()))
    hashes[name]={'sha256':hashlib.sha256(raw).hexdigest(),
                  'git_blob':hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest(),
                  'bytes':len(raw)}
check('policy', 'not turning every historical red node green' in (ROOT/'AGENTS.md').read_text())
check('policy', 'fanout remains DISABLED' in (ROOT/'AGENTS.md').read_text())
check('policy', 'sole live task queue' in (ROOT/'AGENTS.md').read_text())
check('policy', 'source-to-cap' in (ROOT/'docs/idea-triage.md').read_text())
check('policy', 'Unsupported is not refuted' in (ROOT/'docs/agent/research-workflow.md').read_text())
report={'source_base':'9bd39d2f2a72c5efe857b325cf759927806ebc99',
        'status':'PASS','groups':results,'assertions':sum(results.values()),
        'python':platform.python_version(),'sympy':sp.__version__,
        'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'documents':hashes,'scope':'Exact displayed controls and document structure only.',
        'not_run':['Full repository gate','Lean','Independent source/topology proof review'],
        'unchanged_by_this_update':['docs/target.md','docs/proof-graph.yaml',
          'docs/literature-statements.yaml','docs/literature.md','docs/state-of-art-and-novelty.md',
          'Existing mathematical proof/review packets','CLAUDE.md symlink'],
        'archive_blobs_at_9bd39d2f':{
          'AGENTS.md':'92930723223d808d438f7617565b567d3b2d60a8',
          'PLAN.md':'642e24ab9f81f6a1613f27f5067e62ca60fc2832',
          'research-workflow.md':'ad178ac3831b8a057bb3a08fa80dedaa690332e3',
          'unorthodox-ideas.md':'44cba03a417eba61a7807c6906f7258b17ec8903'}}
print(json.dumps(report,indent=2))
