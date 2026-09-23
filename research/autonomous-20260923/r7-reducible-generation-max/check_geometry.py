#!/usr/bin/env python3
"""Exact implicit-equation oracle for the attached-cusp corridor at M=2.

This checks geometry, not the topological isotopy or source-cover theorem.
The interval certificate comes from elimination and Sturm theory, separately
from the explicit root disks used in the proof.
"""
import json
import sympy as sp

x, y, t, s = sp.symbols("x y t s")
f1 = y**4 - 8*x**3*y**2 - 8*x**5*y + 16*x**6 - x**7
f2 = (y-3)**4 - (x-1)**7
checks = []


def require(condition, name):
    if not bool(condition):
        raise AssertionError(name)
    checks.append(name)


def exact_zero(expr):
    return sp.expand(expr) == 0


require(exact_zero(f1.subs({x: t**4, y: 2*t**6+t**7})),
        "first normalization satisfies implicit equation")
require(exact_zero(f2.subs({x: 1+s**4, y: 3+s**7})),
        "second normalization satisfies implicit equation")
require(sp.Poly(f1, y).LC() == 1 and sp.Poly(f2, y).LC() == 1,
        "both defining equations are monic of fibre degree four")
require(sp.degree(f1, y) == 4 and sp.degree(f2, y) == 4,
        "generic fibre has four punctures of each colour")

disc1 = sp.factor(sp.discriminant(f1, y))
disc2 = sp.factor(sp.discriminant(f2, y))
mutual = sp.Poly(sp.resultant(f1, f2, y), x, domain=sp.QQ)


def strip_endpoints(poly):
    poly = sp.Poly(poly, x, domain=sp.QQ)
    orders = []
    for a in (0, 1):
        divisor = sp.Poly(x-a, x, domain=sp.QQ)
        order = 0
        while poly.eval(a) == 0:
            poly, rem = sp.div(poly, divisor)
            require(rem.is_zero, f"exact endpoint division at {a}, step {order}")
            order += 1
        orders.append(order)
    return poly, orders


interval_counts = {}
endpoint_orders = {}
for name, polynomial in (("disc1", disc1), ("disc2", disc2), ("mutual", mutual)):
    reduced, orders = strip_endpoints(polynomial)
    # Endpoint factors have been removed; count_roots is exact Sturm counting.
    count = int(reduced.count_roots(sp.Rational(0), sp.Rational(1)))
    require(count == 0, f"Sturm: {name} has no root in the open corridor")
    interval_counts[name] = count
    endpoint_orders[name] = orders

require(f1.subs({x: 0, y: 0}) == 0 and f2.subs({x: 0, y: 0}) != 0,
        "first collapse point lies only on B1")
require(f1.subs({x: 1, y: 3}) == 0 and f2.subs({x: 1, y: 3}) == 0,
        "second collapse point lies on both components")
gradient = [sp.diff(f1, v).subs({x: 1, y: 3}) for v in (x, y)]
require(gradient[1] != 0, "B1 is smooth and its x projection is regular at attachment")
require(sp.gcd(t**4-1, 2*t**6+t**7-3) == t-1,
        "attached point has a unique B1 normalization preimage")
require(sp.gcd(t**4, 2*t**6+t**7) == t**4,
        "first point has only the normalization preimage zero")
require(sp.gcd(s**4, s**7) == s**4,
        "second cusp has only the normalization preimage zero")

pullback = sp.Poly(f2.subs({x: t**4, y: 2*t**6+t**7}), t)
contact_order = 0
while pullback.eval(1) == 0:
    pullback, rem = sp.div(pullback, sp.Poly(t-1, t))
    require(rem.is_zero, f"exact contact division {contact_order}")
    contact_order += 1
require(contact_order == 4, "mutual local intersection order is four")

# Deliberate mutations: a shifted collapse misses the claimed attachment;
# the nodal immersion below has two normalization preimages at its selected point.
require(f1.subs({x: 1, y: 4}) != 0,
        "mutation rejected: move B2 collapse to (1,4)")
require(sp.degree(sp.gcd(t**2-1, t*(t**2-1)), t) == 2,
        "mutation detected: two B1 branches cannot be priced as one smooth branch")

print(json.dumps({
    "status": "PASS",
    "checks": len(checks),
    "field": "QQ",
    "parameter": {"M": 2},
    "discriminant_B1": str(disc1),
    "discriminant_B2": str(disc2),
    "mutual_resultant_degree": mutual.degree(),
    "open_interval_root_counts": interval_counts,
    "endpoint_orders_at_0_and_1": endpoint_orders,
    "gradient_B1_at_attachment": [str(v) for v in gradient],
    "contact_order": contact_order,
    "non_claims": ["based isotopy", "source applicability", "universal geometry"]
}, indent=2))
