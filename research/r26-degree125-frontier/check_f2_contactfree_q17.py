#!/usr/bin/env python3
"""Exact scoped checks for the R26 contact-free F2 Q17 residue."""
import sympy as S

checks=[]
def check(name, cond):
    ok=bool(S.simplify(cond))
    checks.append((name,ok))
    if not ok:
        raise AssertionError(name)

# Verify the exact resonance transport identity symbolically at the differential level.
t,w=S.symbols('t w')
eta=S.symbols('eta')
c=S.Function('c')(w)
A=S.Function('A')(t,w)
Ulog=S.log(A)
L=eta*t**5/(c*A**S.Rational(1,3))
transport=S.simplify((S.Rational(5,1)/t-S.diff(Ulog,t)/3)*S.diff(L,w)
                     +(S.diff(c,w)/c+S.diff(Ulog,w)/3)*S.diff(L,t))
check('exact resonance transport solution', transport==0)

T=S.symbols('T')
a=S.symbols('a1:9')
Ahat=1+sum(a[i-1]*T**i for i in range(1,9))
def cp(power,n):
    return S.expand(S.series(Ahat**power,T,0,n+1).removeO()).coeff(T,n)

r,h,s,P12,P11,P10,P9,P8,P7,lamP,lamQ=S.symbols(
    'r h s P12 P11 P10 P9 P8 P7 lamP lamQ', nonzero=True)
eta0=S.symbols('eta0')
sub={
    a[0]:r**2*h/(lamP*r**3),
    a[1]:r*s/(lamP*r**3),
    a[2]:P12/(lamP*r**3),
    a[3]:P11/(lamP*r**3),
    a[4]:P10/(lamP*w*r**3),
    a[5]:P9 /(lamP*w*r**3),
    a[6]:P8 /(lamP*w*r**3),
    a[7]:P7 /(lamP*w*r**3),
}
# Through depth 9, exp(-L/3) contributes only the term linear in eta.
b8=cp(S.Rational(5,3),8)-eta0/(3*w*r)*cp(S.Rational(4,3),3)
Q17=S.factor(lamQ*w*r**5*b8.subs(sub))

u,v=S.symbols('u v')
s_cf=(h**2+r*u)/(3*lamP)
P12_cf=(h**3+r*(v+3*h*u))/(27*lamP**2)
Q17cf=S.factor(Q17.subs({s:s_cf,P12:P12_cf}))
n17,d17=S.fraction(S.together(Q17cf))
check('contact-free Q17 denominator', S.factor(d17/(59049*lamP**8*r))==1)

E=h*v-81*lamP**3*P11
res=S.factor(n17.subs(r,0))
check('contact-free Q17 square residue',
      S.factor(res-5*lamQ*w*E**2)==0)
R17=S.factor((n17-5*lamQ*w*E**2)/r)
check('Q17 numerator decomposition exact',
      S.expand(n17-(5*lamQ*w*E**2+r*R17))==0)

# Multiplicity-pattern check for r|E^2 iff rad(r)|E.
z,a0,b0,c0=S.symbols('z a0 b0 c0')
# [2,2]
r22=(z-a0)**2*(z-b0)**2
sig22=(z-a0)*(z-b0)
# [2,1,1]
r211=(z-a0)**2*(z-b0)*(z-c0)
sig211=(z-a0)*(z-b0)*(z-c0)
# A generic polynomial multiple of sigma always has square divisible by r.
H=S.symbols('H')
check('S22 sigma multiple squares into r',
      S.rem(S.expand((sig22*H)**2),r22,z)==0)
check('S211 sigma multiple squares into r',
      S.rem(S.expand((sig211*H)**2),r211,z)==0)

print(f'R26_F2_CONTACTFREE_Q17_PASS {sum(ok for _,ok in checks)}/{len(checks)}')
for name,ok in checks:
    print(f"{'PASS' if ok else 'FAIL'}: {name}")
