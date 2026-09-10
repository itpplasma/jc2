#!/usr/bin/env python3
"""Adversarial checker for research/cx-20260910/two-ended/handle.md Section 5.

Groups:
  A  weighted homogeneity of Res_t(A_t,B_t)   (A_t = dA/dt, B_t = dB/dt)
  B  top-symbol / degree-drop lemma at infinity and at zero
  C  degree bounds for the coefficients of B = S_+ on an actual branch
  D  the signed-strip rescaling identity  Res_w(Ahat_w,Bhat_w) = z^{L(n-1)(m-1)} Res_t(A_t,B_t)
  E  the DROP lemma:  ord_w Res(F,G) >= deg gcd(F(0,.),G(0,.))   and its sharpness
  F  Section 2 divisibility / degree bookkeeping, for A_*,B_* and for A_*',B_*'
  G  exhaustive arithmetic scan of (TE) in its literal, weight-corrected and
     sharpened forms

Everything is exact (SymPy / integer arithmetic).  Output is a JSON blob on
stdout plus a human log on stderr.
"""

import json
import sys
import itertools
from fractions import Fraction
from math import gcd

import sympy as sp

PASS = 0
FAIL = []
NOTES = []


def check(name, cond, detail=""):
    global PASS
    if cond:
        PASS += 1
    else:
        FAIL.append({"name": name, "detail": str(detail)})
        print("FAIL %s : %s" % (name, detail), file=sys.stderr)


def note(s):
    NOTES.append(s)
    print("note: " + s, file=sys.stderr)


t, z, w, lam = sp.symbols("t z w lam")

# ----------------------------------------------------------------------------
# helpers
# ----------------------------------------------------------------------------


def gen_A(n, us):
    """A = t^n + sum_{j=2}^n u_j t^{n-j}; us is a dict j -> expr."""
    return t**n + sum(us[j] * t ** (n - j) for j in us)


def gen_B(m, vs):
    return t**m + sum(vs[r] * t ** (m - r) for r in vs)


def res_der(A, B, var=t):
    """Res_var(dA/dvar, dB/dvar) with the determinant (Sylvester) convention."""
    return sp.resultant(sp.diff(A, var), sp.diff(B, var), var)


def weights_of_monomials(expr, gens, wt):
    """Return the set of weights of the monomials of expr in the generators."""
    p = sp.Poly(sp.expand(expr), *gens)
    out = set()
    for mono in p.monoms():
        out.add(sum(e * wt[g] for e, g in zip(mono, gens)))
    return out


# ----------------------------------------------------------------------------
# GROUP A : weighted homogeneity
# ----------------------------------------------------------------------------
print("== GROUP A : weighted homogeneity of Res_t(A_t,B_t) ==", file=sys.stderr)

A_records = []
for (n, m) in [(2, 3), (3, 4), (4, 6), (3, 5), (2, 5)]:
    us = {j: sp.Symbol("u%d" % j) for j in range(2, n + 1)}
    vs = {r: sp.Symbol("v%d" % r) for r in range(1, m + 1)}
    A = gen_A(n, us)
    B = gen_B(m, vs)
    R = sp.expand(res_der(A, B))
    gens = [us[j] for j in us] + [vs[r] for r in vs]
    wt = {}
    for j in us:
        wt[us[j]] = j
    for r in vs:
        wt[vs[r]] = r
    ws = weights_of_monomials(R, gens, wt)
    claimed_handle = n * m
    correct = (n - 1) * (m - 1)
    check("A.hom.single.%d.%d" % (n, m), len(ws) == 1,
          "weights present: %s" % sorted(ws))
    check("A.hom.value.%d.%d" % (n, m), ws == {correct},
          "weights %s vs (n-1)(m-1)=%d" % (sorted(ws), correct))
    check("A.hom.not_nm.%d.%d" % (n, m), ws != {claimed_handle} or correct == claimed_handle,
          "handle.md claims weight n*m=%d" % claimed_handle)
    # independent confirmation by the explicit scaling substitution
    subs = {us[j]: lam**j * us[j] for j in us}
    subs.update({vs[r]: lam**r * vs[r] for r in vs})
    Rs = sp.expand(R.subs(subs, simultaneous=True))
    check("A.scale.%d.%d" % (n, m), sp.simplify(Rs - lam**correct * R) == 0,
          "scaling test failed")
    A_records.append({"n": n, "m": m, "weights_found": sorted(int(x) for x in ws),
                      "handle_claim_nm": n * m, "correct_weight_nm1": correct,
                      "n_monomials": len(sp.Poly(R, *gens).monoms())})
    note("(n,m)=(%d,%d): Res_t(A_t,B_t) isobaric of weight %d, handle.md says %d"
         % (n, m, correct, n * m))

