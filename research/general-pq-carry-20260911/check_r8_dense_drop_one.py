#!/usr/bin/env python3
"""Exact dense-drop-one exclusion checks. No Groebner basis.
Predictions frozen before execution:
(1) Direct original-square rows yield the stated recurrence and b pivot.
(2) The fixed symbolic inequalities reduce to polynomials with positive
    coefficients after theta=4+z or theta=-2-z.
(3) At d=4..47 BOTH leading roots have epsilon*(-1)^r*l_r>0,
    3<=r<=2d-1. This finite part uses outward-rounded DYADIC INTERVALS,
    not floating-point sign guesses. The remaining d are proved in the note.
(4) The two-root homogeneous boundary survives; omitting b's changed
    pivot is rejected. A 55-second cap applies to the entire checker.
"""
from __future__ import annotations
import math
import signal
import time
from fractions import Fraction
import sympy as S
START=time.monotonic(); COUNT=0

def cap(*_): raise TimeoutError('55-second cap')
if hasattr(signal,'SIGALRM'):
    signal.signal(signal.SIGALRM,cap); signal.alarm(55)
def check(name,condition):
    global COUNT
    if not bool(condition): raise AssertionError('FAIL '+name)
    COUNT+=1; print('PASS',name)
def zero(f): return S.cancel(S.expand(f))==0

# Independent polynomial oracle: the ORIGINAL square, not the reduced rows.
y,z,T,r=S.symbols('y z T r'); A0,A1,Ap,Q,m,b,c=S.symbols('A0 A1 Ap Q m b c')
B=m*Q/4-b*y/6
E=6*(A0-Q**2/4+B)**2-4*y*A0*Ap-6*B**2+b*y*Q**2+m*c*y**2*Q+2*b*c*y**3
u,a3,a4=S.symbols('u a3 a4')
Aj=b*y+c*y*y+a3*y**3+a4*y**4
Ej=S.expand(E.subs({m:0,Q:u*y*y,A0:Aj,Ap:S.diff(Aj,y)}))
check('original square gives E4',zero(Ej.coeff(y,4)+6*b*a3+2*c*c))
check('original square gives E5',zero(Ej.coeff(y,5)+8*c*a3+10*b*a4+S.Rational(3,2)*b*u*u))

# Symbolic-in-degree scalar identities.
d=3*T*T; aa=1/(4*(1-2*T)); kk=6-8*d
C=12*T*T-6*T; beta=3-6*T; N=6*T*T-1; Lmax=N-4
rho=C/(C-1); e=beta*(beta-1)/((C-2)*C*C)
l1=2*aa*rho; l2=aa*rho*rho*(1+e)
alpha=(12-16*d+4*r)*aa-3
check('both leading roots encoded',zero(kk*aa*aa-3*aa+S.Rational(3,8)))
check('ordinary pivot',zero(alpha-4*aa*(r-C)))
check('changed b pivot',zero(kk*aa-S.Rational(3,2)-3*T))

# Direct expansion of the square at d=12 produces the universal series
# differential expression, rather than trusting that expression as an oracle.
ls=S.symbols('l0:5'); PolyL=sum(ls[i]*z**i for i in range(5))
AY=y**24*PolyL.subs(z,1/y); QY=y**12+y**11
Ey=S.expand(E.subs({m:0,b:0,c:0,Q:QY,A0:AY,Ap:S.diff(AY,y)}))
phi=(6-8*12)*PolyL**2+4*z*PolyL*S.diff(PolyL,z)-3*(1+z)**2*PolyL+S.Rational(3,8)*(1+z)**4
check('original square / reversed-series identity',zero(Ey/y**48-phi.subs(z,1/y)))

# Calculate the first four coefficients by independent symbolic expansion.
Lp=aa; coeffs={0:aa}
for j in range(1,5):
    X=S.Symbol('X'); trial=Lp+X*z**j
    row=S.expand(kk*trial**2+4*z*trial*S.diff(trial,z)-3*(1+z)**2*trial+S.Rational(3,8)*(1+z)**4).coeff(z,j)
    value=S.factor(-row.subs(X,0)/S.diff(row,X)); coeffs[j]=value; Lp+=value*z**j
