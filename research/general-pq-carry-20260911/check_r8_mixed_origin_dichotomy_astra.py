#!/usr/bin/env python3
"""AUTHOR PROOF regressions, not arbitrary-profile emptiness.
Frozen predictions: original-square valuation, odd-order lift pivots,
C5 exact modulus with retained m term, and its infinity coefficient agree.
Even positive origin order >=4 is impossible on the m!=0 stratum.
The uniform proofs are in the note; finite cases below only check them.
No Groebner basis, network, imports of other checkers, or file writes.
"""
from __future__ import annotations
import signal
import time
import sympy as s
START = time.monotonic()
y = s.Symbol('y')
Q = s.Rational
COUNT = 0

def zero(e, label):
    global COUNT
    e = s.cancel(s.expand(e))
    if e != 0:
        raise AssertionError(f'FAIL {label}: {e}')
    COUNT += 1
    print('PASS '+label)

def trunc(e,n):
    return s.series(e,y,0,n+1).removeO().expand()

def original(q,A,m,b):
    B=m*q/4-b*y/6
    return s.expand(6*(A-q*q/4+B)**2-4*y*A*s.diff(A,y)-6*B*B+b*y*q*q)

def oracle(q,T,m,b,n):
    A=trunc((q*q-2*m*q+4*b*y)/(4*(1-2*y*T)),n)
    return original(q,A,m,b)

def low(e,n):
    return sum(e.coeff(y,j)*y**j for j in range(n+1))