# Sanity: the resultant of A and B themselves (no derivative) IS isobaric of
# weight n*m.  This pins down exactly where handle.md's weight came from.
for (n, m) in [(2, 3), (3, 4)]:
    us = {j: sp.Symbol("u%d" % j) for j in range(2, n + 1)}
    vs = {r: sp.Symbol("v%d" % r) for r in range(1, m + 1)}
    A = gen_A(n, us)
    B = gen_B(m, vs)
    R = sp.expand(sp.resultant(A, B, t))
    gens = [us[j] for j in us] + [vs[r] for r in vs]
    wt = {us[j]: j for j in us}
    wt.update({vs[r]: r for r in vs})
    check("A.plainres.%d.%d" % (n, m),
          weights_of_monomials(R, gens, wt) == {n * m}, "plain resultant weight")

# ----------------------------------------------------------------------------
# GROUP B : top-symbol lemma
# ----------------------------------------------------------------------------
print("== GROUP B : top symbol / degree lemma ==", file=sys.stderr)

import random
random.seed(20260910)


def symbol_test(n, m, delta_num, delta_den, zero_pattern_u, zero_pattern_v, at_zero=False):
    """Build u_j = a_j z^{delta j} + strictly lower, v_r similarly, with a_j = 0
    exactly on zero_pattern.  delta = delta_num/delta_den; the substitution
    z -> zeta^{delta_den} is used so that all exponents are integers.

    at_zero=False : degree/leading version.
    at_zero=True  : order/trailing version with delta < 0 (pole end).
    """
    Q = delta_den
    P = delta_num  # so delta = P/Q, in zeta-degree the bound is P*j
    us, vs, asym, bsym = {}, {}, {}, {}
    zeta = sp.Symbol("zeta")
    for j in range(2, n + 1):
        top = 0 if j in zero_pattern_u else sp.Integer(random.randint(1, 6))
        asym[j] = top
        e = P * j
        expr = top * zeta**e
        # add strictly lower (resp. strictly higher at the zero end) terms
        for k in range(1, 3):
            c = sp.Integer(random.randint(-4, 4))
            expr += c * zeta ** (e - k) if not at_zero else c * zeta ** (e + k)
        us[j] = expr
    for r in range(1, m + 1):
        top = 0 if r in zero_pattern_v else sp.Integer(random.randint(1, 6))
        bsym[r] = top
        e = P * r
        expr = top * zeta**e
        for k in range(1, 3):
            c = sp.Integer(random.randint(-4, 4))
            expr += c * zeta ** (e - k) if not at_zero else c * zeta ** (e + k)
        vs[r] = expr
    A = gen_A(n, us)
    B = gen_B(m, vs)
    R = sp.expand(res_der(A, B))
    Astar = gen_A(n, asym)
    Bstar = gen_B(m, bsym)
    Rstar = sp.expand(res_der(Astar, Bstar))
    Wt = (n - 1) * (m - 1)
    target = P * Wt
    if R == 0:
        return None
    # Laurent-safe: shift by zeta^BIG so that everything is a genuine polynomial
    BIG = abs(P) * (n + 1) * (m + 1) + 4 * (n + m) + 10
    Rpoly = sp.Poly(sp.expand(R * zeta**BIG), zeta)
    shift = target + BIG
    coeff = Rpoly.coeff_monomial(zeta**shift) if shift >= 0 else sp.Integer(0)
    if not at_zero:
        degR = Rpoly.degree() - BIG
        ok_bound = degR <= target
        ok_coeff = sp.simplify(coeff - Rstar) == 0
        ok_equiv = (degR == target) == (Rstar != 0)
        return {"deg": int(degR), "target": int(target), "bound": bool(ok_bound),
                "coeff_eq_symbolres": bool(ok_coeff), "equality_iff": bool(ok_equiv),
                "Rstar_zero": bool(Rstar == 0)}
    else:
        ordR = min(mo[0] for mo in Rpoly.monoms()) - BIG
        ok_bound = ordR >= target
        ok_coeff = sp.simplify(coeff - Rstar) == 0
        ok_equiv = (ordR == target) == (Rstar != 0)
        return {"ord": int(ordR), "target": int(target), "bound": bool(ok_bound),
                "coeff_eq_symbolres": bool(ok_coeff), "equality_iff": bool(ok_equiv),
                "Rstar_zero": bool(Rstar == 0)}


