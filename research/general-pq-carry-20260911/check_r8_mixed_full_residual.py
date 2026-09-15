#!/usr/bin/env python3
"""R8 full-residual regression oracle (SymPy only; no Groebner bases).
Predictions frozen before execution:
  exact perturbation identity, E4=m^2(eta^2+5*b*tau2-m^2*tau3/2);
  first mismatches (4),(5) with nonzero coefficients; q2=0 stays a stratum;
  both homogeneous leading-root controls and the d=3 family survive.
The E oracle is always constructed from the original square definition.
Finite k,L,d checks are regressions, not proofs of uniform quantifiers.
"""
import signal
import time
import sympy as s

signal.signal(signal.SIGALRM, lambda *_: (_ for _ in ()).throw(TimeoutError('55 s cap')))
signal.alarm(55)
START=time.perf_counter()
y=s.symbols('y')
COUNT=0

def check(label, value):
    global COUNT
    if not bool(value):
        raise AssertionError('FAIL '+label)
    COUNT += 1
    print('PASS '+label)

def zero(label, value):
    check(label, s.cancel(s.expand(value)) == 0)

def trunc(value, n):
    return s.series(value, y, 0, n).removeO().expand()

def E(A, q, b, m, Ap=None):
    if Ap is None:
        Ap=s.diff(A,y)
    B=m*q/4-b*y/6
    return s.expand(6*(A-q*q/4+B)**2-4*y*A*Ap-6*B*B+b*y*q*q)

def first(poly):
    return min((j[0] for j,c in s.Poly(s.expand(poly),y).terms() if c != 0),default=s.oo)

# Independent jets: derive the change directly from the square.
A,Ap,q,qp,b,m,T,Tp,delta,dp=s.symbols('A Ap q qp b m T Tp delta dp')
R=1-2*y*T
C=q*q-2*m*q+4*b*y
A0=C/(4*R)
Ap0=(2*(q-m)*qp+4*b)/(4*R)-C*(-2*T-2*y*Tp)/(4*R**2)
DA=(2*(q-m)*delta+delta**2)/(4*R)
DAp=(2*qp*delta+2*(q-m)*dp+2*delta*dp)/(4*R)-(2*(q-m)*delta+delta**2)*(-2*T-2*y*Tp)/(4*R**2)
F=Ap0-6*y*T*T*A0-b*(1+3*y*T)+s.Rational(3,2)*m*q*T
DF=DAp-6*y*T*T*DA+s.Rational(3,2)*m*T*delta
zero('exact difference all strata', E(A0+DA,q+delta,b,m,Ap0+DAp)-E(A0,q,b,m,Ap0)+4*y*((A0+DA)*DF+DA*F))

eta,t2,t3,t4,h=s.symbols('eta t2 t3 t4 h')
qq=m+eta*y**2
TT=t2*y**2+t3*y**3+t4*y**4
AA=trunc((qq*qq-2*m*qq+4*b*y)/(4*(1-2*y*TT)),6)
EE=E(AA,qq,b,m)
zero('m nonzero first row',EE.coeff(y,4)-m*m*(eta*eta+5*b*t2-m*m*t3/2))
for i in range(4):
    zero('m nonzero lower row '+str(i),EE.coeff(y,i))
zero('zero q2 retained in first row',EE.coeff(y,4).subs(eta,0)-m*m*(5*b*t2-m*m*t3/2))

# Differences of arbitrary germs validate leading sensitivity without using
# the note's F expression in the oracle. Lower terms agree even off solution.
for mm in [s.Integer(0),s.Integer(2),1+s.I]:
    for k in ([2,3,4] if mm==0 else [2]):
        for L in [k+1,k+3]:
            bv=s.Integer(3); et=2+s.I
            q0=mm+et*y**k+y**(k+1)
            q1=q0+h*y**L
            TT=y**(2*k-2)*(2+3*y+y*y)
            row=L+k+1 if mm==0 else L+2
            As=[trunc((v*v-2*mm*v+4*bv*y)/(4*(1-2*y*TT)),row+1) for v in (q0,q1)]
            diff=E(As[1],q1,bv,mm)-E(As[0],q0,bv,mm)
            expected=-2*bv*(L+k)*et*h if mm==0 else mm*mm*(L+2)*et*h/2
            check('first changed row '+str((mm,k,L)),first(diff)==row)
            zero('first changed coefficient '+str((mm,k,L)),diff.coeff(y,row)-expected)

# Formal m=0 germ constructed by the linear ODE, checked by ORIGINAL E.
for k in [2,3]:
    stop=2*k+8; bv=s.Integer(2)
    TT=y**(2*k-2)*(3+2*y)/(1-y)
    Ts=trunc(TT,stop)
    V=s.Integer(0)
    for n in range(stop):
        rhs=s.expand(6*y*Ts**2*V+1+3*y*Ts)
        V += rhs.coeff(y,n)*y**(n+1)/(n+1)
    sq=trunc(4*bv*(V*(1-2*y*Ts)-y),stop)
    lead=sq.coeff(y,2*k)
    zero('formal square leading '+str(k),lead+2*bv*(4*k-3)*3/k)
    AA=bv*V
    direct=6*(AA-sq/4-bv*y/6)**2-4*y*AA*s.diff(AA,y)-6*(-bv*y/6)**2+bv*y*sq
    check('formal full E prefix '+str(k),first(s.expand(direct))>=stop)

# Both roots and retained b=0 families.
for d in [3,4,8]:
    theta=s.sqrt(s.Rational(d,3))
    for sign in [-1,1]:
        a=1/(4*(1-2*sign*theta))
        zero('homogeneous both roots '+str((d,sign)),E(a*y**(2*d),y**d,s.Integer(0),s.Integer(0)))
mu=s.symbols('mu')
qq=y**3+mu
zero('d3 exception retained',E(-qq**2/4,qq,s.Integer(0),mu))
check('divisibility alone rejected',E(y**6,y**3,s.Integer(0),s.Integer(0)) != 0)

x=s.symbols('x')
def jac(P,Q):return s.expand(s.diff(P,x)*s.diff(Q,y)-s.diff(P,y)*s.diff(Q,x))
CC=x*x*y*(y+1)**3; DD=x*y*(y+1)
zero('Abhyankar out-of-class identity',jac(CC,DD)-CC)
P=x+y**3; Q=y+P**2
zero('triangular out-of-class identity',jac(P,Q)-1)
zero('Jacobian-zero composition',jac((x+y)**2,(x+y)**3))
signal.alarm(0)
print(f'{COUNT} PASS, 0 FAIL; {time.perf_counter()-START:.3f} s')
