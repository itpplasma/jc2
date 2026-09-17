#!/usr/bin/env python3
from __future__ import annotations
import json, hashlib, math, time
from pathlib import Path
import sympy as sp

START=time.perf_counter()
z,X,eps=sp.symbols("z X eps")
checks=[]

def ok(label, cond):
    c=bool(cond)
    checks.append((label,c))
    if not c:
        raise AssertionError(label)

def eq(label,a,b=0):
    ok(label, sp.expand(a-b)==0)

def coeff_vector(poly,var,n):
    p=sp.expand(poly)
    return sp.Matrix([p.coeff(var,i) for i in range(n)])

def rem(expr,B):
    return sp.expand(sp.rem(sp.expand(expr),sp.expand(B),z))

def quo(expr,B):
    q,r=sp.div(sp.expand(expr),sp.expand(B),z)
    assert sp.expand(r)==0 or True
    return sp.expand(q)

def unit_series_coeffs(c,a,n):
    A=[sp.Integer(1)]
    for r in range(1,n+1):
        val=0
        for i in range(1,min(r,len(c)-1)+1):
            val += (((a+1)*i-r)*c[i]*A[r-i])
        A.append(sp.factor(val/sp.Integer(r)))
    return A

def response_matrix(B,theta):
    B=sp.expand(B); d=sp.degree(B,z); Bp=sp.diff(B,z)
    cols=[]
    for k in range(1,d):
        u=z**k
        q=sp.div(sp.expand(Bp*u),B,z)[0]
        H=sp.expand(sp.diff(u,z)-theta/sp.Integer(d)*q)
        cols.append(H)
    return sp.Matrix([[c.coeff(z,i) for c in cols] for i in range(d-1)])

def toeplitz(B,theta):
    Bp=sp.Poly(sp.expand(B),z); d=Bp.degree(); bd=Bp.LC()
    c=[sp.Integer(1)]
    for r in range(1,d+1):
        c.append(sp.factor(Bp.coeff_monomial(z**(d-r))/bd))
    aa=theta/sp.Integer(d)
    ap=unit_series_coeffs(c,aa,d-2)
    am=unit_series_coeffs(c,-aa,d-2)
    n=d-1
    P=sp.zeros(n); W=sp.zeros(n)
    for i in range(n):
        for k in range(i,n):
            P[i,k]=ap[k-i]
            W[i,k]=am[k-i]
    return P,W

fixtures=[]
for d in range(2,7):
    B=z**d+sum(sp.Rational((i+2)*(d+1),i+1)*z**i for i in range(d))
    fixtures.append((f"d{d}",sp.expand(B)))
fixtures += [
    ("interior-zero", z**5+2*z**3-3*z+7),
    ("repeated-root-control",(z+1)**2*(z**2+z+2)),
]
for name,B in fixtures:
    d=sp.degree(B,z)
    if sp.gcd(B,sp.diff(B,z))!=1 and name!="repeated-root-control":
        raise AssertionError("unexpected non-coprime fixture")
    # P1 requires B' inverse; the repeated-root fixture tests only response identities.
    if sp.gcd(B,sp.diff(B,z))==1:
        I=sp.invert(sp.diff(B,z),B,z)
        for K in [d-1,d,d+2,2*d+1]:
            e=sum(sp.Rational(i+2,i+1)*z**i for i in range(K+1))
            u=rem(I*e,B)
            r=rem(sp.diff(B,z)*u,B)
            q, rr = sp.div(sp.expand(e-r),B,z)
            eq(f"{name} K{K} coordinate reconstruction",B*q+r,e)
            eq(f"{name} K{K} inverse u",rem(I*r,B),u)
            ok(f"{name} K{K} u cap",sp.degree(u,z)<d)
    for theta in [sp.Rational(1,2), sp.Rational(7,3)] + ([sp.Integer(1)] if d>1 else []):
        H=response_matrix(B,theta)
        P,W=toeplitz(B,theta)
        D=sp.diag(*[sp.Integer(k)-theta for k in range(1,d)])
        ok(f"{name} theta={theta} PW",sp.simplify(P*W-sp.eye(d-1))==sp.zeros(d-1))
        ok(f"{name} theta={theta} WP",sp.simplify(W*P-sp.eye(d-1))==sp.zeros(d-1))
        ok(f"{name} theta={theta} diagonalization",sp.simplify(H*P-P*D)==sp.zeros(d-1))
        eq(f"{name} theta={theta} determinant",sp.det(H),sp.prod(sp.Integer(k)-theta for k in range(1,d)))

