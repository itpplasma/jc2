"""Exact QQ linear ansatz; no degree-completeness claim. Run with infra Python."""
import sympy as s
import json,time
from pathlib import Path
x,y=s.symbols('x y'); out=Path(__file__).parent
J=lambda a,b:s.diff(a,x)*s.diff(b,y)-s.diff(a,y)*s.diff(b,x)
def solve(A,H,degree,label,beta=-1):
    start=time.time(); B=s.expand(A*H+beta); W=s.expand(B-A)
    mons=[x**i*y**(d-i) for d in range(1,degree+1) for i in range(d+1)]
    rhs=s.Poly(A*B*W,x,y); images=[s.Poly(s.expand(B*J(m,A)-A*J(m,B)),x,y) for m in mons]
    support=sorted(set(rhs.monoms()).union(*(set(p.monoms()) for p in images)))
    M=s.polys.matrices.DomainMatrix.from_Matrix(s.Matrix([[p.coeff_monomial(k) for p in images]+[rhs.coeff_monomial(k)] for k in support])).convert_to(s.QQ)
    R,piv=M.rref(); n=len(mons)
    result=dict(label=label,A=str(A),H=str(H),B=str(B),degree=degree,shape=M.shape,consistent=n not in piv)
    if n not in piv:
        rr=R.to_Matrix(); free=[j for j in range(n) if j not in piv]; pars=s.symbols('q:'+str(len(free))); vals=[s.Integer(0)]*n
        for j,q in zip(free,pars): vals[j]=q
        for i,j in enumerate(piv): vals[j]=rr[i,n]-sum(rr[i,k]*vals[k] for k in free)
        u=s.expand(sum(m*v for m,v in zip(mons,vals)))
        assert s.expand(B*J(u,A)-A*J(u,B)-A*B*W)==0
        result.update(u=str(u),free_parameters=len(free))
        if not free:
            G=s.groebner([s.diff(u,x),s.diff(u,y)],x,y);result['gradient_basis']=[str(p.as_expr()) for p in G.polys];result['nonsingular']=G.contains(s.Integer(1))
    result['seconds']=round(time.time()-start,3)
    print(json.dumps(result),flush=True);return result
# Independent behavioral oracles: a known exact positive and its altered RHS.
A=x;H=x*y;u=x*y+x*x*y-x**3*y*y;B=A*H-1
assert s.expand(B*J(u,A)-A*J(u,B)-A*B*(B-A))==0
assert s.expand(B*J(u+x,A)-A*J(u+x,B)-A*B*(B-A))!=0
families=[(x,x*y,6,'coordinate-positive')]
for A in [x*y-1,x*x*y-1,x*y*(x*y-1),x*x+y*y-1,x*y-1+x*x*y]:
    for H in [x,y,x+y,x*y,x*x*y,1+x*y]:families.append((A,H,8,'noncoordinate'))
for k in [1,2,-1,-2]:
    beta=x**k if k>0 else y**(-k)
    for H in [0,1,x,y,x*y,x+y,x*x*y,1+x*y]:
        families.append((x*y-1,H,10,'nonconstant-unit',beta))
results=[solve(*args) for args in families]
(out/'results.json').write_text(json.dumps(results,indent=2)+'\n')
