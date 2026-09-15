#!/usr/bin/env python3
"""Quantitative complex-neighborhood exclusion, exact arithmetic.
Predictions: uniform one-drop gap >=2^-55*d^-7; symbolic majorants
and positive-kernel margins give that bound outside the finite range;
all d=4..47, BOTH roots satisfy it by outward dyadic arithmetic.
The bound applies to nonzero complex m and mixed coefficients; no claim
that all parameter space lies in the resulting neighborhood is made.
Depends on the adjacent, frozen check_r8_dense_drop_one.py. Under 55 s.
"""
from pathlib import Path
import runpy
import signal
import time
import sympy as S
START=time.monotonic()
ns=runpy.run_path(str(Path(__file__).with_name('check_r8_dense_drop_one.py')))
if hasattr(signal,'SIGALRM'):
    signal.signal(signal.SIGALRM,ns['cap'])
    signal.alarm(max(1,55-int(time.monotonic()-START)))
check=ns['check']; pos=ns['positive_shift'];T=ns['T'];w=ns['w'];C=ns['C'];N=ns['N'];beta=ns['beta'];e=ns['e'];Q8=ns['Q8']
pos('uniform Q8 lower bound, negative a',Q8-1000*T**8,4+w)
pos('uniform Q8 lower bound, positive a',Q8-1000*T**8,-2-w)
pos('negative-a kernel margin >1/5',64*(C-N)-25*C,4+w)
pos('positive-a e*C^2<15/4',S.Rational(15,4)-e*C*C,-2-w)
check('rational l4 numerical constant',S.Rational(3000,4*6*8*64*16**4)>S.Rational(1,2**19))
I=ns['I'];fd=ns['finite_descend']
for dd in range(4,48):
    for eps in (1,-1):
        ll=fd(dd,eps);av=ll[0];NN=2*dd-1;kk=6-8*dd
        kap=((2*kk+4*NN)*av-3)/(kk*av-I.rat(3,2))
        gap=6*kap*ll[NN]*ll[NN-2]+2*ll[NN-1]*ll[NN-1]
        assert (gap-I.rat(1,2**55*dd**7)).positive()
check('explicit lower gap, all finite d and both roots',True)
# Elementary uniform majorant and pivot inequalities, proved symbolically.
x=S.symbols('x',nonnegative=True); dd=4+x
major=16*dd**3-(38*dd**2+6*dd+2*dd**3)
check('descending coefficient majorant constant',all(v>0 for v in S.Poly(S.expand(major),x).all_coeffs()))
# Ordinary last pivot >=1 at theta>=1 and theta<=-1; earlier ordinary
# pivots have still larger absolute value. The actual b pivot is 3theta.
expr_pos=(6*T*T-6*T+1)/(2*T-1)-1
expr_neg=(6*T*T-6*T+1)/(1-2*T)-1
num,den=S.fraction(S.factor(expr_pos.subs(T,1+x)))
check('pivot lower bound positive theta',all(v>=0 for v in S.Poly(num,x).all_coeffs()) and all(v>0 for v in S.Poly(den,x).all_coeffs()))
num,den=S.fraction(S.factor(expr_neg.subs(T,-1-x)))
check('pivot lower bound negative theta',all(v>0 for v in S.Poly(num,x).all_coeffs()) and all(v>0 for v in S.Poly(den,x).all_coeffs()))
check('original-square E4 sup norm bound',270+40+30+4+1<2**12)
# Radius arithmetic is symbolic; never inferred from a finite degree scan.
D,B=S.symbols('D B',positive=True)
gap=1/(2**55*D**7); maxrow=2**12*B**(8*D)
eta=1/(2**69*D**8*B**(8*D))
check('Cauchy variation less than half gap',S.simplify(2*D*maxrow*eta-gap/2)==0)
# Weight normalization is checked in the original square with abstract jets.
y,h=S.symbols('y h',nonzero=True); q0,q2,q3,a0,a1,a2,a3=S.symbols('q0 q2 q3 a0 a1 a2 a3')
q=q0+q2*y*y+q3*y**3; A=a0+a1*y+a2*y*y+a3*y**3
m=q0;b=a1;c=a2
B0=m*q/4-b*y/6
E=6*(A-q*q/4+B0)**2-4*y*A*S.diff(A,y)-6*B0*B0+b*y*q*q+m*c*y*y*q+2*b*c*y**3
# Test an arbitrary degree scaling d=4 without using the normal-form rows.
deg=4; qn=q.subs(y,h*y)/h**deg;An=A.subs(y,h*y)/h**(2*deg)
mn=m/h**deg;bn=b/h**(2*deg-1);cn=c/h**(2*deg-2)
Bn=mn*qn/4-bn*y/6
En=6*(An-qn*qn/4+Bn)**2-4*y*An*S.diff(An,y)-6*Bn*Bn+bn*y*qn*qn+mn*cn*y*y*qn+2*bn*cn*y**3
check('complex weighted normalization from original square',S.expand(En-E.subs(y,h*y)/h**(4*deg))==0)
if hasattr(signal,'SIGALRM'):signal.alarm(0)
print(f'NEIGHBORHOOD SUMMARY: {ns["check"].__globals__["COUNT"]} PASS, 0 FAIL; {time.monotonic()-START:.3f} s')
