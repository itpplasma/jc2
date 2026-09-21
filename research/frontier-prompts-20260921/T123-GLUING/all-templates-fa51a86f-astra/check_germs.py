#!/usr/bin/env python3
"""Exact SymPy identities for the local controls; not a source-realization check."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import platform
import sympy as sp


def require_zero(expr: sp.Expr, name: str) -> None:
    if sp.simplify(sp.expand(expr)) != 0:
        raise AssertionError(name)


def jac(p: sp.Expr, q: sp.Expr, s: sp.Symbol, t: sp.Symbol) -> sp.Expr:
    return sp.expand(sp.diff(p, s) * sp.diff(q, t) - sp.diff(p, t) * sp.diff(q, s))


def run() -> dict:
    s, t, P, Q, U, V, W = sp.symbols("s t P Q U V W")
    p = t**4 + s*t
    q = t**6 + sp.Rational(3, 2)*s*t**3 + sp.Rational(3, 8)*s**2
    J = jac(p, q, s, t)
    require_zero(J + sp.Rational(3, 4)*s**2, "Degree-four germ Jacobian")
    require_zero(p.subs({s:-s, t:-t}, simultaneous=True)-p, "P sign invariance")
    require_zero(q.subs({s:-s, t:-t}, simultaneous=True)-q, "Q sign invariance")
    require_zero(q**2-p**3-s**3*(9*s+8*t**3)/64, "Cusp divisor")
    require_zero(p.subs(s, 0)-t**4, "Missing axis first coordinate")
    require_zero(q.subs(s, 0)-t**6, "Missing axis second coordinate")

    # Triangular polynomial coordinate change proves an actual invariant-ring
    # presentation, not merely a univariate equation necessary on the image.
    P_inv = W**2 + V
    Q_inv = W**3 + sp.Rational(3, 2)*V*W + sp.Rational(3, 8)*U
    V_inv = P-W**2
    U_inv = sp.Rational(8, 3)*(Q-W**3-sp.Rational(3, 2)*V_inv*W)
    K = W**4-6*P*W**2+8*Q*W-3*P**2
    require_zero(U_inv*W-V_inv**2-K/3, "Monic quartic relation")
    require_zero(P_inv.subs({U:U_inv, V:V_inv}, simultaneous=True)-P, "P inverse")
    require_zero(Q_inv.subs({U:U_inv, V:V_inv}, simultaneous=True)-Q, "Q inverse")
    require_zero(K.subs({P:P_inv, Q:Q_inv}, simultaneous=True)-3*(U*W-V**2),
                 "Relation inverse")
    if sp.Poly(K, W).degree() != 4 or sp.Poly(K, W).LC() != 1:
        raise AssertionError("Quartic must be monic of degree four")
    # Modding by (P,Q) gives W^4, so the finite degree-four map has one point
    # above zero. The paper supplies the free-module/local-degree argument.
    require_zero(K.subs({P:0, Q:0})-W**4, "Unique origin fibre")
    if sp.Rational(3*2*2*3, 2*(2+3)-1) != 4:
        raise AssertionError("LD quotient-order calibration")
    if sp.Rational(3*2*3, (2+3)-1) == 4:
        raise AssertionError("Omitting quotient order was not detected")

    k = sp.symbols("k", positive=True, integer=True)
    f = t**2+s**(2*k)
    g = t**3+sp.Rational(3, 2)*s**(2*k)*t
    require_zero(jac(f, g, s, t)-3*k*s**(4*k-1), "Fixed-cusp Jacobian for all k")
    require_zero(g**2-f**3+sp.Rational(1,4)*s**(4*k)*(3*t**2+4*s**(2*k)),
                 "Fixed-cusp pullback for all k")
    # Exact triangular presentations exhibit the finite rank 3*(2k).
    require_zero((t**3-3*P*t+2*Q).subs({P:f, Q:g}, simultaneous=True),
                 "Fixed-cusp monic cubic")
    require_zero((s**(2*k)+t**2-P).subs(P, f), "Fixed-cusp transverse monic")
    require_zero(4*k*2*3/(2+3-1)-6*k, "LD exact degree for all k")
    require_zero(6*k-4*k-2*k, "Exact retained defect for all k")

    # Additional smooth-source positive calibrations for the surviving types.
    smooth = []
    for name, p0, q0, j0, n0 in (
        ("A4", t**2+s, t**5+sp.Rational(5,2)*s*t**3+sp.Rational(15,8)*s**2*t,
         sp.Rational(15,8)*s**2, 5),
        ("E6", t**3+s*t, t**4+sp.Rational(4,3)*s*t**2+sp.Rational(2,9)*s**2,
         -sp.Rational(4,9)*s**2, 6),
    ):
        require_zero(jac(p0,q0,s,t)-j0, name+" Jacobian")
        # Weighted homogeneous systems have isolated origin fibre: the
        # specialized one-variable resultant is nonzero, and s=0 is direct.
        resultant = sp.resultant(p0.subs(s,1), q0.subs(s,1), t)
        if resultant == 0:
            raise AssertionError(name+" nonfinite control")
        smooth.append({"name":name,"Jacobian":str(j0),"local_degree":n0,
                       "resultant_at_s1":str(resultant)})

    return {
        "status":"PASS_EXACT_POLYNOMIAL_IDENTITIES",
        "python":platform.python_version(), "sympy":sp.__version__,
        "script_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "quotient_control":{"degree":4,"index_cover_degree":8,"H":2,"e":3,"r":1,
                            "Jacobian":str(J),"monic_relation":str(K),
                            "missing_normalization":"W -> (W^2,W^3)",
                            "source_is_A2":False,"Keller_counterexample":False},
        "fixed_cusp":{"quantifier":"every integer k>=1, symbolic identities",
                      "degree":"6*k","e":"4*k","r":"2*k",
                      "retained_components":2,"retained_normalized_degree_each":"k",
                      "source_Euler":"6*k-4*k-2*k=0, not 1"},
        "smooth_controls":smooth,
        "not_checked":["actual Keller compactification","global caps","all branch types",
                       "independent mathematical review","analytic convergence of LD producer"],
    }


def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path)
    args=parser.parse_args()
    text=json.dumps(run(),indent=2,sort_keys=True)+"\n"
    if args.output:
        args.output.write_text(text,encoding="utf-8")
    print(text,end="")

if __name__=="__main__":
    main()
