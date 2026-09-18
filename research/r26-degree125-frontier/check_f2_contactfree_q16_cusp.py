#!/usr/bin/env python3
"""Exact scoped checks for the R26 contact-free F2 Q16 cusp residue."""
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

# Exact depth-nine transport: only the term linear in eta contributes before depth ten.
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
sigma=d*tau
P11_cf=(h*v-sigma*z)/(81*lamP**3)
r_expr=d**2*tau

# Important: substitute contact-free expressions before replacing r by d^2*tau,
# so their occurrences of r are transformed as well.
Q16cf=S.factor(Q16.subs({s:s_cf,P12:P12_cf,P11:P11_cf}).subs(r,r_expr))
n16,den16=S.fraction(S.cancel(Q16cf))
check('Q16 denominator after Q17 quotient',
      S.factor(den16/(1594323*d**2*lamP**9*tau))==1)

# Remove the harmless global -lambda_Q factor.
N16=S.factor(n16/(-lamQ))
q=v-3*h*u
res_d=S.factor(N16.subs(d,0))
check('double-root cusp residue',
      S.factor(res_d-5*w*(q**3+9*h*tau*z**2))==0)

res_tau=S.factor(N16.subs(tau,0))
check('simple-root cube residue',
      S.factor(res_tau+5*w*(3*h*u-v)**3)==0)

# Direct algebraic equivalence of the two cube conventions.
check('cube convention', S.expand((3*h*u-v)**3+q**3)==0)

print(f'R26_F2_CONTACTFREE_Q16_PASS {sum(ok for _,ok in checks)}/{len(checks)}')
for name,ok in checks:
    print(f"{'PASS' if ok else 'FAIL'}: {name}")
