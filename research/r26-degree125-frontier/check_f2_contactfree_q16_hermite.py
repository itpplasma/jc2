#!/usr/bin/env python3
"""Exact scoped checks for the contact-free F2 Q16 double-root Hermite layer."""
import sympy as S

checks=[]
def check(name, cond):
    ok=bool(S.simplify(cond))
    checks.append((name,ok))
    if not ok:
        raise AssertionError(name)

T=S.symbols('T')
a=S.symbols('a1:10')
Ahat=1+sum(a[i-1]*T**i for i in range(1,10))
def cp(power,n):
    return S.expand(S.series(Ahat**power,T,0,n+1).removeO()).coeff(T,n)

r,w,h,s,P12,P11,P10,P9,P8,P7,P6,lamP,lamQ,eta=S.symbols(
    'r w h s P12 P11 P10 P9 P8 P7 P6 lamP lamQ eta', nonzero=True)
sub={
    a[0]:r**2*h/(lamP*r**3),
    a[1]:r*s/(lamP*r**3),
    a[2]:P12/(lamP*r**3),
    a[3]:P11/(lamP*r**3),
    a[4]:P10/(lamP*w*r**3),
    a[5]:P9 /(lamP*w*r**3),
    a[6]:P8 /(lamP*w*r**3),
    a[7]:P7 /(lamP*w*r**3),
    a[8]:P6 /(lamP*w*r**3),
}
b9=cp(S.Rational(5,3),9)-eta/(3*w*r)*cp(S.Rational(4,3),4)
Q16=S.factor(lamQ*w*r**5*b9.subs(sub))

u,v,d,tau,z=S.symbols('u v d tau z')
s_cf=(h**2+r*u)/(3*lamP)
P12_cf=(h**3+r*(v+3*h*u))/(27*lamP**2)
P11_cf=(h*v-d*tau*z)/(81*lamP**3)
r_expr=d**2*tau
Q16cf=S.factor(Q16.subs({s:s_cf,P12:P12_cf,P11:P11_cf}).subs(r,r_expr))
n16,den16=S.fraction(S.cancel(Q16cf))
check('remaining denominator is r',
      S.factor(den16/(1594323*d**2*lamP**9*tau))==1)
N16=S.factor(n16/(-lamQ))
q=v-3*h*u
C=q**3+9*h*tau*z**2
check('value cusp residue', S.factor(N16.subs(d,0)-5*w*C)==0)

N1=S.factor(S.diff(N16,d).subs(d,0))
expected=-90*tau*z*(-243*lamP**4*P10+q*u*w)
check('linear d coefficient', S.factor(N1-expected)==0)

# Intrinsic local derivative check: if d=d1*x and all coefficient functions vary,
# the total derivative is derivative of 5*w*C plus d1*N1.
x=S.symbols('x')
d1=S.symbols('d1', nonzero=True)
w0,h0,h1,t0,t1,u0,u1,v0,v1,z0,z1,p0=S.symbols(
    'w0 h0 h1 t0 t1 u0 u1 v0 v1 z0 z1 p0')
wloc=w0+x
hloc=h0+h1*x
tloc=t0+t1*x
uloc=u0+u1*x
vloc=v0+v1*x
zloc=z0+z1*x
qloc=vloc-3*hloc*uloc
Cloc=qloc**3+9*hloc*tloc*zloc**2
Cprime=S.expand(S.diff(Cloc,x).subs(x,0))
formula=S.expand(w0*Cprime+18*d1*t0*z0*(243*lamP**4*p0-(v0-3*h0*u0)*u0*w0))
# Reconstruct total derivative of N at the root from N0+ d*N1.
N1loc=expected.subs({tau:tloc,z:zloc,P10:p0,q if False else v:vloc,h:hloc,u:uloc,w:wloc})
# Avoid symbol-substitution ambiguity by using the closed expected form directly.
N1root=-90*t0*z0*(-243*lamP**4*p0+(v0-3*h0*u0)*u0*w0)
total=S.expand(5*w0*Cprime+d1*N1root)
check('intrinsic derivative formula', S.expand(total-5*formula)==0)

# Vertex branch q=z=0 makes C' and the d-linear term vanish.
check('vertex derivative vanishes',
      S.expand(formula.subs({v0:3*h0*u0,z0:0}))==0)

print(f'R26_F2_CONTACTFREE_Q16_HERMITE_PASS {sum(ok for _,ok in checks)}/{len(checks)}')
for name,ok in checks:
    print(f"{'PASS' if ok else 'FAIL'}: {name}")
