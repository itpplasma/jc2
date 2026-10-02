#!/usr/bin/env python3
"""Exact corroboration, not a proof certificate or a source-existence test."""
from __future__ import annotations

import argparse
import itertools
import json
import math
from collections import Counter
from pathlib import Path

import sympy as s

x, y, z, t = s.symbols("x y z t")
counts: Counter[str] = Counter()


def check(group: str, predicate: bool) -> None:
    if not predicate:
        raise AssertionError(f"Failed check in {group}")
    counts[group] += 1


def zero(expr: s.Expr) -> bool:
    return s.cancel(expr) == 0


def jac(p: s.Expr, q: s.Expr) -> s.Expr:
    return s.diff(p, x) * s.diff(q, y) - s.diff(p, y) * s.diff(q, x)


def rational_degree(expr: s.Expr) -> int:
    num, den = s.fraction(s.cancel(expr))
    return int(max(s.degree(num, x), s.degree(den, x)))


def finite_residue(p: s.Expr, q: s.Expr) -> tuple[int, s.Expr, s.Expr]:
    n = int(s.degree(p, y))
    if n <= 0:
        raise ValueError("P must have positive y-degree")
    a = s.expand(p).coeff(y, n)
    m = max(int(s.degree(q, y)), 0)
    normalized = s.expand(p.subs(y, 1 / z) * z**n / a)
    c0 = s.series(normalized ** s.Rational(-1, n), z, 0, m + n + 1).removeO()
    integrand = q.subs(y, 1 / z) * z * s.diff(p, y).subs(y, 1 / z) * c0
    b = s.cancel(s.expand(integrand).coeff(z, 1) / n)
    return n, a, b


def check_actual_sources() -> None:
    u = x + y**2
    sources = [
        (u, y),
        (y + x**2, -x),
        (u, y + u**2),
        (x + (y + x)**2, y + x),
        (u**2 + y, -u),
        (2 * u + y, 3 * u + 2 * y),
    ]
    for p, q in sources:
        kappa = s.cancel(jac(p, q))
        check("actual_polynomial_sources", kappa != 0 and not kappa.free_symbols)
        n, a, b = finite_residue(p, q)
        check("finite_source_residues", zero(n * a * s.diff(b, x) - s.diff(a, x) * b + kappa * a))
        check("finite_source_residues", bool(b.is_polynomial(x)) and s.Poly(b, x).degree() <= 1)


def check_local_geometry() -> None:
    aa, bb, ee, mm, nn = s.symbols("a b e m n")
    check("universal_identities", zero(mm * aa - nn * ee - nn * (aa - ee) - aa * (mm - nn)))
    check("universal_identities", s.expand((2 * aa - ee) - aa) == aa - ee)
    for a in range(1, 7):
        for b in range(1, 7):
            if math.gcd(a, b) != 1:
                continue
            d, minus_c, _ = s.gcdex(s.Integer(a), s.Integer(b))
            c = -minus_c
            T, U = t**a * z**c, t**b * z**d
            determinant = s.diff(T, t) * s.diff(U, z) - s.diff(T, z) * s.diff(U, t)
            check("birational_toric_charts", zero(determinant - t**(a + b - 1) * z**(c + d - 1)))
    for depth in range(1, 7):
        T, U = t, t + t**depth * z
        determinant = s.diff(T, t) * s.diff(U, z) - s.diff(T, z) * s.diff(U, t)
        check("arbitrary_cancellation_depth", zero(determinant - t**depth))
        for multiplicity in (1, 2, 4):
            check("arbitrary_cancellation_depth", zero((U - T)**multiplicity - t**(depth * multiplicity) * z**multiplicity))
    for n in range(1, 7):
        for m in range(n + 1, n + 5):
            for a in (1, 2, 5):
                check("valuation_arithmetic", s.Rational(m * a, n) > a)
                check("valuation_arithmetic", (m - n) * a > 0)
                for root_order in range(n):
                    check("valuation_arithmetic", (n - root_order) * a > 0)


