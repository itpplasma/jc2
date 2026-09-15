#!/usr/bin/env python3
"""R6-4 endpoint-transfer and source-jet regressions. NOT an emptiness certificate.
Predictions: the source polygon gives the row factorization; endpoint jet
matrices have unit determinants; the two homogeneous source windows force
constant polynomial defects, but not rational defects with affine poles.
Characteristic zero; no GB. Python 3.10+ and SymPy; hard timeout 55 seconds.
"""
from __future__ import annotations
import signal
import time
import sympy as s

START = time.monotonic()
COUNT = 0
u, d, e, z, t, x, y = s.symbols('u d e z t x y')


def check(ok: bool, label: str) -> None:
    global COUNT
    if not ok:
        raise AssertionError(label)
    COUNT += 1
    print('PASS', label, flush=True)


def eq(a, b, label: str) -> None:
    check(s.cancel(a-b) == 0, label)


def spec(h: int, ell: int) -> tuple[int, int, int, int]:
    if h < 1 or not -3*h <= ell <= 6*h:
        raise ValueError('outside the marked polygon')
    q = max(0, (ell+1)//2)
    v = max(0, 3*ell-3*h)
    D = 6*h+2*ell-q-v
    b = 3*h-3*ell+v
    return q, v, D, b


def endpoint_tests() -> None:
    for h in (1, 2, 3, 7):
        direct = {(i,j) for i in range(18*h+1) for j in range(30*h+1)
                  if 2*i-j <= 6*h and 2*j-3*i <= 6*h}
        rows = {(i,2*i-ell) for ell in range(-3*h,6*h+1)
                for i in range(max(0,(ell+1)//2),6*h+2*ell+1)}
        check(direct == rows, f'source descent polygon h={h}')
        data = [spec(h,ell) for ell in range(-3*h,6*h+1)]
        check(all(D >= 0 and b >= 0 for q,v,D,b in data), f'nonnegative row degrees h={h}')
        check([ell for ell in range(-3*h,6*h+1) if spec(h,ell)[2] == 0]
              == [-3*h,6*h], f'only two degree-zero rows h={h}')
    for h,ell in ((1,-3),(1,-1),(1,1),(1,5),(1,6),(2,11),(3,17)):
        q,v,D,b = spec(h,ell)
        aa = s.symbols(f'a0:{D+1}')
        A = sum(aa[r]*d**r for r in range(D+1))
        P = u**q*(u-1)**v*A.subs(d,u-1)
        finite = d**b*(1+d)**q*A
        infinite = (1-e)**v*sum(aa[r]*e**(D-r)*(1-e)**r for r in range(D+1))
        eq(d**(3*h-3*ell)*P.subs(u,1+d), finite, f'finite transfer {(h,ell)}')
        eq(e**(6*h+2*ell)*P.subs(u,1/e), infinite, f'infinity transfer {(h,ell)}')
        check(s.Poly(finite,d).degree() <= 12*h and s.Poly(infinite,e).degree() <= 15*h,
              f'termination caps {(h,ell)}')
    for D in range(8):
        q, v = 3, 5
        L = s.Matrix([[s.binomial(q,i-j) if i>=j else 0 for j in range(D+1)] for i in range(D+1)])
        B = s.Matrix([[(-1)**(i-D+r)*s.binomial(r+v,i-D+r) if i>=D-r else 0
                       for r in range(D+1)] for i in range(D+1)])
        check(L.det() == 1, f'finite jet determinant D={D}')
        check(B.det() == (-1)**(D*(D+1)//2), f'infinity jet determinant D={D}')
        check((B*L.inv()).det() == (-1)**(D*(D+1)//2), f'whole transfer determinant D={D}')
    q,v,D,b = spec(2,11)
    check(D == 1, 'subleading marked row really has a free direction')
    eq((d**b*(1+d)**q*d**D).subs(d,0),0,'short finite jet misses the last free coefficient')
    eq(((1-e)**v*(1-e)**D).subs(e,0),1,'same coefficient changes the infinity face')


def jac(F, G, a, b):
    return s.diff(F,a)*s.diff(G,b)-s.diff(F,b)*s.diff(G,a)


def source_tests() -> None:
    P = x+y**2
    Q = y+P**3
    eq(jac(P,Q,x,y),1,'nonzero-Jacobian automorphism control')
    Ft = P.subs({x:u*t**2,y:1/t}, simultaneous=True)
    Gt = Q.subs({x:u*t**2,y:1/t}, simultaneous=True)
    for m,n in ((2,7),(3,7)):
        total=m+n; E=3*total-2; I=6*total+1
        f=d**(3*m)*Ft.subs({u:1+d,t:d**-3*z}, simultaneous=True)
        g=d**(3*n)*Gt.subs({u:1+d,t:d**-3*z}, simultaneous=True)
        Op=d*jac(f,g,z,d)+3*m*f*s.diff(g,z)-3*n*s.diff(f,z)*g
        eq(Op,d**E,f'finite source sign and exponent {(m,n)}')
        B=e**(6*m)*Ft.subs({u:1/e,t:e**2*z}, simultaneous=True)
        C=e**(6*n)*Gt.subs({u:1/e,t:e**2*z}, simultaneous=True)
        Oq=e*jac(B,C,z,e)+6*m*B*s.diff(C,z)-6*n*s.diff(B,z)*C
        eq(Oq,-e**I,f'infinity source sign and exponent {(m,n)}')
        check(E<=12*total-2 and I<=15*total-2,f'nonzero source row retained {(m,n)}')
    for total in (2,5,9,10):
        pts=[(i,j) for i in range(18*total+1) for j in range(30*total+1)
             if 2*i-j<=6*total-2 and 2*j-3*i<=6*total]
        finite=max(3*total-2-3*(2*i-j)+i for i,j in pts)
        infinite=max(6*total+1+2*(2*i-j)-i for i,j in pts)
        check(finite==12*total-2,f'finite defect support cap s={total}')
        check(infinite==15*total-2,f'infinity defect support cap s={total}')
        check(min(2*i-j for i,j in pts)==-3*total and
              max(2*i-j for i,j in pts)==6*total-2,f'all Laurent residual rows s={total}')
    eq(jac(u*t**-2,u*t**3,u,t),5*u,'negative Laurent mode contributes to the source row')
    for h in (1,2,3,7):
        dim=sum(spec(h,ell)[2]+1 for ell in range(-3*h,6*h+1))
        check(2*dim==69*h*h+15*h+2,f'global row space dimension h={h}')
        check(2*(dim-(9*h+1)-5*h)==69*h*h-13*h,
              f'free coefficients after both full faces h={h}')


def early_jet_tests() -> None:
    for degree in (7, 12):
        for ell in range(-3,5):
            rows=[]
            for r in range(max(0,min(3*ell,degree+1))):
                rows.append([s.binomial(k,r) for k in range(degree+1)])
            for k in range(max(0,2*ell+1),degree+1):
                rows.append([s.Integer(j==k) for j in range(degree+1)])
            M=s.Matrix(rows) if rows else s.zeros(0,degree+1)
            expected=degree if ell==0 else degree+1
            check(M.rank()==expected,f'two-end homogeneous defect kernel ell={ell}, degree={degree}')
    hidden=(u-1)**4*t/u**7
    finite=hidden.subs({u:1+d,t:d**-3*z}, simultaneous=True)
    infinity=hidden.subs({u:1/e,t:e**2*z}, simultaneous=True)
    eq(finite,d*z/(1+d)**7,'rational hostile defect invisible through finite source')
    eq(infinity,e**5*(1-e)**4*z,'same rational defect invisible through infinity source')
    check(hidden!=0,'descent countercontrol is genuinely nonzero')
    check(s.denom(s.cancel(hidden))==u**7,'descent countercontrol has forbidden affine pole')


def main() -> None:
    if hasattr(signal, 'SIGALRM'):
        def timeout(signum, frame):
            raise TimeoutError('55-second checker deadline exceeded')
        signal.signal(signal.SIGALRM, timeout)
        signal.alarm(55)
    endpoint_tests()
    source_tests()
    early_jet_tests()
    print(f'PASS: {COUNT} exact checks; {time.monotonic()-START:.3f}s; NO EMPTINESS CLAIM')


if __name__ == '__main__':
    main()
