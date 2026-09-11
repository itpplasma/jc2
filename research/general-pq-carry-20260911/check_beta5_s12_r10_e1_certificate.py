#!/usr/bin/env python3
"""Exact replay for beta=5,s=12,r=10 zero-root normalized Cantor e=1."""
import sympy as sp


t=sp.symbols("t")
b,c,u,p15=sp.symbols("b c u p15", nonzero=True)
X,Y,Z=sp.symbols("X Y Z")
k=sp.symbols("k0:8")

# Constant normalizations a=1,c5=1.
V0=t**3+b*t**2+c*t
lam=-2*b
f=t**6+t
U=sp.factor((f-V0**2)/(lam*t))
assert sp.Poly(U,t)==sp.Poly(
    t**4+(b**2+2*c)/(2*b)*t**3+c*t**2+c**2/(2*b)*t-1/(2*b),t
)

K=u*t**8+sum(k[i]*t**i for i in range(8))
H=sp.expand((K**2*U+2*K*t**2*V0-lam*t**5)/u**2)
Hp=sp.Poly(H,t)
sol={}
for deg,var in zip([19,18,17,16,15,14,13,12],[k[7],k[6],k[5],k[4],k[3],k[2],k[1],k[0]]):
    target=p15 if deg==15 else 0
    expr=sp.factor(Hp.coeff_monomial(t**deg).subs(sol)-target)
    coeff=sp.factor(sp.diff(expr,var))
    assert coeff!=0
    sol[var]=sp.factor(-expr.subs(var,0)/coeff)
H=sp.expand(H.subs(sol)); Hp=sp.Poly(H,t)
for deg in [19,18,17,16,14,13,12]:
    assert sp.factor(Hp.coeff_monomial(t**deg))==0
assert sp.factor(Hp.coeff_monomial(t**15)-p15)==0

raw=[sp.factor(sp.together(Hp.coeff_monomial(t**d)).as_numer_denom()[0]) for d in [11,9,8,7]]

def reduce_b5(expr):
    expr=sp.expand(expr.subs({c:X*b**2,u:Y*b**3}))
    P=sp.Poly(expr,b)
    residues={e[0]%5 for e,_ in P.terms()}
    assert len(residues)==1
    r=residues.pop()
    return sp.expand(sum(coeff*Z**((e[0]-r)//5) for e,coeff in P.terms()))

rows=[]
for expr in raw:
    e=reduce_b5(expr)
    P=sp.Poly(e,Y,p15)
    D=P.coeff_monomial(1)
    A=P.coeff_monomial(Y)
    C=P.coeff_monomial(Y*p15)
    assert sp.expand(e-(D+A*Y+C*Y*p15))==0
    rows.append((D,A,C))

def primitive_minor(indices):
    M=sp.Matrix([[rows[i][1],rows[i][2],-rows[i][0]] for i in indices])
    det=sp.expand(M.det())
    Pz=sp.Poly(det,Z)
    zmin=min(e[0] for e,_ in Pz.terms())
    det=sp.expand(det/Z**zmin)
    _,prim=sp.Poly(det,X,Z,domain=sp.QQ).primitive()
    return prim

F0=primitive_minor((0,1,2))
F1=primitive_minor((0,1,3))
assert F0.degree(X)==20 and F0.degree(Z)==5
assert F1.degree(X)==21 and F1.degree(Z)==5
assert sp.gcd(F0,F1).total_degree()==0

print("beta5 s12 r10 normalized e1 exact certificate: PASS")
print("minor degrees: (20,5), (21,5)")
print("gcd_Q[X,Z] = 1")
