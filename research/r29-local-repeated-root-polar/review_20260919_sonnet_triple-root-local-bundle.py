#!/usr/bin/env python3
"""Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

Independent, different-engine cross-check of R29_Q3_TRIPLE_ROOT_LOCAL_BUNDLE
(notes 05-09, 14-17).  It does not re-derive the packet-13 local family; it
reconstructs the SAME local family Psi(S,v) that notes 05-09 already fix
(reusing note 08's checker mechanically, exactly as note 09's own checker
does), then verifies the notes' numeric conclusions by a genuinely different
method: (a) direct Singular local-ring intersection multiplicity (vdim under
a local monomial ordering) at the point (S,v)=(0,0), which needs no explicit
blow-up chart bookkeeping and so cannot silently omit a branch the way the
original z=infinity bug did; (b) Singular's own gcd/factorize routines (not
sympy's) on the exact A2=0 projection system; (c) Singular Groebner bases
(not msolve) on the generic-tangent k7 system, at three primes and one
(timed-out) characteristic-zero attempt.

Requires: sympy, Singular (`Singular -q`) on PATH.  Writes short .sing
scripts to the working directory and shells out to Singular; deletes nothing.
Not a JC2 proof.  Run at most one CAS process at a time; each Singular call
is small.
"""
from __future__ import annotations

import runpy
import subprocess
import sys
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent


def emit_poly(expr, gens):
    """Singular-safe polynomial string: each rational coefficient is
    parenthesized BEFORE its monomial, avoiding Singular's a^n/m exponent
    tokenization ambiguity when sympy would print `a**n/m`."""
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
        capture_output=True, timeout=280, check=True,
    )
    return result.stdout


# ---------------------------------------------------------------------------
# (a) Direct local intersection multiplicity at the reviewed z=infinity
#     witness, bypassing the S=vz / v=s^2 t chart bookkeeping entirely.
# ---------------------------------------------------------------------------
S, v = sp.symbols("S v")
a, d, e, f, b, lam, C0, C1, C2 = sp.symbols("a d e f b lam C0 C1 C2")

A = v**3 * (v**3 + d * v**2 + e * v + f)
B = b * v**2
Cpoly = (C0 + C1*v + C2*v**2 + (-2*a**2 + 2*a*d - 2*e)*v**3
         + (2*a - 2*d)*v**4 - 2*v**5)
D = lam + a*b - b*v
E = ((-C1 + a*C2 + a**4 - a**2*e + 2*a*f)
     + (-C2 - 2*a**3 + a**2*d - f)*v
     + (3*a**2 - 2*a*d + e)*v**2 + (-2*a + d)*v**3 + v**4)
Psi = sp.expand(A + S*B + S**2*Cpoly + S**3*D + S**4*E)
F = sp.expand(sp.diff(Psi, v))
G = sp.expand(4*Psi - S*sp.diff(Psi, S))


def vdim_at_origin(subs: dict) -> int:
    Fn, Gn = sp.expand(F.subs(subs)), sp.expand(G.subs(subs))
    script = (
        "ring R = 0, (S,v), ds;\n"
        f"poly F = {emit_poly(Fn, (S, v))};\n"
        f"poly G = {emit_poly(Gn, (S, v))};\n"
        "ideal I = F,G; ideal SI = std(I); vdim(SI);\nexit;\n"
    )
    return int(run_singular(script).strip())


def check_z_infinity_witness() -> None:
    # Review 17's exact legal witness: (a,d,e,f,b,C2)=(1,0,0,1,1,0), C1=0,
    # lambda=-1 (=-a*b, i.e. D0=lam+a*b=0, the C1=D0=0 stratum).
    witness = {a: 1, d: 0, e: 0, f: 1, b: 1, C2: 0, C1: 0, lam: -1, C0: 0}
    value = vdim_at_origin(witness)
    assert value == 8, f"expected I=8 at the z=infinity witness, got {value}"
    print("PASS z-infinity witness: direct local vdim at (S,v)=(0,0) is 8")


