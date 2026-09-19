#!/usr/bin/env python3
"""Exact controls; these regressions do not certify the universal author proof."""
from __future__ import annotations
import hashlib
import json
from math import gcd
from pathlib import Path
import platform
import time
import sympy as sp
from native_mate_pencil import (x, y, z, jac, build_pencil, solve_pencil,
                               binomial_resonant_mate)


def main() -> None:
    started = time.monotonic()
    cases = [("linear shear", x, "POLYNOMIAL_MATE"),
             ("triangular", x+y**2, "POLYNOMIAL_MATE"),
             ("composed coordinate", (x+y**2)**2+y, "POLYNOMIAL_MATE"),
             ("rational but nonpolynomial", x+x**2*y, "RATIONAL_ONLY"),
             ("smooth nonexact", x+x**2*y**2, "NO_RATIONAL_MATE")]
    results = []
    for name, p, expected in cases:
        t0 = time.monotonic()
        result = solve_pencil(p)
        assert result["status"] == expected, (name, result)
        assert result["rank"] == result["columns_without_constant"]
        assert result["rows"]-result["rank"] == (result["degree"]-1)**2
        record = {key: result[key] for key in
                  ["degree", "cutoff", "rows", "columns_without_constant", "rank", "status", "shear"]}
        record.update(name=name, seconds=round(time.monotonic()-t0, 4))
        if "rational_mate" in result:
            record["rational_mate"] = str(result["rational_mate"])
            record["nonconstant_denominators"] = sorted(set(str(v) for _, v in result["denominator_obstructions"]))
        else:
            record["dual_certificate_entries"] = sum(v != 0 for v in result["left_certificate"])
        results.append(record)

    # The polynomial centralizer is not silently assumed on composite inputs.
    for p, kwargs, error in [((x+y**2)**2, {}, ValueError),
                             (x+x**2*y, {"max_columns": 2}, RuntimeError),
                             (x+sp.Float("0.5")*y, {}, ValueError)]:
        try:
            solve_pencil(p, **kwargs)
        except error:
            pass
        else:
            raise AssertionError("Required scope/resource rejection did not occur")

    # Weighted-top operator identity, independent of the resultant/pencil code.
    count = 0
    for u in range(1, 4):
        for v in range(1, 4):
            if gcd(u, v) != 1:
                continue
            for r in range(1, 4):
                p = x**(u*r)*y**(v*r)
                for i in range(5):
                    for j in range(5):
                        expected = r*(u*j-v*i)*x**(u*r+i-1)*y**(v*r+j-1)
                        assert sp.expand(jac(p, x**i*y**j)-expected) == 0
                        count += 1
    p = (x**2*y**3-y**2)**2+x
    q = p**3+p**2+x*y
    assert sp.expand(jac(p, q-p**3)-jac(p, q)) == 0
    assert sp.expand(q-p**3-p**2-x*y) == 0

    # Trace-dual basis formula, via multiplication matrices rather than roots.
    f = y**3+(x+1)*y**2+(x**2+2)*y+x**3-z
    K = sp.QQ.frac_field(x, z)
    fpoly = sp.Poly(f, y, domain=K)
    fprime_inverse = sp.invert(sp.Poly(sp.diff(f, y), y, domain=K), fpoly)
    dual = [y**2+(x+1)*y+x**2+2, y+x+1, sp.Integer(1)]
    for i in range(3):
        for j in range(3):
            t = (sp.Poly(y**i*dual[j], y, domain=K)*fprime_inverse).rem(fpoly)
            cols = []
            for k in range(3):
                rem = (t*sp.Poly(y**k, y, domain=K)).rem(fpoly)
                cols.append([rem.coeff_monomial(y**h) for h in range(3)])
            trace = sum(cols[k][k] for k in range(3))
            assert sp.cancel(trace-int(i == j)) == 0

    # A fresh all-degree cyclic-family control for both exactness and descent.
    resonant = 0
    for n in range(1, 5):
        for ell in range(1, 4):
            m = n*ell+1
            p = x+x**m*y**n
            q = binomial_resonant_mate(m, n)
            assert sp.cancel(jac(p, q)-1) == 0
            assert not sp.Poly(sp.denom(q), x, y).is_ground
            assert sp.cancel(q.subs(x, 0)).is_finite is not False
            resonant += 1
    u = sp.Symbol("u")
    recurrences = 0
    for m in range(2, 11):
        for n in range(1, 6):
            bound = m+1
            images = [sp.Poly(sp.expand(n*u*(u-1)*sp.diff(u**j, u)
                        +(m-(m-1)*u)*u**j), u) for j in range(bound+1)]
            A = sp.Matrix(bound+2, bound+1, lambda i,j: images[j].coeff_monomial(u**i))
            b = sp.Matrix([int(i == 1) for i in range(bound+2)])
            assert (A.rank() == A.row_join(b).rank()) == ((m-1) % n == 0)
            recurrences += 1
    receipt = {"status": "PASS_EXACT_CONTROLS_NOT_UNIVERSAL_REVIEW",
               "python": platform.python_version(), "sympy": sp.__version__,
               "cases": results, "weighted_operator_controls": count,
               "scope_rejections": 3, "trace_dual_controls": 9,
               "cyclic_family_rational_primitives": resonant,
               "cyclic_family_ODE_systems": recurrences,
               "seconds": round(time.monotonic()-started, 4),
               "files": {n: hashlib.sha256((Path(__file__).parent/n).read_bytes()).hexdigest()
                         for n in ["native_mate_pencil.py", "check_native_mate_pencil.py"]},
               "full_repository_gate": "NOT_RUN_PARTIAL_CONNECTOR_CHECKOUT",
               "independent_review": "PENDING"}
    print(json.dumps(receipt, indent=2))

if __name__ == "__main__":
    main()
