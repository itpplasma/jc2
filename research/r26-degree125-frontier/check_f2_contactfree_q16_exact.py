#!/usr/bin/env python3
"""Exact checks for the R26 contact-free Q16 reduction."""
import sympy as S

checks=[]
def check(name, cond):
    ok=bool(S.simplify(cond))
    checks.append((name,ok))
    if not ok:
        raise AssertionError(name)

T=S.symbols("T")
a=S.symbols("a1:10")
Ahat=1+sum(a[i-1]*T**i for i in range(1,10))
def cp(power,n):
    return S.expand(S.series(Ahat**power,T,0,n+1).removeO()).coeff(T,n)

r,w,h,s,P12,P11,P10,P9,P8,P7,P6,eta=S.symbols(
    "r w h s P12 P11 P10 P9 P8 P7 P6 eta")
lp,lq=S.symbols("lambda_P lambda_Q", nonzero=True)
sub={
    a[0]:r**2*h/(lp*r**3),
    a[1]:r*s/(lp*r**3),
    a[2]:P12/(lp*r**3),
    a[3]:P11/(lp*r**3),
    a[4]:P10/(lp*w*r**3),
    a[5]:P9/(lp*w*r**3),
    a[6]:P8/(lp*w*r**3),
    a[7]:P7/(lp*w*r**3),
    a[8]:P6/(lp*w*r**3),
}
b9=S.expand(cp(S.Rational(5,3),9))
c4=S.expand(cp(S.Rational(4,3),4))
Q16=S.factor(lq*w*r**5*(b9-eta/(3*w*r)*c4).subs(sub))
n16,d16=S.fraction(S.together(Q16))
check("raw Q16 denominator r^4", d16.as_powers_dict().get(r,0)==4)

U,W=S.symbols("U W")
uvsub={
    s:(U+h**2)/(3*lp),
    P12:(W+3*h*U+h**3)/(27*lp**2),
}
N16=S.expand(S.factor(-n16/(5*lq*w)).subs(uvsub))
u,v=S.symbols("u v")
Ncf=S.factor(N16.subs({U:r*u,W:r*v}))
check("contact-free numerator gains r^2",
      S.rem(S.Poly(S.expand(Ncf),r),S.Poly(r**2,r)).as_expr()==0)
M=S.factor(Ncf/r**2)

X,E=S.symbols("X E")
M=S.factor(M.subs(P11,X/(81*lp**3)))
poly=S.Poly(S.expand(M),r)
m0=S.factor(poly.coeff_monomial(r**0))
m1=S.factor(poly.coeff_monomial(r**1))
check("M constant is 9 h (hv-X)^2",
      S.expand(m0-9*h*(h*v-X)**2)==0)

R=3*h*u-v
K=4374*lp**4*P10/w+54*h*u**2-18*u*v
m1E=S.factor(m1.subs(X,h*v-E))
check("M r coefficient is -R^3+E*K",
      S.expand(m1E-(-R**3+E*K))==0)

M_E=S.expand(M.subs(X,h*v-E))
remainder=S.factor(M_E-(9*h*E**2+r*(-R**3+E*K)))
check("remainder divisible by r^2",
      S.rem(S.Poly(S.together(remainder).as_numer_denom()[0],r),
            S.Poly(r**2,r)).as_expr()==0)

d,tau,z=S.symbols("d tau z")
Phi=9*h*tau*z**2-R**3+d*tau*z*K
reduced=S.expand((9*h*E**2+r*(-R**3+E*K)).subs({
    r:d**2*tau,E:d*tau*z
}))
check("d2tau reduction", S.factor(reduced-d**2*tau*Phi)==0)
check("simple-root residue is -R^3", S.factor(Phi.subs(tau,0)+R**3)==0)
check("double-root value cusp",
      S.factor(Phi.subs(d,0)-(9*h*tau*z**2-R**3))==0)

# Local derivative at a double root.
eps=S.symbols("eps")
d1,w0,h0,h1,t0,t1,z0,z1,u0,u1,v0,v1,p0,p1=S.symbols(
    "d1 w0 h0 h1 t0 t1 z0 z1 u0 u1 v0 v1 p0 p1", nonzero=True)
loc={
    d:d1*eps,
    w:w0,
    h:h0+h1*eps,
    tau:t0+t1*eps,
    z:z0+z1*eps,
    u:u0+u1*eps,
    v:v0+v1*eps,
    P10:p0+p1*eps,
}
Philoc=S.expand(Phi.subs(loc))
der=S.expand(Philoc.coeff(eps,1))
coef_p0=S.factor(S.diff(der,p0))
check("nonzero-defect P10 derivative coefficient",
      S.factor(coef_p0-4374*lp**4*d1*t0*z0/w0)==0)

der_zero=S.factor(der.subs({z0:0,v0:3*h0*u0}))
check("zero-defect derivative automatic", der_zero==0)

print(f"R26_F2_CONTACTFREE_Q16_PASS {sum(ok for _,ok in checks)}/{len(checks)}")
for name,ok in checks:
    print(f"{'PASS' if ok else 'FAIL'}: {name}")
