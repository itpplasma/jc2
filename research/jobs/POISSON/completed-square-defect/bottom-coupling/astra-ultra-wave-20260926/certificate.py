#!/usr/bin/env python3
"""Exact controls for a uniform theorem; no finite mate search."""
import hashlib
import json
from pathlib import Path

import sympy as s

q, w = s.symbols("q w", nonzero=True)
r, beta, v, c0, c1 = s.symbols("r beta v c0 c1")
lam, alpha, c = s.symbols("lam alpha c", nonzero=True)
a, k, degree = s.symbols("a k degree", integer=True, positive=True)
mate_degree = s.symbols("mate_degree", integer=True, nonnegative=True)
T = w*(w-1)
checks = []


def bracket(F, G):
    return q**2*(s.diff(F, q)*s.diff(G, w)-s.diff(F, w)*s.diff(G, q))


def zero(name, expression):
    assert s.simplify(s.cancel(expression)) == 0, (name, expression)
    checks.append(name)


def nonzero(name, expression):
    assert s.simplify(s.cancel(expression)) != 0, name
    checks.append(name)


Hfn = s.Function("H")(w)
zero("general homogeneous power", -a*Hfn*s.diff(Hfn**k, w)
     +a*k*s.diff(Hfn, w)*Hfn**k)
zero("exceptional leading monomials",
     -a*w**degree*s.diff(w**mate_degree, w)
     -(a-1)*s.diff(w**degree, w)*w**mate_degree
     +(a*mate_degree+(a-1)*degree)*w**(degree+mate_degree-1))
zero("linear-H pair all a except one",
     bracket((alpha*w+beta)/q**a, -q**(a-1)/((a-1)*alpha))-1)
zero("constant-H pair all positive a",
     bracket(c/q**a, -w*q**(a-1)/(a*c))-1)
zero("specified linear control", bracket(w/q**2, -q)-1)

H = lam*w**3*(w-1)
F0 = H/q**2
G0 = -q/(lam*w**2)
zero("original rational mate", bracket(F0, G0)-1)
zero("rational time 2T", s.diff(2*T, w)-s.diff(H, w)/(2*H)*(2*T)-1)
zero("rational time reconstruction", -2*H*(G0/q)-2*T)
nonzero("mutated rational mate rejected", bracket(F0, -q/(lam*w))-1)

U4 = T/q**2
U2 = T/q
zero("a4 resonant kernel", bracket(U4**2, U4))
zero("a2 resonant kernel", bracket(U2**2, U2))
zero("mutated full F bracket", bracket(U4**2+q, U4)-(2*w-1))
nonzero("false centralizer repair rejected", bracket(U4**2+q, U4))


def order(poly, point):
    z = s.symbols("z")
    p = s.Poly(s.expand(poly.subs(w, z+point)), z)
    return min(monomial[0] for monomial, coefficient in p.terms() if coefficient != 0)


profiles = [
    (2, w**3*(w-1), 1),
    (4, T**2, 2),
    (2, T**2, 2),
    (2, w**4*(w-1)**2, 2),
]
for depth, poly, expected_d in profiles:
    multiplicities = [exponent for factor, exponent in s.factor_list(poly, w)[1]]
    divisor = int(s.igcd(depth, *multiplicities))
    assert divisor == expected_d
    assert min(order(poly, 0), order(poly, 1)) >= (depth+1)//2
    if divisor > 1:
        primitive_depth = depth//divisor
        for point in [0, 1]:
            assert order(poly, point)//divisor >= (primitive_depth+1)//2
    checks.append("native profile "+str((depth, expected_d, s.degree(poly, w))))
assert order(T, 0) < 2 and order(T, 1) < 2
checks.append("depth4 mutated native coefficient rejected")

# Record the different endpoint orders of the rational exceptional coefficient.
num, den = s.fraction(s.cancel(G0/q))
orders = {str(point): order(num, point)-order(den, point) for point in [0, 1]}
assert orders == {"0": -2, "1": 0}
checks.append("rational coefficient endpoint orders")

Fnew = lam*r**2+(q*(w-v)+alpha*w+beta)**2+c0+c1*w
restriction = Fnew.subs({q: 0, w: 1})
zero("changed endpoint boundary restriction",
     restriction-(lam*r**2+(alpha+beta)**2+c0+c1))
zero("changed endpoint boundary collision",
     restriction.subs(r, 1)-restriction.subs(r, -1))
Fnew2 = lam*(q*r)**2+(q*(w-v)+alpha*w+beta)**2+c0+c1*w
zero("same depth endpoint boundary restriction",
     Fnew2.subs({q: 0, w: 1})-((alpha+beta)**2+c0+c1))
zero("same depth boundary zero derivative",
     s.diff(Fnew2, q).subs({q: 0, w: 0})+2*beta*v)
zero("same depth boundary one derivative",
     s.diff(Fnew2, q).subs({q: 0, w: 1})-2*(1-v)*(alpha+beta))

print(json.dumps({"status": "PASS", "checks": len(checks),
                  "rational_coefficient_endpoint_orders": orders,
                  "coefficient_field": "Q with symbolic nonzero parameters",
                  "sympy_version": s.__version__,
                  "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  "scope": "exact identity and countercontrols; theorem proof in result.md"},
                 indent=2))
