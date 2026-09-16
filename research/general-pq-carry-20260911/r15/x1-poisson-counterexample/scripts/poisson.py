"""Exact normal-form Poisson algebra for q^n r = w(w-1)."""
from __future__ import annotations
import sympy as s
q,r,w=s.symbols('q r w')

def nf(expr: s.Expr,n: int) -> s.Expr:
    if not isinstance(n,int) or n<2: raise ValueError('n must be an integer >=2')
    return s.rem(s.Poly(s.expand(expr),w),s.Poly(w*w-w-q**n*r,w)).as_expr().expand()

def bracket(f: s.Expr,g: s.Expr,n: int) -> s.Expr:
    return nf((2*w-1)*(s.diff(f,q)*s.diff(g,r)-s.diff(f,r)*s.diff(g,q))
       +q**n*(s.diff(f,q)*s.diff(g,w)-s.diff(f,w)*s.diff(g,q))
       +n*r*q**(n-1)*(s.diff(f,w)*s.diff(g,r)-s.diff(f,r)*s.diff(g,w)),n)

def native(n: int):
    x,y=s.symbols('x y'); D=1+x**n*y
    rr=sum(s.binomial(n,j)*x**(n*(j-1))*y**j for j in range(1,n+1))
    return x,y,{q:x*D,w:D**n,r:rr}

def jacobian(f: s.Expr,g: s.Expr,x,y) -> s.Expr:
    return s.expand(s.diff(f,x)*s.diff(g,y)-s.diff(f,y)*s.diff(g,x))

def validate_rational_candidate(f: s.Expr,g: s.Expr,n: int) -> dict:
    """All tests are literal QQ polynomial identities, not sample-point tests."""
    if n%2: raise ValueError('the stated two-point validator requires even n')
    f=nf(s.Poly(f,q,r,w,domain=s.QQ).as_expr(),n)
    g=nf(s.Poly(g,q,r,w,domain=s.QQ).as_expr(),n)
    h=bracket(f,g,n)
    x,y,sub=native(n)
    P=s.Poly(s.expand(f.subs(sub,simultaneous=True)/n),x,y,domain=s.QQ).as_expr()
    Q=s.Poly(s.expand(g.subs(sub,simultaneous=True)),x,y,domain=s.QQ).as_expr()
    J=jacobian(P,Q,x,y)
    points=[{x:1,y:0},{x:-1,y:-2}]
    collision=all(s.expand(v.subs(points[0])-v.subs(points[1]))==0 for v in (P,Q))
    return {'accepted':h==1 and J==1 and collision,'bracket':str(h),
            'native_jacobian':str(J),'collision':collision,'P':str(P),'Q':str(Q)}