# P2 direct source response from capped (q,u) coordinates.
for name,B in fixtures[:5]:
    d=sp.degree(B,z); Bp=sp.diff(B,z)
    M=sp.Integer(30); S=sp.Integer(11)
    for j in [1,4,11,13]:
        theta=sp.Rational(d*(S-j),M)
        u=sum(sp.Rational(i+1,i+2)*z**i for i in range(d))
        q=1+z+2*z**2
        r=rem(Bp*u,B)
        e=sp.expand(B*q+r)
        V=sp.expand((q-sp.div(Bp*u,B,z)[0])/M)
        direct=sp.expand(sp.diff(u,z)+(S-j)*V)
        H=sp.expand(sp.diff(u,z)-theta/sp.Integer(d)*sp.div(Bp*u,B,z)[0])
        eq(f"{name} row {j} capped response",direct,H+sp.Rational(S-j,M)*q)
        eq(f"{name} row {j} defect lift",Bp*u+M*B*V,e)

# P4 resonance arithmetic.
for m,n,D,E in [(2,3,1,1),(2,3,2,4),(3,4,1,3),(4,5,3,2),(5,7,2,5)]:
    M=m*n*D; S=(m+n)*D; d=(m*n-m-n)*E+1
    g=math.gcd(M,d); q0=M//g
    formula={(S-r*q0,(d//g)*r) for r in range(1,(S-1)//q0+1)}
    brute=set()
    for j in range(1,S+1):
        th=sp.Rational(d*(S-j),M)
        for k in range(1,d):
            if th==k: brute.add((j,k))
    ok(f"resonance arithmetic {m},{n},{D},{E}",formula==brute)
    ok(f"no j=S resonance {m},{n},{D},{E}",all(j<S for j,k in brute))

# P5 dual-number determinant keeps its nilpotent factor.
for d in range(2,7):
    B=z**d+2*z**(d-1)+3*z+1
    for k in range(1,d):
        th=sp.Integer(k)+eps
        H=response_matrix(B,th)
        det=sp.expand(sp.det(H))
        det_dual=sp.expand(det.coeff(eps,0)+eps*det.coeff(eps,1))
        expected=sp.expand(sp.prod(sp.Integer(r)-th for r in range(1,d)))
        expected_dual=sp.expand(expected.coeff(eps,0)+eps*expected.coeff(eps,1))
        eq(f"dual determinant d={d} k={k}",det_dual,expected_dual)
        ok(f"dual determinant nonzero nilpotent d={d} k={k}",
           det_dual.coeff(eps,0)==0 and det_dual.coeff(eps,1)!=0)

# P6 literal graph elimination with tail/mark equations.  `r` models a
# resonant coordinate: the nonresonant source graph eliminates only `a`.
a,r,x,y=sp.symbols("a r x y")
E=2*a+x
tail=a**2-y
mark=r*x-y
later=a*y+x
G=sp.groebner([E,tail,mark,later],a,r,x,y,order="lex",domain=sp.QQ)
elim=[sp.expand(p.as_expr()) for p in G.polys if not p.as_expr().has(a)]
sub={a:-x/sp.Integer(2)}
Gt=sp.groebner([sp.expand(tail.subs(sub)),sp.expand(mark.subs(sub)),sp.expand(later.subs(sub))],
               r,x,y,order="lex",domain=sp.QQ)
Gelim=sp.groebner(elim,r,x,y,order="lex",domain=sp.QQ)
ok("graph elimination preserves marked ideal", [p.monic().as_expr() for p in Gelim.polys]==[p.monic().as_expr() for p in Gt.polys])
ok("resonant coordinate retained", any(p.as_expr().has(r) for p in Gt.polys))

summary={"status":"PASS","passed":len(checks),"failed":0,"seconds":round(time.perf_counter()-START,3),
         "scope":"exact capped-response regressions; not universal H9/H10",
         "checks":[{"label":l,"pass":v} for l,v in checks]}
Path(__file__).with_name("capped-normal-form-results.json").write_text(json.dumps(summary,indent=2)+"\n")
print(f"TOTAL {len(checks)} PASS, 0 FAIL; {summary['seconds']} seconds")