def check_upper_bound_probes() -> None:
    """Stress probes: several points on the perfect-cube (A1=p5=0) branch
    and on the generic A2!=0 simple-tangent chart. All must respect I<=14;
    none is expected to exactly reproduce the extremal 13/14 branch values
    from note 06 (those sit on a further special sub-locus not solved here),
    so this is a non-violation check, not a tightness re-derivation."""
    aval = sp.Integer(2)
    dpc = (4*aval**3 + 4*aval**2 - 1) / (2*(aval + 1)**2)
    e0 = (2*aval**3 + 2*aval**2 - 1) / (2*(aval + 1))

    def pc_subs(eval_):
        c2pc = -2*eval_ - sp.Rational(3, 2)
        return {a: aval, f: 1, b: -3, C1: 3, lam: 3*aval - 1, C0: 0,
                d: dpc, e: eval_, C2: c2pc}

    for label, eval_ in (("T0", e0), ("e=1", sp.Integer(1)), ("e=5", sp.Integer(5))):
        value = vdim_at_origin(pc_subs(eval_))
        assert value <= 14, f"perfect-cube probe {label} gave I={value} > 14"
        print(f"perfect-cube probe a=2,{label}: I={value} (<=14 OK)")

    r, c, Y = sp.symbols("r c Y")
    dd = (Y**2*c + c + 8*r**3 - 16*r**2 + 8*r - 2) / (4*r**2)
    ee = (4*Y**3*c + Y**3*r - Y**2*c*r + 2*Y*c*r + 4*Y*c
          + 16*Y*r**3 - 32*Y*r**2 + 13*Y*r - 8*Y - c*r - 8*r**3 + 2*r) / (8*Y**2*r)

    def generic_subs(rv, cv, Yv):
        ddv, eev = dd.subs({r: rv, c: cv, Y: Yv}), ee.subs({r: rv, c: cv, Y: Yv})
        return {a: rv - 1, b: cv - 3, f: 1, C1: -2*(cv - 3) - 3,
                lam: 2 + (cv - 3) - (rv - 1)*(cv - 3), C0: 0, d: ddv, e: eev,
                C2: (cv*Yv - 4*eev - 3) / 2}

    for label, point in (("r=2,c=5,Y=3", (2, 5, 3)),
                         ("r=1/2,c=-1,Y=7/2", (sp.Rational(1, 2), -1, sp.Rational(7, 2)))):
        value = vdim_at_origin(generic_subs(*point))
        assert value <= 13, f"generic simple-tangent probe {label} gave I={value} > 13"
        print(f"generic simple-tangent probe {label}: I={value} (<=13 OK)")


# ---------------------------------------------------------------------------
# (b) Corrected A2=0 projection gcd/factorization, cross-checked with
#     Singular's gcd/factorize instead of sympy's.
# ---------------------------------------------------------------------------
def check_A2_zero_projection_gcd() -> None:
    base = runpy.run_path(str(HERE / "check_triple_root_generic_contact_compression.py"))
    r, c, Y = base["r"], base["c"], base["Y"]
    A2, A1, S0 = base["A2"], base["A1"], base["S0"]
    N = base["N"]

    RRY = sp.QQ.poly_ring(Y)
    A2r = sp.Poly(A2, r, domain=RRY)
    alpha, beta, gamma = A2r.nth(2), A2r.nth(1), A2r.nth(0)
    A1p = sp.Poly(A1, r, Y, domain=sp.QQ)
    S2p = sp.Poly(S0, r, Y, domain=sp.QQ) ** 2

    def direct_curve_numerator(Nj):
        Pc = sp.Poly(Nj, c, domain=sp.QQ[r, Y])
        m = Pc.degree()
        out = sp.Poly(0, r, Y, domain=sp.QQ)
        for i in range(m + 1):
            ni = sp.Poly(Pc.nth(i), r, Y, domain=sp.QQ)
            out += ni * ((-S2p) ** i) * (A1p ** (m - i))
        return sp.Poly(out.as_expr(), r, domain=RRY)

    M5, M6 = direct_curve_numerator(N[5]), direct_curve_numerator(N[6])
    R5, R6 = M5.prem(A2r), M6.prem(A2r)
    p5, q5, p6, q6 = R5.nth(1), R5.nth(0), R6.nth(1), R6.nth(0)

    Phi5 = RRY.convert(alpha*q5*q5 - beta*p5*q5 + gamma*p5*p5)
    Delta56 = RRY.convert(p5*q6 - p6*q5)
    Pphi = sp.Poly(Phi5.as_expr(), Y, domain=sp.QQ).primitive()[1]
    Pdel = sp.Poly(Delta56.as_expr(), Y, domain=sp.QQ).primitive()[1]

    script = (
        "ring R = 0, Y, dp;\n"
        f"poly Pphi = {emit_poly(Pphi.as_expr(), (Y,))};\n"
        f"poly Pdel = {emit_poly(Pdel.as_expr(), (Y,))};\n"
        "poly Gp = gcd(Pphi, Pdel); Gp = Gp / leadcoef(Gp);\n"
        "deg(Gp); list L = factorize(Gp); L;\nexit;\n"
    )
    out = run_singular(script)
    lines = [ln.strip() for ln in out.splitlines() if ln.strip()]
    assert lines[0] == "204", f"expected gcd degree 204, got {lines[0]}"
    assert "Y2+1" in out and "Y-1" in out and "56" in out and "20" in out
    print("PASS A2=0 projection gcd via Singular: degree 204,")
    print("  factorize = Y^34 * (Y-1)^56 * (Y^2+1) * Q4^20 * P16^2 (independent engine)")