B_records = []
cases = [
    # (n, m, P, Q, zeros in u, zeros in v)
    (2, 3, 1, 1, (), ()),
    (2, 3, 2, 1, (2,), ()),          # a_2 = 0  -> strictly smaller degree
    (3, 4, 1, 1, (), (1,)),
    (3, 4, 3, 1, (2,), (1, 2)),      # several symbol coefficients vanish
    (3, 4, 2, 1, (2, 3), ()),        # A_* = t^n exactly
    (4, 6, 1, 1, (3,), (1, 4)),
    (3, 5, 2, 1, (2,), (1, 3)),
    (2, 5, 3, 1, (), (2, 4)),
]
for (n, m, P, Q, zu, zv) in cases:
    r1 = symbol_test(n, m, P, Q, set(zu), set(zv), at_zero=False)
    check("B.deg.bound.%d.%d.%d.%s" % (n, m, P, zu), r1 and r1["bound"], r1)
    check("B.deg.coeff.%d.%d.%d.%s" % (n, m, P, zu), r1 and r1["coeff_eq_symbolres"], r1)
    check("B.deg.iff.%d.%d.%d.%s" % (n, m, P, zu), r1 and r1["equality_iff"], r1)
    B_records.append({"case": [n, m, P, list(zu), list(zv)], "infinity": r1})
    r2 = symbol_test(n, m, -P, Q, set(zu), set(zv), at_zero=True)
    check("B.ord.bound.%d.%d.%d.%s" % (n, m, P, zu), r2 and r2["bound"], r2)
    check("B.ord.coeff.%d.%d.%d.%s" % (n, m, P, zu), r2 and r2["coeff_eq_symbolres"], r2)
    check("B.ord.iff.%d.%d.%d.%s" % (n, m, P, zu), r2 and r2["equality_iff"], r2)
    B_records[-1]["zero"] = r2

# rational delta: delta = 3/2, only even j carry a symbol coefficient
zeta = sp.Symbol("zeta")


def rational_delta_test(n, m, num, den):
    """delta = num/den.  u_j has zeta-degree <= num*j after z = zeta^den, and the
    z-degree of u_j is an integer only when den | j; we simply require
    deg_zeta u_j <= num*j, which is the honest hypothesis on the cover."""
    us, asym, vs, bsym = {}, {}, {}, {}
    for j in range(2, n + 1):
        if (num * j) % den == 0 and random.random() < 0.7:
            top = sp.Integer(random.randint(1, 5))
        else:
            top = sp.Integer(0)
        asym[j] = top
        e = num * j
        us[j] = top * zeta**e + sp.Integer(random.randint(-3, 3)) * zeta ** (e - 1)
    for r in range(1, m + 1):
        if (num * r) % den == 0 and random.random() < 0.7:
            top = sp.Integer(random.randint(1, 5))
        else:
            top = sp.Integer(0)
        bsym[r] = top
        e = num * r
        vs[r] = top * zeta**e + sp.Integer(random.randint(-3, 3)) * zeta ** (e - 1)
    R = sp.expand(res_der(gen_A(n, us), gen_B(m, vs)))
    Rstar = sp.expand(res_der(gen_A(n, asym), gen_B(m, bsym)))
    Wt = (n - 1) * (m - 1)
    target = num * Wt
    if R == 0:
        return None
    Rp = sp.Poly(R, zeta)
    c = Rp.coeff_monomial(zeta**target)
    return {"deg": int(Rp.degree()), "target": int(target),
            "bound": bool(Rp.degree() <= target),
            "coeff_ok": bool(sp.simplify(c - Rstar) == 0),
            "iff": bool((Rp.degree() == target) == (Rstar != 0))}


for (n, m, num, den) in [(4, 6, 3, 2), (3, 4, 3, 2), (4, 6, 5, 2), (3, 5, 4, 3)]:
    r = rational_delta_test(n, m, num, den)
    if r is not None:
        check("B.rat.bound.%d.%d.%d_%d" % (n, m, num, den), r["bound"], r)
        check("B.rat.coeff.%d.%d.%d_%d" % (n, m, num, den), r["coeff_ok"], r)
        check("B.rat.iff.%d.%d.%d_%d" % (n, m, num, den), r["iff"], r)
        B_records.append({"rational_delta": [n, m, num, den], "result": r})

# ----------------------------------------------------------------------------
# GROUP C : degrees of the coefficients of B = S_+
# ----------------------------------------------------------------------------
print("== GROUP C : B = S_+ coefficient degrees ==", file=sys.stderr)


