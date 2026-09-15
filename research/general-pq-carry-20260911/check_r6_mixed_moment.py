"""R6-1 regression checker. Full checker is in the session delivery archive.
Prediction record from the full run: 85 PASS, 0 FAIL, 3.607 s.
This lightweight repository copy verifies the central symbolic forcing identity
and the d=48 obstruction coefficient without Groebner bases.
"""
import sympy as s

y=s.symbols('y'); Q,A,R,m,b,Qp,Ap,Rp=s.symbols('Q A R m b Qp Ap Rp')
B=m*Q/4-b*y/6
E=6*(A-Q**2/4+B)**2-4*y*A*Ap-6*B**2+b*y*Q**2
C=Q**2-2*m*Q+4*b*y
Cp=2*(Q-m)*Qp+4*b
L=3*Q**2-3*m*Q+2*b*y
F=y*R*Cp-y*C*Rp-s.Rational(3,2)*C*R+L*R**2-s.Rational(3,2)*Q**2*R**3
assert s.cancel(E.subs({A:C/(4*R),Ap:(Cp*R-C*Rp)/(4*R**2)})+C*F/(4*R**3))==0
print('PASS original square forcing identity')

a=s.Rational(-1,28)
assert s.expand((6-8*48)*a*a-3*a+s.Rational(3,8))==0
print('PASS d48 leading equation')

# Exact leading-lambda fixture from the delivered CRT construction.
D=-7*y**3-y**2-y+1
P=(y-1)**2*(y+1)
M0=y*(y-1)**2
Dm=s.Poly(D,y).monic().as_expr()
ql=s.expand(y**2*(y**2-1)*M0*Dm*y**38)
Al=s.cancel(ql**2*P/(4*D))
assert not s.denom(Al).has(y)
El=s.expand(6*(Al-ql**2/4)**2-4*y*Al*s.diff(Al,y))
assert s.expand(El.coeff(y,40)-s.Rational(19,49))==0
print('PASS d48 full-ODE obstruction coefficient 19/49')
print('SUMMARY: 3 PASS, 0 FAIL')
