#!/usr/bin/env python3
"""Exact finite regressions for the independent JC2 inversion lane.

Run: python research/nonlinear-inversion-20260909/check_inversion_lane.py
Requires SymPy. No network access, numerical tolerances, or external code.
The universal arguments are in the companion papers; these tests are not
an unrestricted JC2 proof or an independent review of those papers.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Callable

import sympy as sp

x, y, t = sp.symbols("x y t")
Pair = tuple[sp.Expr, sp.Expr]
IDENTITY: Pair = (x, y)
CHECKS = 0


def require(condition: bool, message: str) -> None:
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(message)


def poly(expr: sp.Expr) -> sp.Poly:
    return sp.Poly(sp.expand(expr), x, y, domain=sp.QQ)


def compose(outer: Pair, inner: Pair) -> Pair:
    return tuple(sp.expand(f.subs({x: inner[0], y: inner[1]}, simultaneous=True))
                 for f in outer)  # type: ignore[return-value]


def jacobian(pair: Pair) -> sp.Expr:
    p, q = pair
    return sp.expand(sp.diff(p, x)*sp.diff(q, y)-sp.diff(p, y)*sp.diff(q, x))


def degrees(pair: Pair) -> tuple[int, int]:
    return tuple(int(poly(f).total_degree()) for f in pair)  # type: ignore[return-value]


def check_inverse(pair: Pair, inverse: Pair, label: str) -> None:
    for composition, side in ((compose(inverse, pair), "left"),
                              (compose(pair, inverse), "right")):
        for i, expr in enumerate(composition):
            require(sp.expand(expr-IDENTITY[i]) == 0, f"{label}: {side}[{i}]")


def homogeneous(expr: sp.Expr, degree: int) -> sp.Expr:
    return sp.Add(*(c*x**i*y**j for (i, j), c in poly(expr).terms() if i+j == degree))


def truncate(pair: Pair, degree: int) -> Pair:
    return tuple(sp.Add(*(c*x**i*y**j for (i, j), c in poly(f).terms() if i+j <= degree))
                 for f in pair)  # type: ignore[return-value]


def weighted_initial(expr: sp.Expr, weights: tuple[int, int]) -> tuple[int, sp.Expr]:
    terms = poly(expr).terms()
    m, n = weights
    top = max(m*i+n*j for (i, j), c in terms if c)
    return top, sp.Add(*(c*x**i*y**j for (i, j), c in terms if m*i+n*j == top))


def elementary_reducer(pair: Pair) -> dict:
    """Return a checked inverse or the exact degree obstruction; reject non-Keller input."""
    original = tuple(poly(f).as_expr() for f in pair)
    kappa = jacobian(original)
    if kappa == 0 or poly(kappa).total_degree() != 0:
        raise ValueError("Input is not a rational-coefficient plane Keller pair")
    current: Pair = original  # type: ignore[assignment]
    accumulated = IDENTITY
    log: list[dict] = []
    while degrees(current) != (1, 1):
        m, n = degrees(current)
        if m % n == 0:
            k = m // n
            basis = poly(homogeneous(current[1], n)**k)
            leading = poly(homogeneous(current[0], m))
            c = leading.LC()/basis.LC()
            require(leading.as_expr() == c*basis.as_expr(), "divisible leading forms x")
            step, reverse = (x-c*y**k, y), (x+c*y**k, y)
        elif n % m == 0:
            k = n // m
            basis = poly(homogeneous(current[0], m)**k)
            leading = poly(homogeneous(current[1], n))
            c = leading.LC()/basis.LC()
            require(leading.as_expr() == c*basis.as_expr(), "divisible leading forms y")
            step, reverse = (x, y-c*x**k), (x, y+c*x**k)
        else:
            return {"status": "OPEN_NONDIVISIBLE_DEGREES", "degrees": [m, n], "steps": log}
        check_inverse(step, reverse, "elementary step")
        next_pair = compose(step, current)
        require(sum(degrees(next_pair)) < m+n, "strict degree-sum descent")
        require(jacobian(next_pair) == kappa, "Keller determinant retained")
        accumulated = compose(step, accumulated)
        log.append({"before": [m, n], "after": list(degrees(next_pair)),
                    "step": [str(v) for v in step]})
        current = next_pair
    matrix = sp.Matrix([[sp.diff(f, z) for z in IDENTITY] for f in current])
    constants = sp.Matrix([f.subs({x: 0, y: 0}) for f in current])
    affine_inverse: Pair = tuple(matrix.inv()*(sp.Matrix(IDENTITY)-constants))  # type: ignore[assignment]
    answer = compose(affine_inverse, accumulated)
    check_inverse(original, answer, "reconstructed original inverse")
    return {"status": "INVERSE_CHECKED", "inverse": [str(v) for v in answer], "steps": log}


def critical_scheme_tests() -> list[dict]:
    records = []
    for a, b in ((2, 3), (3, 2), (3, 4), (4, 3), (2, 5), (4, 4)):
        lower = sp.Add(*(((-1)**(i+j)*(i+2*j+1))*x**i*y**j
                         for i in range(b) for j in range(a) if a*i+b*j < a*b))
        h = x**b-y**a+lower
        order: Callable = lambda mon, a=a, b=b: (a*mon[0]+b*mon[1], mon[0], mon[1])
        gb = sp.groebner([sp.diff(h, x), sp.diff(h, y)], x, y, order=order, domain=sp.QQ)
        initials = {p.LM(order=order).exponents for p in gb.polys}
        require(initials == {(b-1, 0), (0, a-1)}, "critical ideal leading monomials")
        require(gb.reduce(sp.Integer(1))[1] == 1, "critical ideal proper")
        basis = [x**i*y**j for i in range(b-1) for j in range(a-1)]
        for monomial in basis:
            require(gb.reduce(monomial)[1] == monomial, "critical rectangle basis")
        require(len(basis) == (a-1)*(b-1), "critical length")
        records.append({"a": a, "b": b, "length": len(basis)})
    return records


def target_rigidity_tests() -> int:
    affines = [(x+y+1, x+2*y-1), (y, x), (x+1, y-2)]
    shears = [(x+y**2+y, y), (x, y+x**3-x), (x-y**3, y)]
    automorphisms = affines + shears
    automorphisms += [compose(a, e) for a in affines for e in shears]
    automorphisms += [compose(shears[0], compose((y, x), shears[2]))]
    cases = 0
    for weights in ((4, 6), (6, 4), (5, 3), (3, 7), (7, 4)):
        for alpha in automorphisms:
            results = [weighted_initial(h, weights) for h in alpha]
            for degree, initial in results:
                terms = poly(initial).terms()
                require(len(terms) == 1, "coordinate has one weighted leading monomial")
                (i, j), coefficient = terms[0]
                require((i == 0) != (j == 0), "leading monomial is pure and nonconstant")
            ds = [result[0] for result in results]
            require(max(ds) >= max(weights) and min(ds) >= min(weights), "sorted weighted bound")
            cases += 1
    # Actual substitutions, including the scoped source-change control.
    base: Pair = (x**2+y**3, x**3+y**2)
    beta, beta_inverse = (x+y**2, y), (x-y**2, y)
    check_inverse(beta, beta_inverse, "source control shear")
    f = compose(base, beta)
    require(degrees(f) == (4, 6), "source control starting degrees")
    require(compose(f, beta_inverse) == base, "source reduction identity")
    require(jacobian(base) == 4*x*y-9*x**2*y**2, "source control explicitly non-Keller")
    for alpha in automorphisms[:6]:
        composed = compose(alpha, f)
        require(degrees(composed) == tuple(weighted_initial(h, (4, 6))[0] for h in alpha),
                "target substitution has no top cancellation")
    return cases


def jet_factor_tests() -> list[dict]:
    records = []
    for m in (2, 3):
        d = m+1
        k = sp.Add(*((i+1)*x**i*y**(d-i) for i in range(d+1)))
        hm: Pair = (sp.diff(k, y), -sp.diff(k, x))
        require(sp.expand((y*hm[0]-x*hm[1])/d-k) == 0, "Euler Hamiltonian recovery")
        matrix = sp.Matrix([[sp.binomial(d, j)*sp.Integer(i)**j
                            for i in range(d+1)] for j in range(d+1)])
        coefficients = sp.Matrix([poly(k).coeff_monomial(x**(d-j)*y**j) for j in range(d+1)])
        lambdas = matrix.inv()*coefficients
        require(sp.expand(sum(lambdas[i]*(x+i*y)**d for i in range(d+1))-k) == 0,
                "binary power decomposition")
        # Only the replay is truncated. Each factor and inverse remains an exact polynomial.
        jet: Pair = (x+hm[0], y+hm[1])
        factors = []
        for i, coefficient in enumerate(lambdas):
            l = x+i*y
            vector = (coefficient*d*i, -coefficient*d)
            shear = (x-vector[0]*l**m, y-vector[1]*l**m)
            inverse = (x+vector[0]*l**m, y+vector[1]*l**m)
            check_inverse(shear, inverse, "jet factor")
            require(jacobian(shear) == 1, "jet factor determinant")
            jet = truncate(compose(shear, jet), m)
            factors.append([str(v) for v in shear])
        require(jet == IDENTITY, "jet killed through its exact claimed order")
        records.append({"jet_degree": m, "exact_factors": len(factors)})
    return records


def flow_and_order_tests() -> list[dict]:
    records = []
    for r in range(2, 6):
        f = x
        factor = sp.Integer(1)
        for k in range(7):
            diagonal = sp.expand(f.subs({x: t, y: t}, simultaneous=True))
            require(diagonal == factor*t**(1+k*(r-1)), "all-order formula finite regression")
            f = sp.expand(y**r*sp.diff(f, x)+x**r*sp.diff(f, y))
            factor *= 1+k*(r-1)
        records.append({"r": r, "diagonal_powers_checked": 7})
    # Full, untruncated commutator computation for r=2.
    a, b = (x+y**2, y), (x, y+x**2)
    ai, bi = (x-y**2, y), (x, y-x**2)
    f, g = compose(b, a), compose(ai, bi)
    check_inverse(f, g, "two-shear automorphism")
    correction = compose(bi, ai)
    check_inverse(correction, compose(a, b), "opposite-order correction")
    residual = compose(correction, f)
    require(degrees(f) == (2, 4), "original degree pair")
    require(degrees(residual) == (8, 16), "corrected degree pair")
    require(homogeneous(residual[0]-x, 3) == -2*x**2*y, "first commutator jet")
    require(homogeneous(residual[1]-y, 3) == 2*x*y**2, "second commutator jet")
    require(truncate(residual, 2) == IDENTITY, "jet improves despite degree growth")
    return records


def main() -> None:
    critical = critical_scheme_tests()
    weighted_cases = target_rigidity_tests()
    jets = jet_factor_tests()
    flow = flow_and_order_tests()
    examples: list[Pair] = [IDENTITY, (2*x+3*y+1, x+2*y-4), (x+y**3, y),
                           (x+y**2, y+(x+y**2)**2)]
    examples.append(compose(examples[1], compose((x, y+x**2), examples[2])))
    reductions = [elementary_reducer(f) for f in examples]
    for result in reductions:
        require(result["status"] == "INVERSE_CHECKED", "fixture inverse reconstructed")
    try:
        elementary_reducer((x**2+y**3, x**3+y**2))
    except ValueError:
        require(True, "reject non-Keller control")
    else:
        require(False, "non-Keller control accepted")
    folder = Path(__file__).resolve().parent
    evidence = {"status": "PASS", "assertions": CHECKS,
                "scope": "exact finite regressions; not a universal JC2 proof or independent review",
                "input_revision": "70cd00cdb9e1348a14fad21e1fde99325f58e4a8",
                "sympy_version": sp.__version__,
                "sha256": {name: hashlib.sha256((folder/name).read_bytes()).hexdigest()
                           for name in (Path(__file__).name, "target-degree-rigidity.md",
                                        "polynomial-jet-cancellation.md")},
                "critical_schemes": critical, "weighted_automorphism_cases": weighted_cases,
                "jet_factor_cases": jets, "flow_cases": flow,
                "reconstructed_inverse_cases": len(reductions),
                "strict_reduction_steps": sum(len(item["steps"]) for item in reductions)}
    print(json.dumps(evidence, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
