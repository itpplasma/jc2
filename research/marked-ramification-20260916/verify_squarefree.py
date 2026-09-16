#!/usr/bin/env python3
"""Independent exact coefficient and valuation checks; no root approximations."""
from pathlib import Path
import hashlib, json
import sympy as s
R,a,b,b1,b2,b3,b4,c1,c2,c3,gamma,t=s.symbols('R a b b1 b2 b3 b4 c1 c2 c3 gamma t')
checks=0

def ck(expr):
    global checks
    assert s.expand(expr)==0, s.factor(expr)
    checks+=1

def cut(f,n):
    return s.Poly(s.expand(f),t).slice(0,n+1).as_expr()

# Sparse truncated-series operations avoid cancellation through numerical roots.
def mul(f,g,n): return cut(f*g,n)
def power(f,k,n):
    out=s.Integer(1)
    for _ in range(k): out=mul(out,f,n)
    return out

def inverse_unit(f,n):
    d=1-f; out=s.Integer(1); p=s.Integer(1)
    for _ in range(1,n+1):
        p=mul(p,d,n); out+=p
    return cut(out,n)

# h=t*A, t=1/H. Solve the actual implicit F=H^2 to order six.
h=s.Integer(1)
bs=[b1,b2,b3,b4]
for order in range(2,7):
    inv=inverse_unit(h-a*t,6)
    B=b
    for j,bj in enumerate(bs,1):
        B+=R**j*bj*mul(t**j,power(inv,j,6),6)
    residual=cut(h*h+t*t*B-1,6)
    hn=-s.expand(residual).coeff(t,order)/2
    h=cut(h+hn*t**order,6)
inv=inverse_unit(h-a*t,6)
B=b+sum(R**j*bj*mul(t**j,power(inv,j,6),6) for j,bj in enumerate(bs,1))
C=sum(R**j*cj*mul(t**j,power(inv,j,6),6) for j,cj in enumerate([c1,c2,c3],1))
ck(cut(h*h+t*t*B-1,6))
# Multiply G by t^3 before truncation; this independently retains all cancellations.
scaledG=cut(power(h,3,6)+s.Rational(3,2)*mul(t*t*h,B,6)+t**3*C,6)
g1,g2,g3=[s.expand(scaledG).coeff(t,j+3) for j in [1,2,3]]
ck(g1-(R*c1-3*b*b/8))
ck(g2-(a*R*c1+R*R*c2-3*b*R*b1/4))
K=a*c2+R*c3-s.Rational(3,8)*b1*b1-s.Rational(3,4)*b*b2
ck(g3-(b**3-3*gamma*b)/16-R**2*K-a*g2-b*(g1+3*gamma/8)/2)

# Independent valuation calibrations, retaining extra multiplicity and zero K.
u=s.symbols('u')
def order(f):
    f=s.Poly(s.expand(f),u)
    return s.oo if f.is_zero else min(k[0] for k in f.as_dict())
for m in range(2,13):
    for extra in range(3):
        rr=u**m*(1+u)
        bb=1+u**(m+extra)*(2+u)
        for kk in [s.Integer(0),s.Integer(1),1+u+u*u]:
            gg=(bb**3-3*bb)/16+rr**2*kk
            assert order(s.diff(gg,u))>=2*m-1
            assert order(rr)==m and 2*m-1>m
            checks+=2

q,w=s.symbols('q w')
def bracket(f,g):
    return s.cancel(q*q*(s.diff(f,q)*s.diff(g,w)-s.diff(f,w)*s.diff(g,q)))
rr=3*w*w/2
F=q*q*rr*rr-2*w
G=q**3*rr**3-3*q*w*rr+1/q
ck(bracket(F,G)+2)
assert s.degree(s.gcd(rr,s.diff(rr,w)),w)==1
checks+=1
# The failed surface membership is exact for any nonconstant T; exhibit both producers.
for T in [w*(w-1),w*(w*w+s.Rational(4,9))]:
    ck(s.rem(s.Poly(1,w),s.Poly(T,w)).as_expr()-1)

for N in range(1,13):
    D=s.chebyshevt(N,2*w-1)
    rr=s.diff(D,w)
    ck(D*D-1-w*(w-1)*rr*rr/(N*N))
    assert s.degree(s.gcd(rr,s.diff(rr,w)),w)==0
    checks+=1

print(json.dumps({'status':'PASS','assertions':checks,'sympy':s.__version__,
 'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'scope':'Exact coefficient identities and falsifiers; universal closure is proved in note 03'},indent=2))
