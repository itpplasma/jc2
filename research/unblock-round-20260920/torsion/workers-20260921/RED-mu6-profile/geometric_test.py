#!/usr/bin/env python3
"""Exact geometric test for the mu=6 profile ((2,1),(1,1)).

Part A. For polynomial curves of type (d,e) (gcd=1, m=1) the double-point
        count is (d-1)(e-1)/2, hence the Abhyankar-Moh degree semigroup is
        exactly <d,e>; a curve meeting such C_1 in exactly 2 finite points
        (with multiplicity) needs 2 in <d,e>, i.e. min(d,e) <= 2.
Part B. Explicit exact pair of common Chau type (2,3), degrees (6,9) and
        (2,3): C_1 nodal with 4 nodes, C_2 nodal with 1 node, meeting
        transversally in exactly 2 finite points.  The x-projection of C_1
        factors through the degree-2 function u = c_2|_{C_1}, so the vertical
        pencil has bitangent members: two-writings constancy then fails.
All arithmetic is exact (sympy over Q(sqrt(3))).
"""
import sympy as sp
import random, json, hashlib

t, t1, t2, s, x, y, u = sp.symbols('t t1 t2 s x y u')


def double_point_degree(p, q):
    """deg_t1 Res_t2((p(t1)-p(t2))/(t1-t2), (q(t1)-q(t2))/(t1-t2)) = 2*delta_fin."""
    D1 = sp.cancel((p.subs(t, t1) - p.subs(t, t2)) / (t1 - t2))
    D2 = sp.cancel((q.subs(t, t1) - q.subs(t, t2)) / (t1 - t2))
    R = sp.resultant(sp.Poly(D1, t2), sp.Poly(D2, t2))
    return sp.Poly(R, t1).degree(), sp.Poly(R, t1)


def part_A(seed=1):
    random.seed(seed)
    rows = []
    for (d, e) in [(2, 3), (2, 5), (3, 4), (3, 5), (4, 5)]:
        p = t**d + sum(random.randint(-3, 3) * t**i for i in range(d - 1))
        q = t**e + sum(random.randint(-3, 3) * t**i for i in range(e - 1))
        deg, _ = double_point_degree(p, q)
        rows.append({"type": (d, e), "2delta_fin": deg, "(d-1)(e-1)": (d - 1) * (e - 1),
                     "two_in_semigroup": (d <= 2 or e <= 2)})
        print("A", rows[-1])
    return rows


