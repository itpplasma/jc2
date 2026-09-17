#!/usr/bin/env python3
"""Exact regression checks, not a universal JC2 proof.

Predictions frozen before execution:
1. The localized homogeneous bracket equals the independent ambient bracket.
2. Bottom common powers impose ceil(g/n) divisibility on their common factor.
3. Top cancellation can increase signed width but decreases the positive top sum.
4. The explicit rational end controls have bracket one and e=a(n-1)+delta>=2.
5. The native decoder has the stated three Jacobians, inverse field formulas,
   and a genuine collision; no Darboux pair on its surface is supplied.
6. Riemann--Hurwitz isolates d+s+2g-2 finite-end ramification excess.
7. The polynomial automorphism controls satisfy all four inverse identities.
8. The weight-zero row at w=0,1 has exactly the (1,-2) determinant contribution.

Two independent oracles are used where possible: ambient versus localized
Poisson brackets; original x,y differentiation versus surface formulas;
explicit branch substitution versus the differential-order formula.
"""
from __future__ import annotations
import hashlib
import json
import math
import platform
from pathlib import Path
import sympy as sp

q, w, r, x, y, t, rho, U, V = sp.symbols('q w r x y t rho U V')
T = w*(w-1)
counts: dict[str, int] = {}

def check(group: str, condition: bool) -> None:
    counts[group] = counts.get(group, 0) + 1
    if not bool(condition):
        raise AssertionError(f'{group}: assertion {counts[group]} failed')

def eq(group: str, a: sp.Expr, b: sp.Expr = sp.Integer(0)) -> None:
    check(group, sp.cancel(a-b) == 0)

def local_bracket(f: sp.Expr, g: sp.Expr, n: int) -> sp.Expr:
    return sp.expand(q**n*(sp.diff(f,q)*sp.diff(g,w)-sp.diff(f,w)*sp.diff(g,q)))

def ambient_bracket(f: sp.Expr, g: sp.Expr, n: int) -> sp.Expr:
    return sp.expand(q**n*(sp.diff(f,q)*sp.diff(g,w)-sp.diff(f,w)*sp.diff(g,q))
      +(2*w-1)*(sp.diff(f,q)*sp.diff(g,r)-sp.diff(f,r)*sp.diff(g,q))
      +n*r*q**(n-1)*(sp.diff(f,w)*sp.diff(g,r)-sp.diff(f,r)*sp.diff(g,w)))

def jac(f: sp.Expr, g: sp.Expr) -> sp.Expr:
    return sp.expand(sp.diff(f,x)*sp.diff(g,y)-sp.diff(f,y)*sp.diff(g,x))

def support(f: sp.Expr) -> dict[int, sp.Expr]:
    out: dict[int, sp.Expr] = {}
    for term in sp.Add.make_args(sp.expand(f)):
        power = term.as_powers_dict().get(q, sp.Integer(0))
        if not power.is_Integer:
            raise ValueError('Not an integer Laurent polynomial in q')
        k = int(power)
        out[k] = out.get(k, 0) + term/q**k
    return {k:sp.expand(v) for k,v in out.items() if sp.expand(v) != 0}

