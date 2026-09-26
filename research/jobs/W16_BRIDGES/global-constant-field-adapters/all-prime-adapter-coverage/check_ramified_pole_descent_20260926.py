#!/usr/bin/env python3
"""Exact falsifiers for the universal pole reduction. NOT a proof or review.

Python 3 + SymPy. No randomness, floats, network or hidden source-degree cutoff.
Universal bounds are proved in the Markdown; finite checks only attack identities.
"""
from __future__ import annotations
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
import sympy as sp

u, z, x, y, A, B, C, D = sp.symbols('u z x y A B C D')
checks: list[str] = []

def check(name: str, condition: bool) -> None:
    if not bool(condition):
        raise AssertionError(name)
    checks.append(name)

def order(f):
    f = sp.expand(f)
    if f == 0:
        return sp.oo
    return min(int(t.as_powers_dict().get(u, 0)) for t in sp.Add.make_args(f))

def leading(f):
    return sp.expand(f).coeff(u, order(f))

def jac(f, g):
    return sp.expand(sp.diff(f, x)*sp.diff(g, y)-sp.diff(f, y)*sp.diff(g, x))

def pull(f, q, e, phi):
    return sp.expand(f.subs({x:u**(-q), y:phi+u**(q+e)*z}, simultaneous=True))

def tower(q: int, e: int, exponents: list[int]):
    n=q+e; current=q; K=0
    for m in sorted(set(exponents)):
        if m >= n:
            raise ValueError('Fixed exponents must precede the generic exponent')
        new=gcd(current, m)
        K+=(current-new)*m
        current=new
    g=current
    return g, K, g*n+K

# Independent root-of-unity orbit oracle: first separation of each DISTINCT
# conjugate, rather than the gcd-tower formula. No floating-point roots used.
for q in range(1, 13):
    for e in range(1, 7):
        n=q+e
        for r in (1,2,3,5,7,10):
            patterns=[[-r],[-r,n-1],[-r,-r+1,n-2],[-r,0,1,n-1]]
            for j, ms in enumerate(patterns):
                ms=sorted(set(ms))
                g,K,Sigma=tower(q,e,ms)
                orbit_degree=q//g
                separate=[]
                for k in range(1,orbit_degree):
                    separate.append(next(m for m in ms if (k*m)%q != 0))
                sigma_oracle=n+sum(separate)
                check(f'orbit-tower-{q}-{e}-{r}-{j}',g*sigma_oracle==Sigma)
                d=gcd(q,r)
                bound=-(q-d)*r+(d-g)*(n-1)+g*n
                check(f'tower-budget-{q}-{e}-{r}-{j}',Sigma<=bound)

# Hand-reconstructible key forms: one negative, one zero, and two positive
# last values, including a last key form OUTSIDE the source polynomial ring.
examples=[
    (4,2,-u**-6-u**5, (y*y-x**3)**2+4*x**-1*y, -1),
    (2,1,u**-3, y*y-x**3, 0),
    (4,3,-u**-6+u**6, y*y-x**3+2, 1),
    (2,3,u**-3+u**4, y*y-x**3-2*x**-2*y, 2),
]
for i,(q,e,phi,key,expected) in enumerate(examples):
    f=pull(key,q,e,phi)
    ms=[int(t.as_powers_dict().get(u,0)) for t in sp.Add.make_args(phi)]
    g,K,Sigma=tower(q,e,ms)
    check(f'key-value-{i}',order(f)==expected and g*expected==Sigma)
    check(f'key-affine-residue-{i}',sp.degree(leading(f),z)==1)
check('nonpolynomial-key-is-not-source-polynomial',
      not examples[-1][3].is_polynomial(x,y))
check('positive-value-source-control',order(pull(y*y-x**3,2,3,u**-3+u**4))==1)

# Symbolic COMPLETE e=2 terminal family and independent Laurent expansion.
phi=A*u**-3+B*u**-1+C*u+D*u**3
H=y*y-(A*A*x**3+2*A*B*x*x+(B*B+2*A*C)*x+2*A*D+2*B*C)
Hp=pull(H,2,2,phi)
check('e2-full-symbolic-leading',order(Hp)==1 and leading(Hp)==2*A*z)
check('e2-chart-determinant',sp.expand(sp.diff(u**-2,u)*sp.diff(phi+u**4*z,z)+2*u)==0)
check('e2-H-monic',sp.Poly(H,y).LC()==1 and sp.degree(H,y)==2)
check('e2-source-x-outside',order(u**-2)<0)
Hnum=H.subs({A:2,B:-1,C:3,D:1})
phinum=phi.subs({A:2,B:-1,C:3,D:1})
# Each test retains ties in the predicted valuation, using powers of a
# transcendental residue to check the absence of leading cancellation.
normal_forms=[
    Hnum, x*Hnum**2+y*Hnum**3, x**2*Hnum**4-2*x*y*Hnum**5,
    1+Hnum+x*Hnum**2+y*Hnum**3,
    x*Hnum**3+y*Hnum**4+3*Hnum,
]
expected_orders=[1,0,0,0,1]
for i,(f,expected) in enumerate(zip(normal_forms,expected_orders)):
    check(f'e2-normal-form-ties-{i}',order(pull(f,2,2,phinum))==expected)
    c0 = 1 if i == 3 else 0
    check(f'e2-constant-mod-H-{i}',sp.rem(sp.Poly(f-c0,y),sp.Poly(Hnum,y)).as_expr()==0)