def build_S_plus(n, m, us, nus, prec=None):
    """B = S_+ where S = sum_{i=0}^{m+n-2} nu_i A^{(m-i)/n}, nu_0 = 1.
    Returns (B, tails) with B the polynomial part in t and tails a dict
    l -> [t^{-l}] S for l = 1..n-1.  Computed as a Laurent expansion at
    t = infinity via the binomial series in the variable eps = 1/t."""
    eps = sp.Symbol("eps")
    # A = t^n (1 + sum u_j eps^j)  with eps = 1/t
    X = sum(us[j] * eps**j for j in us)
    order = m + n + 2
    total = {}
    for i, nu in nus.items():
        e = sp.Rational(m - i, n)
        # (1+X)^e up to eps^order
        ser = sp.Integer(0)
        term = sp.Integer(1)
        for k in range(order + 1):
            ser += sp.binomial(e, k) * X**k
        ser = sp.expand(ser)
        ser = sp.Poly(ser, eps).as_expr() if ser != 0 else ser
        ser = sum(c * eps**k for k, c in
                  enumerate(sp.Poly(sp.expand(ser), eps).all_coeffs()[::-1]) if k <= order)
        # A^{(m-i)/n} = t^{m-i} * ser(eps)
        for k in range(order + 1):
            ck = sp.expand(ser).coeff(eps, k)
            if ck == 0:
                continue
            expo = m - i - k
            total[expo] = sp.expand(total.get(expo, 0) + nu * ck)
    Bpoly = sum(c * t**e for e, c in total.items() if e >= 0)
    tails = {l: total.get(-l, sp.Integer(0)) for l in range(1, n)}
    return sp.expand(Bpoly), tails


C_records = []
for (n, m) in [(2, 3), (3, 4), (3, 5), (4, 6)]:
    us = {j: sp.Symbol("u%d" % j) for j in range(2, n + 1)}
    nus = {0: sp.Integer(1)}
    for i in range(1, m + n - 1):
        nus[i] = sp.Symbol("nu%d" % i)
    Bp, tails = build_S_plus(n, m, us, nus)
    Bp = sp.expand(Bp)
    # v_r = [t^{m-r}] B
    gens = [us[j] for j in us]
    wt = {us[j]: j for j in us}
    ok_all = True
    rec = {"n": n, "m": m, "vr_weight_support": {}}
    for r in range(0, m + 1):
        vr = sp.expand(Bp.coeff(t, m - r))
        if r == 0:
            check("C.monic.%d.%d" % (n, m), sp.simplify(vr - 1) == 0, vr)
            continue
        # split by the nu_i that multiplies it: the i-th piece must be isobaric
        # of weight r - i in the u_j.
        for i in sorted(nus):
            if i == 0:
                piece = vr.subs({nus[k]: 0 for k in nus if k != 0})
            else:
                piece = sp.expand(sp.diff(vr, nus[i]).subs(
                    {nus[k]: 0 for k in nus if k != 0}))
                # linear in nu_i only for the leading structure; use full coeff
                piece = sp.expand(vr.coeff(nus[i], 1).subs(
                    {nus[k]: 0 for k in nus if k not in (0, i)}))
            if piece == 0:
                continue
            wsu = weights_of_monomials(piece, gens, wt) if gens else {0}
            expected = r - i
            good = (wsu == {expected}) or (piece.is_number and expected == 0)
            if not good and piece.is_number:
                good = (expected == 0)
            rec["vr_weight_support"].setdefault(str(r), []).append(
                [i, sorted(int(x) for x in wsu), expected])
            check("C.iso.%d.%d.r%d.i%d" % (n, m, r, i), good,
                  "weights %s expected %d" % (sorted(wsu), expected))
            ok_all = ok_all and good
    C_records.append(rec)
    note("(n,m)=(%d,%d): [t^{m-r}]B splits as sum_i nu_i * (isobaric of weight r-i)"
         % (n, m))

# consequence: deg_z v_r <= delta*r for delta>0, ord_z v_r >= eps*r for eps<0,
# tested numerically on random Laurent branches
for (n, m, delta) in [(2, 3, 2), (3, 4, 1), (3, 5, 3)]:
    us = {j: sp.Integer(random.randint(1, 4)) * z ** (delta * j)
             + sp.Integer(random.randint(-3, 3)) * z ** (delta * j - 1)
          for j in range(2, n + 1)}
    nus = {0: sp.Integer(1)}
    for i in range(1, m + n - 1):
        nus[i] = sp.Integer(random.randint(-3, 3))
    Bp, tails = build_S_plus(n, m, us, nus)
    Bp = sp.expand(Bp)
    for r in range(1, m + 1):
        vr = sp.expand(Bp.coeff(t, m - r))
        d = sp.degree(sp.Poly(vr, z), z) if vr != 0 else -sp.oo
        check("C.deg.%d.%d.r%d" % (n, m, r), d <= delta * r,
              "deg v_%d = %s > delta*r = %d" % (r, d, delta * r))