check('linear response l1',zero(coeffs[1]-l1))
check('quadratic response l2',zero(coeffs[2]-l2))
P=432*T**5-972*T**4+726*T**3-153*T**2-40*T+15
Q8=3456*T**8-8640*T**7+7200*T**6-864*T**5-2220*T**4+1302*T**3-137*T**2-72*T+15
delta=-P/Q8
check('initial relative loss',zero(-rho*coeffs[3]/coeffs[4]-1-delta))

# Recurrence identity after rescaling l_r = epsilon*(-1)^r*rho^r U_r.
mu=1-2*beta/(C*(C-r))
lam=(e*(C-beta-r)+beta/C**2)/(C-r)
p1=2*((C-r)-beta/C)/(C-r)
p2=((1+e)*(C-r)-beta*((2*C-1)/C**2+e))/(C-r)
check('actual preceding coefficient',S.cancel(S.together(p1-(2*(kk+2*r)*l1-6)/(alpha*rho)))==0)
check('actual second preceding coefficient',S.cancel(S.together(p2-(2*(kk+2*r)*l2-3)/(alpha*rho**2)))==0)
check('difference recurrence coefficient',zero(p1-(1+mu)))
check('difference recurrence potential',zero(p2-(mu+lam)))
check('nonnegative potential monotonicity formula',zero(lam-e-beta*(1/C**2-e)/(C-r)))
check('e exceeds 1/C^2',zero((e-1/C**2)-((S.Rational(2,3)*beta**2+2)/((C-2)*C**2))))

# Fixed-degree polynomial inequalities; no extrapolation in theta.
w=S.symbols('w',nonnegative=True)
def positive_shift(name,expr,sub):
    num,den=S.fraction(S.factor(expr))
    nn=S.Poly(S.expand(num.subs(T,sub)),w)
    dd=S.Poly(S.expand(den.subs(T,sub)),w)
    check(name,all(v>=0 for v in nn.all_coeffs()) and nn.nth(0)>0
               and all(v>=0 for v in dd.all_coeffs()) and dd.nth(0)>0)
positive_shift('negative-a: P(theta)>0',P,4+w)
positive_shift('negative-a: Q8(theta)>0',Q8,4+w)
positive_shift('positive-a: Q8(theta)>0',Q8,-2-w)
positive_shift('positive-a: delta<1/C',1/C-delta,-2-w)
positive_shift('positive-a: e*C^2<4',4-beta*(beta-1)/(C-2),-2-w)
lamN=S.factor(lam.subs(r,N))
positive_shift('negative-a: Volterra mass bound',1-lamN*Lmax*(Lmax+1),4+w)
positive_shift('negative-a: product bound P_mu<2',4*(C-N)-C,4+w)
positive_shift('negative-a: damping exponent <=1/3',1-3*(2*(-beta)/C),4+w)
check('C-N-beta=2d-2',zero(C-N-beta-(2*d-2)))

