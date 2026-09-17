#!/usr/bin/env python3
"""Independent oracle for research/r21-faber-tension/01-resolution.md.

Resolves the apparent tension between R20_FABER_SCALARITY
(research/r20/approxroot-faber-terminal/) and R20_CARRY_SAFE_CHANNEL
(research/r20-compositeness/00-top-equation.md). Each check below is an
independent finite computation; a PASS proves only what it computes (see
01-resolution.md for the proof chain these checks corroborate).

Runs in well under 5 minutes. Writes verification.json next to this file.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import sympy as sp

x, y, t = sp.symbols("x y t")
CHECKS: list[tuple[str, bool]] = []


def check(name: str, ok: bool) -> None:
    CHECKS.append((name, bool(ok)))


def J(f, g):
    return sp.expand(sp.diff(f, x) * sp.diff(g, y) - sp.diff(f, y) * sp.diff(g, x))


def ydeg(e):
    e = sp.expand(e)
    return int(sp.degree(sp.Poly(e, y), y)) if e != 0 else -(10**9)


def dadic(F, D):
    """F = sum_i c_i D^i, deg_y c_i < deg_y D. Independent oracle: reassemble."""
    Fp, Dp = sp.Poly(F, y), sp.Poly(D, y)
    out = []
    while not Fp.is_zero and Fp.degree() >= Dp.degree():
        q, r = sp.div(Fp, Dp, y)
        out.append(sp.expand(r.as_expr()))
        Fp = q
    out.append(sp.expand(Fp.as_expr()))
    return out


def dadic_oracle_ok(F, D, digits) -> bool:
    back = sum(c * D**i for i, c in enumerate(digits))
    n = sp.degree(sp.Poly(D, y), y)
    degs_ok = all(ydeg(c) < n for c in digits[:-1] if c != 0)
    return sp.expand(back - F) == 0 and degs_ok


def faber_polys(F, N, mmax):
    """Theta_0..Theta_mmax, monic degree m, for monic-in-y F of y-degree N.

    Independent series method: substitute y=1/t, so F = t^-N * g(x,t) with
    g(x,0)=1 (monicity). Theta_m = positive-y part of t^-m * g^(m/N),
    computed as a genuine truncated power series in t (sympy .series), not
    via any approximate-root recursion shared with either packet.
    """
    g = sp.expand(t**N * F.subs(y, 1 / t))
    g = sp.Poly(g, t).as_expr()
    check("faber base g(x,0)=1 (monicity of F)", g.subs(t, 0) == 1)
    out = []
    for m in range(0, mmax + 1):
        h = sp.expand(sp.series(g ** sp.Rational(m, N), t, 0, N + 1).removeO())
        hp = sp.Poly(h, t)
        theta = sum(
            (hp.coeff_monomial(t**k) if hp.degree() >= k else 0) * y ** (m - k)
            for k in range(0, m + 1)
        )
        out.append(sp.expand(theta))
    return out


def check_lemma_A_and_B() -> dict:
    """Lemma A: deg_y J(F,Theta_m) <= N-2 for all m.
    Lemma B: scalar combination G=sum c_m Theta_m gives deg_y J(F,G) <= N-2,
    for UNENGINEERED scalars (G is not required to solve any equation)."""
    N = 4  # r=2, n=2
    P = sp.expand(y**4 + x * y**2 + 2 * x**2 * y + x**3 - x)
    thetas = faber_polys(P, N, N)
    check("Theta_N == F exactly (sanity of the series method)",
          sp.expand(thetas[N] - P) == 0)
    for m, th in enumerate(thetas):
        d = ydeg(J(P, th))
        check(f"Lemma A: deg_y J(P,Theta_{m}) <= N-2={N-2}", d <= N - 2)

    cs = [3, -1, 2, 5, -4]  # arbitrary, not chosen to make J(P,Q) constant
    Q = sp.expand(sum(c * th for c, th in zip(cs, thetas)))
    JPQ = J(P, Q)
    check("Lemma B: scalar-Faber Q has deg_y J(P,Q) <= N-2, unengineered scalars",
          ydeg(JPQ) <= N - 2)
    check("Lemma B control: J(P,Q) is NOT itself constant (no Keller-ness assumed)",
          JPQ != 0 and ydeg(JPQ) >= 0)

    # Lemma C: transport to an UNRELATED auxiliary monic D of degree n=2.
    D_aux = y**2 + x * y + 1
    digs = dadic(JPQ, D_aux)
    check("dadic oracle agrees (Lemma C input)", dadic_oracle_ok(JPQ, D_aux, digs))
    r = 2
    check("Lemma C: no digit at index >= r=2 for this D (list too short or zero)",
          len(digs) <= r or all(d == 0 for d in digs[r:]))
    return {"N": N, "digits_of_JPQ_base_Daux": [str(d) for d in digs]}


def check_lemma_D_by_hand_example() -> dict:
    """Necessity direction (Lemma D) re-derivation sanity: the algebraic
    identity J(F,G) = sum q_m J(F,Theta_m) - F_y * sum q_m' Theta_m holds,
    checked against direct differentiation for a NON-scalar G (so q_m' != 0
    for some m), confirming the machinery used in the necessity proof."""
    N = 4
    P = sp.expand(y**4 + x * y**2 + 2 * x**2 * y + x**3 - x)
    thetas = faber_polys(P, N, N)
    qs = [x, 2 * x**2 - 1, sp.Integer(3), x, sp.Integer(-2)]  # q_0,q_1 non-scalar
    G = sp.expand(sum(q * th for q, th in zip(qs, thetas)))
    direct = J(P, G)
    Py = sp.diff(P, y)
    via_formula = sp.expand(
        sum(q * J(P, th) for q, th in zip(qs, thetas))
        - Py * sum(sp.diff(q, x) * th for q, th in zip(qs, thetas))
    )
    check("product-rule decomposition J(F,G)=sum q J(F,Theta)-F_y sum q' Theta matches direct diff",
          sp.expand(direct - via_formula) == 0)
    # q_0 = x has q_0'=1 != 0 (M*=0 at least): predicts deg_y J(P,G) >= d-1 = 3
    check("Lemma D witness: non-scalar q_0 forces deg_y J(P,G) >= N-1=3 (not constant)",
          ydeg(direct) >= N - 1)
    return {"deg_y_J_P_G": ydeg(direct)}


def check_product_rule_bug() -> dict:
    """The B_ij bracket: corrected (a's fix) vs b's literal (buggy) formula,
    against DIRECT symbolic Leibniz expansion, independent of both packets'
    displayed derivations."""
    D = y**2 + x * y + 1
    A = x**2 + y
    E = x - y**3
    i, j = 3, 2
    lhs = J(A * D**j, E * D**i)
    common = sp.expand(D ** (i + j) * J(A, E))
    residual = sp.expand(lhs - common)
    corrected = j * A * J(D, E) + i * E * J(A, D)
    buggy = j * A * E * J(D, E) + i * E * J(A, D)  # b's displayed formula
    resid_corrected = sp.expand(residual - D ** (i + j - 1) * corrected)
    resid_buggy = sp.expand(residual - D ** (i + j - 1) * buggy)
    check("corrected bracket (a's fix) matches direct Leibniz expansion exactly",
          resid_corrected == 0)
    check("b's literal bracket (extra E_i factor) does NOT match (confirms the bug)",
          resid_buggy != 0)
    return {"residual_corrected": str(resid_corrected), "residual_buggy_nonzero": str(resid_buggy)}


def check_classification_iff() -> dict:
    """a's note 03 eq (1): deg_y J(D,E)<n iff E = b0(X) + sum c_k Psi_k,
    c_k SCALAR for k>=1. Test both directions (genuine iff, not vacuous)."""
    D = y**2 + x
    n = 2
    b0 = x**3 + 2
    E_scalar = b0 + 5 * y          # c_1=5, scalar
    E_bad = b0 + x * y             # c_1 replaced by nonconstant x
    d_scalar = ydeg(J(D, E_scalar))
    d_bad = ydeg(J(D, E_bad))
    check("classification sufficiency: scalar coeff gives deg_y J(D,E) < n=2", d_scalar < n)
    check("classification necessity: non-scalar coeff BREAKS the bound (deg_y J(D,E) >= n)",
          d_bad >= n)
    return {"deg_scalar": d_scalar, "deg_bad": d_bad}


def check_r1_trap() -> dict:
    """r=1 must be a DEGENERATE (content-free) instance of the mechanism,
    not a nontrivial confirmation. At r=1, N=n, so the bound deg_y H<=N-2<n
    forces a single digit for ANY H by bare Euclidean division, no Faber
    structure needed."""
    D = y**2 + x * y + 1
    n = 2
    N = n  # r=1
    H_random = x**3 + 7  # NOT built via any Faber/scalar process, deg_y=0<=N-2=0
    check("r=1 trap precondition: N-2 < n (bound alone forces single digit)", N - 2 < n)
    digs = dadic(H_random, D)
    check("r=1 trap: random H trivially has only digit_0 (Euclidean division alone, no Lemma A/B used)",
          len(digs) == 1)
    return {"digits_random_H_at_r1": [str(d) for d in digs]}


def check_mandatory_controls() -> dict:
    """Identity map + the mandated carry falsifier, reproduced independently."""
    check("identity map: J(x,y)=1", J(x, y) == 1)
    check("identity map: J(y,x)=-1", J(y, x) == -1)

    D, R, E2, r, s = y**2 + x, x * y, -3 * y, 2, 3
    P = sp.expand(D**r + R)
    Q = sp.expand(D**s + E2 * D ** (s - 1))
    n = sp.degree(sp.Poly(P, y), y)
    check("falsifier: D is the r-th approximate root of P (AM73 degree bound)",
          ydeg(sp.expand(P - D**r)) < n - n // r)
    check("falsifier: D monic of degree n/r", sp.LC(sp.Poly(D, y)) == 1 and
          sp.degree(sp.Poly(D, y), y) == n // r)
    JDE2 = J(D, E2)
    check("falsifier: J(D,E_{s-1}) is a genuine NONZERO constant", JDE2 == -3)

    JPQ = J(P, Q)
    digs = dadic(JPQ, D)
    check("falsifier: dadic oracle agrees", dadic_oracle_ok(JPQ, D, digs))
    top_index = r + s - 1
    channel_top = digs[top_index] if len(digs) > top_index else sp.Integer(0)
    check(f"falsifier: channel r+s-1={top_index} is absent/zero (matches both packets)",
          channel_top == 0)
    check("falsifier: actual highest digit index is 2, not r+s-2=3 or r+s-1=4",
          len(digs) - 1 == 2)

    pi1_JDE2_list = dadic(JDE2, D)
    pi1 = pi1_JDE2_list[1] if len(pi1_JDE2_list) > 1 else sp.Integer(0)
    predicted = r * pi1
    check("formula r*carry_D(J(D,E_{s-1})) matches actual channel r+s-1 digit exactly",
          predicted == channel_top)
    return {"J_D_E2": str(JDE2), "digits_JPQ": [str(d) for d in digs],
            "top_channel_predicted": str(predicted), "top_channel_actual": str(channel_top)}


def main() -> int:
    results = {
        "lemma_A_B": check_lemma_A_and_B(),
        "lemma_D": check_lemma_D_by_hand_example(),
        "product_rule_bug": check_product_rule_bug(),
        "classification_iff": check_classification_iff(),
        "r1_trap": check_r1_trap(),
        "mandatory_controls": check_mandatory_controls(),
    }
    failed = [n for n, ok in CHECKS if not ok]
    out = {
        "status": "PASS" if not failed else "FAIL",
        "checks": len(CHECKS),
        "failed": failed,
        "results": results,
        "scope": ("Corroborates research/r21-faber-tension/01-resolution.md: "
                  "(a) R20_FABER_SCALARITY generalizes (b) R20_CARRY_SAFE_CHANNEL "
                  "via an independently-confirmed bug fix; every high D-adic "
                  "channel (index >= r) is automatically zero for any actual "
                  "Keller mate. Finite computation; proves only what it computes."),
        "verdict": "AUTHOR-PROOF",
    }
    Path(__file__).with_name("verification.json").write_text(json.dumps(out, indent=1))
    print(json.dumps({k: v for k, v in out.items() if k != "results"}, indent=1))
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main())
