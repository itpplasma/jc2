"""Exact bounded oracle for the conjugate-branch leading-degree bound.

This computes the kernel of ALL negative-u Laurent coefficients directly,
without using the proposed valuation proof or its bound to build the kernel.
Coefficient field QQ; monomial order (Y degree, X degree); no localization
of the source, no saturation. The cover substitution uses Laurent u.
"""
from math import gcd
import json
import sympy as s

X, Y, u, c = s.symbols('X Y u c')

def budget(q, e, support):
    n, g, cost = q + e, q, 0
    for k in sorted(support, reverse=True):
        new = gcd(g, n-k)
        cost += k*(g-new)
        g = new
    return q*n-cost, q//g

def laurent(poly):
    out = {}
    for term in s.Add.make_args(s.expand(poly)):
        p = term.as_powers_dict()
        i, j = int(p.get(u, 0)), int(p.get(c, 0))
        out[i,j] = out.get((i,j), 0) + term/u**i/c**j
    return {key: s.cancel(value) for key,value in out.items() if value != 0}

def pull(poly, q, e, support):
    yy = u**(q+e)*c-sum(u**(q+e-k) for k in support)
    return laurent(poly.subs({X:u**(-q), Y:yy}, simultaneous=True))

profiles = [(2,1,[2]), (2,1,[2,6]), (2,1,[2,8]),
            (2,1,[2,9]), (3,1,[2,6]), (3,1,[2,5]),
            (4,3,[1]), (4,3,[2,9]), (6,5,[2,3])]
reports = []
for q,e,support in profiles:
    B, orbit = budget(q,e,support)
    max_a, max_d = 6, 6
    mons = [X**a*Y**j for j in range(max_d+1) for a in range(max_a+1)]
    images = [pull(m,q,e,support) for m in mons]
    rows = sorted({key for im in images for key in im if key[0] < 0})
    M = s.Matrix([[im.get(key,0) for im in images] for key in rows])
    dimensions = []
    for D in range(max_d+1):
        width = (D+1)*(max_a+1)
        null = M[:,:width].nullspace()
        dimensions.append(len(null))
        for v in null:
            # Tests all polynomials in each Y-degree filtration, including
            # combinations whose leading Y-coefficients cancel.
            for a in range(max_a+1):
                coefficient = v[D*(max_a+1)+a]
                if q*q*a > B*D or (D>0 and q*q*a == B*D and D%orbit):
                    assert coefficient == 0, (q,e,support,D,a)
        if B < 0:
            assert len(null) == 1
        if B == 0:
            # Independently check injectivity of reduction on this kernel.
            reds = []
            for v in null:
                reds.append({j:sum(v[t]*images[t].get((0,j),0)
                                  for t in range(width)) for j in range(D+1)})
            redmat = s.Matrix([[im[j] for im in reds] for j in range(D+1)])
            assert redmat.rank() == len(null)
    assert any(i<0 for i,j in pull(X,q,e,support))
    reports.append(dict(q=q,e=e,support=support,B=B,orbit=orbit,
                        kernel_dimensions=dimensions))

# Positive/negative and deliberately mutated-source controls.
Bpoly = X**2*Y**2-X
assert all(i>=0 for i,j in pull(Bpoly,2,1,[2]))
H = Y**2-X**3-2*X
hp = pull(H,2,1,[2,6])
assert all(i>=0 for i,j in hp)
assert hp.get((0,1)) == -2
P, Q = Bpoly**6, Bpoly**9
assert s.expand(s.diff(P,X)*s.diff(Q,Y)-s.diff(P,Y)*s.diff(Q,X)) == 0
assert all(i>=0 for i,j in pull(P,2,1,[2]))
assert all(i>=0 for i,j in pull(Q,2,1,[2]))
# If source invariance is removed, w^3*Y+w^2=c is regular yet its
# leading coefficient has pole degree 3, greater than C_beta*D=2.
assert s.expand(u**(-3)*(u**3*c-u)+u**(-2)) == c
print(json.dumps(dict(status='PASS',box=dict(x_degree=6,y_degree=6),
                     profiles=reports,controls='all passed'), indent=2))