check('e2-pair-J-divisible',sp.rem(sp.Poly(jac(H,x*H**2),y),sp.Poly(H,y)).as_expr()==0)
# Deliberately restore the forbidden beta_e term: the claimed affine leading
# residue is then false, so this mutation must not pass the e=2 certificate.
check('mutated-residue-rejected',order(pull(H,2,2,phi+u**2))==-1)

# Fraction arithmetic formal reversion for the general-r pivot, independent
# of differentiation of rational functions. u=v*Z(v), leading coefficient 1.
def multiply(a, b, N):
    out=[F(0)]*(N+1)
    for i,aa in enumerate(a):
        if not aa: continue
        for j,bb in enumerate(b[:N+1-i]):
            if bb: out[i+j]+=aa*bb
    return out

def power(a, k, N):
    out=[F(1)]+[F(0)]*N
    for _ in range(k): out=multiply(out,a,N)
    return out

def reciprocal(a,N):
    if a[0] != 1: raise ValueError('Unit series with constant 1 required')
    b=[F(1)]+[F(0)]*N
    for n in range(1,N+1): b[n]=-sum(a[j]*b[n-j] for j in range(1,n+1))
    return b

def invert_pivot(q,r,e,coeffs,cvalue):
    N=q+r+e
    Z=[F(1)]+[F(0)]*N
    terms=dict(coeffs)
    terms[N]=terms.get(N,F(0))+F(cvalue)
    # Implicit equation Z^r=1+sum h_j v^j Z^j+c v^N Z^N.
    for k in range(1,N+1):
        rhs=sum(h*power(Z,j,N)[k-j] for j,h in terms.items() if j<=k)
        old=power(Z,r,N)[k]
        Z[k]=(rhs-old)/r
    return power(reciprocal(Z,N),q,N)

for q,r,e in ((5,2,2),(2,3,2),(3,4,3),(4,3,2),(1,3,2),(3,1,4)):
    N=q+r+e
    # Finite genuinely mixed prefix; the generic term enters exactly at N.
    coeffs={1:F(2),3:F(-1)}
    runs=[invert_pivot(q,r,e,coeffs,c) for c in (0,1,2,3)]
    check(f'pivot-constant-prefix-{q}-{r}-{e}',all(v[:N]==runs[0][:N] for v in runs))
    check(f'pivot-affine-slope-{q}-{r}-{e}',
          all(runs[c][N]-runs[0][N]==-F(q,r)*c for c in (1,2,3)))
    check(f'pivot-new-determinant-{q}-{r}-{e}',
          sp.expand(sp.diff(u**-r,u)*sp.diff(u**(r+e)*z,z)+r*u**(e-1))==0)

# Actual polynomial source swaps/shears on one fixed Laurent chart.
q,e=2,3; yy=-u**3+u**5*z
X=y+x**3+x; Y=x
old=(order(pull(X,q,e,-u**3)),order(pull(Y,q,e,-u**3)))
check('initial-swapped-poles',old==(-6,-2))
check('swap-source-automorphism',jac(X,Y)==-1)
records=[(8,6),(8,2),(4,2),(2,2)]
check('lex-measure-strict',all(records[i+1]<records[i] for i in range(len(records)-1)))
Y1=sp.expand(X-Y**3);Y2=sp.expand(Y1-Y)
check('first-exact-shear-poles',order(pull(Y1,q,e,-u**3))==-2)
check('second-exact-shear-terminal',Y2==y and order(pull(Y2,q,e,-u**3))==3)

# Enumerate ONLY the finite range already implied by the proved bounds, to
# attack arithmetic end cases. This is not an increasing source-degree search.
terminal_sets={}
for e in range(2,13):
    pairs=[]
    for q in range(2,2*e):
        for r in range(q+1,3*e):
            d=gcd(q,r);a=q//d;b=r//d
            if a>=2 and b>=2 and d*(a*b-a-b)<e:
                pairs.append([q,r])
                check(f'terminal-inequality-{e}-{q}-{r}',q<2*e and r<3*e and q+e+r<6*e)
    terminal_sets[str(e)]=pairs
check('entire-e2-terminal-set',terminal_sets['2']==[[2,3]])

# Critical survivor control: reaching the regular-coordinate terminal is
# NOT a Keller contradiction. Its members have the wrong full determinant.
P0=x**3*y+x;Q0=y
check('regular-terminal-memberships',pull(P0,1,2,-u**2)==z and order(pull(Q0,1,2,-u**2))>=0)
check('regular-terminal-not-Keller',jac(P0,Q0)==1+3*x*x*y)
check('positive-Keller-outside-chart',jac(x,y)==1 and order(pull(x,1,2,-u**2))<0)

report={
    'status':'PASS','assertions':len(checks),'sympy':sp.__version__,
    'scope':'Finite exact falsifiers/corroborations only; NOT a universal proof or independent review.',
    'checks':checks,'arithmetic_terminal_sets':terminal_sets,
}
Path(__file__).with_suffix('.checks.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k not in ('checks','arithmetic_terminal_sets')},indent=2))
