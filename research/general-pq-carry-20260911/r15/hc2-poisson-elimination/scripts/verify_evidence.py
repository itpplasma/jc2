#!/usr/bin/env python3
"""Check saved duals and all system inputs; replay six GBs with Buchberger.
This is a second algorithm in SymPy, NOT a claim of a second installed CAS.
"""
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import json,time
from poisson import *
ROOT=Path(__file__).resolve().parents[1]
def loadterms(v):return {tuple(row[:3]):s.Rational(row[3]) for row in v}
def replay_gb(path):
    D=json.loads(Path(path).read_text());t=time.monotonic()
    variables=tuple(s.Symbol(v) for v in D['plucker_variables']);equations=[s.sympify(v) for v in D['plucker_equations']]
    G=s.groebner(equations,*variables,domain=s.QQ,order='grevlex',method='buchberger')
    assert [p.as_expr() for p in G.polys]==[1]
    return {'n':D['n'],'shape':D['shape'],'method':'SymPy Buchberger over QQ','status':'UNIT','seconds':round(time.monotonic()-t,6)}
if __name__=='__main__':
    runs=json.loads((ROOT/'results/fixed-F-duals.json').read_text())['runs'];basis_cache={};dual_checks=0
    for v in runs:
        F=loadterms(v['F']);D=loadterms(v['dual']);n=v['n'];assert D.get((0,0,0))==1
        inp={k:v[k] for k in ('n','F','G_support','rows','columns')};assert digest(inp)==v['input_sha256']
        assert digest(v['dual'])==v['dual_sha256']
        for m in map(tuple,v['G_support']):
            C=bracket(F,mono(*m),n)
            assert sum(c*D.get(k,0) for k,c in C.items())==0;dual_checks+=1
            for fm in F:basis_cache[n,fm,m]=None
    print('dual checks',dual_checks,'independent basis pairs',len(basis_cache),flush=True)
    for n,a,b in basis_cache:
        assert bracket(mono(*a),mono(*b),n)==independent_bracket(mono(*a),mono(*b),n)
    input_checks=0
    for p in (ROOT/'systems').glob('*.json'):
        D=json.loads(p.read_text());assert D['input_sha256']==digest(D['input'])
        _,_,_,_,H=system([tuple(m) for m in D['input']['support']],D['n'])
        assert [[*m,str(c)] for m,c in sorted(H.items())]==D['input']['equations'];input_checks+=1
    selected=[ROOT/'systems'/f'n{n}-triangle2.json' for n in (2,4,6,8)]+[ROOT/'systems'/f'n{n}-h2-2.json' for n in (2,4)]
    with ProcessPoolExecutor(max_workers=4) as pool:gb=list(pool.map(replay_gb,selected))
    out={'status':'PASS','saved_dual_column_checks':dual_checks,'independent_basis_pairs':len(basis_cache),
         'literal_input_systems_rebuilt':input_checks,'second_algorithm_groebner_replays':gb,
         'second_CAS_claimed':False,'sympy':s.__version__}
    (ROOT/'results/independent-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