for (n, m, eps) in [(2, 3, -2), (3, 4, -1), (3, 5, -3)]:
    us = {j: sp.Integer(random.randint(1, 4)) * z ** (eps * j)
             + sp.Integer(random.randint(-3, 3)) * z ** (eps * j + 1)
          for j in range(2, n + 1)}
    nus = {0: sp.Integer(1)}
    for i in range(1, m + n - 1):
        nus[i] = sp.Integer(random.randint(-3, 3))
    Bp, tails = build_S_plus(n, m, us, nus)
    Bp = sp.expand(sp.together(Bp))
    for r in range(1, m + 1):
        vr = sp.expand(Bp.coeff(t, m - r))
        if vr == 0:
            continue
        num, den = sp.fraction(sp.cancel(vr))
        o = sp.degree(sp.Poly(num, z), z) - sp.degree(sp.Poly(den, z), z)
        o = sp.Poly(sp.expand(vr * z ** (abs(eps) * (m + n))), z)
        omin = min(mo[0] for mo in o.monoms()) - abs(eps) * (m + n)
        check("C.ord.%d.%d.r%d" % (n, m, r), omin >= eps * r,
              "ord v_%d = %s < eps*r = %d" % (r, omin, eps * r))

# ----------------------------------------------------------------------------
# GROUP D : the strip rescaling identity
# ----------------------------------------------------------------------------
print("== GROUP D : Res_w(Ahat_w,Bhat_w) = z^{L(n-1)(m-1)} Res_t(A_t,B_t) ==",
      file=sys.stderr)
D_records = []
for (n, m, L) in [(2, 3, 1), (3, 4, 2), (2, 5, 3), (4, 6, 1), (3, 5, 2)]:
    us = {j: sp.Symbol("u%d" % j) for j in range(2, n + 1)}
    vs = {r: sp.Symbol("v%d" % r) for r in range(1, m + 1)}
    A = gen_A(n, us)
    B = gen_B(m, vs)
    Ahat = w**n + sum(z ** (L * j) * us[j] * w ** (n - j) for j in us)
    Bhat = w**m + sum(z ** (L * r) * vs[r] * w ** (m - r) for r in vs)
    lhs = sp.expand(sp.resultant(sp.diff(Ahat, w), sp.diff(Bhat, w), w))
    rhs = sp.expand(z ** (L * (n - 1) * (m - 1)) * res_der(A, B))
    check("D.scale.%d.%d.%d" % (n, m, L), sp.simplify(lhs - rhs) == 0,
          "mismatch")
    # and the exponent that the *non*-derivative resultant would give
    lhs2 = sp.expand(sp.resultant(Ahat, Bhat, w))
    rhs2 = sp.expand(z ** (L * n * m) * sp.resultant(A, B, t))
    check("D.scale_plain.%d.%d.%d" % (n, m, L), sp.simplify(lhs2 - rhs2) == 0,
          "plain mismatch")
    D_records.append({"n": n, "m": m, "L": L, "derivative_exponent": L * (n - 1) * (m - 1),
                      "plain_exponent": L * n * m})

# ----------------------------------------------------------------------------
# GROUP E : the drop lemma
# ----------------------------------------------------------------------------
print("== GROUP E : drop lemma ==", file=sys.stderr)


def ordw(expr):
    e = sp.expand(expr)
    if e == 0:
        return None
    p = sp.Poly(e, w)
    return min(mo[0] for mo in p.monoms())


E_records = []
# E1: general lemma  ord_w Res_tau(F,G) >= deg gcd(F(0),G(0))
for trial in range(40):
    dF = random.randint(2, 5)
    dG = random.randint(dF + 1, 7)
    k = random.randint(1, dF)          # forced common factor degree
    common = sp.Integer(1)
    roots = random.sample(range(-3, 4), k) if k <= 7 else []
    for rr in roots:
        common *= (t - rr)
    F0 = sp.expand(common * sp.prod([t - random.randint(-3, 3)
                                     for _ in range(dF - k)]))
    G0 = sp.expand(common * sp.prod([t - random.randint(-3, 3)
                                     for _ in range(dG - k)]))
    kk = sp.degree(sp.gcd(sp.Poly(F0, t), sp.Poly(G0, t)), t)
    F = F0 + w * sum(sp.Integer(random.randint(-3, 3)) * t**i for i in range(dF))
    G = G0 + w * sum(sp.Integer(random.randint(-3, 3)) * t**i for i in range(dG))
    R = sp.expand(sp.resultant(F, G, t))
    o = ordw(R)
    if o is None:
        continue
    check("E.lemma.%d" % trial, o >= kk, "ord %s < deg gcd %s" % (o, kk))
    E_records.append({"degF": dF, "degG": dG, "deg_gcd": int(kk), "ord": int(o)})

