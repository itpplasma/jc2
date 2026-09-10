import json, signal, argparse
from sage.all import QQ, PolynomialRing, matrix, vector

def monomials(weights, degree):
    if degree < 0: return []
    if not weights: return [()] if degree == 0 else []
    return [(a,)+e for a in range(degree//weights[0]+1) for e in monomials(weights[1:],degree-a*weights[0])]

def compile_case(n,m):
    signal.alarm(60)
    names=['k']+['u%d'%j for j in range(2,n+1)]
    R=PolynomialRing(QQ,names,order='degrevlex'); k=R.gen(0)
    u={j:R.gen(j-1) for j in range(2,n+1)}
    alpha=QQ(m)/n; h=[R(1),R(0)]
    for ell in range(2,m+n-1):
        h.append(sum((((alpha+1)*j-ell)*u[j]*h[ell-j] for j in range(2,min(n,ell)+1)),R(0))/ell)
    gs=[k**n+sum((u[j]*k**(n-j) for j in u),R(0)),sum((h[ell]*k**(m-ell) for ell in range(m+1)),R(0))]+h[m+1:m+n-1]
    weights=[1]+list(range(2,n+1)); degrees=[n,m]+list(range(m+1,m+n-1)); W=(n-1)*(m-1)+1
    rows=monomials(weights,W); rowids={e:i for i,e in enumerate(rows)}
    cols=[(i,e) for i,d in enumerate(degrees) for e in monomials(weights,W-d)]
    entries={}
    for c,(i,e) in enumerate(cols):
        for a,b in gs[i].dict().items():
            entries[rowids[tuple(x+y for x,y in zip(a,e))],c]=b
    M=matrix(QQ,len(rows),len(cols),entries,sparse=True)
    rhs=vector(QQ,len(rows)); rhs[rowids[(W,)+(0,)*(n-1)]]=1
    sol=M.solve_right(rhs)
    cs=[R(0) for g in gs]
    for v,(i,e) in zip(sol,cols):
        if v: cs[i]+=v*R.monomial(*e)
    assert sum((a*b for a,b in zip(gs,cs)),R(0)) == k**W
    signal.alarm(0)
    return dict(n=n,m=m,variables=names,weights=weights,target_exponent=W,generators=list(map(str,gs)),cofactors=list(map(str,cs)),matrix_shape=[len(rows),len(cols)])

if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('--n',type=int,required=True); ap.add_argument('--m',type=int,required=True); ap.add_argument('--out',required=True); a=ap.parse_args()
    data=compile_case(a.n,a.m)
    with open(a.out,'w') as f: json.dump(data,f,indent=2)
    print(json.dumps(dict(n=a.n,m=a.m,matrix_shape=data['matrix_shape'],status='exact_certificate')))