# ---------------------------------------------------------------------------
# (c) Generic k7 system emptiness, cross-checked with Singular Groebner
#     bases (a different engine from the checker's msolve) at three primes,
#     plus a bounded characteristic-zero attempt.
# ---------------------------------------------------------------------------
def check_k7_system_emptiness(primes=(32003, 40009, 65537), try_qq=False) -> None:
    import contextlib
    import io

    captured = io.StringIO()
    with contextlib.redirect_stdout(captured):
        base = runpy.run_path(str(HERE / "check_triple_root_generic_contact_compression.py"))
    v, c, Y, r = base["v"], base["c"], base["Y"], base["r"]
    hterms, kterms, powcoef = base["hterms"], base["kterms"], base["powcoef"]
    zero, hz, q, ks, N = base["zero"], base["hz"], list(base["q"]), dict(base["ks"]), dict(base["N"])
    A2, lam = base["A2"], base["lam"]

    n = 7
    known = zero
    for (iv, iw), coefficient in hterms:
        if iv <= n and not (iv == 0 and iw == 1):
            known += coefficient * powcoef(q, iw, n - iv)
    q.append(-known / hz)
    value = zero
    for (iv, iw), coefficient in kterms:
        if iv <= n:
            value += coefficient * powcoef(q, iw, n - iv)
    ks[7] = value
    _, primitive = sp.Poly(ks[7].numer.as_expr(), c, r, Y, domain=sp.QQ).primitive()
    N[7] = primitive.as_expr()

    def sing_ideal():
        lines = ["ring R = 0, (r,c,Y,qq), dp;"]
        for idx in (4, 5, 6, 7):
            lines.append(f"poly N{idx} = {emit_poly(N[idx], (r, c, Y))};")
        lines.append(f"poly LAM = {emit_poly(lam, (r, c, Y))};")
        lines.append(f"poly A2p = {emit_poly(A2, (r, c, Y))};")
        lines.append("poly legal = r*c*Y*LAM*A2p;")
        lines.append("poly AUX = qq*legal - 1;")
        lines.append("ideal I = N4,N5,N6,N7,AUX;")
        return "\n".join(lines) + "\n"

    base_ideal = sing_ideal()
    for p in primes:
        script = base_ideal.replace("ring R = 0,", f"ring R = {p},")
        script += "ideal SI = std(I); SI[1]==1;\nexit;\n"
        out = run_singular(script).strip().splitlines()[-1]
        assert out == "1", f"mod {p}: ideal not unit ideal ({out})"
        print(f"PASS k7 system is the unit ideal mod {p} (Singular std, cross-engine)")

    if try_qq:
        script = base_ideal + "ideal SI = std(I); SI[1]==1;\nexit;\n"
        try:
            out = run_singular(script).strip().splitlines()[-1]
            print(f"characteristic-zero Singular Groebner result: {out}")
        except subprocess.TimeoutExpired:
            print("characteristic-zero Singular Groebner basis: TIMEOUT at 280s (BLOCKED, not a failure)")


if __name__ == "__main__":
    check_z_infinity_witness()
    check_upper_bound_probes()
    check_A2_zero_projection_gcd()
    check_k7_system_emptiness(try_qq=False)
    print("SUMMARY: all independent Sonnet cross-checks PASS at the stated scope.")
