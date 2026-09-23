"""Singular-point case: U|E has a double root at s0 AND dU/dz(p)=0, so v_M(U)>=2."""
import sys; sys.argv = ["x", "3"]
exec(open("oracle.py").read().split("def R():")[0])
import random
from fractions import Fraction as F
def series(f, s0, N=12):
    byd = {}
    for (i, j), cc in f.items():
        d = 2*i+3*j; byd.setdefault(d, {}); byd[d][i+j] = byd[d].get(i+j, 0) + cc
    dmax = max(byd); M = dmax + N; w = {7: F(s0)}; tot = {}
    for d, q in byd.items():
        Lp = {0: F(1)}; acc = {}; one_w = add({0: F(1)}, w)
        for e in range(max(q)+1):
            if e in q:
                for k, v in Lp.items(): acc[k] = acc.get(k, 0) + q[e]*v
            Lp = upoly_mul(Lp, one_w, M)
        for k, v in acc.items():
            if k+dmax-d < M: tot[k+dmax-d] = tot.get(k+dmax-d, 0) + v
    return {k-dmax: v for k, v in tot.items() if v != 0}
yg3 = mul(Y, pw(g1, 3)); xg3 = mul(X, pw(g1, 3))
for s0, a1 in [(F(1, 2), F(-4)), (F(-3, 5), F(7, 2)), (F(2), F(-1, 3))]:
    a2 = -2*a1/(3*s0)   # U|E = c0+a1 s^2+a2 s^3, double root
    base = add(add(c := {(0, 0): -(a1*s0**2 + a2*s0**3)}, {k: a1*v for k, v in h.items()}),
               {k: -a2*v for k, v in yg3.items()})
    base = add(base, {k: F(5, 3)*v for k, v in xg3.items()})
    c1_0 = series(base, s0).get(1, 0); c1_1 = series(add(base, g1), s0).get(1, 0)
    t = -c1_0/(c1_1 - c1_0)
    U = add(base, {k: t*v for k, v in g1.items()})
    P = mul(X, pw(U, 2)); Q = mul(Y, pw(U, 3)); J = jac(P, Q)
    for mu in [F(3, 7), F(-5, 2)]:
        vMU = val(U, s0, mu); vMUD = val(add(U, D(U)), s0, mu); vMJ = val(J, s0, mu)
        print("s0=%s t=%s mu=%s vE(U)=%d vM(U)=%d vM(U+DU)=%d vM(J)=%d  4vU+v(U+DU)=%d"
              % (s0, t, mu, val(U), vMU, vMUD, vMJ, 4*vMU+vMUD))
