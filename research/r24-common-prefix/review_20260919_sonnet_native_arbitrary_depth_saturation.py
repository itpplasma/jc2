"""Independent Sonnet review script for R24_NATIVE_ARBITRARY_DEPTH_SATURATION.

Note 07 has NO companion checker (confirmed: no check_*.py file is named by
the proof-graph node, and none exists in research/r24-common-prefix/ for
this note). Its k=2 specialization (note 09 / R27_Q3_ARBITRARY_DEPTH_SHADOW)
is machine-checked only for k=2, N in {0,1} by check_q3_arbitrary_depth_shadow.py.

This script tests the GENERAL k,r claim of note 07 at k=3 (never checked by
any existing script in the repository) and two depths N=1,2, by the same
fresh (x,y)-Jacobian method used for the shadow-control review (independent
of both the note's hand derivation and of check_q3_arbitrary_depth_shadow.py).
"""
import sympy as sp
import time

x, y = sp.symbols('x y')


def build_PQ(k, r, lam, N):
    z = x**2 * y
    H = y**k * (z - 1)
    P = sp.expand(H**r + lam * x)

    def c(j):
        return (-1)**j * sp.binomial((k + 1) * j + k - 1, j)

    def M(j):
        return 2 * k * (j + 1) - 2

    def T(j):
        Mj = M(j)
        acc = sp.Integer(0)
        for ell in range(0, Mj + 1):
            expo = j + r * ell + 1
            acc += (-1)**ell * sp.binomial(Mj, ell) * P**(Mj - ell) * H**expo / expo
        return sp.expand(c(j) / lam**(Mj + 1) * acc)

    QN = sp.expand(sum(T(j) for j in range(0, N + 1)))
    return P, H, QN, z


def check_depth(k, r, lam, N):
    t0 = time.time()
    P, H, QN, z = build_PQ(k, r, lam, N)
    Jac = sp.expand(sp.diff(P, x) * sp.diff(QN, y) - sp.diff(P, y) * sp.diff(QN, x))
    zz, w = sp.symbols('zz w')
    F = zz**k * (zz - 1)
    Fp = sp.diff(F, zz)

    def c(j):
        return (-1)**j * sp.binomial((k + 1) * j + k - 1, j)

    pred_z = sp.expand(Fp * sum(c(j) * F**j for j in range(0, N + 1)))
    identity_ok = sp.expand(Jac - pred_z.subs(zz, z)) == 0
    predw = sp.expand(pred_z.subs(zz, 1 + w) - 1)
    order = min(m[0] for m, co in sp.Poly(predw, w).terms() if co != 0)
    # cross-check against note 07's own row-depth formula: terminal agreement
    # depth k_row = 2*k*(N+2)-2 in the (t,W) chart, i.e. order N+1 at z=1
    # after multiplying by the chart Jacobian factor t^(2k-2); the (z=1)-order
    # claim checked directly above is the chart-independent core of that
    # statement.
    dt = time.time() - t0
    print(f"k={k} r={r} lam={lam} N={N}: fresh Jacobian identity = {identity_ok}; "
          f"ord_(z=1)(J-1) = {order} (claimed N+1={N+1}); {dt:.1f}s")
    assert identity_ok and order == N + 1
    return identity_ok, order


if __name__ == "__main__":
    print("== general-k saturation claim, k=3 (never checked elsewhere), N=1,2 ==")
    check_depth(3, 2, sp.Integer(3), 1)
    check_depth(3, 2, sp.Integer(3), 2)
    print("== sanity cross-check at the already-checked k=2 case, N=0,1 ==")
    check_depth(2, 2, sp.Integer(2), 0)
    check_depth(2, 2, sp.Integer(2), 1)
    print("ALL CHECKS PASS")