def part_B():
    r3 = sp.sqrt(3)
    P = u**3 - 2 * u                      # x = P(u), u = t^2
    h = 2 * u**4 - 6 * u**2 + 3           # v = t h(t^2), v^2 = u h^2
    p = sp.expand(P.subs(u, t**2))
    q = sp.expand(t * h.subs(u, t**2) + p)
    G = 4 * P**3 - 4 * P                  # u h^2 = u + G(P)
    out = {"p": str(p), "q": str(q)}
    out["u_identity"] = sp.expand(q**2 - 2 * p * q + p**2 - 4 * p**3 + 4 * p - t**2) == 0
    out["uh2_identity"] = sp.expand(u * h**2 - u - G) == 0
    # nodes of C_1
    deg, R = double_point_degree(p, q)
    hh = sp.Poly(h.subs(u, t1**2), t1)
    quo, rem = sp.div(R, hh**2)
    out["double_point_degree"] = deg                       # expect 2*4 = 8 -> R = c * h(t1^2)^? ; check
    out["R_equals_const_times_h(t^2)"] = (sp.Poly(sp.gcd(R.as_expr(), hh.as_expr()), t1).degree() == 8 and deg == 8)
    out["nodes_transverse_det"] = str(sp.factor(8 * u**sp.Rational(3, 2) * sp.diff(P, u) * sp.diff(h, u)))
    out["P'_nonzero_at_h_roots"] = sp.resultant(sp.Poly(sp.diff(P, u), u), sp.Poly(h, u)) != 0
    out["h_squarefree_nonzero_root"] = (sp.discriminant(sp.Poly(h, u)) != 0 and h.subs(u, 0) != 0)
    out["immersed_gcd(p',q')"] = str(sp.gcd(sp.diff(p, t), sp.diff(q, t)))
    # C_2: (y-x)^2 = 4x^3 - 4x - gamma with a double root at rho0 = 1/sqrt(3)
    rho0 = 1 / r3
    gamma = -8 * rho0**3
    c2 = (y - x)**2 - 4 * x**3 + 4 * x + gamma
    x2 = s**2 - 2 * rho0
    y2 = 2 * s * (s**2 - 3 * rho0) + x2
    out["c2_on_C2"] = sp.simplify(c2.subs({x: x2, y: y2})) == 0
    out["cubic_double_root"] = sp.simplify(4 * x**3 - 4 * x - gamma - 4 * (x - rho0)**2 * (x + 2 * rho0)) == 0
    out["c2_on_C1"] = str(sp.simplify(sp.expand(c2.subs({x: p, y: q}))))      # expect t^2 + gamma
    # finite intersection number via resultant in s, then in t
    Rt = sp.resultant(sp.Poly(sp.expand(p - x2), s, extension=True), sp.Poly(sp.expand(q - y2), s, extension=True))
    Rt = sp.Poly(sp.expand(Rt), t, extension=True)
    out["fin_deg_t"] = Rt.degree(); out["Rt"] = str(Rt.as_expr())
    out["fin_t_squarefree"] = sp.discriminant(Rt) != 0
    # the two intersection parameters: t^2 = -gamma (from c_2|_{C_1} = t^2 + gamma)
    r = sp.sqrt(-gamma)
    out["Rt_vanishes_at_+-r"] = [sp.minimal_polynomial(Rt.as_expr().subs(t, w), x) == x for w in (r, -r)]
    troots = [r, -r]
    out["t_roots"] = [str(w) for w in troots]
    # transversality and smoothness at the two points (zero/nonzero certified by minimal polynomials)
    trans = []
    for w in troots:
        pt = (sp.expand(p.subs(t, w)), sp.expand(q.subs(t, w)))
        s0 = sp.sqrt(2 * rho0 + pt[0])
        cands = [w2 for w2 in (s0, -s0) if sp.minimal_polynomial(sp.expand(y2.subs(s, w2) - pt[1]), x) == x]
        v1 = sp.Matrix([sp.diff(p, t), sp.diff(q, t)]).subs(t, w)
        v2 = sp.Matrix([sp.diff(x2, s), sp.diff(y2, s)]).subs(s, cands[0])
        det = sp.expand(v1[0] * v2[1] - v1[1] * v2[0])
        trans.append({"t": str(w), "n_s_matches": len(cands), "det_minpoly": str(sp.minimal_polynomial(det, x)),
                      "det_numeric": str(sp.N(det, 20)),
                      "h(t^2)_minpoly": str(sp.minimal_polynomial(sp.expand(h.subs(u, w**2)), x)),
                      "C2_node_test_s^2-3rho0_minpoly": str(sp.minimal_polynomial(sp.expand(cands[0]**2 - 3 * rho0), x))})
    out["transversality"] = trans
    # bitangent vertical lines: critical points of P
    crit = sp.solve(sp.diff(P, u), u)
    bit = []
    for u0 in crit:
        f = sp.Poly(sp.expand(p - P.subs(u, u0)), t)
        mult = [sp.Poly(f, t).as_expr().subs(t, w) for w in (sp.sqrt(u0), -sp.sqrt(u0))]
        dmult = [sp.simplify(sp.diff(f.as_expr(), t).subs(t, w)) for w in (sp.sqrt(u0), -sp.sqrt(u0))]
        d2 = [sp.simplify(sp.diff(f.as_expr(), t, 2).subs(t, w)) for w in (sp.sqrt(u0), -sp.sqrt(u0))]
        bit.append({"u0": str(u0), "x0": str(sp.simplify(P.subs(u, u0))), "f(+-sqrt u0)": [str(sp.simplify(m)) for m in mult],
                    "f'(+-sqrt u0)": [str(m) for m in dmult], "f''(+-sqrt u0)_nonzero": [m != 0 for m in d2]})
    out["bitangent_vertical_lines"] = bit
    # simple tangency at t=0 (x=0): ord_t p = 2
    out["ord_t_p_at_0"] = sp.Poly(p, t).all_coeffs()[::-1][:3]
    # Chau leading data A^e/B^d
    out["chau_A^3/B^2"] = {"C1": str(sp.Rational(1, 1)**3 / sp.Integer(2)**2), "C2": str(sp.Rational(1, 1)**3 / sp.Integer(2)**2)}
    for k, v in out.items():
        print("B", k, "=", v)
    return out


if __name__ == "__main__":
    res = {"A": part_A(), "B": part_B()}
    payload = json.dumps(res, sort_keys=True, default=str)
    print("sha256", hashlib.sha256(payload.encode()).hexdigest())
