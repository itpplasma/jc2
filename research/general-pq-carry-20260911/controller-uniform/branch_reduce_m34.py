#!/usr/bin/env python3
"""Branch-and-reduce on the saved reduced (3,4) chart system (84 equations, 32 variables).
Strategy: factor every equation; branch on the factors of the equation with the fewest/lowest-degree
factors; substitute linear factors; detect nonzero constants (closed branch); on irreducible residual
systems with few variables run a Groebner basis with a time limit. Exhaustive: every factor branch is
explored, so a closed tree is an inconsistency certificate for the system."""
import json, sys, time, signal, sympy as S
from sympy import groebner
sys.setrecursionlimit(10000)
T0=time.time(); BUDGET=float(sys.argv[1]) if len(sys.argv)>1 else 1200
d=json.load(open(''+str(__import__('pathlib').Path(__file__).resolve().parent.parent/'formal'/'m3'/'final_reduced_m3n4.json')+''))
polys=[S.sympify(v) for v in d['polynomials'].values()]
allsyms=sorted(set().union(*[p.free_symbols for p in polys]),key=str)
class Timeout(Exception): pass
def handler(signum, frame): raise Timeout()
signal.signal(signal.SIGALRM, handler)
def groebner_closed(eqs, gens, secs):
    signal.alarm(secs)
    try:
        G=groebner(eqs, *gens, order='grevlex', method='f5b'); signal.alarm(0)
        return (list(G.exprs)==[1] or (len(G.exprs)==1 and G.exprs[0].is_number and G.exprs[0]!=0)), G
    except Timeout: return None, None
    finally: signal.alarm(0)
stats={'closed_const':0,'closed_groebner':0,'open':0,'nodes':0,'timeouts':0}
open_leaves=[]
def reduce_system(eqs, subs):
    out=[]
    for p in eqs:
        q=S.expand(p.subs(subs)) if subs else S.expand(p)
        if q==0: continue
        out.append(q)
    return out
FCACHE={}
def factors_of(p):
    if p in FCACHE: return FCACHE[p]
    fl=S.factor_list(p); fs=[f for f,m in fl[1] if not f.is_number]; FCACHE[p]=fs; return fs
def choose_branch(eqs):
    best=None
    for p in eqs:
        if p.is_number: return ('const',p)
        factors=factors_of(p)
        if len(factors)==1:
            f=factors[0]
            lin=[v for v in f.free_symbols if S.degree(f,v)==1 and S.Poly(f,v).LC().is_number]
            cls=0 if lin else 3
        else:
            cls=1 if all(S.total_degree(f)<=2 for f in factors) else 2
        score=(cls, len(factors), sum(S.total_degree(f) for f in factors), len(p.free_symbols))
        if best is None or score<best[0]: best=(score,p,factors)
    return ('factors',best[1],best[2])
def solve_node(eqs, subs, depth, path):
    stats['nodes']+=1
    if time.time()-T0>BUDGET: open_leaves.append((path,'budget',len(eqs))); stats['open']+=1; return
    eqs=reduce_system(eqs, subs)
    if not eqs: open_leaves.append((path,'EMPTY SYSTEM (consistent!)',0)); stats['open']+=1; return
    for p in eqs:
        if p.is_number and p!=0: stats['closed_const']+=1; return
    kind,*rest=choose_branch(eqs)
    if kind=='const': stats['closed_const']+=1; return
    p,factors=rest
    if len(factors)==1 and not [v for v in factors[0].free_symbols if S.degree(factors[0],v)==1 and S.Poly(factors[0],v).LC().is_number]:
        # no cheap branching left: try Groebner on the whole residual system if small, else record open
        gens=sorted(set().union(*[q.free_symbols for q in eqs]),key=str)
        if len(gens)<=10:
            closed,G=groebner_closed(eqs, gens, 60)
            if closed: stats['closed_groebner']+=1; return
            if closed is None: stats['timeouts']+=1
        open_leaves.append((path,'irreducible residual',len(eqs),len(gens))); stats['open']+=1; return
    for f in factors:
        # branch: f = 0
        sub={}
        lin=[v for v in f.free_symbols if S.degree(f,v)==1 and S.Poly(f,v).LC().is_number]
        if lin:
            v=lin[0]; sol=S.solve(f,v)[0]; sub={v:sol}; new_eqs=eqs
        else:
            new_eqs=eqs+[f]
        solve_node(new_eqs, sub, depth+1, path+[str(f)])
solve_node(polys, {}, 0, [])
print('stats:',stats,'elapsed',round(time.time()-T0,1))
for leaf in open_leaves[:20]: print('OPEN:', leaf[1:], 'path:', ' & '.join(leaf[0])[:300])
print('open leaves total:', len(open_leaves))
