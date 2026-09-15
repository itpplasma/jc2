#!/usr/bin/env python3
"""Exact checks for the residual ramification divisor. No Groebner bases.
Predictions: Wronskian=-2 Q_J(x^2); full m=0 residual is equivalent to
4AxZ'=qK_x; K_x clears to K_T/(2xN^2); degree arithmetic gives deg G=Delta.
Local finite/pole tests are regressions of the written all-multiplicity proof.
"""
import time
import sympy as s
START=time.perf_counter(); COUNT=0
x,y=s.symbols('x y')

def check(label,cond):
    global COUNT
    if not bool(cond):
        print('FAIL',label); raise AssertionError(label)
    COUNT+=1; print('PASS',label)

def zero(label,e): check(label,s.cancel(e)==0)

# Wronskian identity with independent y-jets of P,N.
P,N,Pp,Np=s.symbols('P N Pp Np')
D=P-2*y*N; Dp=Pp-2*N-2*y*Np
# A_Z'=2xD', B_Z'=2N+4x^2N'.
Wr=s.expand((2*x*Dp)*(2*x*N)-D*(2*N+4*x*x*Np)).subs(x*x,y)
QJ=2*y*(Np*P-N*Pp)+N*P+2*y*N*N
zero('critical Wronskian equals -2 QJ',Wr+2*QJ)

ell,theta=s.symbols('ell theta')
lc=2*((ell-1)*theta-ell*theta)+theta+2*theta**2
zero('QJ leading coefficient',lc-theta*(2*theta-1))
check('nonzero leading coefficient on normalized roots',
      s.factor((theta*(2*theta-1)).subs(theta,s.Integer(1)))!=0)

# Full m=0 equation in Z coordinates. All quantities are independent jets.
Z,Zp,q,qx,b=s.symbols('Z Zp q qx b', nonzero=True)
T=1/(2*x*(Z+x)); R=Z/(Z+x)
A=(q*q+4*b*x*x)/(4*R)
# total x derivative
def dx(e): return s.diff(e,x)+s.diff(e,Z)*Zp+s.diff(e,q)*qx
F=s.cancel(dx(A)/(2*x)-6*x*x*T*T*A-b*(1+3*x*x*T))
Kx=2*(Z+x)**2*qx+q*(Z-2*x)
zero('full residual critical identity',
     F+(4*A*x*Zp-q*Kx)/(8*Z*x*(Z+x)))

qp=s.symbols('qp')
KTy=2*P**2*qp+q*N*(P-6*y*N)
KxPN=2*(P/(2*x*N))**2*(2*x*qp)+q*(P-6*y*N)/(2*x*N)
zero('Kx polynomial clearance',s.cancel(KxPN-KTy/(2*x*N**2)))

# Riemann-Hurwitz/defect arithmetic over many legal integer labels.
for k in range(2,8):
  for h in range(1,7):
    for j in range(1,9):
      for u in range(1,j+1):
        for ss in range(0,u+1):
          ellv=2*h+ss; d=k+h+j
          Delta=2*ellv-2*k-2*j+u+1
          total=4*ellv-2
          marked=(4*k-4)+(4*j-2*u)
          check('defect identity',total-marked==2*Delta)
          check('R6-bound equivalence',
                (Delta>=0)==(2*d<=6*h+2*ss+u+1))

# Local dictionary: use exact rational T models.  Nonzero y point alpha=4.
a=s.Integer(4); x0=s.Integer(2); uu=s.symbols('u')
# origin: T=y^(2k-2) gives pole degree 4k-3 for Z.
for k in range(2,6):
    T0=(x*x)**(2*k-2)
    Z0=s.cancel(1/(2*x*T0)-x)
    inv=s.series((1/Z0),x,0,4*k).removeO()
    poly=s.Poly(inv,x)
    first=min(mon[0] for mon,coef in poly.terms() if coef!=0)
    check(f'origin local degree k={k}',first==4*k-3)
# contact-like pole order 2e is unramified.
for e in range(1,5):
    Tc=1/(x*x-a)**(2*e)
    Zc=s.cancel(1/(2*x*Tc)-x)
    zero(f'contact lift unramified e={e}',s.diff(Zc,x).subs(x,x0)+1)
# simple residue-one pole gives at least the f=1 marked ramification.
Ts=1/(x*x-a); Zs=s.cancel(1/(2*x*Ts)-x)
zero('simple-A f1 critical derivative',s.diff(Zs,x).subs(x,x0))
check('simple-A f1 exact ramification one',s.diff(Zs,x,2).subs(x,x0)!=0)
# T zero of order g: Z pole local degree g and QJ/J order g-1.
for g in range(1,6):
    Tr=(x*x-a)**g
    Zr=s.cancel(1/(2*x*Tr)-x)
    Jr=s.cancel(x*s.diff(Tr,x)+Tr+2*x*x*Tr*Tr)
    ser=s.series(Jr.subs(x,x0+uu),uu,0,g+2).removeO().expand()
    pol=s.Poly(ser,uu)
    oj=min(mon[0] for mon,coef in pol.terms() if coef!=0)
    inv=s.series((1/Zr).subs(x,x0+uu),uu,0,g+2).removeO().expand()
    pi=s.Poly(inv,uu)
    oz=min(mon[0] for mon,coef in pi.terms() if coef!=0)
    check(f'ramified pole J order g={g}',oj==g-1)
    check(f'ramified pole map degree g={g}',oz==g)

# Repeated-N local consequence: exact leading orders from the full ODE.
# If T=c u^g, R'= -2(alpha+u)T' -2T has order g-1.
alpha,c,A0=s.symbols('alpha c A0', nonzero=True)
for g in range(2,7):
    u=s.symbols('u')
    Tloc=c*u**g
    Rloc=1-2*(alpha+u)*Tloc
    Rp=s.diff(Rloc,u)
    check(f'Rprime exact order g-1 g={g}',
          s.Poly(Rp,u).nth(g-1)!=0 and all(s.Poly(Rp,u).nth(i)==0 for i in range(g-1)))
    # Unit-A branch: q q' = 2(A'R+A R'-b), with A'=b+O(u^g).
    lead=s.expand(2*A0*Rp)
    check(f'unit-A forces qprime order g-1 g={g}',
          s.Poly(lead,u).nth(g-1)!=0)

check('under 55 seconds',time.perf_counter()-START<55)
print(f'{COUNT} PASS, 0 FAIL; {time.perf_counter()-START:.3f} seconds')