def main():
    m,b,eta,tau,eps = s.symbols('m b eta tau eps')
    # The minimum-order formula includes ties, not just strict inequalities.
    cases=[(2,3),(2,4),(3,3),(3,4),(3,5),(3,6),(4,4),(4,5),(4,7),(4,8),(5,9)]
    for ell,nu in cases:
        r=min(nu,2*ell-1)
        # Higher coefficients may vanish; do not assume genericity.
        q=m+eta*y**ell+(1+s.I)*y**(ell+1)
        T=tau*y**nu+2*y**(nu+1)
        E=oracle(q,T,m,b,r+1)
        expected=(m**4*(2-nu)*tau/2 if nu==r else 0)
        expected+=(m*m*ell*eta*eta/2 if 2*ell-1==r else 0)
        zero(low(E,r), f'lower original-E rows ell={ell} nu={nu}')
        zero(E.coeff(y,r+1)-expected,f'first original-E row ell={ell} nu={nu}')
    for ell,n in [(2,3),(3,4),(3,5),(4,5)]:
        index=ell+n
        T=tau*y**(2*ell-1)+3*y**(2*ell)
        base=m+eta*y**ell
        difference=oracle(base+eps*y**n,T,m,b,index)-oracle(base,T,m,b,index)
        zero(low(difference,index-1),f'lower odd-branch variations ell={ell} n={n}')
        zero(difference.coeff(y,index)-m*m*(ell+n)*eta*eps/2,
             f'odd-branch pivot ell={ell} n={n}')
    # Exact C5 identity with independent jets, from the original square.
    z,zp,t,tp = s.symbols('z zp t tp')
    q=m+z
    R=1-2*y*t
    Rp=-2*t-2*y*tp
    C=z*z-m*m+4*b*y
    Cp=2*z*zp+4*b
    A=C/(4*R)
    Ap=(Cp*R-C*Rp)/(4*R*R)
    B0=m*q/4-b*y/6
    E=6*(A-q*q/4+B0)**2-4*y*A*Ap-6*B0*B0+b*y*q*q
    J=m*m*(2*t-y*tp-9*y*t*t+6*y*y*t**3)+2*b*y*(t+2*y*tp+2*y*t*t)
    BR=4*y*R*zp-3*z*R*(R-1)**2-2*y*z*Rp+6*m*R*R*(1-R)
    zero(8*R**3*E-C*(-4*y*J-z*BR),'full original-square modulus')
    # Nonresonant exact order of BR, including ell=2.
    for ell in (2,3,4,5):
        nu=2*ell-1
        Bt=s.expand(BR.subs({z:eta*y**ell,zp:ell*eta*y**(ell-1),
                             t:tau*y**nu,tp:nu*tau*y**(nu-1)}))
        zero(low(Bt,ell-1),f'BR lower order ell={ell}')
        zero(Bt.coeff(y,ell)-4*ell*eta,f'BR leading order ell={ell}')
    # Resonant cancellation is real and must not be divided away.
    Bt=s.expand(BR.subs({z:eta*y**3,zp:3*eta*y*y,t:tau*y*y,tp:2*tau*y}))
    zero(low(Bt,2),'resonant BR lower rows')
    zero(Bt.coeff(y,3)-12*(eta+m*tau),'resonant BR possible cancellation')
    # Infinity leading term computed by polynomial arithmetic, not a limit.
    th=s.Symbol('theta')
    for p in (3,4,6):
        P=s.Poly(y**p+2*y**(p-1)+1,y)
        N=s.Poly(th*y**(p-1)+y,y)
        Y=s.Poly(y,y)
        DT=N.diff()*P-N*P.diff()
        JP=(m*m*(2*N*P*P-Y*DT*P-9*Y*N*N*P+6*Y*Y*N**3)
            +2*b*Y*(N*P*P+2*Y*DT*P+2*Y*N*N*P))
        zero(JP.nth(3*p)-2*b*th*(2*th-1),f'global modulus leading coefficient p={p}')
        if JP.degree()>3*p:
            raise AssertionError('FAIL global modulus degree')
    # Construct odd-order full formal germs in both square-root choices.
    for ell in (2,3,4):
        for sign in (1,-1):
            mm,bb=s.Integer(2),s.Integer(-3)
            et=sign*s.Integer(2)
            tv=Q(ell,2*ell-3)
            TT=tv*y**(2*ell-1)+(1+s.I)*y**(2*ell)+y**(2*ell+1)
            qq=mm+et*y**ell
            for n in range(ell+1,ell+4):
                row=oracle(qq,TT,mm,bb,n+ell).coeff(y,n+ell)
                qq+=s.expand(-2*row/(mm*mm*(n+ell)*et))*y**n
            EE=oracle(qq,TT,mm,bb,2*ell+3)
            zero(low(EE,2*ell+3),f'constructed odd-order formal germ ell={ell} sign={sign}')
    # A resonant nonzero T with vanishing q_2 is not silently excluded.
    # At q2=0, rows 4 and 5 prescribe tau3 and tau4, not tau2=0.
    TT=y*y+Q(5,2)*y**3+Q(35,8)*y**4
    EE=oracle(2+3*y**3,TT,2,1,5)
    zero(low(EE,5),'resonant q2=0 lower-row control')
    # Marked normalization and nonzero-b hypotheses are load-bearing.
    zero(original(m,-m*m/4+b*y,m,b),'degree-zero arbitrary-b survivor')
    for d in (3,4,8):
        a=s.Symbol('a')
        zero(original(y**d,a*y**(2*d),0,0)-((6-8*d)*a*a-3*a+Q(3,8))*y**(4*d),
             f'b=0 both-leading-root control d={d}')
    zero(original(y**3+m,-(y**3+m)**2/4,m,0),'genuine d=3 m!=0 q2=0 survivor')
    print(f'{COUNT} PASS, 0 FAIL; {time.monotonic()-START:.3f} s')
    print('Scope: origin-order exclusion and formal lifting; arbitrary mixed target remains open.')

if __name__=='__main__':
    if hasattr(signal,'SIGALRM'):
        def timeout(_s,_f): raise TimeoutError('55-second cap exceeded')
        signal.signal(signal.SIGALRM,timeout)
        signal.alarm(55)
    try: main()
    finally:
        if hasattr(signal,'SIGALRM'): signal.alarm(0)
