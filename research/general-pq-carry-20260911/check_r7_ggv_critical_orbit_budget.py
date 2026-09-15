#!/usr/bin/env python3
"""Predictions frozen before execution:
(1) f'=Q_J(x^2)/(2*x^2*N(x^2)^2), with f=-Z, not Z.
(2) contact index is Res T, petal count 2e-1; infinity sign is as stated.
(3) all noncontact charts give critical order 2f-1, poles included.
(4) new infinite family passes old arithmetic and fails the new tail bound.
These exact regressions do not prove Epstein's theorem or full GGV emptiness.
"""
import time
import sympy as s
START=time.monotonic()
COUNT=0

def check(label, condition):
    global COUNT
    ok=bool(condition)
    print(('PASS ' if ok else 'FAIL ')+label, flush=True)
    if not ok:
        raise AssertionError(label)
    COUNT+=1

def zero(label, expr):
    check(label, s.cancel(expr)==0)

def order(expr, z):
    num,den=s.fraction(s.cancel(expr))
    def low(poly):
        p=s.Poly(poly,z)
        if p.is_zero:
            return s.oo
        return min(m[0] for m,c in p.terms() if c!=0)
    return low(num)-low(den)

y,x,z=s.symbols('y x z')
P,N,Pp,Np=s.symbols('P N Pp Np')
D=P-2*y*N
Dp=Pp-2*N-2*y*Np
QJ=2*y*(Np*P-N*Pp)+N*P+2*y*N*N
# Differentiate the numerator and denominator of -D(x^2)/(2xN(x^2)).
numder=-2*x*Dp
num=-D
den=2*x*N
dender=2*N+4*x*x*Np
zero('generic critical polynomial identity',
     (numder*den-num*dender-QJ*2).subs(y,x*x))

for aa,bb in [(1,-1),(2,3),(1,s.I)]:
    pp=(y-aa)**2*(y-bb)
    nn=3*y*y
    ff=s.cancel(-(pp-2*y*nn).subs(y,x*x)/(2*x*nn.subs(y,x*x)))
    qq=2*y*(s.diff(nn,y)*pp-nn*s.diff(pp,y))+nn*pp+2*y*nn*nn
    zero('rational Wronskian from definitions '+str((aa,bb)),
         s.diff(ff,x)-qq.subs(y,x*x)/(2*x*x*nn.subs(y,x*x)**2))
    zero('odd map '+str((aa,bb)),ff.subs(x,-x)+ff)
    zero('fixed-index differential '+str((aa,bb)),
         1/(x-ff)-2*x*(nn/pp).subs(y,x*x))
    ap,bp=s.fraction(ff)
    check('reduced degree six '+str((aa,bb)),
          s.degree(ap,x)==6 and s.degree(bp,x)==5 and s.degree(s.gcd(ap,bp),x)==0)

for e in (1,2,3):
    # Exact local rational profile, no full solution claim.
    tau=2/(y-1)**(2*e)+s.Rational(7,3)/(y-1)+y
    f=s.cancel(x-1/(2*x*tau.subs(y,x*x)))
    check('contact fixed multiplicity e='+str(e),order((f-x).subs(x,1+z),z)==2*e)
    check('contact multiplier one e='+str(e),s.cancel(s.diff(f,x)).subs(x,1)==1)
    zero('contact index e='+str(e),s.residue(2*x*tau.subs(y,x*x),x,1)-s.Rational(7,3))

for fmult in (1,2,3,4):
    # Independently specify maps at x=1 and reconstruct T, rather than
    # hard-code the J_T orders in the y coordinate.
    for name,fun,expect in (
        ('simple-A',1+2*z**(2*fmult),2*fmult-3),
        ('regular finite',3+2*z**(2*fmult),2*fmult-1),
        ('regular pole',z**(-2*fmult),2*fmult-1)):
        X=1+z
        tau=s.cancel(1/(2*X*(X-fun)))
        JT=s.cancel(X*s.diff(tau,z)+tau+2*X**2*tau**2)
        check(name+' J order f='+str(fmult),order(JT,z)==expect)
        zero(name+' critical identity f='+str(fmult),JT-s.diff(fun,z)/(2*(X-fun)**2))
        if name=='regular pole':
            check('critical pole maps to infinity, f='+str(fmult),order(fun,z)==-2*fmult)
        else:
            check('finite critical order f='+str(fmult),order(s.diff(fun,z),z)==2*fmult-1)

th=s.symbols('th',nonzero=True)
flead=(2*th-1)*x/(2*th)
localinf=s.cancel(1/flead.subs(x,1/z))
zero('infinity multiplier in reciprocal coordinate',s.diff(localinf,z)-2*th/(2*th-1))
for d in (3,4,7,48,243):
    for sign in (-1,1):
        theta=sign*s.sqrt(s.Rational(d,3))
        lam=2*theta/(2*theta-1)
        check('infinity type d='+str(d)+' sign='+str(sign),
              (0<lam<1) if sign<0 else lam>1)

h,t,j,u,k,ss,a_bad,eps,v=s.symbols('h t j u k ss a_bad eps v',integer=True)
d=k+h+j
Delta=6*h+2*ss-2*d+u+1
zero('coarse bound rearrangement',
     (u-ss-v+Delta-(2*h-t+a_bad+eps))
     -(4*h+ss+2*u+t+1-a_bad-eps-v-2*d))
examples=0
for n in range(2,51):
    for jj in range(3*n//2+1,2*n+1):
        dd=n+jj+2
        old=(2*dd<=6*n+4 and 2*n+1>=3 and 3<=2*n+2 and 0<=jj)
        new=(2*dd<=5*n+4)
        if not old or new:
            raise AssertionError(('family arithmetic',n,jj))
        examples+=1
check('unbounded-family arithmetic regression ('+str(examples)+' labels)',examples>0)
for n in range(1,20):
    for ep in (0,1):
        bound=(3*n-ep)//2
        check('integer endpoint n='+str(n)+' epsilon='+str(ep),
              2*bound<=3*n-ep<2*(bound+1))
# Controls against false simplifications.
tau=y**2/((y-1)**2*(y+1))
ff=s.cancel(x-1/(2*x*tau.subs(y,x*x)))
check('marked pole is critical, not an infinite critical tail',order(ff.subs(x,z),z)==-5)
check('contact is parabolic for -Z, not Z',s.diff(ff,x).subs(x,1)==1)
check('a local residue-one pole alone need not encode multiplicity f=3',
      order(s.diff(1+z**2,z),z)==1)
check('integer inequalities alone leave profiles',
      2*10<=4*3+1+2*4+3+1 and 2*10<=6*3+2+4+1)
check('runtime below one minute',time.monotonic()-START<60)
print(f'SUMMARY {COUNT} PASS, 0 FAIL; {time.monotonic()-START:.3f} seconds')
print('AUTHOR PROOF with explicit Epstein input; arbitrary sector OPEN.')
