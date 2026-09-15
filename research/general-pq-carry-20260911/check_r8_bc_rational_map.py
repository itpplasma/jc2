#!/usr/bin/env python3
"""Exact regression/oracle checks for R8-4 rational-map ramification note.

Predictions fixed before execution: nested-square identity is exactly 8E;
the D,W,T form is exactly 32E/y^2; Phi has the displayed form; the first
high-drop response reduces to the claimed theta formula; the z-substitution
produces the Pell identity; both Riemann-Hurwitz arithmetic bounds simplify
as stated. Finite d checks are regressions only, never the all-d proof.
No Groebner bases, external CAS, numerical root guesses, or repository imports.
Hard cap 55 seconds.
"""
import signal
import time
import sympy as s

START=time.monotonic(); N=0

def timeout(*_):
    raise TimeoutError('55-second cap')
if hasattr(signal,'SIGALRM'):
    signal.signal(signal.SIGALRM,timeout); signal.alarm(55)

def ck(label,test):
    global N
    if not bool(test):
        raise AssertionError('FAIL '+label)
    N+=1; print('PASS '+label)

y,q,A,Ap,b,c,D,Dp,W,T=s.symbols('y q A Ap b c D Dp W T')
E=6*(A-q**2/s.Integer(4)-b*y/s.Integer(6))**2-4*y*A*Ap-s.Rational(1,6)*b**2*y**2+b*y*q**2+2*b*c*y**3
nested=3*(4*A-q**2-2*b*y)**2-(32*y*A*Ap-32*b*y*A+12*b**2*y**2-16*b*c*y**3)
ck('nested square equals 8E',s.expand(nested-8*E)==0)

Esub=s.expand(E.subs({A:y*D,Ap:D+y*Dp,q**2:y*W}))
maplhs=s.expand(3*(8*D-2*W-4*b)**2+64*b*c*y-48*b**2-128*D*(D+y*Dp-b))
ck('DWT equation equals 32E/y^2',s.factor(maplhs-32*Esub/y**2)==0)
phi=s.cancel((8*D-2*W-4*b+4*b)/(8*D))
ck('Phi exact formula',s.cancel(phi-(1-W/(4*D)))==0)

# Independent coefficient extraction for the first active top drop.
th,r,p,l,t=s.symbols('th r p l t')
d=3*th**2; a=1/(4*(1-2*th)); kap=6-8*d
# At t^r only linear contributions from p,l occur because earlier drops vanish.
coef_l=2*kap*a+4*r*a-3
coef_p=-6*a+s.Rational(3,2)
lr=s.factor(-coef_p*p/coef_l)
claimed_lr=s.factor(3*p*th/(r-12*th**2+6*th))
ck('first high A response',s.simplify(lr-claimed_lr)==0)
phi_r=s.factor(-(1/(4*a))*(2*p-lr/a))
claimed_phi=s.factor(2*p*r*(2*th-1)/(r-12*th**2+6*th))
ck('first Phi response',s.simplify(phi_r-claimed_phi)==0)
ck('Phi infinity value',s.simplify(1-1/(4*a)-2*th)==0)

# Direct polynomial test of the same coefficient at concrete symbolic r=5.
r0=5
Q=1+p*t**r0
L=a+l*t**r0
F=s.expand(kap*L**2+4*t*L*s.diff(L,t)-3*L*Q**2+s.Rational(3,8)*Q**4)
coef=s.expand(F).coeff(t,r0)
ck('direct source-free row r=5',s.simplify(coef-(coef_l.subs(r,r0)*l+coef_p*p))==0)

z=s.symbols('z')
Y=s.Rational(3,4)*(1-z**2)
ck('z substitution left side',s.simplify((3*T**2+64*Y-48)/(48*z**2)-(T**2/(16*z**2)-1))==0)

# Riemann-Hurwitz arithmetic, kept symbolic.
di,sq,sD,sF,rr=s.symbols('di sq sD sF rr', integer=True)
n=2*di-1
ck('Phi RH defect',s.expand((2*di-2-sq)+(2*di-1-sD)+(rr-1)-(2*n-2))==rr-sq-sD)
Ng=4*di-2
ck('Psi generic RH defect',s.expand((4*di-4)+(2*Ng-2*sF)-(2*Ng-2))==4*di-2-2*sF)
Ne=4*di-3
ck('Psi exceptional RH defect',s.expand((Ne-1)+(2*Ne-2*(sF-1))-(2*Ne-2))==4*di-2*sF)

# Exact algebraic regressions: denominator of the first response is nonzero for
# all admissible first drops in these degrees and both roots. The note proves
# this for all d; this loop is only an oracle against transcription errors.
for degree in (4,5,6,7,8,12,27,48):
    for sign in (-1,1):
        theta=sign*s.sqrt(s.Rational(degree,3))
        vals=[]
        for drop in range(1,degree-1):
            den=s.simplify(drop-4*degree+6*theta)
            vals.append(s.simplify(den)!=0)
        ck(f'first-response denominators d={degree} sign={sign}',all(vals))

# Degree/fibre arithmetic regressions independent of any root coordinates.
for degree in range(4,13):
    nn=2*degree-1
    for k in range(2,degree+1):
        nonzero_degree=degree-k
        ck(f'Phi=1 fibre degree d={degree} k={k}',(2*k-1)+2*nonzero_degree==nn)

print(f'{N} PASS, 0 FAIL, {time.monotonic()-START:.3f} seconds')
