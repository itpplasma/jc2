#!/usr/bin/env python3
"""Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

Independent, different-engine cross-check of R29_Q3_TRIPLE_THREE_PARTITION
(notes 20-22, opposite-face partition [3,3]).  Three independent checks:

(a) B=0 coupling: reconstructs the exact k2 obstruction system (Erho, E,
    Ka_red, Kc_red) that note 20's own checker builds mechanically, then
    computes its Groebner basis and its saturation by h*w with Singular
    (not sympy's own groebner, used twice by the checker) to confirm
    h^5*w^2 and h^4*(rho+1) are consequences and that the h*w-saturated
    ideal is the unit ideal over Q.

(b) Model-independent Newton-polygon sanity check of the imported rule
    "ord_root(B)=0 => I=2, ord_root(B)=1 => I=3" used by note 21: builds
    GENERIC (non-packet-13) local families with a triple root of A at v=0
    and a prescribed order of vanishing of B, and confirms the direct local
    vdim at (S,v)=(0,0) matches, for several random instances. This does not
    depend on the specific packet-13 C,D,E formulas at all, so it is a
    strictly more independent check of that rule than replaying the note's
    own construction would be.

(c) Re-derivation of the nonzero-B allocation arithmetic (4,5,5,6,16,16)
    from the imported local values (2,3,14) and the exhaustive degree-two
    allocation list, confirming all totals are below the 24-unit budget.

Requires: sympy, Singular (`Singular -q`) on PATH. Not a JC2 proof.
"""
from __future__ import annotations

import random
import subprocess
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent


def emit_poly(expr, gens):
    poly = sp.Poly(sp.expand(expr), *gens, domain=sp.QQ)
    if poly.is_zero:
        return "0"
    terms = []
    for monom, coeff in poly.terms():
        num, den = sp.fraction(sp.nsimplify(coeff))
        cstr = f"({int(num)})" if den == 1 else f"({int(num)}/{int(den)})"
        parts = [f"{g}^{e}" if e > 1 else str(g) for g, e in zip(gens, monom) if e]
        terms.append(cstr + ("*" + "*".join(parts) if parts else ""))
    return "+".join(terms).replace("+(-", "-(")


def run_singular(script: str) -> str:
    result = subprocess.run(
        ["Singular", "-q"], input=script, text=True,
        capture_output=True, timeout=200, check=True,
    )
    return result.stdout


# ---------------------------------------------------------------------------
# (a) B=0 coupling: independent Groebner basis + saturation in Singular.
# ---------------------------------------------------------------------------
def check_bzero_coupling() -> None:
    u, a, h = sp.symbols("u a h")
    c = a + h
    c0, c1, c2 = sp.symbols("c0 c1 c2")
    rho, w = sp.symbols("rho w")

    Aface = sp.expand((u - a) ** 3 * (u - c) ** 3)
    P = sp.Poly(Aface, u, domain=sp.QQ.frac_field(a, h))
    a4, a5 = P.coeff_monomial(u**4), P.coeff_monomial(u**5)
    C = sp.expand(c0 + c1*u + c2*u**2 - 2*a4*u**3 - 2*a5*u**4 - 2*u**5)
    Cp, C2p = sp.diff(C, u), sp.diff(C, u, 2) / 2

    low = sp.solve([sp.Eq(C.subs(u, a), 0), sp.Eq(C.subs(u, c), 0)], (c0, c1), dict=True)[0]
    Cpa, Cpc = sp.factor(Cp.subs(u, a).subs(low)), sp.factor(Cp.subs(u, c).subs(low))
    C2a, C2c = sp.factor(C2p.subs(u, a).subs(low)), sp.factor(C2p.subs(u, c).subs(low))

    aa, dd, ee, ff, C2loc, ww = sp.symbols("aa dd ee ff C2loc ww")
    k2_generic = (
        -C2loc**2*ww**4 - 4*C2loc*ee*ww**2 - 3*C2loc*ff*ww**4
        - 6*aa**3*ff*ww**4 + 3*aa**2*dd*ff*ww**4 - 6*aa**2*ff*ww**2
        + 6*aa*dd*ff*ww**2 + 3*dd*ff - 4*ee**2 - 6*ee*ff*ww**2 - 3*ff**2*ww**4
    ) / (3*ff)

    k2a = sp.factor(k2_generic.subs({aa: a, dd: -3*h, ee: 3*h**2, ff: -h**3, C2loc: C2a, ww: w}))
    k2c = sp.factor(k2_generic.subs({aa: c, dd: 3*h, ee: 3*h**2, ff: h**3, C2loc: C2c, ww: rho*w}))

    c2_solution = sp.solve(sp.Eq(Cpa, 3*h**3/w**2), c2, dict=True)[0][c2]
    E = 2*a*(a + h)*rho**2*w**2 + 3*h*(rho**2 - 1)
    Ka_num = sp.together(k2a.subs(c2, c2_solution)).as_numer_denom()[0]
    Kc_num = sp.together(k2c.subs(c2, c2_solution)).as_numer_denom()[0]
    Erho = rho**3 + 1
    Ka_red = sp.Poly(Ka_num, rho, domain=sp.QQ[a, h, w]).rem(sp.Poly(Erho, rho, domain=sp.QQ[a, h, w])).as_expr()
    Kc_red = sp.Poly(Kc_num, rho, domain=sp.QQ[a, h, w]).rem(sp.Poly(Erho, rho, domain=sp.QQ[a, h, w])).as_expr()

    ring_line = "ring R = 0, (rho,w,a,h), dp;\n"
    ideal_lines = (
        f"poly Erho = {emit_poly(Erho, (rho, w, a, h))};\n"
        f"poly Ep = {emit_poly(E, (rho, w, a, h))};\n"
        f"poly Ka = {emit_poly(Ka_red, (rho, w, a, h))};\n"
        f"poly Kc = {emit_poly(Kc_red, (rho, w, a, h))};\n"
        "ideal I = Erho,Ep,Ka,Kc;\n"
    )
    script = (
        ring_line + ideal_lines +
        "ideal SI = std(I);\n"
        "reduce(h^5*w^2, SI);\n"
        "reduce(h^4*(rho+1), SI);\n"
        "ring Rsat = 0, (rho,w,a,h,zz), dp;\n"
        "setring Rsat;\n"
        "ideal Isat = imap(R,I) + (zz*h*w-1);\n"
        "ideal SIsat = std(Isat);\n"
        "(SIsat[1]==1); reduce(1,SIsat);\nexit;\n"
    )
    out = [ln.strip() for ln in run_singular(script).splitlines() if ln.strip()]
    assert out[0] == "0", f"h^5*w^2 did not reduce to 0 mod SI (got {out[0]})"
    assert out[1] == "0", f"h^4*(rho+1) did not reduce to 0 mod SI (got {out[1]})"
    assert out[2] == "1", f"saturated ideal SIsat[1]==1 check failed (got {out[2]})"
    assert out[3] == "0", f"reduce(1,SIsat) did not vanish (got {out[3]})"
    print("PASS B=0 coupling: Singular Groebner basis confirms h^5*w^2, h^4*(rho+1)")
    print("  are consequences, and the h*w-saturated ideal is the unit ideal (cross-engine)")


