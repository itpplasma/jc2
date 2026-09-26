"""Bounded independent exact oracles; no source-existence assertion."""
from itertools import product
from pathlib import Path
import json
import sympy as S

v, X, Y, x, z, tau = S.symbols('v X Y x z tau')
R = S.Rational

def parametrization(a):
    b, L, c, d, e = map(S.sympify, a)
    return v*v+b, L*v**3+c*v*v+d*v+e

def implicit_resultant(a):
    p, q = parametrization(a)
    poly = S.Poly(S.resultant(X-p, Y-q, v), X, Y)
    return S.expand(poly.as_expr()/poly.coeff_monomial(Y**2))

def signature(a):
    b, L, c, d, e = map(S.sympify, a)
    return L*L, c, d/L-R(3,2)*b, e-c*b, b

def infinity_graph(g, cutoff=9):
    # Independent oracle: local implicit equation in Y=1, with dG/dz=1.
    poly = S.Poly(g, X, Y)
    degree = poly.total_degree()
    local = S.expand(sum(co*x**ix*z**(degree-ix-iy)
                        for (ix, iy), co in poly.terms()))
    assert S.diff(local, z).subs({x: 0, z: 0}) == 1
    eta = S.S.Zero
    for n in range(1, cutoff+1):
        residual = S.series(local.subs(z, eta), x, 0, n+1).removeO()
        eta -= S.expand(residual).coeff(x, n)*x**n
    return S.expand(eta)

baseline = (0, 1, 0, 1, 0)
cases = [
    ('different leading square', baseline, (0, 2, 0, 1, 0), 3),
    ('different quadratic shear', baseline, (0, 1, 1, 1, 0), 4),
    ('different alpha', baseline, (0, 1, 0, 2, 0), 5),
    ('different zeta', baseline, (0, 1, 0, 1, 1), 6),
    ('glued finite intersection', baseline, (1, 1, 0, R(5,2), 0), 7),
    ('glued affine disjoint', baseline, (R(-4,3), 1, 0, -1, 0), 9),
]
contacts = []
cache = {}
for label, a, b, expected in cases:
    graphs = []
    for data in (a, b):
        if data not in cache:
            cache[data] = infinity_graph(implicit_resultant(data))
        graphs.append(cache[data])
    diff = S.Poly(graphs[0]-graphs[1], x)
    actual = min(k[0] for k, coefficient in diff.terms() if coefficient)
    assert actual == expected, (label, actual)
    contacts.append({'label': label, 'local_graph_contact': actual})

# Independent elimination oracle compared with normalization-automorphism test.
menu = list(product((0, 1), (-2, -1, 1, 2), (0, 1), (-1, 0, 1), (0, 1)))
equations = [implicit_resultant(a) for a in menu]
comparisons = 0
for i, a in enumerate(menu):
    for j in range(i, len(menu)):
        image_equal = equations[i] == equations[j]
        assert image_equal == (signature(a) == signature(menu[j]))
        comparisons += 1

# Actual node branches and cusp, using parametric fibres and tangent slopes.
nodal = (2, 3, 5, -3, 7)
p, q = parametrization(nodal)
assert (p.subs(v,1), q.subs(v,1)) == (p.subs(v,-1), q.subs(v,-1))
slope = S.diff(q,v)/S.diff(p,v)
assert {slope.subs(v,1), slope.subs(v,-1)} == {2, 8}
pc, qc = parametrization((0, 1, 0, 0, 0))
assert S.diff(pc,v).subs(v,0) == S.diff(qc,v).subs(v,0) == 0
assert implicit_resultant(nodal) == implicit_resultant((2,-3,5,3,7))
assert implicit_resultant(nodal) != implicit_resultant((2,-3,5,-3,7))

# Deliberate mutation: normalizing degree one does not imply image injectivity.
assert 1 != -1 and p.subs(v,1) == p.subs(v,-1) and q.subs(v,1) == q.subs(v,-1)
g0 = implicit_resultant(baseline)
g1 = implicit_resultant((R(-4,3),1,0,-1,0))
assert S.expand(g1-g0) == R(-4,27)
quartics = [S.expand(g.subs(Y,Y-X**2)) for g in (g0,g1)]
assert all(S.Poly(g,X,Y).total_degree() == 4 for g in quartics)
p0, q0 = parametrization(baseline)
assert S.expand(quartics[1].subs({X:p0,Y:q0+p0**2}, simultaneous=True)) == R(-4,27)
# Independent homogeneous pullback, including the changed infinity place.
t = S.symbols('t')
ph, qh, zh = t**2, 1+t+t**3, t**4
homogeneous_pullback = S.expand(sum(
    co*ph**ix*qh**iy*zh**(4-ix-iy)
    for (ix, iy), co in S.Poly(quartics[1], X, Y).terms()))
assert homogeneous_pullback == R(-4,27)*t**16

gt = Y**2-(X-tau)*(X+1+tau/2)**2
assert S.expand(gt.subs(tau,0)-g0) == 0
assert S.expand((g0*gt).subs(tau,0)-g0**2) == 0
assert S.expand(gt.subs(tau,R(-4,3))-g1) == 0

report = {
    'status': 'PASS', 'coefficient_field': 'Q; exact SymPy arithmetic',
    'contact_oracle': 'local formal implicit graphs through order 9',
    'contacts': contacts, 'resultant_models':len(menu),
    'resultant_equality_comparisons': comparisons,
    'controls': ['node two branches', 'cusp', 'parameter sign reversal',
                 'wrong d sign rejected', 'injectivity mutant rejected',
                 'm9 affine-disjoint cubics', 'quartic shear', 'flat collision'],
    'nonclaim': 'No source realization, source exclusion or universal finite verification.'
}
Path(__file__).with_name('check-results.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
