"""Exact arc/volume check on the bb2 blowup model; not a universal proof."""
import json
import signal
import sympy as s

signal.alarm(120)
z, lam, t, f, u = s.symbols('z lam t f u')
beta = f**8 + f**4 + 2*f**3 + 3*f**2 + 4*f + 5
u0_arc = s.expand(z**3*lam - z**5*beta.subs(f, 1/z))
u_arc = s.expand(u0_arc + z**-3)

def order(expr):
    expr = s.expand(expr)
    if expr == 0:
        return None
    return min(int(term.as_powers_dict().get(z, 0))
               for term in s.Add.make_args(expr))

def volume(u_expr, parameter):
    return s.simplify(s.det(s.Matrix([
        [s.diff(1/z, z), s.diff(1/z, parameter)],
        [s.diff(u_expr, z), s.diff(u_expr, parameter)],
    ])))

assert volume(u0_arc, lam) == -z
assert volume(u_arc.subs(lam, 7+z*t), t) == -z**2
lam_poly = f**3*u + f**2 + 2*f
lam_arc = s.expand(lam_poly.subs({f: 1/z, u: u_arc}, simultaneous=True))
assert lam_arc == lam - 3 - 4*z - 5*z**2
cases = [u, f*u, f**2*u**2+f, lam_poly,
         f**2*lam_poly**3, lam_poly**2+f*u+1]
records = []
for expr in cases:
    arc = s.expand(expr.subs({f: 1/z, u: u_arc}, simultaneous=True))
    val = order(arc)
    pole = max(0, -val)
    r = s.degree(expr, u)
    degree = s.Poly(expr, f, u).total_degree()
    assert degree <= pole + 4*r
    records.append({'degree': int(degree), 'u_degree': int(r),
                    'valuation': val, 'bound': int(pole+4*r)})
assert records[4] == {'degree': 14, 'u_degree': 3,
                      'valuation': -2, 'bound': 14}
print(json.dumps({'E1_volume': '-z', 'M_volume': '-z^2',
                  'normalized_lambda': str(lam_arc), 'cases': records}, indent=2))
