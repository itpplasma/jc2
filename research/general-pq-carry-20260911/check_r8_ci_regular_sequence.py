#!/usr/bin/env python3
"""R8 CI checker, checkpoint 1. No Groebner computations.
Predictions fixed before this test:
P1: (weights 1,2,3,5; degrees 10,11,12,13) has no pure-power matching.
P2: d=4 has the unique matching (9,10,8); d=6 has a matching.
P3: the hypothetical CI Hilbert polynomials at d=4,5,6 have respective
lengths 90,572,3640 and top weights 20,35,54. P3 is NOT a CI proof.
"""
import time
import sympy as sp


def matchings(weights, degrees):
    if not weights:
        yield ()
        return
    w = weights[0]
    for i, e in enumerate(degrees):
        if e % w == 0:
            for rest in matchings(weights[1:], degrees[:i] + degrees[i+1:]):
                yield (e,) + rest


def expected_hilbert(d):
    weights = tuple(range(1, d-1)) + (d,)
    top = 2*d*d-3*d
    h = [1]+[0]*(top+2*d)
    for w in weights:
        for t in range(w, len(h)):
            h[t] += h[t-w]
    for e in range(2*d, 3*d-1):
        for t in range(len(h)-1, e-1, -1):
            h[t] -= h[t-e]
    return h


def check(ok, label):
    if not ok:
        raise AssertionError('FAIL: '+label)
    print('PASS:', label)


def main():
    started = time.monotonic()
    check(list(matchings((1,2,3,5), (10,11,12,13))) == [], 'd=5 matching obstruction')
    check(list(matchings((1,2,4), (8,9,10))) == [(9,10,8)], 'd=4 unique permissible matching')
    check(bool(list(matchings((1,2,3,4,6), tuple(range(12,17))))), 'd=6 degree test alone does not obstruct')
    t = sp.Symbol('t')
    for d, length, top in ((4,90,20),(5,572,35),(6,3640,54)):
        h = expected_hilbert(d)
        check(sum(h)==length and max(i for i,a in enumerate(h) if a)==top
              and all(a>=0 for a in h), f'd={d} hypothetical Hilbert length/top')
        numerator = sp.prod(1-t**e for e in range(2*d,3*d-1))
        denominator = (1-t**d)*sp.prod(1-t**r for r in range(1,d-1))
        check(sp.Poly(sum(a*t**i for i,a in enumerate(h))*denominator-numerator,t).is_zero,
              f'd={d} rational Hilbert expression')
    print(f'ALL PASS in {time.monotonic()-started:.3f}s; no universal CI claim.')

if __name__ == '__main__':
    main()
