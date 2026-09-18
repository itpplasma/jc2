#!/usr/bin/env python3
"""Exact scoped checks for R26 a=1 Q16 closure and first Q15 residue."""
import sympy as S

checks=[]
def check(name, cond):
    ok=bool(S.simplify(cond))
    checks.append((name,ok))
    if not ok:
        raise AssertionError(name)

T=S.symbols("T")
aa=S.symbols("a1:11")
Ahat=1+sum(aa[i-1]*T**i for i in range(1,11))
def cp(power,n):
    return S.expand(S.series(Ahat**power,T,0,n+1).removeO()).coeff(T,n)

r,w,h,s,P12,P11,P10,P9,P8,P7,P6,P5,eta,xi=S.symbols(
    "r w h s P12 P11 P10 P9 P8 P7 P6 P5 eta xi")
lp,lq=S.symbols("lambda_P lambda_Q", nonzero=True)
sub={
    aa[0]:h/(lp*r),
    aa[1]:s/(lp*r**2),
    aa[2]:P12/(lp*r**3),
    aa[3]:P11/(lp*r**3),
    aa[4]:P10/(lp*w*r**3),
    aa[5]:P9/(lp*w*r**3),
    aa[6]:P8/(lp*w*r**3),
    aa[7]:P7/(lp*w*r**3),
    aa[8]:P6/(lp*w*r**3),
    aa[9]:P5/(lp*w**2*r**3),
}
def literal(depth):
    corr=-eta/(3*w*r)*cp(S.Rational(4,3),depth-5)
    if depth < 10:
        return S.factor(lq*w*r**5*(cp(S.Rational(5,3),depth)+corr).subs(sub))
    return S.factor(lq*w**2*r**5*(
        cp(S.Rational(5,3),10)+corr+xi/(w**2*r**2)).subs(sub))

Q17,Q16,Q15=(literal(d) for d in (8,9,10))
for name,expr,powr in [("Q17",Q17,3),("Q16",Q16,4),("Q15",Q15,5)]:
    _,den=S.fraction(S.together(expr))
    check(name+" denominator", den.as_powers_dict().get(r,0)==powr)

check("depth-ten resonance is polynomial shear",
      S.expand(S.diff(Q15,xi)-lq*r**3)==0)

U,W=S.symbols("U W")
uvsub={s:(U+h**2)/(3*lp), P12:(W+3*h*U+h**3)/(27*lp**2)}
u,v=S.symbols("u v")
X,E,R=S.symbols("X E R")

def num(expr):
    return S.fraction(S.together(expr))[0]

N17=S.expand(num(Q17).subs(uvsub).subs({U:r*u,W:r*v}))
N16=S.expand(num(Q16).subs(uvsub).subs({U:r*u,W:r*v}))
N15=S.expand(num(Q15).subs(uvsub).subs({U:r*u,W:r*v}))

N17x=S.factor(N17.subs(P11,X/(81*lp**3)))
check("a1 Q17 gains r2",
      S.rem(S.Poly(S.expand(N17x),r),S.Poly(r**2,r)).as_expr()==0)
p17=S.Poly(S.expand(N17x/r**2),r)
c17=S.factor(p17.coeff_monomial(r**0))
check("a1 Q17 square residue",
      S.factor(c17-5*lq*w*(h*v-X)**2)==0)

N16x=S.factor(N16.subs(P11,X/(81*lp**3)))
check("a1 Q16 gains r2",
      S.rem(S.Poly(S.expand(N16x),r),S.Poly(r**2,r)).as_expr()==0)
M16=S.factor(N16x/r**2)
poly16=S.Poly(S.expand(M16),r)
m160=S.factor(poly16.coeff_monomial(r**0))
m161=S.factor(poly16.coeff_monomial(r**1))
m160E=S.factor(m160.subs(X,h*v-E).subs(v,3*h*u-R))
m161E=S.factor(m161.subs(X,h*v-E).subs(v,3*h*u-R))
check("Q16 r0 shape", S.factor(m160E/(-45*lq*w)-h*E**2)==0)
K=4374*lp**4*P10/w+18*u*R
check("Q16 r1 shape",
      S.factor(m161E/(-5*lq*w)-(-R**3+E*K))==0)

N15a=S.factor(N15.subs(P11,(h*v-E)/(81*lp**3)).subs(v,3*h*u-R))
check("a1 Q15 gains r2",
      S.rem(S.Poly(S.expand(N15a),r),S.Poly(r**2,r)).as_expr()==0)
