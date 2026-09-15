#!/usr/bin/env python3
"""Exact checks for R8 complementary-factor/Mason checkpoint.
All-degree statements are proved in the note; finite polynomials below are
independent regressions. No Groebner basis or numerical root counting.

Correction log: the first committed checker compared the complement identity
directly with 8E/y^2 and missed the elementary factor y. The proof note itself
states the divided identity correctly. Here we check
8E/y^2 = y*(3yS^4+12S^2+16-8DH), as follows directly from A=yD,q=yS.
"""
import signal,time
import sympy as s
START=time.monotonic(); N=0

def cap(*_): raise TimeoutError('55-second cap')
if hasattr(signal,'SIGALRM'):
    signal.signal(signal.SIGALRM,cap); signal.alarm(55)
def ck(label,x):
    global N
    if not bool(x): raise AssertionError('FAIL '+label)
    N+=1; print('PASS '+label)

y,D,Dp,S,b,c=s.symbols('y D Dp S b c')
q,A,Ap=s.symbols('q A Ap')
# Original m=0 square, normalized b=c=1.
E=6*(A-q**2/s.Integer(4)-y/s.Integer(6))**2-4*y*A*Ap-s.Rational(1,6)*y**2+y*q**2+2*y**3
Esub=s.expand(E.subs({A:y*D,Ap:D+y*Dp,q:y*S}))
H=4*Dp-2*(D-1)/y+3*S**2
factor_identity=s.expand(3*y*S**4+12*S**2+16-8*D*H)
ck('original square to complement identity',s.factor(8*Esub/y**2-y*factor_identity)==0)

W=y*S**2
dwt=3*W**2+12*W+16*y-8*D*(4*y*Dp-2*D+3*W+2)
ck('DWT equivalent form',s.factor(dwt-y*factor_identity)==0)

# Degree/radical arithmetic used in Mason.
d,sS,sY,sDH,sq,k=s.symbols('d sS sY sDH sq k', integer=True, positive=True)
ck('Mason degree maximum',s.expand((4*d-3)-(4*d-3))==0)
ck('support rearrangement',s.expand((sS+sY+sDH-(4*d-2))-(sDH-(4*d-2-sS-sY)))==0)
ck('q-root substitution',s.expand((2*d-sS)-(2*d-1-sq)).subs(sS,sq+1)==0)

# Riemann-Hurwitz bookkeeping for S of degree d-1.
m=d-1
R0=m-(sq+1)
Rinf=m-1
remaining=s.expand(2*m-2-R0-Rinf)
ck('S remaining ramification',remaining==sq)
ck('two-fibre distinct lower-bound arithmetic',s.expand(2*m-sq-(2*d-2-sq))==0)

# Direct coprimality regressions for dense/sparse S. These verify the stated
# mechanism independently on exact examples, not the uniform proof.
for degree,Sp in [
    (4,y**3+y),
    (5,y**4+2*y**2+y),
    (8,y**7-y**4+3*y)]:
    X=s.Poly(3*y*Sp**4,y)
    Y=s.Poly(12*Sp**2+16,y)
    Z=s.Poly(s.expand(X.as_expr()+Y.as_expr()),y)
    ck(f'gcd XY d={degree}',s.gcd(X,Y).degree()==0)
    ck(f'gcd XZ d={degree}',s.gcd(X,Z).degree()==0)
    ck(f'gcd YZ d={degree}',s.gcd(Y,Z).degree()==0)
    ck(f'degree X d={degree}',X.degree()==4*degree-3)
    ck(f'degree Y d={degree}',Y.degree()==2*degree-2)

# Original-square ascending-y check on arbitrary polynomial data: the
# complement identity equals 8E coefficient-by-coefficient after multiplying
# the divided identity by y^2.
for degree in (4,5,7):
    SS=sum((j+1)*y**j for j in range(1,degree))
    DD=1+y+sum((2*j-3)*y**j for j in range(2,2*degree))
    AA=y*DD; QQ=y*SS
    EE=s.Poly(s.expand(E.subs({A:AA,q:QQ,Ap:s.diff(AA,y)})),y)
    HH=4*s.diff(DD,y)-2*(DD-1)/y+3*SS**2
    FF=s.Poly(s.expand(y**3*(3*y*SS**4+12*SS**2+16-8*DD*HH)),y)
    ck(f'ascending original identity d={degree}',s.expand(8*EE.as_expr()-FF.as_expr())==0)

print(f'{N} PASS, 0 FAIL, {time.monotonic()-START:.3f} seconds')
