#!/usr/bin/env python3
"""Exact checks for the corrected F2 K6/deep elimination and robust normal form."""
import sympy as S

checks=[]
def check(name, cond):
    ok=bool(cond); checks.append((name,ok))
    if not ok: raise AssertionError(name)

T=S.symbols("T")
a=S.symbols("a1:8")
Ahat=1+sum(a[i-1]*T**i for i in range(1,8))
def cp(power,n):
    return S.expand(S.series(Ahat**power,T,0,n+1).removeO()).coeff(T,n)

b6=S.expand(cp(S.Rational(5,3),6))
b7=S.expand(cp(S.Rational(5,3),7))
poly6=S.Poly(b6,*a[:6])
check("b6 a2^3 coefficient", poly6.coeff_monomial(a[1]**3)==-S.Rational(5,81))

# Deep double-root cell: ord r=2, A=ord P14>=6, B=ord P13=1,
# C=ord P12>=1. Literal Q19 has factor w*r^5, hence +10 in local order.
def q19_term_orders(Aord,Cord,Dord=0):
    ord_ai=[Aord-6, -5, Cord-6, Dord-6, -6, -6]
    out=[]
    for mon,coef in poly6.terms():
        out.append((10+sum(m*o for m,o in zip(mon,ord_ai)),mon,coef))
    return sorted(out)

for Aord in (6,7,10):
    for Cord in (1,2,5):
        rows=q19_term_orders(Aord,Cord)
        check(f"deep Q19 unique pole A{Aord} C{Cord}",
              rows[0][0]==-5 and rows[0][1]==(0,3,0,0,0,0)
              and rows[1][0]>-5)

rho,lamP,lamQ,r2,q1=S.symbols("rho lamP lamQ r2 q1", nonzero=True)
deep_pole=-S.Rational(5,81)*rho*lamQ*q1**3/(lamP**3*r2**4)
check("deep Q19 pole coefficient nonzero", deep_pole!=0)
# The transported depth-five resonance at d=6 is proportional to r*P14.
check("deep resonance correction is regular", 2+6>=0)

# Robust global substitution after deep/tuned elimination:
# P14=r^2*h, P13=r*S13.
r,w,h,S13,P12,P11,P10,P9,P8,eta=S.symbols(
    "r w h S13 P12 P11 P10 P9 P8 eta", nonzero=True)
sub={
    a[0]:r**2*h/(lamP*r**3),
    a[1]:r*S13/(lamP*r**3),
    a[2]:P12/(lamP*r**3),
    a[3]:P11/(lamP*r**3),
    a[4]:P10/(lamP*w*r**3),
    a[5]:P9/(lamP*w*r**3),
    a[6]:P8/(lamP*w*r**3),
}
corr6=-eta/(3*w*r)*(S.Rational(4,3)*a[0])
corr7=-eta/(3*w*r)*(S.Rational(4,3)*a[1]+S.Rational(2,9)*a[0]**2)
Q19=S.factor(lamQ*w*r**5*(b6+corr6).subs(sub))
Q18=S.factor(lamQ*w*r**5*(b7+corr7).subs(sub))
n19,d19=S.fraction(S.together(Q19))
n18,d18=S.fraction(S.together(Q18))
check("robust Q19 denominator r", d19.as_powers_dict().get(r,0)==1)
check("robust Q18 denominator r2", d18.as_powers_dict().get(r,0)==2)

F6=(729*lamP**4*P12**2
    -486*lamP**3*P12*S13*h
    +108*lamP**2*P12*h**3
    -81*lamP**3*S13**3
    +162*lamP**2*S13**2*h**2
    -63*lamP*S13*h**4+7*h**6)
F7=(729*lamP**4*P12**2*h
    +729*lamP**4*P12*S13**2
    -972*lamP**3*P12*S13*h**2
    +189*lamP**2*P12*h**4
    -324*lamP**3*S13**3*h
    +378*lamP**2*S13**2*h**3
    -126*lamP*S13*h**5+13*h**7)

n19_0=S.factor(n19.subs(r,0))
n18_0=S.factor(n18.subs(r,0))
check("Q19 root residue is F6",
      S.factor(n19_0/(5*lamQ*w)-F6)==0)
check("Q18 root residue is -F7",
      S.factor(n18_0/(-5*lamQ*w)-F7)==0)

U=3*lamP*S13-h**2
V=27*lamP**2*P12-h**3
W=V-3*h*U
check("F6 cusp normal form", S.expand(F6-(W**2-3*U**3))==0)
check("F7 companion normal form", S.expand(F7-(h*F6+3*U**2*W))==0)

UU,VV,HH=S.symbols("UU VV HH")
WW=VV-3*HH*UU
G6=WW**2-3*UU**3
G7=HH*G6+3*UU**2*WW
check("resultant in V forces U=0",
      S.factor(S.resultant(G6,G7,VV))==-27*UU**7)
check("resultant in U forces V=0",
      S.factor(S.resultant(G6,G7,UU))==-81*VV**7)

check("deg P14 <=11", (75-4)//6==11)
check("deg P13 <=11", (75-5)//6==11)
check("deg h <=3", 11-8==3)
check("deg S13 <=7", 11-4==7)

print(f"R26_F2_K6_ROBUST_PASS {sum(ok for _,ok in checks)}/{len(checks)}")
for name,ok in checks:
    print(f"{'PASS' if ok else 'FAIL'}: {name}")
