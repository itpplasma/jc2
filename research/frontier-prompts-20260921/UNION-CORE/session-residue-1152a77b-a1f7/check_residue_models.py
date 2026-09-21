#!/usr/bin/env python3
"""Exact AUTHOR checks for proof.md, not independent review or exhaustion.

Requires Python >=3.10 and SymPy. All tests are rational/polynomial, including
exact algebraic numbers. No floating point sampling is used. The paper proof,
not these finitely many inputs, supplies parameter-uniform claims.

Run:
    python check_residue_models.py --output check-results.json
"""
from __future__ import annotations

import argparse
import hashlib
import json
import platform
from pathlib import Path
from typing import Any

import sympy as sp

x, y, z, w, h, t, U, V = sp.symbols("x y z w h t U V")
checks: list[dict[str, Any]] = []


def reduced(expression: sp.Expr) -> sp.Expr:
    return sp.cancel(sp.expand(expression))


def zero(name: str, expression: sp.Expr) -> None:
    value = reduced(expression)
    if value != 0:
        raise AssertionError(f"{name}: expected zero, got {value}")
    checks.append({"name": name, "type": "identity", "result": "PASS"})


def nonzero(name: str, expression: sp.Expr, *, mutation: bool = False) -> None:
    value = reduced(expression)
    if value == 0:
        raise AssertionError(f"{name}: expected a nonzero exact witness")
    checks.append({"name": name,
                   "type": "mutation-detected" if mutation else "negative-control",
                   "result": "PASS", "witness": str(value)})


def jacobian(p: sp.Expr, q: sp.Expr) -> sp.Expr:
    return reduced(sp.diff(p, x)*sp.diff(q, y)-sp.diff(p, y)*sp.diff(q, x))


def moment(f: sp.Expr, m: int, lam: sp.Expr) -> sp.Expr:
    """Coefficient specification, equation (4.1). Input must be polynomial."""
    if not isinstance(m, int) or m < 1:
        raise ValueError("m must be a positive integer")
    poly = sp.Poly(sp.expand(f), x, y)
    value = sp.S.Zero
    for (a, b), coefficient in poly.terms():
        if b == m*(a+1)-1:
            value += coefficient * lam**(a+1) / sp.Integer(a+1)
    return reduced(value)


def transverse_residue(f: sp.Expr, m: int, lam: sp.Expr) -> sp.Expr:
    """Separate calculation: integrate, pull back to the transverse curve,
    expand the resulting Laurent polynomial, and extract y**(-1).
    This is a second calculation, NOT an independent human/code review.
    """
    primitive = sp.integrate(sp.expand(f), x)
    zero("primitive derivative", sp.diff(primitive, x)-f)
    pulled_back = sp.expand(primitive.subs(x, lam*y**(-m)))
    return reduced(pulled_back.coeff(y, -1))


def polynomial_primitive(a: sp.Expr, b: sp.Expr) -> sp.Expr:
    """Lemma 1.2, after verifying closedness."""
    zero("closed one-form hypothesis", sp.diff(a, y)-sp.diff(b, x))
    ix = sp.integrate(a, x)
    ix -= ix.subs(x, 0)
    iy = sp.integrate(b.subs(x, 0), y)
    iy -= iy.subs(y, 0)
    return sp.expand(ix+iy)


def source_maps(m: int, k: int, A: sp.Expr) -> dict[sp.Symbol, sp.Expr]:
    Z = x*y**m
    AZ = A.subs(z, Z)
    return {z: Z, w: x*AZ, h: y**(m-k)*x**2*AZ}


