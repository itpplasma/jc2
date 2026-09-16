#!/usr/bin/env python3
"""Complete lower-set census for max-q + max-r <=3; exact wedge/Pluecker solve.
Every F and G coefficient on each named support is free over C. Constants may
be omitted because they do not change the bracket. Rank-two skew tensors are
imposed by ALL Pluecker quadrics, not replaced by linear bracket membership.
"""
from itertools import combinations, product
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from math import gcd
import time,json,sys
from poisson import *
ROOT=Path(__file__).resolve().parents[1]

def shapes(limit=3):
    out=[]
    for a in range(limit+1):
        for b in range(limit+1-a):
            for tail in product(range(1,b+2),repeat=a):
                h=(b+1,)+tail
                if any(h[i]<h[i+1] for i in range(a)):continue
                S=sorted((i,j,e) for i in range(a+1) for j in range(h[i]) for e in range(2))
                out.append((f'h'+('-'.join(map(str,h))),S))
    out.sort(key=lambda v:(max(m[0] for m in v[1])+max(m[1] for m in v[1]),
                           max(max(m[0] for m in v[1]),max(m[1] for m in v[1])),
                           max(m[0] for m in v[1]),max(m[1] for m in v[1]),len(v[1]),v[0]))
    return out

def modular_rank(M,p):
    A=[[int(s.numer(v))%p*pow(int(s.denom(v))%p,-1,p)%p for v in M.row(i)] for i in range(M.rows)]
    k=0
    for j in range(M.cols):
        hit=next((i for i in range(k,M.rows) if A[i][j]),None)
        if hit is None:continue
        A[k],A[hit]=A[hit],A[k];z=pow(A[k][j],-1,p);A[k]=[v*z%p for v in A[k]]
        for i in range(k+1,M.rows):
            z=A[i][j]
            if z:A[i]=[(v-z*u)%p for v,u in zip(A[i],A[k])]
        k+=1
        if k==M.rows:break
    return k

