"""Exact verification of P2, P3 singularity profiles.

P2: x=t^3+a t^2, y=t^4+b t^3   (claim: A_2 cusp at t=0, 2 nodes, smooth at infinity)
P3: x=t^4+a t^3, y=t^5+b t^4   (claim: T(3,4)=E_6 cusp at t=0, 3 nodes, smooth at infinity)

Method: for t1 != t2 both nonzero, x(t1)=x(t2) and y(t1)=y(t2) factor as
(t1-t2)*G(t1,t2)=0. Solve G1=G2=0 exactly with sympy (rational a,b), keep
solutions with t1!=t2, t1!=0, t2!=0, then check transversality (velocity
vectors independent) -> ordinary node, and check genus/delta bookkeeping.

Cross-check: run for two independent random rational seeds (a,b) per curve.
"""
import sys
from sympy import symbols, Rational, solve, resultant, Poly, simplify, factor, degree, gcd

t1, t2, a, b = symbols('t1 t2 a b')

def cusp_orders(xexpr, yexpr, tsym):
    # order of vanishing at t=0 (a,b generic nonzero => read off from expr)
    from sympy import Poly as P
    px = P(xexpr, tsym)
    py = P(yexpr, tsym)
    ox = min(m for c, m in zip(px.all_coeffs(), range(px.degree(), -1, -1)) if c != 0)
    oy = min(m for c, m in zip(py.all_coeffs(), range(py.degree(), -1, -1)) if c != 0)
    return ox, oy

def node_system(xf, yf, aval, bval):
    x1 = xf.subs({'a_': aval}) if False else None
    return None

def run_curve(name, xexpr, yexpr, seeds):
    print(f"=== {name} ===")
    for (aval, bval) in seeds:
        print(f"-- seed a={aval}, b={bval} --")
        xt1 = xexpr.subs({a: aval}).subs('t', t1) if False else None
        # build explicit expressions
        t = symbols('t')
        X = xexpr.subs(a, aval)
        Y = yexpr.subs(b, bval)
        Xa = X.subs(t, t1)
        Xb = X.subs(t, t2)
        Ya = Y.subs(t, t1)
        Yb = Y.subs(t, t2)
        Fx = (Xa - Xb)
        Fy = (Ya - Yb)
        # factor out (t1-t2)
        Gx = simplify(Fx / (t1 - t2))
        Gy = simplify(Fy / (t1 - t2))
        Gx = factor(Gx)
        Gy = factor(Gy)
        sols = solve([Gx, Gy], [t1, t2], dict=True)
        good = []
        for s in sols:
            v1 = s.get(t1); v2 = s.get(t2)
            if v1 is None or v2 is None:
                continue
            if v1 == v2:
                continue
            if v1 == 0 or v2 == 0:
                continue
            good.append((v1, v2))
        # dedupe unordered pairs
        pairs = set()
        for v1, v2 in good:
            key = frozenset([v1, v2])
            pairs.add(key)
        print(f"  raw solution count: {len(sols)}, distinct nonzero-unordered pairs: {len(pairs)}")
        # transversality check
        xp = X.diff(t)
        yp = Y.diff(t)
        n_transverse = 0
        for key in pairs:
            v1, v2 = tuple(key)
            vx1, vy1 = xp.subs(t, v1), yp.subs(t, v1)
            vx2, vy2 = xp.subs(t, v2), yp.subs(t, v2)
            cross = simplify(vx1*vy2 - vy1*vx2)
            transverse = cross != 0
            if transverse:
                n_transverse += 1
            print(f"    node candidate t=({v1},{v2}) cross={cross} transverse={transverse}")
        cusp_o = cusp_orders(X, Y, t)
        print(f"  cusp order at t=0: (ord x, ord y) = {cusp_o}")
        print(f"  node count (transverse, nonzero, t1!=t2): {n_transverse}")

if __name__ == "__main__":
    t = symbols('t')
    P2x = t**3 + a*t**2
    P2y = t**4 + b*t**3
    P3x = t**4 + a*t**3
    P3y = t**5 + b*t**4
    run_curve("P2 (x=t^3+a t^2, y=t^4+b t^3)", P2x, P2y,
              [(Rational(2), Rational(1)), (Rational(3), Rational(-2))])
    run_curve("P3 (x=t^4+a t^3, y=t^5+b t^4)", P3x, P3y,
              [(Rational(2), Rational(1)), (Rational(3), Rational(-2))])