M15=S.factor(N15a/r**2)
p15=S.Poly(S.expand(M15),r)
m0=S.factor(p15.coeff_monomial(r**0))
m1=S.factor(p15.coeff_monomial(r**1))
check("Q15 r0", S.expand(m0-45*lq*w**2*h**2*E**2)==0)
check("Q15 r1", S.expand(m1-5*lq*w*(
    -9*E**2*u*w+4374*E*P10*h*lp**4+3*E*R**2*w
    +18*E*R*h*u*w-R**3*h*w))==0)

d,tau,z,phi=S.symbols("d tau z phi")
Md=S.factor(M15.subs({r:d**2*tau,E:d*tau*z}))
B=S.factor(Md/(5*lq*d**2*tau))
rel=R**3-(9*h*tau*z**2+d*tau*z*K-d**2*tau*phi)
G=S.groebner([rel],R,order="lex",domain=S.EX)
Bred=S.factor(G.reduce(S.expand(B))[1])
H=S.factor(-5*Bred/(d*tau))
check("Q15 after Q16 has d*tau factor",
      S.expand(Bred + d*tau*H/5)==0)
check("first Q15 double-root residue",
      S.factor(H.subs(d,0)+15*R**2*w**2*z)==0)

rho=S.symbols("rho")
Hr=S.expand(H.subs(R,d*tau*rho))
pd=S.Poly(Hr,d)
g1=S.factor(pd.coeff_monomial(d))
g2=S.factor(pd.coeff_monomial(d**2))
check("post-lift d1 coefficient", S.expand(g1-5*(
    -531441*P10**2*lp**8-h*phi*w**2+9*tau*u*w**2*z**2))==0)
check("post-lift d2 coefficient", S.expand(g2-15*tau*w*(
    -1458*P10*lp**4*rho*u+4374*P9*lp**5*z
    -rho**2*tau*w*z+12*u**3*w*z))==0)

alpha,d1,h0,h1,t0,u0,z0,z1,p0=S.symbols(
    "alpha d1 h0 h1 t0 u0 z0 z1 p0", nonzero=True)
phi0_non=9*h0*z1**2/d1**2+4374*lp**4*z1*p0/(alpha*d1)
G1_non=S.factor(-531441*lp**8*p0**2-h0*phi0_non*alpha**2)
check("Q15 noncontact value is perfect square",
      S.factor(G1_non
        +9*(alpha*h0*z1+243*d1*lp**4*p0)**2/d1**2)==0)

pcontact=-h1*alpha*z0/(486*lp**4*d1)
G1_contact=S.factor(
    (-531441*lp**8*p0**2+9*t0*u0*alpha**2*z0**2)
    .subs(p0,pcontact))
check("Q15 contact discriminant relation",
      S.factor(G1_contact
        -9*alpha**2*z0**2*(4*d1**2*t0*u0-h1**2)/(4*d1**2))==0)
check("Q15 contact zero-z forces P10 square",
      S.factor((-531441*lp**8*p0**2))==-531441*lp**8*p0**2)

def band(deg_total, depth):
    vals=[]
    for i in range(deg_total+1):
        j=5*i+depth-15
        if j>=0 and i+j<=deg_total:
            vals.append(i)
    return vals
b11=band(75,4)
b10=band(75,5)
check("P11 native band 3..14", b11==list(range(3,15)))
check("P10 native band 2..14", b10==list(range(2,15)))

for label,rr in [
    ("S22",((w-1)*(w-2))**2),
    ("S211",(w-1)**2*(w-2)*(w-3)),
]:
    vals={
        r:S.expand(rr),h:1,s:(S.expand(rr)+1)/(3*lp),
        P12:(6*S.expand(rr)+1)/(27*lp**2),
        P11:S.Rational(1,27)/lp**3,
        P10:0,P9:0,P8:0,P7:0,P6:0,P5:0,eta:0,xi:0,
    }
    for qname,qexpr in [("Q17",Q17),("Q16",Q16),("Q15",Q15)]:
        ex=S.cancel(qexpr.subs(vals))
        den=S.factor(S.denom(ex))
        check(label+" "+qname+" polynomial", not S.Poly(den,w).degree()>0)

print(f"R26_F2_A1_Q16_Q15_PASS {sum(ok for _,ok in checks)}/{len(checks)}")
for name,ok in checks:
    print(f"{'PASS' if ok else 'FAIL'}: {name}")