def run_checks() -> dict[str, Any]:
    # Deliberately small exact calibrations: no exhaustion claim.
    cases = [(1, 1, (sp.Integer(1),)),
             (2, 1, (sp.Integer(1),)),
             (2, 2, (sp.Integer(1), sp.Integer(-2))),
             (3, 1, (sp.Integer(1), sp.I)),
             (3, 3, (sp.Integer(1), sp.Integer(-2), sp.I))]
    for m, k, roots in cases:
        label = f"m={m},k={k},roots={roots}"
        A = sp.prod(z-lam for lam in roots)
        g = sp.expand(z**2*A)
        gp = sp.diff(g, z)
        equations = [y**m*w-z*A, y**k*h-z*w,
                     y**(m-k)*w**2-A*h]
        maps = source_maps(m, k, A)
        for idx, eq in enumerate(equations, 1):
            zero(f"source equation {idx}: {label}", eq.subs(maps, simultaneous=True))
        E = y**(m+k)*h-g
        zero(f"D(z) first equation: {label}",
             equations[0].subs(w, y**k*h/z)-E/z)
        zero(f"D(z) second equation: {label}",
             equations[1].subs(w, y**k*h/z))
        zero(f"D(z) third equation: {label}",
             equations[2].subs(w, y**k*h/z)-h*E/z**2)
        for lam in roots:
            nonzero(f"simple boundary derivative {lam}: {label}", gp.subs(z, lam))
            zero(f"unweighted moment {lam}: {label}",
                 moment(sp.S.One, m, lam)-(lam if m == 1 else 0))
        samples = [sp.S.One, y, maps[z], maps[w], maps[h],
                   y**(m-1), maps[z]*y**(m-1), maps[w]*maps[h]]
        for idx, f in enumerate(samples):
            for lam in roots:
                zero(f"coefficient vs Laurent {idx},{lam}: {label}",
                     moment(f, m, lam)-transverse_residue(f, m, lam))
        r = len(roots)
        matrix = sp.Matrix([[moment(maps[z]**b*y**(m-1), m, lam)
                             for b in range(r)] for lam in roots])
        predicted = (sp.prod(roots)/sp.factorial(r)
                     *sp.prod(roots[j]-roots[i] for i in range(r) for j in range(i+1,r)))
        zero(f"residue Vandermonde determinant: {label}", matrix.det()-predicted)
        nonzero(f"full residue rank: {label}", matrix.det())

    # Singleton charts and source-volume identities.
    for m, k in [(1, 1), (2, 1), (2, 2), (3, 1), (3, 3), (4, 2)]:
        Z = 1+y**(m+k)*t
        maps = {z: Z, w: y**k*t*Z, h: t*Z**2}
        eqs = [y**m*w-z*(z-1), y**k*h-z*w,
               y**(m-k)*w**2-(z-1)*h]
        for idx, eq in enumerate(eqs, 1):
            zero(f"missing chart {m},{k}: equation {idx}",
                 eq.subs(maps, simultaneous=True))
        X = y**(-m)+y**k*t
        zero(f"volume order {m},{k}", sp.diff(X, t)-y**k)
        theta_res = sp.expand(X).coeff(y, -1)
        zero(f"theta residue {m},{k}", theta_res-(1 if m == 1 else 0))
        if m > 1:
            ax, ay = y/sp.Integer(m-1), m*x/sp.Integer(m-1)
            zero(f"source primitive {m},{k}", sp.diff(ay,x)-sp.diff(ax,y)-1)
            at = reduced(ax.subs(x,X)*sp.diff(X,t))
            by = reduced(ax.subs(x,X)*sp.diff(X,y)+ay.subs(x,X))
            zero(f"missing primitive dt {m},{k}", at-y**(k+1)/sp.Integer(m-1))
            zero(f"missing primitive dy {m},{k}",
                 by-(m+k)*y**k*t/sp.Integer(m-1))
            zero(f"primitive differentiated {m},{k}",
                 sp.diff(by,t)-sp.diff(at,y)-y**k)

    # Genuine polynomial Keller calibration with nonunit constant c=2.
    p = x+y**2
    q = 2*y+p**3
    c = sp.Integer(2)
    zero("Keller calibration J=2", jacobian(p,q)-c)
    for G in [sp.S.One, U**2+U*V+3]:
        f = sp.expand(G.subs({U:p,V:q}, simultaneous=True))
        R = sp.integrate(G,U)
        R_source = R.subs({U:p,V:q}, simultaneous=True)
        beta_x = sp.expand(R_source*sp.diff(q,x)/c)
        beta_y = sp.expand(R_source*sp.diff(q,y)/c)
        eta_y = sp.integrate(f,x)
        H = polynomial_primitive(-beta_x, eta_y-beta_y)
        zero(f"source exact identity dx for {G}", sp.diff(H,x)+beta_x)
        zero(f"source exact identity dy for {G}", sp.diff(H,y)+beta_y-eta_y)
    nonzero("mutation: omit c inverse", jacobian(p,q)-1, mutation=True)

    # Two literal finite maps, neither Keller.
    F1p, F1q = y, x**2*(x*y-1)
    J1 = jacobian(F1p,F1q)
    zero("F1 Jacobian exact", J1+x*(3*x*y-2))
    nonzero("F1 not constant", sp.diff(J1,x))
    maps1 = source_maps(1,1,z-1)
    zero("F1 monic cubic", (z**3-z**2-y**2*h).subs(maps1, simultaneous=True))
    zero("F1 monic quadratic", (w**2-(z-1)*h).subs(maps1, simultaneous=True))

    maps2 = source_maps(2,1,z-1)
    p2, q2 = sp.expand(maps2[w]), sp.expand(maps2[h]+y)
    J2 = jacobian(p2,q2)
    expected_J2 = -x**3*y**2+x**2+2*x*y**2-1
    zero("F2 Jacobian exact", J2-expected_J2)
    nonzero("F2 not constant", sp.diff(J2,x))
    cubic = y**3-2*V*y**2+(V**2+U-U**3)*y-U*V
    zero("F2 monic cubic on source", cubic.subs({U:p2,V:q2}, simultaneous=True))
    eqs2 = [y**2*w-z*(z-1), y*h-z*w, y*w**2-(z-1)*h]
    normal_form = sp.groebner(eqs2,z,w,h,y).reduce(cubic.subs({U:w,V:h+y}, simultaneous=True))[1]
    zero("F2 monic cubic ideal membership", normal_form)
    zero("F2 unweighted residue zero", moment(sp.S.One,2,sp.S.One))
    zero("F2 P moment zero", moment(p2,2,sp.S.One))
    zero("F2 Q moment one", moment(q2,2,sp.S.One)-1)
    nonzero("F2 target-weighted obstruction", moment(q2,2,sp.S.One))
    X = y**(-2)+y*t
    Pchart, Qchart = [sp.expand(f.subs(x,X)) for f in (p2,q2)]
    det_chart = sp.expand(sp.diff(Pchart,y)*sp.diff(Qchart,t)-sp.diff(Pchart,t)*sp.diff(Qchart,y))
    zero("F2 generically unramified boundary", det_chart.subs(y,0)-t)

    # Deliberate mutations: a correct checker must reject these identities.
    nonzero("mutation: m=1 unweighted residue claimed zero", moment(sp.S.One,1,sp.S.One), mutation=True)
    nonzero("mutation: remove -U^3*y from cubic",
            (cubic+U**3*y).subs({U:p2,V:q2}, simultaneous=True), mutation=True)
    nonzero("mutation: remove y factor in m=2,k=1 transition",
            sp.diff(y**(-2)+t,t)-y, mutation=True)
    nonzero("mutation: reverse primitive sign",
            sp.diff(-2*x,x)-sp.diff(-y,y)-1, mutation=True)
    nonzero("mutation: exactness implies target moment zero", moment(q2,2,sp.S.One), mutation=True)
    return {"F1_Jacobian": str(J1), "F2_Jacobian": str(J2),
            "F2_L1": str(moment(sp.S.One,2,sp.S.One)),
            "F2_LP": str(moment(p2,2,sp.S.One)),
            "F2_LQ": str(moment(q2,2,sp.S.One)),
            "finite_degree_3": "paper irreducibility proof, not inferred from a numerical test"}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("check-results.json"))
    args = parser.parse_args()
    summary = run_checks()
    here = Path(__file__).resolve().parent
    hashes = {name: hashlib.sha256((here/name).read_bytes()).hexdigest()
              for name in ("proof.md", "check_residue_models.py")}
    result = {"status": "PASS_AUTHOR_EXACT_CHECKS",
              "independent_review": "NOT PERFORMED",
              "universal_frontier": "NOT CLOSED",
              "scope": "finite exact calibrations; uniform statements require the paper proofs",
              "python": platform.python_version(), "sympy": sp.__version__,
              "specification_and_code_sha256": hashes,
              "number_of_checks": len(checks),
              "mutation_controls_detected": sum(c["type"]=="mutation-detected" for c in checks),
              "summary": summary, "checks": checks}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(json.dumps({k:v for k,v in result.items() if k!="checks"},indent=2))


if __name__ == "__main__":
    main()
