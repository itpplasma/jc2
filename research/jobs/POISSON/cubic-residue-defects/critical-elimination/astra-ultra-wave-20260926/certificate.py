#!/usr/bin/env python3
"""Exact behavioral/identity controls for the degree-25 critical norm.

Target: source-to-equations, degree drops, excluded roots, explicit critical
points. No parameter search or mate-degree cutoff. Expected runtime <120 s.
"""
import json
import sympy as s

x, q, w = s.symbols("x q w")
v, lam = s.symbols("v lambda", nonzero=True)
a, b, c0, c1, c2, e0, e1, e2, e3 = s.symbols(
    "a b c0 c1 c2 e0 e1 e2 e3"
)
A = w-v
B = a*w+b
C = c2*w**2+c1*w+c0
E = e3*w**3+e2*w**2+e1*w+e0
H = lam*w**3*(w-1)
J = H*A**2
F = H/q**2+q**3*A**3+q**2*A**2*B+q*A*C+E
P = 3*x**5+2*B*x**4+C*x**3-2*J
Q = a*x**4+s.diff(C,w)*x**3+s.diff(E,w)*x**2+s.diff(J,w)
calE = s.cancel(q**3*s.diff(F,q))
calN = s.cancel(q**2*s.diff(F,w))
assert s.expand(P.subs(x,q*A)-A**2*calE) == 0
assert s.expand(Q.subs(x,q*A)-A*(A*calN-calE)) == 0


def norm_by_matrix(p, z):
    coefficients = s.Poly(p/3,x).all_coeffs()
    assert coefficients[0] == 1
    m = s.zeros(5)
    for i in range(4):
        m[i+1,i] = 1
    for i, coefficient in enumerate(reversed(coefficients[1:])):
        m[i,4] = -coefficient
    matrix = s.zeros(5)
    for (degree,), coefficient in s.Poly(z,x).terms():
        matrix += coefficient*m**degree
    return s.Poly(matrix.det(method="domain-ge"),w)


def order_at(poly, value):
    shift = s.Poly(poly.as_expr().subs(w,w+value).expand(),w)
    return min(monomial[0] for monomial, coefficient in shift.terms()
               if coefficient != 0)


cases = [
    ("Q_degree_2", {v:2,lam:1,a:0,b:0,c0:1,c1:0,c2:0,
                    e0:0,e1:1,e2:0,e3:0}, (6,3)),
    ("v1_native_endpoint", {v:1,lam:1,a:0,b:0,c0:1,c1:0,c2:0,
                            e0:0,e1:1,e2:0,e3:0}, (6,6)),
    ("v1_endpoint_exception", {v:1,lam:1,a:0,b:0,c0:1,c1:-1,c2:0,
                               e0:1,e1:-2,e2:1,e3:0}, (6,9)),
    ("Delta0_zero", {v:2,lam:1,a:0,b:0,c0:1,c1:0,c2:0,
                     e0:0,e1:3,e2:0,e3:0}, (7,3)),
]
summaries = []
for name, values, expected_orders in cases:
    p, z = s.expand(P.subs(values)), s.expand(Q.subs(values))
    norm = norm_by_matrix(p,z)
    # This resultant uses the actual degree of Q, independently of M.
    resultant_norm = s.Poly(s.resultant(p,z,x)/3**s.degree(z,x),w)
    assert norm == resultant_norm
    assert norm.degree() == 25 and norm.LC() == 6**5
    orders = (order_at(norm,0), order_at(norm,values[v]))
    assert orders == expected_orders
    residual = s.cancel(norm.as_expr()/w**orders[0]
                        /(w-values[v])**orders[1])
    assert s.degree(residual,w) > 0
    assert residual.subs(w,0) != 0
    assert residual.subs(w,values[v]) != 0
    summaries.append({"case":name,"norm_degree":25,
                      "Q_x_degree":int(s.degree(z,x)),
                      "orders_0_v":orders,
                      "good_root_degree":int(s.degree(residual,w))})

# Independent positive behavioral oracle: for lambda=1,v=2,B=0,C=1,E=3w,
# the native point w=1 and either q-root of 3q^2+1=0 is critical.
positive = cases[0][1].copy()
positive[e1] = 3
fq = s.cancel(s.diff(F,q).subs(positive).subs(w,1))
fw = s.cancel(s.diff(F,w).subs(positive).subs(w,1))
relation = 3*q**2+1
assert s.rem(s.fraction(fq)[0],relation,q) == 0
assert s.rem(s.fraction(fw)[0],relation,q) == 0
assert s.resultant(relation,q,q) != 0

# Positive/negative endpoint control for the padded resultant D0.
D0 = (a*a*c0*c0+4*a*b*b*e1-2*a*b*c0*c1-6*a*c0*e1
      -6*b*c1*e1+3*c0*c1*c1+9*e1*e1)
assert D0.subs({a:0,b:0,c0:1,c1:0,e1:1}) == 9
assert D0.subs({a:0,b:0,c0:1,c1:1,e1:s.I/s.sqrt(3)}) == 0
assert (3*x*x+1).subs(x,-s.I/s.sqrt(3)).simplify() == 0

# Deliberate hypothesis mutation: lambda=0 leaves a common x=0 component,
# so the finite length and nonzero leading coefficient must fail.
mutated = cases[0][1].copy()
mutated[lam] = 0
mutant_norm = norm_by_matrix(P.subs(mutated),Q.subs(mutated))
assert mutant_norm.is_zero
print(json.dumps({"source_identities":"pass", "specializations":summaries,
                  "explicit_native_critical_point":"pass",
                  "D0_positive_and_negative_controls":"pass",
                  "lambda_zero_mutation":"norm_is_zero_as_expected"},
                 indent=2))