# Exact dyadic interval arithmetic for the finite part. Every arithmetic
# operation rounds OUTWARDS using integer floor/ceiling; no float is used.
BITS=2048; SCALE=1<<BITS
class I:
    __slots__=('lo','hi')
    def __init__(self,lo,hi=None):
        self.lo=lo; self.hi=lo if hi is None else hi
        if self.lo>self.hi: raise ValueError('reversed interval')
    @staticmethod
    def rat(p,q=1):
        if q<0: p,q=-p,-q
        return I((p*SCALE)//q,-((-p*SCALE)//q))
    def __add__(self,o):
        if not isinstance(o,I):o=I.rat(o)
        return I(self.lo+o.lo,self.hi+o.hi)
    __radd__=__add__
    def __neg__(self):return I(-self.hi,-self.lo)
    def __sub__(self,o):return self+-o if isinstance(o,I) else self+(-o)
    def __rsub__(self,o):return -self+o
    def __mul__(self,o):
        if not isinstance(o,I):o=I.rat(o)
        vs=(self.lo*o.lo,self.lo*o.hi,self.hi*o.lo,self.hi*o.hi)
        return I(min(vs)//SCALE,-((-max(vs))//SCALE))
    __rmul__=__mul__
    def inv(self):
        if self.lo<=0<=self.hi:raise ZeroDivisionError('interval contains zero')
        return I((SCALE*SCALE)//self.hi,-((-(SCALE*SCALE))//self.lo))
    def __truediv__(self,o):
        if not isinstance(o,I):o=I.rat(o)
        return self*o.inv()
    def __rtruediv__(self,o):return self.inv()*o
    def positive(self):return self.lo>0
    def contains(self,f):return self.lo*f.denominator<=f.numerator*SCALE<=self.hi*f.denominator

# Arithmetic oracle checks, including negative denominators.
for p,q in [(-7,3),(2,7),(13,5),(-19,11)]:
    X=I.rat(p,q); xx=Fraction(p,q)
    for v,wq in [(3,8),(-5,9)]:
        Y=I.rat(v,wq); yy=Fraction(v,wq)
        assert (X+Y).contains(xx+yy) and (X-Y).contains(xx-yy)
        assert (X*Y).contains(xx*yy) and (X/Y).contains(xx/yy)
check('outward interval arithmetic against rationals',True)

def finite_descend(dd,eps):
    low=math.isqrt((dd*SCALE*SCALE)//3)
    theta=I(low,low+1)
    if eps<0:theta=-theta
    av=1/(4*(1-2*theta)); K=6-8*dd; NN=2*dd-1
    ll=[av]+[I.rat(0) for _ in range(NN)]
    q2=[1,2,1];q4=[1,4,6,4,1]
    for j in range(1,NN+1):
        sq=sum((ll[i]*ll[j-i] for i in range(1,j)),I.rat(0))
        lq=sum((ll[j-i]*q2[i] for i in (1,2) if i<=j),I.rat(0))
        H=(K+2*j)*sq-3*lq+(I.rat(3*q4[j],8) if j<=4 else I.rat(0))
        pivot=(2*K+4*j)*av-3
        ll[j]=-H/pivot
        if j>=3 and not (eps*((-1)**j)*ll[j]).positive():
            raise AssertionError(f'finite sign failed d={dd}, eps={eps}, r={j}')
    kap=((2*K+4*NN)*av-3)/(K*av-I.rat(3,2))
    assert kap.positive()
    bval=kap*ll[NN]; cval=ll[NN-1]; a3val=ll[NN-2]
    assert (6*bval*a3val+2*cval*cval).positive()
    return ll
for dd in range(4,48):
    for eps in (1,-1):finite_descend(dd,eps)
    check(f'finite exact two-root sign certificate d={dd}',True)

# Independent exact ascending-y oracle at rational leading roots d=12.
# Here the actual b source is included at its pivot, rather than inferred.
for av in (S.Rational(-1,12),S.Rational(1,20)):
    AY=av*y**24; QY=y**12+y**11; X=S.Symbol('X')
    for j in range(23,1,-1):
        trial=AY+X*y**j
        row=S.expand(E.subs({m:0,b:0,c:0,Q:QY,A0:trial,Ap:S.diff(trial,y)})).coeff(y,24+j)
        AY+=S.cancel(-row.subs(X,0)/S.diff(row,X))*y**j
    cv=S.expand(AY).coeff(y,2);trial=AY+X*y
    row=S.expand(E.subs({m:0,b:X,c:cv,Q:QY,A0:trial,Ap:S.diff(trial,y)})).coeff(y,25)
    bv=S.cancel(-row.subs(X,0)/S.diff(row,X));AY+=bv*y
    residual=S.expand(E.subs({m:0,b:bv,c:cv,Q:QY,A0:AY,Ap:S.diff(AY,y)}))
    check(f'actual high rows d=12 a={av}',all(residual.coeff(y,j)==0 for j in range(25,49)))
    check(f'actual origin failure d=12 a={av}',residual.coeff(y,4)<0)

# Hostile controls admitted only at their actual scope.
x=S.Symbol('x')
def jac(P,Q):return S.expand(S.diff(P,x)*S.diff(Q,y)-S.diff(P,y)*S.diff(Q,x))
C0=x*x*y*(y+1)**3;D0=x*y*(y+1)
check('Abhyankar bracket retained',jac(C0,D0)==C0.expand())
P0=x+y**5;Q0=y+P0**3
check('automorphism bracket retained',jac(P0,Q0)==1)
check('Jacobian-zero composition retained',jac(P0**2,P0**3)==0)
for av in (S.Rational(-1,12),S.Rational(1,20)):
    AY=av*y**24;QY=y**12
    check(f'homogeneous u=0 boundary a={av}',zero(E.subs({m:0,b:0,c:0,Q:QY,A0:AY,Ap:S.diff(AY,y)})))
if hasattr(signal,'SIGALRM'):signal.alarm(0)
print(f'SUMMARY: {COUNT} PASS, 0 FAIL; {time.monotonic()-START:.3f} s')