def run(job):
    n,name,S=job
    cached=ROOT/'systems'/f'n{n}-{name}.json'
    if cached.exists():
        data=json.loads(cached.read_text())
        assert data['input_sha256']==digest(data['input'])
        assert data['input']['support']==[list(m) for m in S]
        return {k:v for k,v in data.items() if k not in ('input','rational_wedge_solution','plucker_equations','plucker_variables','dual')}
    t=time.monotonic();S0=[m for m in S if m!=(0,0,0)]
    variables,raw,F,G,Hraw=system(S,n)
    input_data={'n':n,'support':[list(m) for m in S],'variables':[str(v) for v in variables],
                'equations':[[*m,str(c)] for m,c in sorted(Hraw.items())]}
    sha=digest(input_data)
    pairs=list(combinations(range(len(S0)),2));ps=s.symbols('p:'+str(len(pairs)));H={}
    for p,(i,j) in zip(ps,pairs):H=add(H,scale(bracket(mono(*S0[i]),mono(*S0[j]),n),p))
    H=add(H,scale(mono(),-1));rows=sorted(H);eq=[H[m] for m in rows]
    data={'n':n,'shape':name,'q_max':max(m[0] for m in S),'r_max':max(m[1] for m in S),
          'normal_form_monomials':len(S),'nonconstant_monomials':len(S0),'bilinear_variables':len(variables),
          'bilinear_equations':len(raw),'wedge_variables':len(pairs),'input_sha256':sha,'input':input_data}
    if not ps:
        data.update(status='EXACT_LINEAR_DUAL',dual=[[0,0,0,'1']],modular=[])
    else:
        M,b=s.linear_eq_to_matrix(eq,ps)
        R,pivot=M.row_join(b).rref(); rank=sum(j<M.cols for j in pivot)
        data['wedge_linear_rank']=rank
        if M.cols in pivot:
            A=M.T.col_join(b.T);target=s.zeros(A.rows,1);target[-1]=1
            z,params=A.gauss_jordan_solve(target);z=z.subs(dict.fromkeys(params,0))
            assert M.T*z==s.zeros(M.cols,1) and (b.T*z)[0]==1
            data.update(status='EXACT_LINEAR_DUAL',dual=[[*m,str(c)] for m,c in zip(rows,z) if c],modular=[])
        else:
            solution=tuple(next(iter(s.linsolve((M,b),ps))))
            assert all(s.expand(e.subs(dict(zip(ps,solution)),simultaneous=True))==0 for e in eq)
            P=dict(zip(pairs,solution));plucker=[]
            for i,j,k,l in combinations(range(len(S0)),4):
                v=s.expand(P[i,j]*P[k,l]-P[i,k]*P[j,l]+P[i,l]*P[j,k])
                if v and v not in plucker:plucker.append(v)
            free=sorted(set().union(*(v.free_symbols for v in plucker)),key=str)
            constant=next((v for v in plucker if not v.free_symbols and v!=0),None)
            if constant is not None: gb=[s.S.One]; method='nonzero constant Pluecker relation'
            elif free:
                print(f'STAGE {n} {name} QQ F5B vars={len(free)} eqs={len(plucker)}',flush=True)
                gb=[p.as_expr() for p in s.groebner(plucker,*free,domain=s.QQ,order='grevlex',method='f5b').polys];method='SymPy F5B over QQ'
                print(f'STAGE {n} {name} QQ done basis={gb}',flush=True)
            else: gb=[];method='no Pluecker equations'
            data.update(status='EXACT_UNIT_GROEBNER' if gb==[1] else 'OPEN_COMPONENT',
                rational_wedge_solution=[str(v) for v in solution],plucker_variables=[str(v) for v in free],
                plucker_equations=[str(v) for v in plucker],groebner_basis=[str(v) for v in gb],method=method)
            modular=[]
            for prime in (101,1009,32003):
                rankp=modular_rank(M,prime);augp=modular_rank(M.row_join(b),prime)
                if rankp!=rank or augp!=rank:modular.append({'prime':prime,'status':'RANK_CHANGE_SKIP'});continue
                if constant is not None:
                    nonzero=(int(s.numer(constant))%prime!=0 and int(s.denom(constant))%prime!=0)
                    modular.append({'prime':prime,'status':'UNIT' if nonzero else 'BAD_CONSTANT_SKIP'});continue
                if not free:modular.append({'prime':prime,'status':'UNRESOLVED'});continue
                # Denominator screening is explicit, before coefficient reduction.
                denominators=[int(s.denom(c)) for v in plucker for c in s.Poly(v,*free).coeffs()]
                if any(d%prime==0 for d in denominators):modular.append({'prime':prime,'status':'BAD_DENOMINATOR_SKIP'});continue
                integer_eq=[s.Poly(v,*free).clear_denoms()[1].as_expr() for v in plucker]
                print(f'STAGE {n} {name} prime={prime}',flush=True)
                mg=s.groebner(integer_eq,*free,modulus=prime,order='grevlex',method='f5b')
                modular.append({'prime':prime,'status':'UNIT' if [p.as_expr() for p in mg.polys]==[1] else 'NONUNIT',
                                'rank':rankp,'method':'SymPy modular F5B; discovery only'})
            data['modular']=modular
    data['elapsed_seconds']=round(time.monotonic()-t,6)
    # Raw (not wedge) polynomial system: directly usable by independent CAS.
    names=','.join(map(str,variables)) or 'dummy'
    text='// Generated, not executed in Singular in this environment.\n'
    text+='// input SHA256 '+sha+'\nring R=0,('+names+'),dp;\nideal I=\n'
    text+=',\n'.join(str(v).replace('**','^') for v in raw)+';\nideal G=std(I);\nG;\n'
    (ROOT/'systems'/f'n{n}-{name}.sing').write_text(text)
    (ROOT/'systems'/f'n{n}-{name}.json').write_text(json.dumps(data,sort_keys=True,indent=2)+'\n')
    return {k:v for k,v in data.items() if k not in ('input','rational_wedge_solution','plucker_equations','plucker_variables','dual')}

if __name__=='__main__':
    ss=shapes();jobs=[(n,name,S) for name,S in ss for n in (2,4,6,8)]
    # Additional triangular Newton support, not in max-degree sum <=3 census.
    jobs += [(n,'triangle2',support_triangle(2)) for n in (2,4,6,8)]
    with ProcessPoolExecutor(max_workers=4) as pool: result=list(pool.map(run,jobs,chunksize=1))
    summary={'shapes_in_complete_census':len(ss),'runs':len(result),'n_values':[2,4,6,8],
         'status_counts':{k:sum(v['status']==k for v in result) for k in set(v['status'] for v in result)},
         'modular_discovery_runs':sum(len(v['modular']) for v in result),
         'scope':'All lower sets with q_max+r_max<=3, both w copies, plus named triangle2; no arbitrary-degree conclusion.'}
    (ROOT/'results'/'support-census.json').write_text(json.dumps({'summary':summary,'runs':result},indent=2)+'\n')
    print(json.dumps(summary,indent=2))
