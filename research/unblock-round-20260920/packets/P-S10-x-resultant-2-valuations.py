"""S10 run 2: Newton polygon of R in x over the generic point of a component
h of S_F, root valuations u_alpha = -v(alpha), and the predicted order
   v_h(disc_x R) = 2 * sum_{alpha<beta} min(u_alpha,u_beta)
checked against the actual order of vanishing of disc_x R along h.
MUTATION control: the same sum with max instead of min must FAIL."""
import sympy as sp, importlib.util
from itertools import combinations
spec = importlib.util.spec_from_file_location("lib", "P-S10-x-resultant-lib.py")
lib = importlib.util.module_from_spec(spec); spec.loader.exec_module(lib)
x, y, U, V = lib.x, lib.y, lib.U, lib.V
t = sp.Symbol('t')
SIG = (1, 2, 3, 7)

def ordt(expr, other):
    """t-adic order of expr in C(other)[[t]] (expr polynomial in t, other)."""
    e = sp.expand(expr)
    if e == 0:
        return sp.oo
    p = sp.Poly(e, t)
    return min(m[0] for m, c in zip(p.monoms(), p.coeffs()) if c != 0)

def lower_hull(pts):
    pts = sorted(pts)
    h = []
    for p in pts:
        while len(h) >= 2:
            (x1, y1), (x2, y2) = h[-2], h[-1]
            if (y2 - y1)*(p[0] - x1) >= (p[1] - y1)*(x2 - x1):
                h.pop()
            else:
                break
        h.append(p)
    return h

def root_valuations(R, N, var_on_h):
    """R in C[U,V][x] restricted to the local field at h={var=0}; returns the
    multiset of u_alpha = -v(alpha) for the N roots (v(local param)=1)."""
    sub = {var_on_h: t}
    Rp = sp.Poly(sp.expand(R.subs(sub)), x)
    pts = []
    for i in range(N + 1):
        c = Rp.nth(i)
        o = ordt(c, None)
        if o is not sp.oo:
            pts.append((i, sp.Integer(o)))
    hull = lower_hull(pts)
    vals = []
    for (i1, v1), (i2, v2) in zip(hull, hull[1:]):
        slope = sp.Rational(v2 - v1, i2 - i1)
        vals += [-slope]*(i2 - i1)      # v(root) = -slope
    return [-vv for vv in vals]          # u = -v(root)

CASES = [
 ("F_2  (x, x y^2 + y)",        x, x*y**2 + y,          U),
 ("F_3  (x, x y^3 + y)",        x, x*y**3 + y,          U),
 ("F_4  (x, x y^4 + y)",        x, x*y**4 + y,          U),
 ("F_5  (x, x y^5 + y)",        x, x*y**5 + y,          U),
 ("(x, x^2 y^3 + y)",           x, x**2*y**3 + y,       U),
 ("(x, x^3 y^2 + y)",           x, x**3*y**2 + y,       U),
 ("(x, x^2 y^3 + y^2)",         x, x**2*y**3 + y**2,    U),
 ("(x, x y^2)      [contracts]",x, x*y**2,              U),
 ("(x, x^2y^2 + xy)[contracts]",x, x**2*y**2 + x*y,     U),
 ("(xy, x)         [contracts]",x*y, x,                 V),
]

for name, P, Q, hvar in CASES:
    Ps, Qs = lib.coords_change(P, Q, SIG)
    d = lib.resultant_data(Ps, Qs)
    N, R, R0, D = d['N'], d['R'], d['R0'], d['D']
    us = root_valuations(R, N, hvar)
    miss = [u for u in us if u > 0]
    pred_R0 = sum(miss)
    act_R0 = ordt(R0.subs({hvar: t}), None)
    pred_D = 2*sum(min(a, b) for a, b in combinations(us, 2))
    mut_D = 2*sum(max(a, b) for a, b in combinations(us, 2))
    act_D = ordt(D.subs({hvar: t}), None)
    print('-'*62)
    print(name, '   h = {%s = 0}   N = %d' % (hvar, N))
    print('   root valuations u_alpha =', us, '  (missing: %d)' % len(miss))
    print('   ord_h(R_0): predicted sum u =', pred_R0, ' actual =', act_R0,
          ' ->', 'OK' if sp.simplify(pred_R0-act_R0) == 0 else 'MISMATCH')
    print('   ord_h(disc): predicted 2*sum min =', pred_D, ' actual =', act_D,
          ' ->', 'OK' if sp.simplify(pred_D-act_D) == 0 else 'MISMATCH')
    print('   MUTATION 2*sum max =', mut_D,
          '->', 'correctly fails' if sp.simplify(mut_D-act_D) != 0 else 'COLLIDES (uninformative)')

print()
print('=== appended: larger cases ===')
EXTRA = [("(x, y + x^4 y^6)", x, y + x**4*y**6, U),
         ("F_6  (x, x y^6 + y)", x, x*y**6 + y, U),
         ("(x, x^3 y^5 + y)",   x, x**3*y**5 + y, U)]
for name, P, Q, hvar in EXTRA:
    Ps, Qs = lib.coords_change(P, Q, SIG)
    d = lib.resultant_data(Ps, Qs)
    N, R, R0, D = d['N'], d['R'], d['R0'], d['D']
    us = root_valuations(R, N, hvar)
    pred_R0 = sum(us); act_R0 = ordt(R0.subs({hvar: t}), None)
    pred_D = 2*sum(min(a, b) for a, b in combinations(us, 2))
    act_D = ordt(D.subs({hvar: t}), None)
    print('-'*62)
    print(name, ' N =', N, ' root valuations', us)
    print('   ord_h(R_0) pred', pred_R0, 'act', act_R0,
          'OK' if sp.simplify(pred_R0-act_R0) == 0 else 'MISMATCH')
    print('   ord_h(disc) pred', pred_D, 'act', act_D,
          'OK' if sp.simplify(pred_D-act_D) == 0 else 'MISMATCH')
