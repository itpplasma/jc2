#!/usr/bin/env python3
"""R7 global connection/square-class oracle; exact SymPy, no Groebner basis.
Predictions fixed before execution:
  * independent E,K,F syzygy vanishes;
  * origin/contact coefficients from E give the claimed square class;
  * CRT profiles theta=4,beta=-1 and theta=9,beta=1/4 give 60,-3240;
  * an inhomogeneous rational solution can exist outside the marked system;
  * allowing a pole at the marked origin destroys kernel injectivity.
The field-descent and arbitrary-multiplicity statements are hand proofs,
not extrapolations from these regressions. Standalone runtime <60 seconds.
"""
import math
import time
import sympy as s

START = time.perf_counter()
COUNT = 0
y, z = s.symbols('y z')

def check(label, condition):
    global COUNT
    if not bool(condition):
        print('FAIL', label)
        raise AssertionError(label)
    COUNT += 1
    print('PASS', label)

def zero(label, expr):
    check(label, s.cancel(expr) == 0)

def E_of(A, q, b, m=0):
    B = m*q/4-b*y/6
    return 6*(A-q*q/4+B)**2-4*y*A*s.diff(A,y)-6*B*B+b*y*q*q

def rational_square(x):
    x=s.Rational(x)
    return x >= 0 and math.isqrt(int(x.p))**2 == x.p and math.isqrt(int(x.q))**2 == x.q

# Independent jets; E is typed from the original square, not from F.
A, Ap, q, b, m, T = s.symbols('A Ap q b m T')
B = m*q/4-b*y/6
E = 6*(A-q*q/4+B)**2-4*y*A*Ap-6*B*B+b*y*q*q
R = 1-2*y*T
K = q*q-2*m*q+4*b*y-4*A*R
F = Ap-6*y*T*T*A-b*(1+3*y*T)+s.Rational(3,2)*m*q*T
zero('independent original-square connection syzygy',
     E+4*A*y*F-(s.Rational(3,8)*q*q+s.Rational(3,2)*A*(R-2))*K)

# Origin jet derived independently from the first sourced row of E.
eta, aa, bb = s.symbols('eta aa bb', nonzero=True)
for k in (2,3,4,5):
    qq = eta*y**k
    AA = bb*y+aa*y**(2*k)
    row = s.Poly(s.expand(E_of(AA,qq,bb)),y).nth(2*k+1)
    aval = s.solve(row,aa)[0]
    TT = s.cancel((1-(qq**2+4*bb*y)/(4*AA))/(2*y))
    tau = s.cancel(TT/y**(2*k-2)).subs(y,0).subs(aa,aval)
    zero('source coefficient k='+str(k), tau+k*eta**2/(2*bb*(4*k-3)))

# Contact jet from E: the equation at order 2e determines A/q^2.
alpha, qe, ae = s.symbols('alpha qe ae', nonzero=True)
for e in (1,2,3):
    qq = qe*(y-alpha)**e
    AA = ae*(y-alpha)**(2*e)
    row = s.Poly(s.expand(E_of(AA,qq,bb).subs(y,alpha+z)),z).nth(2*e)
    av = s.solve(row,ae)[0]
    zero('contact ratio e='+str(e),av-s.Rational(3,4)*qe**2)
    TT = s.cancel((1-(qq**2+4*bb*y)/(4*AA))/(2*y))
    top = s.cancel(TT*(y-alpha)**(2*e)).subs(y,alpha).subs(ae,av)
    zero('contact top e='+str(e),top+2*bb/(3*qe**2))

k = s.symbols('k', integer=True, positive=True)
tau = -k*eta**2/(2*bb*(4*k-3))
top = -2*bb/(3*qe**2)
zero('source/contact square class, symbolic k',3*(4*k-3)/k*tau*top-(eta/qe)**2)

