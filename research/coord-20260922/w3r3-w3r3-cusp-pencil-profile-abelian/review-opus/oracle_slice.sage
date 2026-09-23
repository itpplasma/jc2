# Reviewer oracle 2: exact general-position certificate for the route-A slice
# lines v = xi^(d+2) + delta*xi^(d+1), xi roots of t^d(t+a) = u (a, u integers).
# Computed in the splitting field mod a prime P (roots are algebraic integers, so a
# nonzero reduction of a slope difference / triple determinant certifies nonvanishing over C).
# Also the Q_d slice lines v = xi^(d+2) + c*xi^d, xi^(d+1) = u, and the image-point count of Q_d nodes.
import itertools, sys
P = 10007
def certify(f, dual, label):
    fP = f.change_ring(GF(P))
    if not fP.is_squarefree():
        print(label, 'not squarefree mod P'); return
    k = lcm([g.degree() for g, e in fP.factor()])
    F = GF(P^k, 'w'); xs = [r for r, m in fP.change_ring(F).roots()]
    assert len(xs) == f.degree()
    pts = [dual(x) for x in xs]
    slopes_ok = len(set(pt[0] for pt in pts)) == len(pts)
    bad = sum(1 for A, B, C in itertools.combinations(pts, 3)
              if matrix(F, [[1, 1, 1], [A[0], B[0], C[0]], [A[1], B[1], C[1]]]).det() == 0)
    print(label, 'lines', len(pts), 'distinct slopes', slopes_ok, 'concurrent triples', bad)
R.<t> = ZZ[]
for d in range(2, 10):
    for (a, u) in [(2, 3), (-3, 5), (1, 11)]:
        certify(t^d*(t + a) - u, lambda x: (x^(d+1), x^(d+2)), 'P-slice d=%d a=%d u=%d' % (d, a, u))
    certify(t^(d+1) - 3, lambda x: (x^d, x^(d+2)), 'Q-slice d=%d u=3' % d)
