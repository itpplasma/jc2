#!/usr/bin/env python3
"""AUTHOR PROOF: first-residual quadratic unit and rank-two presentation.
Predictions made before computation: the c^2 coefficient is a unit for
all d>=4 at BOTH roots; its norm has a zero at d=3; at j<=6 coefficients
from the complete miner match the closed form. All matched.
Oracle: substitute q=T+c, A=lambda*T^2+gamma*c*T-c^2/4 directly into
original corrected GGV squares, with y*d/dy=d*T*d/dT. Do not use the
expanded error or the first-residual coefficient formula as the oracle.
Companion multiplication and b^3 are independently reduced by polynomial
division. No claim that the target lies in the module for all d.
"""
import signal,time
import sympy as S
from check_r5_resj_miner import build

def check():
    d,L,g,c,T=S.symbols('d L g c T');k=6-8*d
    rel=L**2-3*L/k+S.Rational(3,8)/k
    A=L*T*T+g*c*T-c*c/4;q=T+c
    E=S.expand(6*(A-q*q/4+c*q/4)**2
               -4*d*T*A*S.diff(A,T)-6*(c*q/4)**2)
    eq=E.coeff(c,1).coeff(T,3)
    gamma=S.solve(eq,g)[0]
    gamma_closed=((16*d-12)*L-1)/(4*(3*d-4))
    def zero_in_field(expr):
        num=S.together(expr).as_numer_denom()[0]
        return S.cancel(S.rem(num,rel,L))==0
    assert zero_in_field(gamma-gamma_closed)
    print('PASS original GGV axis oracle for gamma (all d)',flush=True)
    lead=S.factor(E.coeff(c,2).coeff(T,2).subs(g,gamma_closed))
    lead_closed=(6-4*d)*gamma_closed**2+(2*d-3)*L+S.Rational(3,4)-3*gamma_closed
    assert zero_in_field(lead-lead_closed)
    expected=-(d-3)*(27*d**3-64*d**2+48*d-9)/(4*(3*d-4)**2*(4*d-3))
    assert zero_in_field(lead*lead.subs(L,3/k-L)-expected)
    print('PASS all-d norm of first residual c^2 coefficient',flush=True)
    z=S.Symbol('z',nonnegative=True)
    assert all(v>0 for v in S.Poly((27*d**3-64*d**2+48*d-9).subs(d,z+4),z).all_coeffs())
    print('PASS numerator positivity for d>=4 (positive shifted coefficients)',flush=True)
    x=S.Symbol('x')
    for dd in range(3,8):
        M=build(dd);ctx=M['C'];p=M['E'][2*dd]
        mon=(0,)*(dd-2)+(2,)
        actual=S.Rational(str(p.a.get(mon,0)))+x*S.Rational(str(p.b.get(mon,0)))
        lam=(3*(2*dd-1)*x-S.Rational(3*(2*dd+1),4))/(4*dd-3)
        pred=lead_closed.subs({d:dd,L:lam})
        rr=x*x-S.Rational(dd,2*dd-1)*x+S.Rational(dd*(3*dd-1),12*(2*dd-1)**2)
        assert S.rem(S.together(actual-pred),rr,x)==0
        for e,P in M['E'].items():
            assert all(m[-1]<=e//dd for m in set(P.a)|set(P.b))
        assert all(m[-1]<=1 for m in set(M['b'].a)|set(M['b'].b))
        print('PASS j=%d complete first residual and c-degree caps'%(dd-1),flush=True)
    ell,h,u,v,rho,sigma=S.symbols('ell h u v rho sigma')
    phi=c*c+ell*c+h
    assert S.rem(c*(sigma+rho*c),phi,c)==-rho*h+(sigma-rho*ell)*c
    cubic0=v**3-3*u*u*v*h+u**3*ell*h
    cubic1=3*u*v*v-3*u*u*v*ell+u**3*(ell**2-h)
    assert S.expand(S.rem((u*c+v)**3,phi,c)-cubic0-cubic1*c)==0
    print('PASS companion columns and cubic target from independent division',flush=True)
    print('PASS rank-two presentation only; universal module membership OPEN')

if __name__=='__main__':
    def expired(*_):raise TimeoutError('58-second companion budget exceeded')
    signal.signal(signal.SIGALRM,expired);signal.alarm(58);t=time.monotonic()
    check();print('elapsed %.3fs'%(time.monotonic()-t))