# ---------------------------------------------------------------------------
# (b) Model-independent ord(B) Newton-polygon sanity check.
# ---------------------------------------------------------------------------
def check_ordB_rule(seed=20260919, trials=3) -> None:
    random.seed(seed)
    S, v = sp.symbols("S v")

    def rand_poly(deg, maxc=9):
        return sum(random.randint(-maxc, maxc) * v**k for k in range(deg + 1))

    def vdim_case(A, B, C, D, E):
        Psi = sp.expand(A + S*B + S**2*C + S**3*D + S**4*E)
        F = sp.expand(sp.diff(Psi, v))
        G = sp.expand(4*Psi - S*sp.diff(Psi, S))
        script = (
            "ring R = 0, (S,v), ds;\n"
            f"poly F = {emit_poly(F, (S, v))};\n"
            f"poly G = {emit_poly(G, (S, v))};\n"
            "ideal I = F,G; ideal SI = std(I); vdim(SI);\nexit;\n"
        )
        return int(run_singular(script).strip())

    for ordB, expected in ((0, 2), (1, 3)):
        for _ in range(trials):
            Acub = rand_poly(3)
            while Acub.subs(v, 0) == 0:
                Acub = rand_poly(3)
            A = sp.expand(v**3 * Acub)
            if ordB == 0:
                B = rand_poly(2)
                while B.subs(v, 0) == 0:
                    B = rand_poly(2)
            else:
                B = v * rand_poly(2)
                while sp.diff(B, v).subs(v, 0) == 0:
                    B = v * rand_poly(2)
            C, E = rand_poly(4), rand_poly(4)
            D = rand_poly(3)
            while D.subs(v, 0) == 0:
                D = rand_poly(3)
            value = vdim_case(A, B, C, D, E)
            assert value == expected, (
                f"ord(B)={ordB}: expected I={expected}, got {value} "
                f"(A={A}, B={B})"
            )
        print(f"PASS generic ord(B)={ordB} local check: I={expected} "
              f"over {trials} random instances (model-independent)")


# ---------------------------------------------------------------------------
# (c) Nonzero-B allocation arithmetic re-derivation.
# ---------------------------------------------------------------------------
def check_nonzero_B_arithmetic() -> None:
    local = {0: 2, 1: 3, 2: 14}
    allocations = [(0, 0), (1, 0), (0, 1), (1, 1), (2, 0), (0, 2)]
    totals = {alloc: local[alloc[0]] + local[alloc[1]] for alloc in allocations}
    expected = {(0, 0): 4, (1, 0): 5, (0, 1): 5, (1, 1): 6, (2, 0): 16, (0, 2): 16}
    assert totals == expected, totals
    assert all(t < 24 for t in totals.values())
    print("PASS nonzero-B allocation arithmetic:", totals, "all <24")


if __name__ == "__main__":
    check_bzero_coupling()
    check_ordB_rule()
    check_nonzero_B_arithmetic()
    print("SUMMARY: all independent Sonnet cross-checks PASS at the stated scope.")
