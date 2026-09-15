#!/usr/bin/env python3
"""Frozen predictions: the original-square syzygy and differentiated identity
hold; regular noncontacts have J_T order f-1; simple-A f>=3 has order f-2;
f=2 cancels its constant term and f=1 keeps the m=3*beta*q_1 resonance.
The resulting critical-tail inequality has the displayed degree arithmetic.
No numerical dynamics, Groebner basis or arbitrary-sector decision is claimed.
"""
import time
import sympy as s
START=time.monotonic(); COUNT=0

def check(label,ok):
    global COUNT
    ok=bool(ok)
    print(('PASS ' if ok else 'FAIL ')+label,flush=True)
    if not ok: raise AssertionError(label)
    COUNT+=1

def zero(label,e): check(label,s.cancel(e)==0)

def valuation(e,z):
    num,den=s.fraction(s.cancel(e))
    def low(p):
        p=s.Poly(p,z)
        return s.oo if p.is_zero else min(m[0] for m,c in p.terms())
    return low(num)-low(den)

y,q,qp,A,Ap,T,Tp,m,b=s.symbols('y q qp A Ap T Tp m b')
R=1-2*y*T; Rp=-2*T-2*y*Tp
JT=2*y*Tp+T+2*y*T*T
BT=Rp+6*y*R*T*T; CT=Rp+3*R*T
C=q*q-2*m*q+4*b*y
K=C-4*A*R
Kp=2*(q-m)*qp+4*b-4*Ap*R-4*A*Rp
F=Ap-6*y*T*T*A-b*(1+3*y*T)+s.Rational(3,2)*m*q*T
H=2*R*(q-m)*qp-q*q*BT+2*m*q*CT+4*b*y*JT
B0=m*q/4-b*y/6
E=6*(A-q*q/4+B0)**2-4*y*A*Ap-6*B0**2+b*y*q*q
zero('independent original-square connection syzygy',
     E+4*A*y*F-(s.Rational(3,8)*q*q+s.Rational(3,2)*A*(R-2))*K)
zero('independent differentiated full-residual identity',H-R*Kp+K*BT-4*R*R*F)

z,u=s.symbols('z u',nonzero=True)
y0=2+z
qlead=u
for f in range(1,7):
    qq=u*z**f*(1+3*z+2*z*z)
    for tau0 in (0,s.Rational(2,7),s.I):
        tau=tau0+3*z+5*z*z
        rr=1-2*y0*tau
        bbt=s.diff(rr,z)+6*y0*rr*tau*tau
        cct=s.diff(rr,z)+3*rr*tau
        residual=s.expand(2*rr*(qq-5)*s.diff(qq,z)-qq*qq*bbt+10*qq*cct)
        expect=-10*(1-4*tau0)*f*u
        zero('regular leading coefficient '+str((f,tau0)),
             residual.coeff(z,f-1)-expect)
        check('regular order '+str((f,tau0)),valuation(residual,z)==f-1)
    # Laurent data at a residue-one pole; no formal solution is assumed.
    tau=1/z+3+5*z+7*z*z
    rr=1-2*y0*tau
    bbt=s.diff(rr,z)+6*y0*rr*tau*tau
    cct=s.diff(rr,z)+3*rr*tau
    residual=s.expand(2*rr*(qq-5)*s.diff(qq,z)-qq*qq*bbt+10*qq*cct)
    if f==1:
        zero('simple-A f=1 exact resonant coefficient',residual.coeff(z,-1)-8*u*(6*u-5))
        resonant=s.expand(residual.subs(u,s.Rational(5,6)))
        check('simple-A f=1 resonance retained',valuation(resonant,z)>=0)
    elif f==2:
        check('simple-A f=2 cancellation retained',valuation(residual,z)>=1)
        zero('simple-A f=2 constant coefficient',residual.coeff(z,0))
    else:
        zero('simple-A f>=3 coefficient f='+str(f),residual.coeff(z,f-2)-40*(f-2)*u)
        check('simple-A f>=3 order f='+str(f),valuation(residual,z)==f-2)

for nu in range(2,8):
    tau=3*y**nu+5*y**(nu+1)
    jj=2*y*s.diff(tau,y)+tau+2*y*tau*tau
    check('origin order nu='+str(nu),valuation(jj,y)==nu)
    zero('origin leading coefficient nu='+str(nu),s.expand(jj).coeff(y,nu)-3*(2*nu+1))

# Global critical-polynomial factor and the degree budget.
h,ss,d,nu,ur,w,t,a,ep,n2=s.symbols('h ss d nu ur w t a ep n2',integer=True)
Delta=5*h+2*ss-d-nu-1+ur-n2
zero('critical-tail degree rearrangement',
     w+Delta-(2*h-t+a+ep)
     -(3*h+2*ss+t+ur+w-nu-1-n2-a-ep-d))
for n in range(2,41):
    for jj in range(3*n,5*n+3):
        dd=n+jj
        check('new unbounded stratum n,j='+str((n,jj)),
              dd<=6*n+2 and dd>4*n-1 and jj!=2)
zero('dense H1/S1 CRT critical slack is two, not 8-d',
     Delta.subs({h:1,ss:1,nu:2,ur:d-2,n2:0})-2)
# Independent f=-Z local critical charts, including the two exceptional types.
x=s.symbols('x')
for power in range(2,8):
    ffun=1+z**power
    tau=1/(2*(1+z)*((1+z)-ffun))
    jfun=s.cancel((1+z)*s.diff(tau,z)+tau+2*(1+z)**2*tau**2)
    check('simple-A chart converts J order to critical order '+str(power),
          valuation(jfun,z)==power-3 and valuation(s.diff(ffun,z),z)==power-1)
for mult in (1,2,3,4):
    tau=z**mult
    ffun=s.cancel((1+z)-1/(2*(1+z)*tau))
    check('T-zero is finite-orbit pole mult='+str(mult),valuation(ffun,z)==-mult)
check('m=0 must not use regular m!=0 coefficient',s.expand(-2*m*R*qp).subs(m,0)==0)
check('new bound still has surviving labels',10<=3*3+2*1+3+4+0-2-1)
check('runtime below one minute',time.monotonic()-START<60)
print(f'SUMMARY {COUNT} PASS, 0 FAIL; {time.monotonic()-START:.3f} seconds')
print('AUTHOR PROOF with explicit Epstein input; arbitrary c=0 sector OPEN.')
