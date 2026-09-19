"""Independent Sonnet review script for R27_Q3_ARBITRARY_DEPTH_SHADOW.

Method, deliberately different from note 09's own derivation:
  1. Build P, H, Q_N directly as explicit bivariate polynomials in (x, y)
     from the raw formula for T_j(p,h) (packet 07/09, eq. (1)), for concrete
     numeric k, r, lambda, N.
  2. Compute the Jacobian J(P,Q_N) = P_x Q_y - P_y Q_x directly by symbolic
     differentiation in (x, y) -- NOT by trusting the claimed closed form.
  3. Compare against the claimed closed form F'(z) * sum_j c_j F(z)^j with
     z = x^2 y, and separately verify its order of vanishing at z=1 equals
     N+1 by a w = z-1 series expansion.
  4. Independently construct the affine critical point of note 09 section 4
     (equation (9)-(10)) by first showing P_y vanishes IDENTICALLY on the
     curve y = 2/(3X^2) (a stronger and independently-derived fact, not
     assumed from the note), then solving the resulting univariate equation
     in X for P_x = 0 and checking both partials numerically at the root.

No step reuses check_q3_arbitrary_depth_shadow.py's code.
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
    dt = time.time() - t0
    print(f"k={k} r={r} lam={lam} N={N}: Jacobian identity holds (fresh (x,y) "
          f"differentiation) = {identity_ok}; ord_(z=1)(J-1) = {order} "
          f"(claimed N+1={N+1}); {dt:.1f}s")
    assert identity_ok and order == N + 1
    return identity_ok, order


def check_critical_point(r, lam):
    P, H, _, z = build_PQ(2, r, lam, 0)
    Px, Py = sp.diff(P, x), sp.diff(P, y)
    Xs = sp.symbols('X', nonzero=True)
    yv = sp.Rational(2, 3) / Xs**2
    Py_curve = sp.simplify(sp.expand(Py.subs({x: Xs, y: yv})))
    print(f"r={r}: P_y on the whole curve y=2/(3X^2) simplifies to {Py_curve} "
          f"(identically zero: {Py_curve == 0})")
    assert Py_curve == 0
    Px_curve = sp.simplify(sp.expand(Px.subs({x: Xs, y: yv})))
    rhs = 4 * r * sp.Rational(-4, 27)**r
    Xval = sp.solve(sp.Eq(lam * Xs**(4 * r + 1), rhs), Xs)[0]
    Xn = complex(Xval)
    yn = complex(sp.Rational(2, 3)) / Xn**2
    pxf = sp.lambdify((x, y), Px, 'numpy')
    pyf = sp.lambdify((x, y), Py, 'numpy')
    px_num, py_num = pxf(Xn, yn), pyf(Xn, yn)
    ok = abs(px_num) < 1e-6 and abs(py_num) < 1e-6
    print(f"r={r}: root X={Xn}; numeric P_x={px_num:.3e} P_y={py_num:.3e}; "
          f"CRITICAL POINT CONFIRMED = {ok}")
    assert ok
    return ok


if __name__ == "__main__":
    print("== depth-shadowing identity, fresh (x,y) computation ==")
    check_depth(2, 2, sp.Integer(2), 0)
    check_depth(2, 2, sp.Integer(2), 1)
    check_depth(2, 2, sp.Integer(2), 2)
    check_depth(2, 2, sp.Integer(2), 3)
    check_depth(2, 3, sp.Integer(5), 0)
    check_depth(2, 3, sp.Integer(5), 1)
    print("== explicit affine critical point (packet 09 section 4) ==")
    check_critical_point(2, sp.Integer(3))
    check_critical_point(3, sp.Integer(5))
    print("ALL CHECKS PASS")
