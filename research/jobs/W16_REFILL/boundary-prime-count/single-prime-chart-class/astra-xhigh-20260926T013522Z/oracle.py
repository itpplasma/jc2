#!/usr/bin/env python3
"""Exact finite-module discriminant oracle; n=2,...,6 only.

The trace pairing is computed from source-polynomial multiplication and
reduction, independently of the chart-Jacobian proof in result.md.
"""
import json
import sympy as s

x, y, c, u = s.symbols("x y c u")
records = []
for n in range(2, 7):
    # Derive multiplication matrices by polynomial reduction in the field
    # presentation, then change to the actual integral R-basis.
    defining = s.Poly(x**n + x/y - c/y, x)
    basis = [s.Integer(1)] + [y*x**j for j in range(1, n)]
    mats = []
    for b in basis:
        columns = []
        for bj in basis:
            rem = s.rem(s.Poly(b*bj, x), defining).as_expr()
            coeffs = [s.cancel(rem.coeff(x, 0))]
            coeffs += [s.cancel(rem.coeff(x, j)/y) for j in range(1, n)]
            assert all(s.denom(v) == 1 for v in coeffs)
            columns.append(s.Matrix(coeffs))
        mats.append(s.Matrix.hstack(*columns))
    pairing = s.Matrix(n, n, lambda i, j: s.trace(mats[i]*mats[j]))
    disc = s.factor(pairing.det(method="domain-ge"))
    expected = y**(n-2)*(n**n*y*c**(n-1)+(n-1)**(n-1))
    disc_unit = s.cancel(disc/expected)
    assert disc_unit in (1, -1)

    P, Q = y, x**n*y+x
    source_j = s.det(s.Matrix([[s.diff(P,x),s.diff(P,y)],
                              [s.diff(Q,x),s.diff(Q,y)]]))
    yp = u**n*c-u**(n-1)
    coord_j = s.det(s.Matrix([[s.diff(1/u,u),s.diff(1/u,c)],
                             [s.diff(yp,u),s.diff(yp,c)]]))
    chart_j = s.diff(yp,u)
    pulled_j = s.cancel(source_j.subs({x:1/u,y:yp}, simultaneous=True))
    assert s.cancel(chart_j - pulled_j*coord_j) == 0
    H = n*x**(n-1)*y+1
    retained_image = s.factor(s.resultant(H, x**n*y+x-c, x))
    image_unit = s.cancel(retained_image/(n**n*y*c**(n-1)+(n-1)**(n-1)))
    # Extraneous y powers in this resultant are allowed because H's degree
    # drops there; its non-y factor is the second discriminant component.
    assert image_unit != 0 and not image_unit.has(c)
    image_num, image_den = s.fraction(image_unit)
    assert len(s.Poly(image_num,y).terms()) == 1
    assert len(s.Poly(image_den,y).terms()) == 1
    # A mutated ledger keeping only boundary ramification misses a nonunit.
    omitted = s.cancel(disc/y**(n-2))
    assert s.diff(omitted,c) != 0
    assert s.gcd(s.Poly(omitted,c,y),s.Poly(y,c,y)).as_expr() == 1

    alpha_u = s.expand(s.diff(yp,u)/u)
    alpha_c = s.expand(s.diff(yp,c)/u)
    dalpha = s.expand(s.diff(alpha_c,u)-s.diff(alpha_u,c))
    assert s.cancel(dalpha-coord_j) == 0
    primitive_residue = s.residue(alpha_u,u,0)
    assert primitive_residue == (-1 if n == 2 else 0)
    assert source_j.subs(x,0) == -1
    records.append({"n":n,"q":1,"e":n-1,
                    "trace_discriminant":str(disc),
                    "interior_branch_factor":str(s.factor(expected/y**(n-2))),
                    "source_jacobian":str(source_j),
                    "alpha_normal_residue":str(primitive_residue)})

print(json.dumps({"oracle":"exact trace pairing and independent elimination",
                  "range":"2 <= n <= 6", "all_checks_passed":True,
                  "universal_claim":"none from bounded computation",
                  "records":records}, indent=2))
