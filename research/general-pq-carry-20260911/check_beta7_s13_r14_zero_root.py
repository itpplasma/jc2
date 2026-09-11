#!/usr/bin/env python3
"""Exact self-check for beta=7,s=13,r=14 zero-root nonsquare closure."""
import sympy as sp

t=sp.symbols('t')
C=sp.symbols('C', nonzero=True)


def solve_high(U,V0,lam):
    b,c,u,p14=sp.symbols('b c u p14')
    k=sp.symbols('k0:8')
    K=u*t**8+sum(k[i]*t**i for i in range(8))
    H=sp.expand((K**2*U+2*K*t**3*V0-lam*t**6)/u**2)
    # For e=1 lam already includes one t; caller passes formula separately below.
    return b,c,u,p14,k,K,H

# ---------------- e=0 ----------------
b,c,u,p14=sp.symbols('b c u p14', nonzero=True)
f=t**8+C*t
V0=t**4+b*t+c
lam=-2*b
U=sp.factor((f-V0**2)/lam)
assert sp.Poly(U,t)==sp.Poly(
    t**5+c/b*t**4+b/sp.Integer(2)*t**2+(-C+2*b*c)/(2*b)*t+c**2/(2*b),t)
k=sp.symbols('k0:8')
K=u*t**8+sum(k[i]*t**i for i in range(8))
H=sp.expand((K**2*U+2*K*t**3*V0-lam*t**6)/u**2)
Hp=sp.Poly(H,t); sol={}
for deg,var in zip(range(20,12,-1),[k[7],k[6],k[5],k[4],k[3],k[2],k[1],k[0]]):
    target=p14 if deg==14 else 0
    expr=sp.factor(Hp.coeff_monomial(t**deg).subs(sol)-target)
    coeff=sp.factor(sp.diff(expr,var))
    assert coeff==2/u
    sol[var]=sp.factor(-expr.subs(var,0)/coeff)
H=sp.expand(H.subs(sol)); Hp=sp.Poly(H,t)
N=sp.expand(K.subs(sol)*U+t**3*V0); Np=sp.Poly(N,t)
n=[sp.factor(Np.coeff_monomial(t**(13-i))) for i in range(14)]
def Cj(j):
    return sp.factor(sum(n[a]*n[bb]*n[j-a-bb]
        for a in range(j+1) for bb in range(j-a+1)))
E5=sp.factor(Cj(5)); E6=sp.factor(Cj(6))
# invariant X=b*c, Z=b^7; source-character reduction performed explicitly.
X,Z=sp.symbols('X Z', nonzero=True)
v=sp.symbols('v', nonzero=True)
subs={b:v,c:X/v,u:sp.symbols('Y')/v**2}
# Direct known reduced forms; verify by substitution and v^7=Z.
def reduce_b7(expr):
    Y=sp.symbols('Y')
    ex=sp.expand(sp.together(expr.subs(subs)))
    terms=sp.Add.make_args(ex); parsed=[]; residues=set()
    for term in terms:
        pd=term.as_powers_dict(); e=int(pd.get(v,0))
        parsed.append((e,sp.simplify(term/v**e))); residues.add(e%7)
    assert len(residues)==1
    r=residues.pop(); out=0
    for e,co in parsed:
        out += co*Z**((e-r)//7)
    return sp.factor(sp.fraction(sp.factor(sp.together(out)))[0])
R5=reduce_b7(E5); R6=reduce_b7(E6)
Y=sp.symbols('Y', nonzero=True)
F0=X**4+32*C*Z-120*X*Z
F1=7*X**6+240*X**3*Z+96*C*X**2*Z+96*Z**2
assert sp.factor(R5/(-3*X*Y**3))==F0
assert sp.factor(R6/(Y**3))==F1
assert sp.factor(sp.resultant(F0,F1,Z))==32*X**6*(128*C**2-1560*C*X+4053*X**2)

# ---------------- e=1 ----------------
b,c,u,p14=sp.symbols('b c u p14')
V1=t**4+b*t**2+c*t
lam=-2*b
U1=sp.factor((f-V1**2)/(lam*t))
assert sp.Poly(U1,t)==sp.Poly(
    t**5+c/b*t**4+b/sp.Integer(2)*t**3+c*t**2+c**2/(2*b)*t-C/(2*b),t)
k=sp.symbols('k0:8')
K=u*t**8+sum(k[i]*t**i for i in range(8))
H=sp.expand((K**2*U1+2*K*t**3*V1-lam*t**7)/u**2)
Hp=sp.Poly(H,t); sol={}
for deg,var in zip(range(20,12,-1),[k[7],k[6],k[5],k[4],k[3],k[2],k[1],k[0]]):
    target=p14 if deg==14 else 0
    expr=sp.factor(Hp.coeff_monomial(t**deg).subs(sol)-target)
    coeff=sp.factor(sp.diff(expr,var))
    assert coeff==2/u
    sol[var]=sp.factor(-expr.subs(var,0)/coeff)
H=sp.expand(H.subs(sol)); Hp=sp.Poly(H,t)
N=sp.expand(K.subs(sol)*U1+t**3*V1); Np=sp.Poly(N,t)
n=[sp.factor(Np.coeff_monomial(t**(13-i))) for i in range(14)]
def D(j):
    return sp.factor(sum(n[a]*n[bb]*n[j-a-bb]
        for a in range(j+1) for bb in range(j-a+1)))
E5=sp.factor(D(5)); E6=sp.factor(D(6))
assert sp.factor(E5.subs(c,0))==-192*C*b**4*u**3

# Nonzero c stratum: A=b^3/c^2, X=b^2*c/C.
A,X=sp.symbols('A X', nonzero=True)
v=sp.symbols('v', nonzero=True)
Y=sp.symbols('Y', nonzero=True)
subs={b:v,c:X*C/v**2,u:Y*v**4/(X**2*C**2)}
v7=A*X**2*C**2

def reduce_inv(expr):
    ex=sp.expand(sp.together(expr.subs(subs)))
    terms=sp.Add.make_args(ex); parsed=[]; residues=set()
    for term in terms:
        pd=term.as_powers_dict(); e=int(pd.get(v,0))
        parsed.append((e,sp.simplify(term/v**e))); residues.add(e%7)
    assert len(residues)==1
    r=residues.pop(); out=0
    for e,co in parsed:
        out += co*v7**((e-r)//7)
    return sp.factor(sp.fraction(sp.factor(sp.together(out)))[0])
R5=reduce_inv(E5); R6=reduce_inv(E6)
G0=28*A**2*X-64*A**2+20*A*X-X
G1=8*A**3*X-420*A**2*X+384*A**2+30*A*X-7*X
assert sp.factor(R5/(3*Y**3))==G0
assert sp.factor(R6/(-Y**3))==G1
assert sp.factor(sp.resultant(G0,G1,X))==64*A**2*(2*A-1)*(4*A**2-124*A+13)
assert sp.gcd(sp.Poly(G0,A,X),sp.Poly(G1,A,X)).total_degree()==0

print('beta7 s13 r14 zero-root exact certificate: PASS')
print('e0 resultant = 32*X^6*(128*C^2-1560*C*X+4053*X^2)')
print('e1 c=0 stratum: excluded')
print('e1 resultant = 64*A^2*(2*A-1)*(4*A^2-124*A+13)')
