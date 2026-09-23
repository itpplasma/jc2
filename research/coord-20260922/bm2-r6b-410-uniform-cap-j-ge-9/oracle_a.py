#!/usr/bin/env python3
"""Oracle A (Python, exact Fractions): source-S3 cap/companion exhaustion
for the special (4,10), I=1 marked cap at every odd level j, index e.

Models, from first principles (not from the proof's summary equations):
  * cap constants c_inf = m(r-1)(s-1)+(m-1)(a-1), B = m*a - c_inf with
    m=2, (r,s)=(2,5), a = 20-j (bridge B (0.2), CAP-SI a2=20-j);
  * G=gcd(e,B) (gcd(e,0)=e), N=e/G, A=B/G (bridge B (3.2));
  * distinguished cable C_*: base = annulus with one order-2 cone covered
    with degree G+k, k retained discs filled; Euler characteristic solved
    for genus b, outer boundaries t, inherited order-2 cones v;
  * homology of the filled piece in S3 (torsion-free, rank t): b=0 and
    pairwise coprime cone orders; B=0 fibre filling: b=0, v=0;
  * companions: Euler of a genus-0 one-boundary piece with cones 2^a2 5^a5
    equals -3(q+r)/10 + r; L=nq, D=n(q+r); ordinary (r=0) needs gcd(D,10)=1;
  * N=1 slope: hC trivial on the outer orbit, d an L-cycle, h0 written in
    the (d,hC) basis by exact 2x2 inversion; q = L / (cycle length of h0);
  * sheet totals sum L_i = N(G+k), sum D_i = 2e.
Prints the surviving configurations per (j,e). Exit 1 on a failed assert.
"""
from fractions import Fraction as F
from itertools import combinations_with_replacement as cwr
from math import gcd
import json
import sys

USE_SLOPE = True  # the controls below switch the N=1 slope filter off


def cap(j):
    a = 20 - j
    c_inf = 2 * (2 - 1) * (5 - 1) + (2 - 1) * (a - 1)
    return a, c_inf, 2 * a - c_inf


def slope_coeffs(a):
    """h0 = alpha*d + beta*hC on the splice torus, (m0,ell0) coordinates."""
    hC = (a, 2)
    d = ((a + 1) // 2, 1)
    det = d[0] * hC[1] - d[1] * hC[0]
    assert det == 1
    h0 = (10, 1)
    # solve alpha*d + beta*hC = h0 by Cramer
    alpha = F(h0[0] * hC[1] - h0[1] * hC[0], det)
    beta = F(d[0] * h0[1] - d[1] * h0[0], det)
    assert alpha.denominator == 1 and beta.denominator == 1
    assert (alpha * d[0] + beta * hC[0], alpha * d[1] + beta * hC[1]) == h0
    return int(alpha), int(beta)


def cycle_len(perm):
    x, n = perm[0], 1
    while x != 0:
        x, n = perm[x], n + 1
    return n


def slope_q(L, alpha):
    # d = L-cycle, hC = identity; h0 = d^alpha
    h0 = [(i + alpha) % L for i in range(L)]
    return L // cycle_len(h0)


def companion_records(maxdeg):
    recs = []
    for n in range(1, maxdeg + 1):
        for q in range(1, maxdeg + 1):
            for r in range(0, maxdeg + 1):
                L, D = n * q, n * (q + r)
                if D > maxdeg:
                    continue
                for a2 in (0, 1):
                    for a5 in (0, 1):
                        if 1 - F(a2, 2) - F(4 * a5, 5) != F(-3 * (q + r), 10) + r:
                            continue
                        if r == 0 and gcd(D, 10) != 1:
                            continue
                        recs.append((L, D, n, q, r, a2, a5))
    return recs


def cone_ok(orders):
    return all(gcd(orders[i], orders[k]) == 1 for i in range(len(orders))
               for k in range(i + 1, len(orders)))


def survivors(j, e):
    a, c_inf, B = cap(j)
    G = gcd(e, abs(B)) if B != 0 else e
    N, A = e // G, (B // G)
    alpha, beta = slope_coeffs(a)
    recs = companion_records(2 * e)
    out = []
    for k in range(0, G + 1):
        for t in range(1, G + 2):
            for b in range(0, G + 1):
                for v in range(0, G + 1):
                    lhs = 1 - 2 * b - t - F(v, 2)
                    if lhs != F(-(G + k), 2) + k:
                        continue
                    if B == 0:
                        if b or v:
                            continue
                    else:
                        cones = [2] * v + ([abs(A)] if abs(A) >= 2 else [])
                        if b or not cone_ok(cones):
                            continue
                    SL, SD = N * (G + k), 2 * e
                    for combo in cwr(recs, t):
                        if sum(c[0] for c in combo) != SL:
                            continue
                        if sum(c[1] for c in combo) != SD:
                            continue
                        if USE_SLOPE and N == 1 and any(slope_q(c[0], alpha) != c[3]
                                          for c in combo):
                            continue
                        out.append(dict(k=k, t=t, b=b, v=v, comps=[c[:5] for c in combo]))
    return dict(j=j, a=a, B=B, G=G, N=N, A=A, h0=(alpha, beta), survivors=out)


def main():
    res = {}
    for j in (1, 3, 5, 7, 9, 11, 13, 15, 17, 19):
        for e in range(2, 10):
            res[(j, e)] = survivors(j, e)
    # h0 slope formula check: h0 = j d - (j-1)/2 hC
    for j in range(1, 20, 2):
        assert res[(j, 2)]['h0'] == (j, -(j - 1) // 2), j
    summary = {f"j={j},e={e}": len(r['survivors']) for (j, e), r in res.items()}
    target = {k: v for k, v in summary.items()
              if int(k.split(',')[0][2:]) >= 9 and k.split('=')[-1] in ('5', '6')}
    print("TARGET j>=9, e in {5,6}:", json.dumps(target))
    print("CONTROLS j<=7 (e=5,6,8):", json.dumps({k: summary[k] for k in
          ("j=3,e=5", "j=3,e=6", "j=5,e=5", "j=5,e=6", "j=5,e=8",
           "j=7,e=5", "j=7,e=6", "j=1,e=9")}))
    print("j=1,e=9 survivors:", res[(1, 9)]['survivors'][:3])
    print("j=3,e=5 survivors:", res[(3, 5)]['survivors'][:3])
    for j in (9, 11, 13, 15):
        for e in (5, 6):
            r = res[(j, e)]
            print(f"j={j} e={e} B={r['B']} G={r['G']} N={r['N']} A={r['A']} h0={r['h0']}")
    ok = all(v == 0 for v in target.values())
    print("STATUS", "PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