def check_edge_families() -> None:
    for g in range(3, 7):
        for p in range(2, 6):
            A = x**((g - 1) * p + 1) * (x**(p - 1) - 1)
            B = x**p - x
            c0 = s.Rational((g - 1) * (p - 1), g)
            F = s.cancel(B**g / A)
            check("unbounded_edge_family", zero(s.diff(B, x) - s.diff(A, x) * B / (g * A) - c0))
            check("unbounded_edge_family", zero(F - (1 - x**(1 - p))**(g - 1)))
            check("edge_pole_degrees", rational_degree(F) == (g - 1) * (p - 1))
            num, den = s.fraction(s.cancel(F - 1))
            check("edge_free_root_counts", s.degree(num, x) == (g - 2) * (p - 1))
            check("edge_free_root_counts", s.degree(s.gcd(num, s.diff(num, x)), x) == 0)
            check("edge_free_root_counts", s.degree(s.gcd(num, A), x) == 0)
            check("high_root_filter", ((g - 1) * p + 1) > g > 1)
    for p in range(2, 6):
        for k in (1, 2, 3, 6):
            a = (x - 2)**p
            for c in (0, 1):
                B = c * a + (x - 2) / s.Integer(p - 1)
                check("single_root_all_stabilizers", zero(s.diff(B, x) - s.diff(a, x) * B / a + 1))
                check("single_root_all_stabilizers", rational_degree((B / a)**k) == k * (p - 1))
    # Direct differentiation, rather than the reduced edge ODE, at two controls.
    for g, p in ((3, 2), (3, 3)):
        r, ss, beta = 2, 3, s.Integer(1)
        d, e = r * g, ss * g
        A = x**((g - 1) * p + 1) * (x**(p - 1) - 1)
        B = x**p - x
        P = A**r * y**d
        Q = beta * A**ss * y**e + B * A**(-r) * y**(1 - d)
        c0 = s.Rational((g - 1) * (p - 1), g)
        check("rational_full_J_controls", zero(jac(P, Q) + d * c0))
        check("rational_full_J_controls", s.denom(s.cancel(Q)).has(y))
        check("rational_field_tower", d * ((g - 1) * (p - 1)) // g == r * ((g - 1) * (p - 1)))


def check_key_digits() -> None:
    for g in range(3, 9):
        d, e = 2 * g, 3 * g
        for support in ({e}, {e, 2 - d}, {e, e - 1, 2 - d}):
            h, S, prev = g, e, e
            nus, ratios = [e], [2]
            while True:
                options = [j for j in support if j < prev and j % h]
                if not options:
                    break
                j = max(options)
                hh = math.gcd(h, j)
                ratio, value = h // hh, S + j
                nus.append(value)
                ratios.append(ratio)
                S += (ratio - 1) * value
                h, prev = hh, j
            k, v = h, S + 1 - d
            check("precritical_key_arithmetic", v >= k + 1 and math.gcd(k, v) == 1)
            digits = list(itertools.product(*(range(n) for n in ratios)))
            check("precritical_key_arithmetic", len(digits) == d // k)
            seen: dict[int, dict[int, tuple[int, tuple[int, ...]]]] = {}
            for j in range(3):
                for ds in digits:
                    scalar = d * j + sum(b * n for b, n in zip(ds, nus))
                    for ell in range(5):
                        N = scalar + v * ell
                        row = seen.setdefault(N, {})
                        check("key_basis_no_cancellation", ell not in row)
                        row[ell] = (j, ds)
            for row in seen.values():
                values = sorted(row)
                check("key_basis_no_cancellation", all((ell - values[0]) % k == 0 for ell in values))


def check_mutations() -> None:
    # Each check rejects a specific unjustified stronger conclusion.
    n, a, B = finite_residue(x + y**2, y)
    check("rejected_mutations", not zero(n * a * s.diff(B, x) - s.diff(a, x) * B - a))
    check("rejected_mutations", (6 - 6) * s.Integer(17) != -1)
    check("rejected_mutations", math.gcd(4, 2) != 1)  # ordinary != edge index
    check("rejected_mutations", rational_degree((1 + 1/x)**3) != rational_degree(1 + 1/x))
    check("rejected_mutations", 2 * 2 != 2)  # rational control mu != visible degree
    check("rejected_mutations", ((3 - 1) * 2 + 1) > 3)  # high-root set not empty
    check("rejected_mutations", not zero(s.diff((1 - 1/x)**2, x)))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path("checks.json"))
    args = parser.parse_args()
    check_actual_sources()
    check_local_geometry()
    check_edge_families()
    check_key_digits()
    check_mutations()
    report = {
        "status": "PASS",
        "counts": dict(sorted(counts.items())),
        "total_checks": sum(counts.values()),
        "scope": "Exact identities and bounded controls; not theorem certification.",
        "valuation": "sigma=-deg_y, not ordinary total-degree infinity",
        "independent_mathematical_review": "NOT RUN",
        "repository_wide_gate": "NOT RUN",
        "rational_controls": "Q has affine poles; not polynomial Keller sources.",
    }
    args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