def in_surface(f: sp.Expr, n: int) -> bool:
    for k,h in support(f).items():
        if not h.is_polynomial(w):
            return False
        if k<0 and sp.rem(h,T**((-k+n-1)//n),w) != 0:
            return False
    return True

for n in (2,3,4):
    mons = [q**i*r**j*w**e for i in range(3) for j in range(2) for e in range(2)]
    for f in mons:
        for g in mons:
            native = ambient_bracket(f,g,n).subs(r,T/q**n)
            localized = local_bracket(f.subs(r,T/q**n),g.subs(r,T/q**n),n)
            eq('independent_bracket',native,localized)
    for k in range(-4,4):
        for ell in range(-4,4):
            h=(w+2)**2; h2=w**3+1
            eq('homogeneous_formula',local_bracket(q**k*h,q**ell*h2,n),
               q**(k+ell+n-1)*(k*h*sp.diff(h2,w)-ell*sp.diff(h,w)*h2))
    for g0 in range(1,9):
        for a in range(1,6):
            for c in range(1,6):
                if math.gcd(a,c)!=1: continue
                for mult in range(0,8):
                    original = a*mult >= (g0*a+n-1)//n and c*mult >= (g0*c+n-1)//n
                    reduced = mult >= (g0+n-1)//n
                    check('bottom_factor',original==reduced)

# An all-tail endpoint formula: independent coefficient extraction checks it.
for seed in range(1,5):
    fs={k:(w+seed+k*k)*T**max(0,(-k+1)//2) for k in range(-7,6)}
    gs={k:(w*w+seed*k+3)*T**max(0,(-k+1)//2) for k in range(-6,8)}
    f=sum(q**k*h for k,h in fs.items()); g=sum(q**k*h for k,h in gs.items())
    zero=support(local_bracket(f,g,2)).get(0,0)
    for j in (0,1):
        det=fs[1]*sp.cancel(gs[-2]/T)-sp.cancel(fs[-2]/T)*gs[1]
        eq('cross_row_endpoints',zero.subs(w,j),(sp.diff(T,w)*det).subs(w,j))

# All objects below are actual elements of B_2, but not asserted to be a Darboux pair.
f=q+T/q**2; g=q**3+T/q
newg=sp.expand(g-f**3)
for h in (f,g,newg): check('width_control',in_surface(h,2))
old=support(g); new=support(newg)
check('width_control',max(old)==3 and min(old)==-1)
check('width_control',max(new)==0 and min(new)==-6)
check('width_control',max(new)-min(new)>max(old)-min(old))
check('width_control',local_bracket(f,g,2)!=1)

for b in range(1,5):
    for m in range(1,5):
        R=w+2
        f=q**b*R+T/q**2
        g=3*f**m+q**(m*b-1)*(w+1)+T/q
        gp=sp.expand(g-3*f**m)
        check('top_cancellation',max(support(gp)) < max(support(g)))
        check('top_cancellation',in_surface(f,2) and in_surface(g,2) and in_surface(gp,2))

# Unbounded formulas are proved in the note; these are exact finite regressions.
for n in range(2,5):
    for b in range(1,5):
        for ell in range(1,5):
            h=math.gcd(b,ell); a=ell//h; delta=b//h
            M=b+ell*(n-1)
            f=q**b*(w-2)**ell
            g=q**(1-n-b)*(w-2)**(1-ell)/M
            eq('rational_end',local_bracket(f,g,n),1)
            sub={q:t**(-a),w:2+rho*t**delta}
            eq('rational_end',f.subs(sub, simultaneous=True),rho**ell)
            e=a*(n-1)+delta
            eq('rational_end',g.subs(sub, simultaneous=True),
               rho**(1-ell)*t**e/M)
            # W_p = W_rho / (ell*rho**(ell-1)), p=rho**ell.
            Wp=t**delta/(ell*rho**(ell-1))
            branchg=rho**(1-ell)*t**e/M
            eq('rational_end',sp.diff(branchg,t),a*t**(a*(n-1)-1)*Wp)
            check('rational_end',e>=2)
            check('rational_end',math.gcd(a,delta)==1)

# The imported one-shot rational control: divisibility with ramification >1.
for n in range(2,5):
    for b in range(1,5):
        f=q**b*w
        for m in range(1,4):
            g=f**m+q**(-(b+n-1))/sp.Integer(b+n-1)
            eq('imported_bridge_control',local_bracket(f,g,n),1)
            check('imported_bridge_control',not in_surface(g,n))
            eq('imported_bridge_control',g.subs({q:1/t,w:U*t**b},simultaneous=True),
               U**m+t**(b+n-1)/sp.Integer(b+n-1))

for n in range(2,6):
    s=1+x*y**n
    qq=y*s; ww=1-s**n
    rr=sum(sp.binomial(n,j)*x**j*y**(n*(j-1)) for j in range(1,n+1))
    eq('native_decoder',qq**n*rr,ww*(ww-1))
    eq('native_decoder',jac(qq,ww),n*qq**n)
    eq('native_decoder',jac(qq,rr),n*(2*ww-1))
    eq('native_decoder',jac(ww,rr),n*n*qq**(n-1)*rr)
    eq('native_decoder',qq/s,y)
    eq('native_decoder',(s-1)*s**n/qq**n,x)
    if n%2==0:
        for coord in (qq,ww,rr):
            eq('native_collision',coord.subs({x:-1,y:1}),coord.subs({x:-1,y:-1}))

D,S,gen=sp.symbols('D S gen', integer=True)
eq('riemann_hurwitz',2*gen-2+2*D-(D-S),2*gen-2+D+S)
for d in range(1,12):
    for s in range(1,d+1):
        for genus in range(4):
            excess=2*genus-2+d+s
            check('riemann_hurwitz',(excess==0)==(genus==0 and d==1 and s==1))
for d in range(2,10):
    eq('curve_control',sp.diff(t**d,t),d*t**(d-1))
    check('curve_control',d-1 == 2*0-2+d+1)

for d in range(1,5):
    for m in range(1,4):
        P=x+y**d; Q=y+P**m
        A=U-(V-U**m)**d; B=V-U**m
        eq('four_inverse_identities',jac(P,Q),1)
        eq('four_inverse_identities',A.subs({U:P,V:Q},simultaneous=True),x)
        eq('four_inverse_identities',B.subs({U:P,V:Q},simultaneous=True),y)
        eq('four_inverse_identities',P.subs({x:A,y:B},simultaneous=True),U)
        eq('four_inverse_identities',Q.subs({x:A,y:B},simultaneous=True),V)

result={
  'status':'PASS', 'terminal_status':'OPEN',
  'scope':'Exact regression evidence for symbolic notes; not universal JC2 and not independent mathematical review',
  'python':platform.python_version(), 'sympy':sp.__version__,
  'assertions':sum(counts.values()), 'groups':counts,
  'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
  'full_repository_gate':'NOT RUN: repository not locally mounted; shell GitHub DNS unavailable',
}
output=Path(__file__).resolve().parent.parent/'results.json'
output.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
