#!/usr/bin/env python3
import sympy as sp


t=sp.symbols('t')
u,a,b=sp.symbols('u a b', nonzero=True)
p15,p10,p5,p0=sp.symbols('p15 p10 p5 p0')
h3,h2,h1,h0=sp.symbols('h3 h2 h1 h0')
ms={j:sp.symbols(f'm{j}') for j in range(0,9)}

M=t**11+a*t**10+b*t**9+sum(ms[j]*t**j for j in range(9))
N=u*M
H=(t**20+p15*t**15+p10*t**10+p5*t**5+p0
   +h3*t**3+h2*t**2+h1*t+h0)
Q,Rem=sp.div(sp.expand(N**2),H,t)

checks=0
expected_Q=u**2*(t**2+2*a*t+(a**2+2*b))
assert sp.expand(Q-expected_Q)==0
checks+=1

# Vanishing t^19,...,t^11 coefficients solve successively for m8,...,m0.
sol={}
for deg,var in zip(range(19,10,-1),[ms[j] for j in range(8,-1,-1)]):
    coeff=sp.Poly(sp.expand(Rem.subs(sol)/u**2),t).coeff_monomial(t**deg)
    roots=sp.solve(sp.Eq(coeff,0),var)
    assert len(roots)==1
    sol[var]=sp.factor(roots[0])
    checks+=1

R2=sp.Poly(sp.expand(Rem.subs(sol)/u**2),t)
e9=sp.factor(R2.coeff_monomial(t**9))
e8=sp.factor(R2.coeff_monomial(t**8))
e7=sp.factor(R2.coeff_monomial(t**7))
e6=sp.factor(R2.coeff_monomial(t**6))
e10=sp.factor(R2.coeff_monomial(t**10))

E9=(-16*a**9+192*a**7*b-504*a**5*b**2+4*a**4*p15
    +336*a**3*b**3-8*a**2*b*p15-42*a*b**4+b**2*p15)
E8=(-72*a**10+960*a**8*b-2940*a**6*b**2+16*a**5*p15
    +2520*a**4*b**3-40*a**3*b*p15-525*a**2*b**4
    +10*a*b**2*p15+12*b**5+4*p10-p15**2)

assert sp.expand(e9-sp.Rational(5,8)*b**2*E9)==0
assert sp.expand(e8+sp.Rational(1,8)*b**2*E8)==0
checks+=2

# A degree-10 remainder has nonzero top coefficient; verify the exact factor b.
assert sp.factor(e10/b).is_zero is False
assert sp.simplify(e10.subs(b,0))==0
checks+=2

# Solve only by nonzero rational constants: E8 for p10, then t^7 for p5.
p10_expr=sp.solve(sp.Eq(E8,0),p10)
assert len(p10_expr)==1
p10_expr=p10_expr[0]
checks+=1

e7_sub=sp.factor(e7.subs(p10,p10_expr))
p5_expr=sp.solve(sp.Eq(e7_sub,0),p5)
assert len(p5_expr)==1
p5_expr=p5_expr[0]
checks+=1

e6_sub=sp.factor(e6.subs({p10:p10_expr,p5:p5_expr}))
E6=(-512*a**12+6272*a**10*b-15888*a**8*b**2+128*a**7*p15
    +7392*a**6*b**3-288*a**5*b*p15+2016*a**4*b**4
    +32*a**3*b**2*p15-480*a**2*b**5-3*b**6)
assert sp.expand(e6_sub-sp.Rational(5,64)*b**2*E6)==0
checks+=1

# Eliminate p15 from the two linear equations by their cross-product.
P_hom=(6080*a**12-31360*a**10*b+51312*a**8*b**2-33504*a**6*b**3
       +7188*a**4*b**4-456*a**2*b**5-3*b**6)
A1=sp.diff(E9,p15); B1=E9.subs(p15,0)
A2=sp.diff(E6,p15); B2=E6.subs(p15,0)
assert sp.expand(A2*B1-A1*B2+b**2*P_hom)==0
checks+=1

x=sp.symbols('x')
P=(6080*x**6-31360*x**5+51312*x**4-33504*x**3
   +7188*x**2-456*x-3)
F=8*x**4-96*x**3+252*x**2-168*x+21
assert P.subs(x,0)==-3
assert sp.resultant(P,F,x)==13476740069290378788864
checks+=2

print({"status":"PASS","checks":checks,"resultant_P_F":int(sp.resultant(P,F,x))})