# E2: the actual configuration.  D0 monic of degree g, A_* = D0^{n/g},
# B_* = D0^{m/g}; the relevant resultant is of the DERIVATIVES.
E2 = []
for (g, a, b) in [(2, 2, 3), (2, 3, 4), (3, 2, 3), (2, 2, 5), (3, 2, 4), (4, 2, 3)]:
    n, m = g * a, g * b
    D0 = sp.expand(sp.prod([t - c for c in random.sample(range(-4, 5), g)]))
    Astar = sp.expand(D0**a)
    Bstar = sp.expand(D0**b)
    gcd_full = sp.degree(sp.gcd(sp.Poly(Astar, t), sp.Poly(Bstar, t)), t)
    check("E.A_divides_B.%d.%d.%d" % (g, a, b), sp.rem(sp.Poly(Bstar, t), sp.Poly(Astar, t)) == 0,
          "A_* does not divide B_*")
    check("E.gcd_full.%d.%d.%d" % (g, a, b), gcd_full == n, gcd_full)
    gd = sp.degree(sp.gcd(sp.Poly(sp.diff(Astar, t), t), sp.Poly(sp.diff(Bstar, t), t)), t)
    check("E.gcd_der.%d.%d.%d" % (g, a, b), gd == n - 1,
          "deg gcd(A_*',B_*') = %s, expected %d" % (gd, n - 1))
    drops = []
    for trial in range(6):
        Ah = Astar + w * sum(sp.Integer(random.randint(-4, 4)) * t**i for i in range(n))
        Bh = Bstar + w * sum(sp.Integer(random.randint(-4, 4)) * t**i for i in range(m))
        R = sp.expand(sp.resultant(sp.diff(Ah, t), sp.diff(Bh, t), t))
        o = ordw(R)
        if o is None:
            continue
        drops.append(int(o))
        check("E.drop.%d.%d.%d.%d" % (g, a, b, trial), o >= n - 1,
              "drop %s < n-1 = %d" % (o, n - 1))
    E2.append({"g": g, "n": n, "m": m, "deg_gcd_der": int(gd),
               "predicted_min_drop": n - 1, "observed_drops": drops,
               "sharp": bool(drops and min(drops) == n - 1)})
    note("g=%d n=%d m=%d : predicted drop >= %d, observed %s"
         % (g, n, m, n - 1, drops))
E_records = {"generic_lemma": E_records, "actual_configuration": E2}

