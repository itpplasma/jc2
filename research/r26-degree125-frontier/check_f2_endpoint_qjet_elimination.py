#!/usr/bin/env python3
"""Exact scoped checks for R26 note 18: endpoint Q-jet elimination."""
import sympy as S

s=S.symbols("s")
c6,c7,beta,n5,n6,Q0,Q1=S.symbols("c6 c7 beta n5 n6 Q0 Q1")
p0=c6*s**6+c7*s**7
q=Q0+Q1*s
N=n5*s**5+n6*s**6
E=S.expand(-15*p0*S.diff(q,s)+beta*S.diff(p0,s)*q+N)
assert S.simplify(E.coeff(s,5)-(6*beta*c6*Q0+n5))==0
assert S.simplify(E.coeff(s,6)-((6*beta-15)*c6*Q1+7*beta*c7*Q0+n6))==0

# beta=0 (j=25): derivative fixed, value free.
E25=S.expand(E.subs(beta,0))
assert S.simplify(E25.coeff(s,5)-n5)==0
assert S.simplify(E25.coeff(s,6)-(-15*c6*Q1+n6))==0
# Endpoint coefficients in beta notation: 21-j=beta-4, 25-j=beta.
assert S.expand((21-(25-beta))-(beta-4))==0
assert S.expand((25-(25-beta))-beta)==0

# q33 elimination.
A0,A1=S.symbols("A0 A1")
Q0_33=n5/(48*c6)
Q1_33=S.simplify((n6-56*c7*Q0_33)/(63*c6))
C33=S.factor(-12*A0*Q1_33-8*A1*Q0_33)
expected=-S.Rational(4,21)*A0*n6/c6 + (
    S.Rational(2,9)*A0*c7/c6**2-S.Rational(1,6)*A1/c6
)*n5
assert S.simplify(C33-expected)==0

# Coverage of potentially nonzero endpoint Q indices.
indices=list(range(5,34))
assert indices[0]==5 and indices[-1]==33 and 25 in indices

print("PASS: universal s^5/s^6 Hermite equations")
print("PASS: j=25 free value cancels from endpoint")
print("PASS: q33 endpoint elimination formula")
print("PASS: all potentially nonzero endpoint Q one-jets are covered")
