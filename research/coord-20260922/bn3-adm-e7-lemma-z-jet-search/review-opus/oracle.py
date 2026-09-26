"""Independent reviewer oracle (pure Python, Fractions; no sympy).
Polys are dicts {(i,j): Fraction}. v_E7 and v_M are computed by grouping by
(2,3)-weight d, reducing each piece to a univariate q_d(L)=f_d(L,L), then
substituting L=1+w, w=z^7*s (E7) or w=z^7*(s0+z*mu) with mu a random rational (M).
J is computed by explicit differentiation, never through the factorization."""
import random, sys
from fractions import Fraction as F
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
def add(a, b, c=1):
    r = dict(a)
    for k, v in b.items():
        r[k] = r.get(k, 0) + c*v
        if r[k] == 0: del r[k]
    return r
def mul(a, b):
    r = {}
    for (i, j), u in a.items():
        for (k, l), v in b.items():
            r[(i+k, j+l)] = r.get((i+k, j+l), 0) + u*v
    return {k: v for k, v in r.items() if v != 0}
def pw(a, n):
    r = {(0, 0): F(1)}
    for _ in range(n): r = mul(r, a)
    return r
def dx(a): return {(i-1, j): i*v for (i, j), v in a.items() if i > 0}
def dy(a): return {(i, j-1): j*v for (i, j), v in a.items() if j > 0}
X = {(1, 0): F(1)}; Y = {(0, 1): F(1)}
def upoly_mul(p, q, N):  # univariate in z, truncated to degree < N (dict deg->coef)
    r = {}
    for a, u in p.items():
        for b, v in q.items():
            if a+b < N: r[a+b] = r.get(a+b, 0) + u*v
    return r
def val(f, s0=None, mu=None, extra=40):
    """z-order of chart(f). s0=None: v_E7 (s kept generic via random value)."""
    byd = {}
    for (i, j), c in f.items():
        d = 2*i+3*j
        byd.setdefault(d, {}); byd[d][i+j] = byd[d].get(i+j, 0) + c
    dmax = max(byd); N = dmax + extra  # shift all by z^dmax
    if s0 is None: w = {7: F(random.randint(2, 97), random.randint(2, 97))}
    else: w = {7: F(s0), 8: F(mu)}
    tot = {}
    for d, q in byd.items():
        # q(L) = sum q[e] L^e, L = 1+w ; compute sum_e q[e](1+w)^e truncated
        Lp = {0: F(1)}; acc = {}
        one_w = add({0: F(1)}, w)
        for e in range(max(q)+1):
            if e in q:
                for k, v in Lp.items(): acc[k] = acc.get(k, 0) + q[e]*v
            Lp = upoly_mul(Lp, one_w, N)
        for k, v in acc.items():
            kk = k + dmax - d
            if kk < N: tot[kk] = tot.get(kk, 0) + v
    nz = [k for k, v in tot.items() if v != 0]
    assert nz and min(nz) < N - 10, "truncation too short"
    return min(nz) - dmax
def D(f): return add(mul({(1, 0): F(2)}, dx(f)), mul({(0, 1): F(3)}, dy(f)))
def jac(P, Q): return add(mul(dx(P), dy(Q)), mul(dy(P), dx(Q)), -1)
g1 = add(pw(Y, 2), pw(X, 3), -1)          # y^2-x^3
h = mul(X, pw(g1, 2))                      # x g1^2, v_E=0
def R(): return F(random.choice([-1, 1])*random.randint(1, 9), random.randint(1, 9))
def c(a, f): return {k: a*v for k, v in f.items()}
yg3 = mul(Y, pw(g1, 3)); xg3 = mul(X, pw(g1, 3))
fails = 0
cases = [("c7", {(0, 0): F(1)}, h, None, F(-4), F(0), F(1, 2))]
for n in range(6):
    s0 = R(); a1 = R()
    a2 = R() if n % 2 == 0 else -2*a1/(3*s0)   # odd n: double root of U|E at s0
    cases.append(("rand%d%s" % (n, "-dbl" if n % 2 else ""), None, None, None, a1, a2, s0))
for name, _, _, _, a1, a2, s0 in cases:
    U = add(c(a1, h), c(-a2, yg3))           # U|E = a1 s^2 - a2*(-1)^? ; fixed below
    # extra v_E>0 terms (random), free of S2:
    if name != "c7":
        U = add(U, add(c(R(), g1), add(c(R(), pw(g1, 2)), c(R(), xg3))))
    # choose constant so that U vanishes at p=(z=0,s=s0): evaluate U|E(s0) via val trick
    # U|E(s0) = a1 s0^2 + a2 s0^3 (y g1^3 -> -s^3, times -a2); set c0 = -(that)
    U = add(U, {(0, 0): -(a1*s0**2 + a2*s0**3)})
    if name == "c7": U = add({(0, 0): F(1)}, c(F(-4), h))
    P = mul(X, pw(U, 2)); Q = mul(Y, pw(U, 3)); J = jac(P, Q)
    mu = R()
    vEU, vEJ = val(U), val(J)
    vMU, vMUD, vMJ = val(U, s0, mu), val(add(U, D(U)), s0, mu), val(J, s0, mu)
    vEUD = val(add(U, D(U)))
    vMP, vMQ = val(P, s0, mu), val(Q, s0, mu)
    ok = vEU == 0 and vMU >= 1 and vEUD >= 0 and vMUD >= 0 and vMJ == 4*vMU+vMUD and vMJ >= 4
    fails += not ok
    print(name, "s0=%s" % s0, "vE(U)=%d vE(U+DU)=%d vE(J)=%d | vM(U)=%d vM(U+DU)=%d vM(J)=%d vM(P,Q)=(%d,%d) ok=%s"
          % (vEU, vEUD, vEJ, vMU, vMUD, vMJ, vMP, vMQ, ok))
print("FAILS", fails)
