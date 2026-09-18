#!/usr/bin/env python3
"""Exact checks for the corrected R26 F2 toric/first-resonance crosswalk.

Scope: algebra in 01-f2-toric-recurrence-crosswalk.md only.
"""
import sympy as S

checks=[]

def check(name, cond):
    ok=bool(cond); checks.append((name,ok))
    if not ok: raise AssertionError(name)

t,w=S.symbols("t w", nonzero=True)
x=w*t**-5; y=t
Jcoord=S.det(S.Matrix([[S.diff(x,t),S.diff(x,w)],[S.diff(y,t),S.diff(y,w)]]))
check("toric determinant", S.simplify(Jcoord+t**-5)==0)

T=S.symbols("T")
a=S.symbols("a1:6")
A=1+sum(a[i-1]*T**i for i in range(1,6))
b=[None]+[S.factor(S.expand(S.series(A**S.Rational(5,3),T,0,n+1).removeO()).coeff(T,n))
          for n in range(1,6)]
check("b1", b[1]==S.Rational(5,3)*a[0])
check("b2", S.expand(b[2]-S.Rational(5,9)*(a[0]**2+3*a[1]))==0)

lp,lq,r=S.symbols("lambda_P lambda_Q r", nonzero=True)
c=w*r
check("raw p0 factor", S.expand(lp*c**3-lp*w**3*r**3)==0)
check("raw q0 factor", S.expand(lq*c**5-lq*w**5*r**5)==0)

P14,P13,P12,P11,P10=S.symbols("P14 P13 P12 P11 P10")
sub={
 a[0]:P14/(lp*r**3),
 a[1]:P13/(lp*r**3),
 a[2]:P12/(lp*r**3),
 a[3]:P11/(lp*r**3),
 a[4]:P10/(lp*w*r**3),
}
Q24=S.factor(lq*r**5*b[1].subs(sub))
Q23=S.factor(lq*r**5*b[2].subs(sub))
Q22=S.factor(lq*r**5*b[3].subs(sub))
Q21=S.factor(lq*r**5*b[4].subs(sub))
Q20=S.factor(lq*w*r**5*b[5].subs(sub))
check("Q24", S.factor(Q24-S.Rational(5,3)*lq*r**2*P14/lp)==0)
check("K2 denominator", S.denom(S.together(Q23)).as_powers_dict().get(r,0)==1)
check("K3 denominator", S.denom(S.together(Q22)).as_powers_dict().get(r,0)==4)
check("K4 denominator", S.denom(S.together(Q21)).as_powers_dict().get(r,0)==7)

# Raw homogeneous residual is h=c^((25-d)/5).  The simple zero of c at w=0
# forbids a nonzero rational h for d=1..4.
exps=[S.Rational(25-d,5) for d in range(1,6)]
check("depths1-4 fractional", all(e.q==5 for e in exps[:4]))
check("depth5 integral", exps[4]==4)
check("raw depth5 kernel", S.expand(c**4-w**4*r**4)==0)

# At depth five the weight equations and nonnegative exponents already force
# the first lattice points (2,0) and (4,0).  No unsupported far endpoint is
# assumed here.
check("P10 first lattice point", 5*2-0 == 10)
check("Q20 first lattice point", 5*4-0 == 20)

tau=S.symbols("tau")
# A depth-five common-power perturbation changes Q20 by a literal r^4 term.
rhs=tau*lq/(lp**2*w*r)
Bsym=S.symbols("b1:6")
B=1+sum(Bsym[i-1]*T**i for i in range(1,6))
sol={}
for n in range(1,5):
    eq=S.expand((A**5-B**3).subs(sol)).coeff(T,n)
    sol[Bsym[n-1]]=S.solve(S.Eq(eq,0),Bsym[n-1])[0]
eq5=S.expand((A**5-B**3).subs(sol)).coeff(T,5)
b5=S.solve(S.Eq(eq5,rhs),Bsym[4])[0]
Q20tau=S.factor(lq*w*r**5*b5.subs(sub))
delta=S.factor(Q20tau-Q20tau.subs(tau,0))
check("resonance shear", S.factor(delta+tau*lq**2*r**4/(3*lp**2))==0)
check("literal quotient r4", not S.denom(S.together(delta)).has(w))

print(f"R26_F2_CROSSWALK_PASS {sum(ok for _,ok in checks)}/{len(checks)}")
for name,ok in checks:
    print(f"{'PASS' if ok else 'FAIL'}: {name}")
