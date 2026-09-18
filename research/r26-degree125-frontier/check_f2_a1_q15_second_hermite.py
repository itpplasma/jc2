#!/usr/bin/env python3
"""Exact scoped checks for R26 a=1 Q15 second Hermite layer."""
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

Q15=literal(10)
U,W=S.symbols("U W")
uvsub={s:(U+h**2)/(3*lp), P12:(W+3*h*U+h**3)/(27*lp**2)}
u,v=S.symbols("u v")
E,R=S.symbols("E R")
def num(expr):
    return S.fraction(S.together(expr))[0]

N15=S.expand(num(Q15).subs(uvsub).subs({U:r*u,W:r*v}))
N15a=S.factor(N15.subs(P11,(h*v-E)/(81*lp**3)).subs(v,3*h*u-R))
M15=S.factor(N15a/r**2)

d,tau,z,phi=S.symbols("d tau z phi")
Md=S.factor(M15.subs({r:d**2*tau,E:d*tau*z}))
B=S.factor(Md/(5*lq*d**2*tau))
K=4374*lp**4*P10/w+18*u*R
rel=R**3-(9*h*tau*z**2+d*tau*z*K-d**2*tau*phi)
G=S.groebner([rel],R,order="lex",domain=S.EX)
Bred=S.factor(G.reduce(S.expand(B))[1])
H=S.factor(-5*Bred/(d*tau))
rho=S.symbols("rho")
Hr=S.expand(H.subs(R,d*tau*rho))
pd=S.Poly(Hr,d)
g1=S.factor(pd.coeff_monomial(d))
g2=S.factor(pd.coeff_monomial(d**2))
check("formal d1 layer", S.expand(g1-5*(
    -531441*P10**2*lp**8-h*phi*w**2+9*tau*u*w**2*z**2))==0)
check("formal d2 layer", S.expand(g2-15*tau*w*(
    -1458*P10*lp**4*rho*u+4374*P9*lp**5*z
    -rho**2*tau*w*z+12*u**3*w*z))==0)

# Simple-root tau residue.
phi_tau=9*h*z**2/d**2+4374*lp**4*z*P10/(d*w)
simple=S.factor(531441*lp**8*P10**2+h*phi_tau*w**2)
check("simple-root Q15 perfect square",
      S.factor(simple-(729*lp**4*P10+3*h*w*z/d)**2)==0)

# Local double-root expansions.
q=S.symbols("q")
alpha,d1,d2,t0,t1=S.symbols("alpha d1 d2 t0 t1", nonzero=True)
h0,h1,h2,u0,u1=S.symbols("h0 h1 h2 u0 u1")
z0,z1,z2,rho0,rho1,p0,p1,p90=S.symbols("z0 z1 z2 rho0 rho1 p0 p1 p90")
dser=d1*q+d2*q**2
wser=alpha+q
tauser=t0+t1*q
user=u0+u1*q
rhoser=rho0+rho1*q
p10ser=p0+p1*q

# z(alpha)=0 branch.
hser=h0+h1*q
zser=z1*q+z2*q**2
Rser=dser*tauser*rhoser
Kser=4374*lp**4*p10ser/wser+18*user*Rser
Phiser=9*hser*tauser*zser**2-Rser**3+dser*tauser*zser*Kser
phiser=S.series(Phiser/(dser**2*tauser),q,0,2).removeO().expand()
Hloc=S.series(Hr.subs({
    d:dser,tau:tauser,z:zser,phi:phiser,rho:rhoser,u:user,w:wser,h:hser,
    P10:p10ser,P9:p90,P8:0,P7:0,P6:0,P5:0,eta:0,xi:0
}),q,0,3).removeO().expand()
c1=S.factor(Hloc.coeff(q,1))
p0rel=-alpha*h0*z1/(243*d1*lp**4)
check("zero-z first Hermite square",
      S.factor(c1+45*(alpha*h0*z1+243*d1*lp**4*p0)**2/d1)==0)
c2rel=S.factor(Hloc.coeff(q,2).subs(p0,p0rel))
check("zero-z second Hermite collapse",
      S.factor(c2rel-5*alpha**2*d1**2*h0*rho0**3*t0**2)==0)

# z(alpha)!=0 contact branch.
z0n=S.symbols("z0n", nonzero=True)
z1n=S.symbols("z1n")
hcontact=h1*q+h2*q**2
zcontact=z0n+z1n*q
p0contact=-h1*alpha*z0n/(486*lp**4*d1)
p10contact=p0contact+p1*q
Rcontact=dser*tauser*rhoser
Kcontact=4374*lp**4*p10contact/wser+18*user*Rcontact
Phicontact=9*hcontact*tauser*zcontact**2-Rcontact**3+dser*tauser*zcontact*Kcontact
phicontact=S.series(Phicontact/(dser**2*tauser),q,0,2).removeO().expand()
Hcontact=S.series(Hr.subs({
    d:dser,tau:tauser,z:zcontact,phi:phicontact,rho:rhoser,u:user,w:wser,h:hcontact,
    P10:p10contact,P9:p90,P8:0,P7:0,P6:0,P5:0,eta:0,xi:0
}),q,0,3).removeO().expand()
c1c=S.factor(Hcontact.coeff(q,1))
check("contact first Hermite discriminant",
      S.factor(c1c-45*alpha**2*z0n**2*(4*d1**2*t0*u0-h1**2)/(4*d1))==0)
u0rel=h1**2/(4*d1**2*t0)
c2c=S.factor(Hcontact.coeff(q,2).subs(u0,u0rel))
p9coef=S.factor(S.diff(c2c,p90))
check("contact P9 pivot coefficient",
      S.factor(p9coef-65610*alpha*d1**2*lp**5*t0*z0n)==0)

print(f"R26_F2_A1_Q15_SECOND_HERMITE_PASS {sum(ok for _,ok in checks)}/{len(checks)}")
for name,ok in checks:
    print(f"{'PASS' if ok else 'FAIL'}: {name}")