# Repeated contact algebra check using the full congruence, not root tests.
H = (y-1)**2*(y+2)
J = (y-3)*(y*y+1)
S = y-3
kk=2; bval=s.Rational(7,3)
qq=s.expand(y**kk*H*J)
v=s.cancel(qq/H)
U=s.rem(-2*bval*s.invert(3*v**2,H**2,y),H**2,y)
N=s.expand(H**2*s.diff(S,y)-2*H*s.diff(H,y)*S+U*S)
tauval=-kk*s.expand(H*J).subs(y,0)**2/(2*bval*(4*kk-3))
Xi=s.rem(s.Rational(3*(4*kk-3),kk)*tauval*N*s.invert(S,H,y),H,y)
sq=s.rem(s.expand(H*J).subs(y,0)**2*s.invert(v**2,H,y),H,y)
zero('square class in a NONREDUCED contact algebra',s.rem(Xi-sq,H,y))
norm=s.Rational(3*(4*kk-3),kk)**s.degree(H,y)*tauval**s.degree(H,y)*s.resultant(H,N,y)/s.resultant(H,S,y)
check('contact norm is a rational square in local identity calibration',rational_square(norm))

# Hostile profiles: evaluate from the actual rational functions.
for theta,beta,expected in [(s.Integer(4),s.Integer(-1),s.Integer(60)),
                             (s.Integer(9),s.Rational(1,4),s.Integer(-3240))]:
    PP=(y-1)**2*(y-beta)
    NN=theta*y*y
    TT=NN/PP
    tv=s.cancel(TT/y**2).subs(y,0)
    cv=s.cancel((y-1)**2*TT).subs(y,1)
    obstruction=s.cancel(s.Rational(15,2)*tv*cv)
    zero('CRT exact square obstruction '+str(theta),obstruction-expected)
    check('CRT obstruction nonsquare over Q '+str(theta),not rational_square(obstruction))
    zero('CRT marked origin order '+str(theta),s.cancel(TT/y**2).subs(y,0)-tv)
    zero('CRT simple-A residue '+str(theta),s.cancel((y-beta)*TT).subs(y,beta)-1)
    zero('CRT infinity relation '+str(theta),s.Limit(y*TT,y,s.oo).doit()-theta)

# We do not exclude inhomogeneous solutions merely by an irregular pole.
TT=-1/(2*(y-1)); VV=y-1
zero('inhomogeneous rational solution control',s.diff(VV,y)-6*y*TT**2*VV-(1+3*y*TT))
check('control is outside marked T=O(y^2)',TT.subs(y,0)!=0)
# The nonzero-location hypothesis for injectivity is essential.
TT=1/y; HH=y**6
zero('origin-pole homogeneous kernel control',s.diff(HH,y)-6*y*TT**2*HH)
zero('negative number IS square over C control',s.I**2+1)

# Exact older degree-48 CRT germ: its first additional source row fails.
TT=4*y*y/((y-1)**2*(y+1))
qq=2*s.sqrt(15)*y*y
AA=s.series((qq**2-12*y)/(4*(1-2*y*TT)),y,0,7).removeO()
row6=s.Poly(s.expand(E_of(AA,qq,s.Integer(-3))),y).nth(6)
zero('degree-48 hostile original-square row y^6',row6+1008)

# Both leading roots and b=0 homogeneous controls are retained.
for theta in (s.Integer(1),s.Integer(-1)):
    av=1/(4*(1-2*theta))
    zero('b=0 homogeneous leading root '+str(theta),E_of(av*y**6,y**3,s.Integer(0)))

# Chart controls: no chart-to-scalar map is asserted here.
X,Y=s.symbols('X Y')
def jac(P,Q):
    return s.expand(s.diff(P,X)*s.diff(Q,Y)-s.diff(P,Y)*s.diff(Q,X))
C=X**2*Y*(Y+1)**3; DD=X*Y*(Y+1)
zero('Abhyankar control: bracket C, no perfect-power inference',jac(C,DD)-C)
P=X+Y**2;Q=Y+P**3
zero('triangular automorphism retained',jac(P,Q)-1)
zero('Jacobian-zero composition retained',jac(P**2,P**3))
check('runtime <60 seconds',time.perf_counter()-START<60)
print(f'{COUNT} PASS, 0 FAIL; {time.perf_counter()-START:.3f} seconds')