# ----------------------------------------------------------------------------
# GROUP F : Section 2 bookkeeping
# ----------------------------------------------------------------------------
print("== GROUP F : Section 2 bookkeeping ==", file=sys.stderr)
F_records = []
for beta in range(2, 13):
    for p in range(1, 9):
        for q in range(p + 1, 12):
            n, m = beta * p, beta * q
            g = gcd(n, m)
            check("F.g.%d.%d.%d" % (beta, p, q), g == beta * gcd(p, q), g)
            check("F.min.%d.%d.%d" % (beta, p, q), min(n // g, m // g) == n // g,
                  "n<m fails")
            check("F.coprime.%d.%d.%d" % (beta, p, q), gcd(n // g, m // g) == 1, "")
            check("F.degD.%d.%d.%d" % (beta, p, q), (n // g) * g == n and (m // g) * g == m,
                  "deg D_* bookkeeping")
            check("F.gsize.%d.%d.%d" % (beta, p, q), g > 1, "g must exceed 1")
F_records.append({"range": "2<=beta<=12, 1<=p<q<=11",
                  "claims": ["g=gcd(n,m)=beta*gcd(p,q)", "deg D_* = g",
                             "gcd(A_*,B_*)=D_*^{n/g}=A_*", "deg gcd = n",
                             "deg gcd(A_*',B_*') = n-1"]})

# ----------------------------------------------------------------------------
# GROUP G : exhaustive arithmetic scan of (TE)
# ----------------------------------------------------------------------------
print("== GROUP G : arithmetic scan ==", file=sys.stderr)


def is_prime(x):
    if x < 2:
        return False
    d = 2
    while d * d <= x:
        if x % d == 0:
            return False
        d += 1
    return True


SCAN = {
    "beta": [2, 40],
    "alpha": "1<=alpha<beta, gcd(alpha,beta)=1",
    "p": [1, 40],
    "q": "p<q<=40, p nmid q, q nmid p",
    "N": "0..(n-1)(m-1)",
}

def count_open_interval(lo_excl_num, hi_excl_num, beta, C, Nmax):
    """Number of integers N in [0, Nmax] with lo_excl_num < beta*N - C < hi_excl_num.
    All arguments are integers; the two outer bounds are strict."""
    # beta*N > lo_excl_num + C  ->  N >= floor((lo+C)/beta) + 1
    lo = (lo_excl_num + C) // beta + 1
    # beta*N < hi_excl_num + C  ->  N <= ceil((hi+C)/beta) - 1
    hi = -((-(hi_excl_num + C)) // beta) - 1
    lo = max(lo, 0)
    hi = min(hi, Nmax)
    return max(0, hi - lo + 1), lo, hi


tot = 0
excl_literal = 0
excl_corrected = 0
excl_sharp = 0
tot_pub = 0
excl_sharp_pub = 0
tot_intake = 0
excl_sharp_intake = 0
excl_literal_pub = 0
excl_corrected_pub = 0
examples = {"literal": [], "corrected": [], "sharp": [],
            "sharp_published": [], "sharp_intake": []}
witness = []
min_slack_sharp = None

for beta in range(2, 41):
    for alpha in range(1, beta):
        if gcd(alpha, beta) != 1:
            continue
        L = beta - alpha
        for p in range(1, 41):
            for q in range(p + 1, 41):
                if q % p == 0 or p % q == 0:
                    continue
                n, m = beta * p, beta * q
                W = (n - 1) * (m - 1)
                tot += 1
                C = L * W                      # r = beta*N - C
                # (TE) literally as written in handle.md Section 4 (weight n*m),
                # closed with the only two-sided bounds available, eps >= -L and
                # delta <= alpha:   -L*n*m < r < alpha*n*m
                cl, _, _ = count_open_interval(-L * n * m, alpha * n * m, beta, C, W)
                # (TE) with the weight repaired to (n-1)(m-1):
                #   -L*W < r < alpha*W
                cc, _, _ = count_open_interval(-L * W, alpha * W, beta, C, W)
                # (TE) sharpened by the drop lemma, stated directly on N:
                #   n-1 <= N <= (n-1)*(m-2)
                slo, shi = n - 1, min((n - 1) * (m - 2), W)
                cs = max(0, shi - slo + 1)
                if cl == 0:
                    excl_literal += 1
                    if len(examples["literal"]) < 5:
                        examples["literal"].append([alpha, beta, p, q])
                if cc == 0:
                    excl_corrected += 1
                    if len(examples["corrected"]) < 5:
                        examples["corrected"].append([alpha, beta, p, q])
                if cs == 0:
                    excl_sharp += 1
                    if len(examples["sharp"]) < 5:
                        examples["sharp"].append([alpha, beta, p, q])
                if min_slack_sharp is None or cs < min_slack_sharp[0]:
                    min_slack_sharp = (cs, [alpha, beta, p, q])
                degP, degQ = (alpha + beta) * p, (alpha + beta) * q
                Gd = (alpha + beta) * gcd(p, q)
                pub = (max(degP, degQ) >= 108 and Gd >= 16 and
                       not (Gd % 2 == 0 and is_prime(Gd // 2)))
                if pub:
                    tot_pub += 1
                    if cs == 0:
                        excl_sharp_pub += 1
                        if len(examples["sharp_published"]) < 5:
                            examples["sharp_published"].append([alpha, beta, p, q])
                    if cl == 0:
                        excl_literal_pub += 1
                    if cc == 0:
                        excl_corrected_pub += 1
                intake = (gcd(p, q) >= 3 and p not in (1, 4) and q not in (1, 4)
                          and not is_prime(p) and not is_prime(q))
                if pub and intake:
                    tot_intake += 1
                    if cs == 0:
                        excl_sharp_intake += 1
                        if len(examples["sharp_intake"]) < 5:
                            examples["sharp_intake"].append([alpha, beta, p, q])
                    if len(witness) < 12:
                        witness.append({"alpha": alpha, "beta": beta, "p": p, "q": q,
                                        "n": n, "m": m, "N_max_(n-1)(m-1)": W,
                                        "sharp_N_range": [slo, shi],
                                        "n_admissible_N_literal": cl,
                                        "n_admissible_N_corrected": cc,
                                        "n_admissible_N_sharpened": cs})

G_records = {
    "scan_ranges": SCAN,
    "total_sectors": tot,
    "excluded_by_TE_literal": excl_literal,
    "excluded_by_TE_weight_corrected": excl_corrected,
    "excluded_by_TE_sharpened": excl_sharp,
    "sectors_passing_published_filters": tot_pub,
    "excluded_by_TE_sharpened_among_published": excl_sharp_pub,
    "excluded_by_TE_literal_among_published": excl_literal_pub,
    "excluded_by_TE_weight_corrected_among_published": excl_corrected_pub,
    "min_number_of_admissible_N_sharpened": min_slack_sharp[0],
    "min_number_of_admissible_N_sharpened_at": min_slack_sharp[1],
    "sectors_passing_published_and_moskowicz": tot_intake,
    "excluded_among_those": excl_sharp_intake,
    "examples_excluded": examples,
    "sample_surviving_sectors": witness,
}
note("scan: %d sectors, excluded literal=%d corrected=%d sharpened=%d"
     % (tot, excl_literal, excl_corrected, excl_sharp))
note("scan: %d sectors pass the published filters, %d of them excluded by sharpened (TE)"
     % (tot_pub, excl_sharp_pub))

check("G.literal_vacuous", excl_literal == 0, excl_literal)
check("G.corrected_vacuous", excl_corrected == 0, excl_corrected)
check("G.sharp_vacuous", excl_sharp == 0, excl_sharp)

# ----------------------------------------------------------------------------
# GROUP H : the explicit ramified control of theorems.md Section 3.1
# ----------------------------------------------------------------------------
print("== GROUP H : the v-control W=t^2-v^-2 ==", file=sys.stderr)
v = sp.Symbol("v")
Wc = t**2 - v**-2
Ac = sp.expand(Wc**2 + v * t)
Bc = sp.expand(Wc**3 + sp.Rational(3, 2) * v * t * Wc + sp.Rational(3, 8) * v**2)
brk = sp.simplify(sp.diff(Ac, v) * sp.diff(Bc, t) - sp.diff(Ac, t) * sp.diff(Bc, v))
check("H.bracket", sp.simplify(brk + sp.Rational(3, 4) * v**2) == 0, brk)
Rder = sp.simplify(sp.resultant(sp.diff(Ac, t), sp.diff(Bc, t), t))
Rplain = sp.simplify(sp.resultant(Ac, Bc, t))
check("H.res_der_is_monomial_1728v5",
      sp.simplify(sp.Abs(Rder) - 1728 * v**5) == 0 or
      sp.simplify(Rder + 1728 * v**5) == 0 or
      sp.simplify(Rder - 1728 * v**5) == 0, Rder)
check("H.res_plain_is_NOT_a_monomial",
      len(sp.Poly(sp.numer(sp.cancel(Rplain)), v).monoms()) > 1, Rplain)
nH, mH = 4, 6
uH = {2: sp.cancel(Ac.coeff(t, 2)), 3: sp.cancel(Ac.coeff(t, 1)),
      4: sp.cancel(Ac.coeff(t, 0))}


def laurent_deg_ord_lc(e):
    num, den = sp.fraction(sp.cancel(e))
    pn, pd = sp.Poly(num, v), sp.Poly(den, v)
    d = int(pn.degree() - pd.degree())
    o = int(min(mo[0] for mo in pn.monoms()) - min(mo[0] for mo in pd.monoms()))
    lc = sp.LC(pn, v) / sp.LC(pd, v)
    return d, o, lc


degs, ords, lcs = {}, {}, {}
for j, e in uH.items():
    degs[j], ords[j], lcs[j] = laurent_deg_ord_lc(e)
delta_c = max(Fraction(degs[j], j) for j in uH)
eps_c = min(Fraction(ords[j], j) for j in uH)
WH = (nH - 1) * (mH - 1)
rH = laurent_deg_ord_lc(Rder)[0]
check("H.r_equals_delta_times_weight", Fraction(rH) == delta_c * WH,
      "r=%d, delta*(n-1)(m-1)=%s" % (rH, delta_c * WH))
check("H.r_differs_from_delta_times_nm", Fraction(rH) != delta_c * nH * mH,
      "delta*n*m=%s" % (delta_c * nH * mH))
asym = {j: (lcs[j] if Fraction(degs[j], j) == delta_c else sp.Integer(0)) for j in uH}
Astar_c = sp.expand(gen_A(nH, asym))
mults = [e for (_, e) in sp.factor_list(Astar_c, t)[1]]
check("H.symbol_squarefree", max(mults) == 1,
      "A_* = %s has repeated factors" % sp.factor(Astar_c))
note("control: delta=%s, eps=%s, r=deg_v Res(A_t,B_t)=%d = delta*(n-1)(m-1)=%s "
     "(delta*n*m would be %s); A_* = %s is squarefree, so no degeneration and no drop"
     % (delta_c, eps_c, rH, delta_c * WH, delta_c * nH * mH, sp.factor(Astar_c)))
H_records = {"u_laurent_degrees": degs, "u_laurent_orders": ords,
             "delta": str(delta_c), "eps": str(eps_c),
             "Res_A_t_B_t": str(sp.factor(Rder)),
             "Res_A_B": str(sp.factor(Rplain)),
             "r": rH, "weight_(n-1)(m-1)": WH,
             "delta_times_weight": str(delta_c * WH),
             "delta_times_nm": str(delta_c * nH * mH),
             "A_star": str(sp.factor(Astar_c)),
             "comment": ("Res(A_t,B_t) is the Laurent monomial of theorems.md 3.1 while "
                         "Res(A,B) is not a monomial at all: this fixes A_t,B_t as "
                         "DERIVATIVES and gives r = delta*(n-1)(m-1), not delta*n*m")}

# ----------------------------------------------------------------------------
out = {
    "passed": PASS,
    "failed": len(FAIL),
    "failures": FAIL,
    "A_weighted_homogeneity": A_records,
    "B_symbol_lemma": B_records,
    "C_S_plus_coefficients": C_records,
    "D_rescaling": D_records,
    "E_drop_lemma": E_records,
    "F_bookkeeping": F_records,
    "G_arithmetic_scan": G_records,
    "H_control": H_records,
    "notes": NOTES,
}
print(json.dumps(out, indent=1, sort_keys=True))
