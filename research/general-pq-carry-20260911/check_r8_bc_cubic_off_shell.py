#!/usr/bin/env python3
"""Predictions fixed before execution: the divided difference of the original
square is the claimed cubic regardless of E=0; the norm and infinity-leading
identities hold off shell; an explicit both-root all-d control satisfies the
whole high prefix above 2d+2 but has E4=-2. The chosen positive nonsquare
remains nonsquare after adjoining i. Symbolic d proves the prefix;
small-degree ascending-y checks are independent regressions. No Groebner
bases, numerical roots, network, or repository imports. Hard cap: 55 seconds.
"""
import signal
import time
import sympy as s
START=time.monotonic()
N=0

def cap(*args):
    raise TimeoutError('55-second cap')
if hasattr(signal,'SIGALRM'):
    signal.signal(signal.SIGALRM,cap)
    signal.alarm(55)

def ck(label, test):
    global N
    if not bool(test):
        raise AssertionError('FAIL '+label)
    N+=1
    print('PASS '+label)

y,X,z,A,J,m,b,c,h=s.symbols('y X z A J m b c h')

def square(q,AA,yAAp,mm,bb,cc):
    B=mm*q/4-bb*y/6
    return s.expand(6*(AA-q*q/4+B)**2-4*AA*yAAp-6*B*B+bb*y*q*q+mm*cc*y*y*q+2*bb*cc*y**3)

p=s.Rational(8,3)*square(X+m/2,A,J,m,b,c)
pz=p.subs(X,z)
cubic=s.div(p-pz,X-z,X)[0]
U=-8*A+4*b*y-s.Rational(3,2)*m*m
W=m*(4*b*y+s.Rational(8,3)*c*y*y-m*m)
expected=X**3+z*X**2+(z*z+U)*X+z**3+U*z+W
ck('divided difference from original square',s.expand(cubic-expected)==0)
ck('remainder is zero without any equation',s.div(p-pz,X-z,X)[1]==0)
H=2*z*z+U
new=s.expand(cubic.subs(X,h-z))
ck('norm cubic off shell',s.expand(new-(h**3-2*z*h*h+H*h+W))==0)
ck('norm computed by resultant',s.expand(s.resultant(new,h,h)+W)==0)
ck('origin cubic discriminant off shell',s.factor(s.discriminant(cubic.subs({y:0,z:m/2,A:-m*m/4}),X))==-16*m**6)
T,D,a,L=s.symbols('T D a L')
fd=(6-8*D)*a*a-3*a+s.Rational(3,8)
ck('a=1/4 cannot occur',s.simplify(fd.subs(a,s.Rational(1,4))+D/2)==0)
ck('a=1/8 cannot occur',s.simplify(fd.subs(a,s.Rational(1,8))-(3-4*D)/32)==0)
leading=(L+1)*(L*L+1-8*a)
ck('cubic leading polynomial',s.expand(leading-(L**3+L*L+(1-8*a)*L+1-8*a))==0)
Y=s.symbols('Y')
aT=1/(4*(1-2*T));rT=-1/(2*(3*T-2));dT=3*T*T
AA=aT*Y*Y+rT*Y+y+y*y-s.Rational(1,4)
yAp=2*dT*aT*Y*Y+dT*rT*Y+y+2*y*y
control=s.Poly(square(Y+1,AA,yAp,1,1,1),Y,y)
ck('top two Y powers vanish identically',all(s.cancel(v)==0 for (i,j),v in control.terms() if i>=3))
ck('origin E4=-2',s.cancel(control.coeff_monomial(y**4)+2)==0)
ck('other origin rows through three vanish',all(s.cancel(control.coeff_monomial(y**j))==0 for j in range(4)))
# For every nonzero symbolic coefficient its exponent i*d+j is <=2*d+2
# for d>=5. This is an exact affine inequality, not degree interpolation.
for (i,j),value in control.terms():
    if s.cancel(value)!=0:
        ck(f'uniform degree term Y^{i} y^{j}',i<=2 and (2-i)*5+2-j>=0)
for degree in (5,6,12):
    for sign in (-1,1):
        theta=sign*s.sqrt(s.Rational(degree,3))
        a0=1/(4*(1-2*theta));r0=-1/(2*(3*theta-2))
        Q=y**degree+1
        AP=a0*y**(2*degree)+r0*y**degree+y*y+y-s.Rational(1,4)
        # Independent ascending-y derivative, not weighted Y differentiation.
        residual=s.Poly(square(Q,AP,y*s.diff(AP,y),1,1,1),y)
        ck(f'ascending high prefix d={degree}, sign={sign}',all(s.simplify(residual.nth(j))==0 for j in range(2*degree+3,4*degree+1)))
        ck(f'ascending E4 d={degree}, sign={sign}',residual.nth(4)==-2)
        ck(f'normalized jets d={degree}, sign={sign}',AP.subs(y,0)==-s.Rational(1,4) and s.diff(AP,y).subs(y,0)==1 and s.diff(AP,y,2).subs(y,0)==2 and Q.subs(y,0)==1 and s.diff(Q,y).subs(y,0)==0)
for degree in (4,5,6,8,12):
    base=s.sqrt(s.Rational(degree,3))
    K=s.QQ.algebraic_field(base,s.I)
    r0=s.integer_nthroot(degree//6,2)[0] if degree%6==0 else 0
    u0=3 if degree==6*r0*r0 else 2
    try:
        K.from_sympy(s.sqrt(u0)); absent=False
    except s.polys.polyerrors.CoercionFailed:
        absent=True
    ck(f'nonsquare survives adjoining i d={degree}',absent)
print(f'{N} PASS, 0 FAIL, {time.monotonic()-START:.3f} seconds')
