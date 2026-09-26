"""Exact local controls; these are not polynomial Keller source models."""
import json
import sympy as sp

t, z = sp.symbols('t z')


def valuation(f):
    f = sp.cancel(f)
    if f == 0:
        return sp.oo
    n, d = sp.fraction(f)
    return min(m[0] for m in sp.Poly(n, t).monoms()) - min(
        m[0] for m in sp.Poly(d, t).monoms())


rows = []
for e in (1, 2, 3, 5):
    # Nonconstant normal unit, nonzero tangential coupling, valuation-one g.
    H = z + t**e * (1 + z + t)
    g = t * (2 + z + z*t) + t**3
    Ht, Hz = sp.diff(H, t), sp.diff(H, z)

    def du(f):
        return sp.cancel(sp.diff(f, t) / Ht)

    def dv(f):
        return sp.cancel(sp.diff(f, z) - Hz * sp.diff(f, t) / Ht)

    assert sp.cancel(du(dv(g)) - dv(du(g))) == 0
    current = [g]
    for k in range(1, 4):
        # All words, so the test does not rely on commutation to enumerate.
        current = [op(f) for f in current for op in (du, dv)]
        observed = min(valuation(f) for f in current)
        expected_floor = 0 if e == 1 else 1 - k*e
        assert observed >= expected_floor
        if e > 1:
            assert observed == expected_floor
        rows.append({'e': e, 'k': k, 'minimum_order': int(observed)})

# Independent monomial control exposes the deliberately wrong k(e-1) rule.
f = t
for _ in range(2):
    f = sp.diff(f, t) / (2*t)
assert sp.cancel(f + 1/(4*t**3)) == 0
assert valuation(t**2 * f) == -1  # first denominator squared fails
assert valuation(t**3 * f) == 0   # exact second-order denominator works

# Dropping the valuation-one-generator hypothesis destroys attainment.
f = t**2
for _ in range(2):
    f = sp.diff(f, t) / (2*t)
assert f == 0

print(json.dumps({'scope': 'local exact rational controls only',
                  'rows': rows,
                  'mutated_power_rule': 'rejected at e=2,k=2',
                  'missing_order_one_generator': 'attainment fails',
                  'unramified_control': 'all tested derivatives regular'},
                 indent=2))
