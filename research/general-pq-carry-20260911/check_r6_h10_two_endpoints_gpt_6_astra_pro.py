#!/usr/bin/env python3
"""R6-4 exact endpoint-transfer regressions. NOT an emptiness certificate.
Predictions: the marked support gives the row factorization in the note;
the two jet maps have unit determinants; both endpoint powers and zero
coefficient strata survive. All arithmetic is characteristic zero. No GB.
Run directly with Python 3.10+ and SymPy. Hard timeout: 55 seconds.
"""
from __future__ import annotations
from math import comb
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
    # Exhaustive integer-point comparison is a regression, not the all-h proof.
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


def main() -> None:
    if hasattr(signal, 'SIGALRM'):
        def timeout(signum, frame):
            raise TimeoutError('55-second checker deadline exceeded')
        signal.signal(signal.SIGALRM, timeout)
        signal.alarm(55)
    endpoint_tests()
    print(f'PASS: {COUNT} exact checks; {time.monotonic()-START:.3f}s; NO EMPTINESS CLAIM')


if __name__ == '__main__':
    main()
