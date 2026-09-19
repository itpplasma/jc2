#!/usr/bin/env python3
"""All-mate-degree rational exactness for P=A(y)x^2+B(y)x+C(y).

Uses a proved denominator/numerator bound on the actual quadratic generic
function field.  This is NOT a bounded polynomial-Q search and NOT a
polynomial-descent certificate.  Positive outputs are verified in the original
ring.  Inconsistent linear systems return checked left-null certificates.
"""
from __future__ import annotations
from dataclasses import dataclass
import json
import sympy as sp

x,y,p=sp.symbols('x y p')
K=sp.QQ.frac_field(p)

def poly(f):
    return sp.Poly(sp.cancel(f),y,domain=K)

@dataclass
class Result:
    status: str
    square_part: sp.Expr
    squarefree_part: sp.Expr
    denominator: sp.Expr
    numerator_bound: int
    matrix: sp.Matrix | None = None
    rhs: sp.Matrix | None = None
    left_certificate: sp.Matrix | None = None
    odd_part: sp.Expr | None = None
    generic_primitive: sp.Expr | None = None
    source_primitive: sp.Expr | None = None


def solve(P: sp.Expr) -> Result:
    """Decide rational time over QQ(p) for a geometrically integral quadratic field.

    Raises ValueError for unsupported coefficient fields, nonquadratic input,
    or a degree-zero squarefree part (constant-field/geometric reducibility).
    """
    P=sp.Poly(sp.expand(P),x,y,domain=sp.QQ).as_expr()
    px=sp.Poly(P,x)
    if px.degree()!=2:
        raise ValueError('source must have exact degree two in x')
    A,B,C=[px.nth(i) for i in (2,1,0)]
    disc=poly(B**2-4*A*(C-p))
    lc, factors=disc.sqf_list()
    S=sp.Poly(1,y,domain=K)
    D=sp.Poly(lc,y,domain=K)
    for f,m in factors:
        S*=f**(m//2)
        D*=f**(m%2)
    assert S**2*D==disc
    assert D.gcd(D.diff()).degree()==0
    degree=D.degree()
    if degree<1:
        raise ValueError('generic quadratic field not geometrically integral')
    rad=S.sqf_part().monic()
    U=(S.exquo(rad)*rad.gcd(D)).monic()
    s,u=S.degree(),U.degree()
    infinity_bound=1-s-degree
    if degree%2==0:
        infinity_bound=max(infinity_bound,-degree//2)
    N=u+infinity_bound
    base=dict(square_part=S.as_expr(),squarefree_part=D.as_expr(),
              denominator=U.as_expr(),numerator_bound=int(N))
    if N<0:
        return Result(status='NO_RATIONAL_MATE_BY_POLE_BOUND',**base)
    cols=[]
    for j in range(N+1):
        V=sp.Poly(y**j,y,domain=K)
        # Clear S U^2 in D*(V/U)' + D'/2*(V/U)=1/S.
        cols.append(S*(D*(V.diff()*U-V*U.diff())+(D.diff()*V*U).mul_ground(sp.Rational(1,2))))
    target=U**2
    nr=max([target.degree()]+[c.degree() for c in cols if not c.is_zero])+1
    M=sp.Matrix([[c.nth(i) for c in cols] for i in range(nr)])
    rhs=sp.Matrix([target.nth(i) for i in range(nr)])
    solutions=sp.linsolve((M,rhs))
    if solutions==sp.EmptySet:
        certificate=None
        for ell in M.T.nullspace():
            value=sp.cancel((ell.T*rhs)[0])
            if value!=0:
                certificate=ell/value
                break
        assert certificate is not None
        assert all(sp.cancel(a)==0 for a in certificate.T*M)
        assert sp.cancel((certificate.T*rhs)[0]-1)==0
        return Result(status='NO_RATIONAL_MATE_BY_EXACT_LINEAR_CERTIFICATE',
                      matrix=M,rhs=rhs,left_certificate=certificate,**base)
    sol=next(iter(solutions))
    # A nontrivial rational homogeneous solution would square to const/D,
    # impossible for squarefree nonconstant D; the odd solution is unique.
    assert all(c.free_symbols <= {p} for c in sol)
    W=sp.Add(*(c*y**j for j,c in enumerate(sol)))
    odd=sp.cancel(W/U.as_expr())
    ode=sp.cancel(D.as_expr()*sp.diff(odd,y)+sp.diff(D.as_expr(),y)*odd/2-1/S.as_expr())
    assert ode==0
    Rgeneric=sp.cancel((2*A*x+B)/S.as_expr()*odd)
    Rsource=sp.cancel(Rgeneric.subs(p,P))
    assert sp.cancel(sp.diff(P,x)*sp.diff(Rsource,y)-sp.diff(P,y)*sp.diff(Rsource,x)-1)==0
    return Result(status='RATIONAL_MATE_FOUND_POLYNOMIAL_DESCENT_NOT_DECIDED',
                  matrix=M,rhs=rhs,odd_part=odd,generic_primitive=Rgeneric,
                  source_primitive=Rsource,**base)


def main():
    results=[]
    for P,expected in [
        (x*x+y,True),
        ((x+y*y)**2+y,True),
        (x*x+y**3,False),
        (x*x+y**4+y,False),
        (x+y*x*x,True),
        (y**4*x*x+2*y*x,False),
    ]:
        ans=solve(P)
        found=ans.source_primitive is not None
        assert found==expected,(P,ans)
        results.append({'P':str(P),'status':ans.status,'numerator_bound':ans.numerator_bound})
    # Independent comparison with the existing all-n,b smooth family proof.
    # Here the solver only sees the original polynomial, not its known ODE.
    family_count=0
    for n in range(1,4):
        for b in range(1,10):
            H=y**(n+1)*(x*y**b-1)
            P=sp.expand(H**2+2*y*(x*y**b-1))
            ans=solve(P)
            expected=(b%n==0 and (b//n)%2==1)
            assert (ans.source_primitive is not None)==expected,(n,b,ans.status)
            if expected:
                # Primitive may differ from the note's R_j by K(P).
                assert sp.cancel(sp.diff(P,x)*sp.diff(ans.source_primitive,y)
                     -sp.diff(P,y)*sp.diff(ans.source_primitive,x)-1)==0
            family_count+=1
    print(json.dumps({'status':'PASS exact generic-field solver regressions',
       'fixed_sources':results,'smooth_family_cases':family_count,
       'scope':'quadratic-in-x rational exactness only; polynomial descent and general RNS remain open'},indent=2))

if __name__=='__main__':
    main()
