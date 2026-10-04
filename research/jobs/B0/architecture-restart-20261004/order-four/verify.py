#!/usr/bin/env python3
"""Exact checks for a fourth-order obstruction; never a JC2 proof certificate."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import sympy as s

x,y,t=s.symbols('x y t')

def jac(a,b):
    return s.expand(s.diff(a,x)*s.diff(b,y)-s.diff(a,y)*s.diff(b,x))

def div(a,b):
    return s.expand(s.diff(a,x)+s.diff(b,y))

def compose(f,g):
    return tuple(s.expand(h.subs({x:g[0],y:g[1]}, simultaneous=True)) for h in f)

def linear_obstruction(m):
    """Independent full homogeneous coefficient solve, not selected coefficients."""
    k=2*m-1
    av=s.symbols(f'a0:{k+1}')
    bv=s.symbols(f'b0:{k+1}')
    A=sum(av[i]*x**(k-i)*y**i for i in range(k+1))
    B=sum(bv[i]*x**(k-i)*y**i for i in range(k+1))
    U,V=x**m,-m*x**(m-1)*y
    equations=s.Poly(div(A,B)+jac(U,V),x,y).coeffs()
    equations+=s.Poly(jac(U,B)+jac(A,V),x,y).coeffs()
    matrix,rhs=s.linear_eq_to_matrix(equations,av+bv)
    solutions=s.linsolve((matrix,rhs),av+bv)
    if solutions is s.EmptySet:
        raise AssertionError('An advertised third-order witness disappeared')
    sol=next(iter(solutions))
    obstruction=s.Poly(jac(A,B),x,y).coeff_monomial(x**(4*m-4))
    value=s.factor(obstruction.subs(dict(zip(av+bv,sol)),simultaneous=True))
    assert value == s.Rational(m**4,4)
    free=set().union(*(e.free_symbols for e in sol))
    return dict(m=m,budget=k,rank=matrix.rank(),unknowns=len(av+bv),
                free_parameters=len(free),forced_order4_coefficient=str(value))

def run():
    checks=[]
    def require(ok,label):
        if not bool(ok):
            raise AssertionError(label)
        checks.append(label)
    witnesses=[]
    for m in range(2,9):
        k=2*m-1
        A=s.Rational(m*m,2*k)*x**k
        B=s.Rational(m*m,2)*x**(k-1)*y
        P=x+t*x**m+t*t*A
        Q=y-m*t*x**(m-1)*y+t*t*B
        det=jac(P,Q)
        require(s.expand(det-1-s.Rational(m**4,4)*t**4*x**(4*m-4))==0,f'm={m}: full determinant witness')
        for order in range(1,4):
            require(s.Poly(det-1,t).coeff_monomial(t**order)==0,f'm={m}: coefficient {order}')
        witnesses.append(linear_obstruction(m))
        require(True,f'm={m}: independent complete linear system')
    # Symbolic, all-m projection certificate (k=2m-1 substituted explicitly).
    m=s.symbols('m',integer=True,positive=True)
    a0,a1,b0,b1,b2=s.symbols('a0 a1 b0 b1 b2')
    k=2*m-1
    equations=[k*a0+b1-m*m,b1-k*a0,(k-1)*a1+2*b2,2*b2+(m-k)*a1]
    sol=s.solve(equations,[a0,b1,a1,b2],dict=True)[0]
    require(s.factor((k*(a0*b1-a1*b0)).subs(sol)-m**4/4)==0,'all-m forced coefficient certificate')
    # Exact polynomial automorphisms with a RAMIFIED parameter: no false extension
    # of the fixed-budget obstruction to a larger degree cap or time reparametrization.
    positive=[]
    for m in range(2,5):
        L=x+t*y+t*t*x**m
        P=x+t*t*L**m
        Q=y+t*x**m-t*L**m
        require(jac(P,Q)==1,f'm={m}: two-shear direct determinant')
        require(s.expand(P+t*Q-L)==0,f'm={m}: preserved second shear coordinate')
        require(s.expand(P-t*t*(P+t*Q)**m-x)==0,f'm={m}: inverse first coordinate')
        require(s.expand(Q+t*(P+t*Q)**m-t*x**m-y)==0,f'm={m}: inverse second coordinate')
        # Reverse composition using its preserved linear form before expansion.
        W=x+t*y
        U=x-t*t*W**m
        V=y+t*W**m-t*U**m
        require(s.expand(U+t*V+t*t*U**m-W)==0,f'm={m}: reverse linear form')
        require(s.expand(U+t*t*W**m-x)==0,f'm={m}: reverse first coordinate')
        require(s.expand(V+t*U**m-t*W**m-y)==0,f'm={m}: reverse second coordinate')
        Pj=s.Poly(s.expand(P-x),t)
        Qj=s.Poly(s.expand(Q-y),t)
        require(Pj.coeff_monomial(t)==Qj.coeff_monomial(t)==0,f'm={m}: no order-one tangent')
        require(Pj.coeff_monomial(t*t)==x**m,f'm={m}: ramified first tangent')
        require(Qj.coeff_monomial(t*t)==-m*x**(m-1)*y,f'm={m}: ramified second tangent')
        deg=max(s.Poly(s.expand(h),x,y).total_degree() for h in (P,Q))
        require(deg==m*m,f'm={m}: exact larger source degree')
        positive.append(dict(m=m,source_degree=deg,first_parameter_order=2))
    # Vandermonde decomposition: the elementary first-order polynomial integration.
    for n in range(1,7):
        coeff=s.Matrix([s.Rational((-1)**i*(i+2),i+1) for i in range(n+1)])
        matrix=s.Matrix([[s.binomial(n,i)*j**i for j in range(n+1)] for i in range(n+1)])
        weights=matrix.inv()*coeff
        H=sum(coeff[i]*x**(n-i)*y**i for i in range(n+1))
        reconstructed=sum(weights[j]*(x+j*y)**n for j in range(n+1))
        require(s.expand(reconstructed-H)==0,f'n={n}: full Vandermonde reconstruction')
        for j in range(n+1):
            ell=x+j*y
            a=n*weights[j]
            F=(x-t*a*j*ell**(n-1),y+t*a*ell**(n-1))
            require(s.expand(F[0]+j*F[1]-ell)==0,f'n={n},j={j}: shear coordinate')
            require(jac(*F)==1,f'n={n},j={j}: shear Jacobian')
    # A first-order (not ramified) polynomial integration of the m=2 tangent.
    Ks=[-(x+y)**3/6,(x-y)**3/6,y**3/3]
    fields=[(-s.diff(K,y),s.diff(K,x)) for K in Ks]
    require(s.expand(sum(H[0] for H in fields)-x*x)==0,'three shears: first tangent x^2')
    require(s.expand(sum(H[1] for H in fields)+2*x*y)==0,'three shears: second tangent -2xy')
    F=(x,y)
    for H in fields:
        F=compose((x+t*H[0],y+t*H[1]),F)
    require(jac(*F)==1,'three shears: exact composed Jacobian')
    require(max(s.Poly(h,x,y).total_degree() for h in F)==8,'three shears: source degree eight')
    require(s.expand(s.diff(F[0],t).subs(t,0)-x*x)==0,'three shears: true order-one first derivative')
    require(s.expand(s.diff(F[1],t).subs(t,0)+2*x*y)==0,'three shears: true order-one second derivative')
    # Canonical bounded scaling family on an actual normalized automorphism.
    P=x+y*y
    Q=y+P*P
    scale=tuple(s.expand(h.subs({x:t*x,y:t*y},simultaneous=True)/t) for h in (P,Q))
    require(jac(*scale)==1,'scaling: determinant remains one')
    require(tuple(h.subs(t,0) for h in scale)==(x,y),'scaling: identity special fibre')
    require(all(s.expand(h.subs(t,1)-g)==0 for h,g in zip(scale,(P,Q))),'scaling: original pair at one')
    require(max(s.Poly(h,x,y).total_degree() for h in scale)==4,'scaling: original degree retained')
    # Deliberately forgetting the degree budget would falsely admit this example.
    m=3
    P=x+t*x**m+s.Rational(m*m,2*(2*m-1))*t*t*x**(2*m-1)
    Q=y-m*t*x**(m-1)*y+s.Rational(m*m,2)*t*t*x**(2*m-2)*y
    require(jac(P,Q)!=1,'mutation: third-order pass is not exact Keller')
    return dict(status='PASS',total_checks=len(checks),checks=checks,
                full_coefficient_oracles=witnesses,ramified_parameter_controls=positive,
                independent_mathematical_review='NOT RUN',jc2_completed=False)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,default=Path(__file__).with_name('checks.json'))
    args=parser.parse_args()
    result=run()
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(status=result['status'],checks=result['total_checks'])))
