import json, pathlib, sys
from sage.all import QQ, PolynomialRing, binomial, gcd

path=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else pathlib.Path(__file__).with_name('certificates.json')
cases=json.loads(path.read_text())
if isinstance(cases,dict): cases=[cases]
for case in cases:
    n,m=case['n'],case['m']; assert gcd(n,m)==1
    names=['k']+['u%d'%j for j in range(2,n+1)]
    assert case['variables']==names
    R=PolynomialRing(QQ,names); k=R.gen(0)
    T=PolynomialRing(R,'z'); z=T.gen(); U=sum((R.gen(j-1)*z**j for j in range(2,n+1)),T(0))
    L=m+n-2
    expansion=sum((binomial(QQ(m)/n,r)*U**r for r in range(L//2+1)),T(0))
    gs=[k**n+sum((R.gen(j-1)*k**(n-j) for j in range(2,n+1)),R(0)),sum((expansion[ell]*k**(m-ell) for ell in range(m+1)),R(0))]+[expansion[ell] for ell in range(m+1,m+n-1)]
    assert len(gs)==n
    assert gs==[R(s) for s in case['generators']]
    W=(n-1)*(m-1)+1; assert W==case['target_exponent']
    weights=[1]+list(range(2,n+1)); assert weights==case['weights']
    degrees=[n,m]+list(range(m+1,m+n-1))
    cs=[R(s) for s in case['cofactors']]; assert len(cs)==n
    for g,c,d in zip(gs,cs,degrees):
        assert all(sum(a*b for a,b in zip(e,weights))==d for e in g.dict())
        assert all(sum(a*b for a,b in zip(e,weights))==W-d for e in c.dict())
    assert sum((g*c for g,c in zip(gs,cs)),R(0))==k**W
    print('PASS n=%d m=%d target=k^%d independent_binomial_identity cofactor_terms=%s'%(n,m,W,[len(c.dict()) for c in cs]))
