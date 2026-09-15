#!/usr/bin/env python3
"""R8-4 mixed cubic kernel: exact original-square and sign certificates.
Predictions (made before execution): the cubic response is symmetric;
its numerator is strictly decreasing in each index on [1,d-2]^3;
its minimum is the positive all-equal upper corner, at BOTH roots.
No generic-complex positivity, higher-order sign, or all-d emptiness is
asserted. Rational identities are symbolic, not inferred from a scan.
"""
import signal
import time
import sympy as S
START=time.monotonic(); COUNT=0

def cap(*_):
    raise TimeoutError('55-second checker cap')
if hasattr(signal,'SIGALRM'):
    signal.signal(signal.SIGALRM,cap); signal.alarm(55)

def check(name, condition):
    global COUNT
    if not condition:
        raise AssertionError('FAIL '+name)
    COUNT+=1; print('PASS '+name)

T,r,s,t,z,w=S.symbols('T r s t z w')
C=12*T*T-6*T; a=1/(4*(1-2*T)); k=6-24*T*T; n=3*T*T-2
D=lambda e:(2*k+4*e)*a-3
l=lambda x:S.factor((6*a-S.Rational(3,2))/D(x))
M=lambda x,y:S.factor(-((k+2*(x+y))*l(x)*l(y)-3*a-3*(l(x)+l(y))+S.Rational(9,4))/D(x+y))
N=S.factor(S.Rational(2,3)*(k+2*(r+s+t))*(l(r)*M(s,t)+l(s)*M(r,t)+l(t)*M(r,s))-(l(r)+l(s)+l(t))-2*(M(r,s)+M(r,t)+M(s,t))+S.Rational(3,2))
e1=r+s+t; e2=r*s+r*t+s*t; e3=r*s*t
H=(3456*T**6-6912*T**5+5184*T**4-1728*T**3+216*T*T
   +(-288*T**4+480*T**3-264*T*T+48*T)*e1
   +(2-4*T)*(e1*e1+e2)+e1*e2-e3)
claim=3*r*s*t*H/(2*(C-r)*(C-s)*(C-t)*(C-r-s)*(C-r-t)*(C-s-t))
check('symbolic mixed kernel identity',S.cancel(N-claim)==0)
# Independent oracle: expand original square with multivariate weighted Euler.
# a1,a2,a3 are first responses; b12,b13,b23 are ordered second responses.
X,Y,Z=S.symbols('X Y Z'); aa,bb,cc,uv,uw,vw,lam,dd=S.symbols('aa bb cc uv uw vw lam dd')
Q=1+X+Y+Z
L=lam+aa*X+bb*Y+cc*Z+2*uv*X*Y+2*uw*X*Z+2*vw*Y*Z
Euler=lambda F:r*X*S.diff(F,X)+s*Y*S.diff(F,Y)+t*Z*S.diff(F,Z)
# A=y^(2d)L(1/y), so y*A'/y^(2d)=2d*L-Euler(L).
original=6*(L-Q*Q/4)**2-4*L*(2*dd*L-Euler(L))
xyz=S.Poly(S.expand(original),X,Y,Z).coeff_monomial(X*Y*Z)
expected=4*(6-8*dd+2*(r+s+t))*(aa*vw+bb*uw+cc*uv)-6*(aa+bb+cc)-12*(uv+uw+vw)+9
check('XYZ coefficient directly from original square',S.expand(xyz-expected)==0)
check('XYZ coefficient is six times mixed kernel definition',S.expand(expected/6-(S.Rational(2,3)*(6-8*dd+2*(r+s+t))*(aa*vw+bb*uw+cc*uv)-(aa+bb+cc)-2*(uv+uw+vw)+S.Rational(3,2)))==0)
A=-288*T**4+480*T**3-264*T*T+48*T
J=A+w*w+(6-12*T)*w+2*r*(w+2-4*T)
check('partial derivative only depends on other-index sum',S.expand(S.diff(H,r)-J.subs(w,s+t))==0)
check('derivative affine in first index',S.diff(J,r,2)==0)
check('derivative convex in other-index sum',S.diff(J,w,2)==2)
corner_factors=[
 8*(6*T*T-7*T+3)*(6*T*T-3*T-1),
 4*(3*T-1)*(21*T**3-27*T*T+13*T-3),
 8*T*(3*T-1)*(12*T*T-15*T+5),
 8*T*(9*T-7)*(3*T*T-3*T+2)]
for j,((rr,ww),fac) in enumerate(zip([(1,2),(1,2*n),(n,2),(n,2*n)],corner_factors)):
    check(f'derivative corner {j} factorization',S.expand(-J.subs({r:rr,w:ww})-fac)==0)
    for name,root in [('positive',1+z),('negative',-1-z)]:
        p=S.Poly(S.expand(fac.subs(T,root)),z)
        check(f'negative derivative corner {j}, {name} root',p.nth(0)>0 and all(x>=0 for x in p.all_coeffs()))
minimum=8*(3*T*T-3*T+2)**2*(15*T*T-12*T+1)
check('global minimum factorization',S.expand(H.subs({r:n,s:n,t:n})-minimum)==0)
for name,root in [('positive',1+z),('negative',-1-z)]:
    for label,pol in [('minimum',minimum),('pair denominator',C-2*n),('single denominator',C-n)]:
        p=S.Poly(S.expand(pol.subs(T,root)),z)
        check(label+', '+name+' root',p.nth(0)>0 and all(x>=0 for x in p.all_coeffs()))
# Repeated-index import: verify new formula specializes to the cited old one.
old=3*r**3*(r+12*T*T-12*T+3)/(2*(6*T*T-3*T-r)*(C-r)**3)
check('agrees with existing repeated-index kernel',S.cancel(N.subs({s:r,t:r})-old)==0)
# Complex cancellation is possible even with positive scalar coefficients.
i=S.I
check('positive coefficients do not forbid complex cancellation',1+i*i==0)
# General finite quotient and bracket controls: no false Keller/real inference.
x,y=S.symbols('x y');F=x+y**3; G=y+F**2
Jaco=lambda P,Q:S.expand(S.diff(P,x)*S.diff(Q,y)-S.diff(P,y)*S.diff(Q,x))
check('triangular automorphism control',Jaco(F,G)==1)
check('composition control',Jaco(F**2,F**3)==0)
Ab=x*x*y*(y+1)**3;Db=x*y*(y+1)
check('Abhyankar control',S.expand(Jaco(Ab,Db)-Ab)==0)
if hasattr(signal,'SIGALRM'): signal.alarm(0)
print(f'SUMMARY: {COUNT} PASS, 0 FAIL; {time.monotonic()-START:.3f} s')
