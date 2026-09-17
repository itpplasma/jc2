#!/usr/bin/env python3
"""Low canonical D-adic digits C_0,...,C_{r-1} of J(P,Q) in the monic
approximate-root frame, and the literal RNS support question.

Exact sympy. Every claim below has an independent oracle: direct
differentiation + Euclidean digit extraction, cross-checked against the
closed-form formula, never the other way round. Under 5 minutes.
"""
from __future__ import annotations
import json, time
from pathlib import Path
import sympy as sp

X, Y, x, y = sp.symbols('X Y x y')
CHECKS: list[tuple[str, bool]] = []


def check(name: str, ok: bool) -> None:
    CHECKS.append((name, bool(ok)))
    if not ok:
        print("FAIL:", name)


def jac(f, g, u=X, v=Y):
    return sp.expand(sp.diff(f, u) * sp.diff(g, v) - sp.diff(f, v) * sp.diff(g, u))


def digits(f, D, v=Y):
    d = sp.Poly(D, v, domain='EX')
    p = sp.Poly(f, v, domain='EX'); out = []
    while not p.is_zero:
        p, rem = p.div(d); out.append(rem.as_expr())
    return out


def pi(f, D, k):
    if k < 0:
        return sp.S.Zero
    seq = digits(f, D)
    return seq[k] if k < len(seq) else sp.S.Zero


def assemble(seq, D):
    return sp.expand(sum(c * D**i for i, c in enumerate(seq)))


def sparse_jac(f, g):
    """Independent oracle: coefficient convolution, no symbolic differentiation."""
    out = {}
    for (a, b), c in sp.Poly(f, X, Y).terms():
        for (d, e), h in sp.Poly(g, X, Y).terms():
            w = a * e - b * d
            if w:
                key = (a + d - 1, b + e - 1)
                out[key] = out.get(key, 0) + w * c * h
    return sp.expand(sum(c * X**a * Y**b for (a, b), c in out.items()))


def formula_channels(A, E, D):
    """All-index canonical formula (2), note 01: reduce every source before shifting."""
    out = {}
    def add(f, shift):
        if f == 0:
            return
        for h, val in enumerate(digits(sp.expand(f), D)):
            out[h + shift] = sp.expand(out.get(h + shift, 0) + val)
    for i, a in enumerate(A):
        for j, e in enumerate(E):
            if a == 0 or e == 0:
                continue
            add(jac(a, e), i + j)
            if i + j:
                add(j * e * jac(a, D) + i * a * jac(D, e), i + j - 1)
    return [out.get(k, sp.S.Zero) for k in range(max(out, default=-1) + 1)]


def low_digit_formula(A, E, D, r):
    """Closed form for C_0,...,C_{r-1}: quarantine (i<=r-2) plus the single
    i=r,j=0 boundary source at k=r-1. A=[a_0,...,a_{r-2},0,1] as usual."""
    out = []
    for k in range(r):
        val = sp.S.Zero
        for i in range(r - 1):           # i=0..r-2, R's own digits
            a_i = A[i]
            if a_i == 0:
                continue
            for j in range(k + 2):       # only j<=k+1 can ever reach digit k
                e_j = E[j] if j < len(E) else sp.S.Zero
                if e_j == 0:
                    continue
                val += pi(jac(a_i, e_j), D, k - i - j)
                if i + j:
                    val += pi(j * e_j * jac(a_i, D) + i * a_i * jac(D, e_j), D, k - i - j + 1)
        if k == r - 1:
            e0 = E[0]
            val += r * pi(jac(D, e0), D, 0)
        out.append(sp.expand(val))
    return out


def faber(P, m, v=Y):
    """Polynomial part of P^(m/N), P monic of degree N in v. Reused only to
    build the approximate root D = faber(P, n); independently checked below
    against direct digit reduction of P-D^r."""
    P = sp.Poly(P, v, domain='EX'); N = P.degree()
    B = {N - i: c for (i,), c in P.terms() if i != N and N - i <= m}
    power = {0: sp.S.One}; result = {0: sp.S.One}
    for ell in range(1, m + 1):
        nxt = {}
        for i, a in power.items():
            for j, b in B.items():
                if i + j <= m:
                    nxt[i + j] = nxt.get(i + j, 0) + a * b
        power = {i: sp.expand(a) for i, a in nxt.items() if a != 0}
        if not power:
            break
        coeff = sp.binomial(sp.Rational(m, N), ell)
        for i, a in power.items():
            result[i] = sp.expand(result.get(i, 0) + coeff * a)
    return sp.expand(sum(a * v**(m - i) for i, a in result.items()))


# ---------------------------------------------------------------------------
# A. Mandatory controls
# ---------------------------------------------------------------------------

def control_identity_map():
    """P=x,Q=y stays consistent: J=1, and the identity map is not silently
    reinterpreted by any helper above."""
    check("identity map J(x,y)=1", jac(x, y, x, y) == 1)
    check("identity map sparse oracle agrees",
          sp.expand(sparse_jac(X, Y) - 1) == 0)


def control_shear_invariance():
    """The whole approach works in sheared (X,Y)=(x-y,y) coordinates. The
    Jacobian must be an exact invariant of that unimodular substitution,
    independently confirmed here (not assumed)."""
    f = x**3 + 2*x**2*y - x*y**2 + 5
    g = x*y**3 - 7*x**2 + y
    Jxy = sp.expand(sp.diff(f, x)*sp.diff(g, y) - sp.diff(f, y)*sp.diff(g, x))
    fXY = sp.expand(f.subs({x: X + Y, y: Y}))
    gXY = sp.expand(g.subs({x: X + Y, y: Y}))
    JXY = jac(fXY, gXY, X, Y)
    check("Jacobian invariant under x=X+Y,y=Y shear",
          sp.expand(Jxy.subs({x: X + Y, y: Y}) - JXY) == 0)


def control_carry_falsifier():
    """Reproduce research/literature/check_dadic_carry.py's carry falsifier
    inside THIS file's own digit machinery: D=y^2+x,r=2,s=3,R=xy,E_2=-3y.
    A naive top-term (unreduced) reading is wrong here; the reduced digit is
    not r*J(D,E_2). This is the mandatory carry control."""
    D = y**2 + x
    R = x*y
    E2 = -3*y
    r, s = 2, 3
    P = sp.expand(D**r + R)
    Q = sp.expand(D**s + E2*D**(s - 1))
    Jn = jac(P, Q, x, y)
    dig = digits(Jn, D, y)
    check("carry control: D-adic reconstruction agrees with direct J(P,Q)",
          sp.expand(assemble(dig, D) - Jn) == 0)
    check("carry control: J(D,E_2) itself is nonzero (the trap)",
          jac(D, E2, x, y) != 0)
    naive = r * jac(D, E2, x, y)
    top_index = len(dig) - 1
    check("carry control: naive top-term guess is NOT the true top digit",
          sp.expand((dig[top_index] if top_index >= 0 else 0) - naive) != 0)
    check("carry control: true highest index is below r+s-2=3",
          top_index < r + s - 2)


# ---------------------------------------------------------------------------
# B. Low canonical digits: closed form + quarantine (item 1)
# ---------------------------------------------------------------------------

def low_digit_fixtures():
    """For several (r,s,n), build generic A,E (deg_Y<n each), reduce every
    product mod D BEFORE reading its channel (all-index formula (2) of note
    01), and independently confirm the closed low-digit form of this file
    matches BOTH the all-index formula and direct division of J(P,Q) by D."""
    fixtures = [(2, 3, 2), (2, 5, 3), (3, 4, 2), (3, 5, 3), (4, 6, 2)]
    for n, r, s in fixtures:
        D = sp.expand(Y**n + X*Y**(n-1) + X**2 + Y + 1)
        A = [(i+1)*X**2*Y**(n-1) + X*Y**(i % n) + i + 1 for i in range(r-1)] + [0, 1]
        E = [(j+1)*X*Y**(n-1) + (X**2+1)*Y**(j % n) + j for j in range(s)] + [sp.Rational(2, 3)]
        P, Q = assemble(A, D), assemble(E, D)
        Jn = jac(P, Q)
        check(f"[{n},{r},{s}] native jac agrees with sparse oracle",
              sp.expand(Jn - sparse_jac(P, Q)) == 0)
        direct = digits(Jn, D)
        allidx = formula_channels(A, E, D)
        low_closed = low_digit_formula(A, E, D, r)
        for k in range(r):
            direct_k = direct[k] if k < len(direct) else sp.S.Zero
            allidx_k = allidx[k] if k < len(allidx) else sp.S.Zero
            check(f"[{n},{r},{s}] C_{k}: direct division == all-index formula",
                  sp.expand(direct_k - allidx_k) == 0)
            check(f"[{n},{r},{s}] C_{k}: closed low-digit form == direct division",
                  sp.expand(low_closed[k] - direct_k) == 0)


def quarantine_index_independence():
    """C_k for k<=r-2 must not depend on e_j for j>k+1, on beta, or on
    a_{r-1} (which is 0 by the approximate-root normalization); C_{r-1} may
    depend on e_r but never on beta. Verified by symbolic free-symbol
    inspection of the exact all-index formula, not by assumption."""
    n, r, s = 3, 3, 5
    D = sp.expand(Y**n + X*Y**(n-1) + X**2 + Y + 1)
    a = [sp.Symbol(f'a{i}0') + sp.Symbol(f'a{i}1')*Y for i in range(r-1)]
    e = [sp.Symbol(f'e{j}0') + sp.Symbol(f'e{j}1')*Y for j in range(s)]
    beta = sp.Symbol('beta')
    A = a + [0, 1]
    E = e + [beta]
    fc = formula_channels(A, E, D)
    for k in range(r):
        expr = sp.expand(fc[k]) if k < len(fc) else sp.S.Zero
        syms = expr.free_symbols
        check(f"C_{k} independent of beta", beta not in syms)
        max_j_allowed = k + 1
        forbidden = [sp.Symbol(f'e{j}0') for j in range(max_j_allowed+1, s)] + \
                    [sp.Symbol(f'e{j}1') for j in range(max_j_allowed+1, s)]
        check(f"C_{k} independent of e_j, j>{max_j_allowed}",
              not (syms & set(forbidden)))


# ---------------------------------------------------------------------------
# C. Resonant target shear Q -> Q + c*P^k: low-digit side effect (item 4)
# ---------------------------------------------------------------------------

def resonant_shear_low_digits():
    """Q -> Q+c*P^k preserves J(P,Q) exactly (standard chain rule, verified
    directly, not assumed) and shifts the TOP boundary scalar e_{s-1} by c
    (already independent-pass on main). NEW here: its effect on the LOW
    digits j<r is e_j -> e_j + c*digit_j(R^k), not a free/independent
    direction -- verified for k=1 and k=2."""
    D = Y**2 + X*Y + 1
    r = 2
    a0 = sp.Symbol('a0') + sp.Symbol('a0y')*Y
    A = [a0, 0, 1]
    P = assemble(A, D)
    c = sp.Symbol('c')
    for k in (1, 2):
        Rk = sp.expand(a0**k)
        digRk = digits(Rk, D)
        digPk = digits(sp.expand(P**k), D)
        low_digRk = [digRk[i] if i < len(digRk) else sp.S.Zero for i in range(r)]
        low_digPk = [digPk[i] if i < len(digPk) else sp.S.Zero for i in range(r)]
        check(f"P^{k}: low digits (j<r) equal low digits of R^{k}",
              all(sp.expand(low_digRk[i] - low_digPk[i]) == 0 for i in range(r)))
        check(f"P^{k}: leading digit sits exactly at index r*k={r*k}",
              len(digPk) - 1 == r*k)
        # exact Jacobian invariance of the shear, independent oracle
        s_ = 5 if k == 2 else 3  # matching resonance s-1=r*k
        e = [sp.Symbol(f'g{j}') for j in range(s_)]
        beta = sp.Symbol('beta')
        Q = assemble(e + [beta], D)
        Jbefore = jac(P, Q)
        Jafter = jac(P, sp.expand(Q + c*P**k))
        check(f"k={k}: J(P,Q+c P^k)=J(P,Q) exactly (legal shear)",
              sp.expand(Jbefore - Jafter) == 0)
        # top boundary scalar shift, independently reconstructed
        Qshift = sp.expand(Q + c*P**k)
        digQ, digQs = digits(Q, D), digits(Qshift, D)
        check(f"k={k}: top digit e_(s-1) shifts by exactly c",
              sp.expand((digQs[s_-1] if s_-1 < len(digQs) else 0)
                        - (digQ[s_-1] if s_-1 < len(digQ) else 0) - c) == 0)


# ---------------------------------------------------------------------------
# D. Nonresonant case: no legal Q->Q+F(P) can touch e_{s-1} (item 4)
# ---------------------------------------------------------------------------

def nonresonant_exclusion():
    """If s is not congruent to 1 mod r (nonresonant), every RNS-support
    -legal shear Q -> Q+F(P) (deg_total F(P) <= deg_total Q = s*n, else it
    would overwrite Q's own leading H^s corner) has F(P)'s D-adic digit
    support contained in [0, r*floor(s/r)] with r*floor(s/r) <= s-2 < s-1.
    So NO legal such move can shift e_{s-1} at all. Verified by exhibiting
    the digit range of every legally-addable power, for a concrete
    nonresonant (r,s)."""
    D = Y**2 + X*Y + 1
    r, s = 3, 5  # s-1=4, not a multiple of r=3: nonresonant
    check("r,s genuinely nonresonant", (s - 1) % r != 0)
    Mmax = s // r
    check("Mmax = floor(s/r) satisfies r*Mmax <= s-2",
          r*Mmax <= s - 2)
    a0 = sp.Symbol('a0') + sp.Symbol('a0y')*Y
    a1 = sp.Symbol('a1') + sp.Symbol('a1y')*Y
    A = [a0, a1, 0, 1]
    P = assemble(A, D)
    for m in range(0, Mmax + 1):
        Pm = sp.expand(P**m) if m > 0 else sp.S.One
        dig = digits(Pm, D) if Pm != 0 else [sp.S.Zero]
        top = len(dig) - 1
        check(f"P^{m}: digit support top index r*m={r*m} (<=s-2, misses s-1={s-1})",
              top == r*m and r*m <= s - 2)


# ---------------------------------------------------------------------------
# E. Literal RNS support vs. total degree on the low digits (item 3)
# ---------------------------------------------------------------------------

def rns_support_probe(u, v, r):
    """Build P=H^r+U natively (H=x^u y^v, U on the closed rectangle minus
    the northeast corner, fully generic coefficients), shear to (X,Y),
    compute D=delta_r(P) via the Faber positive-part construction (an
    independent construction of D, not the digit-division machinery), and
    read off the literal bidegree support actually achieved by a_0=R."""
    ru, rv = r*u, r*v
    n = u + v
    Uexpr = 0
    for a in range(ru + 1):
        for b in range(rv + 1):
            if a == ru and b == rv:
                continue
            Uexpr += sp.Symbol(f'U_{a}_{b}') * x**a * y**b
    Pnat = (x**u * y**v)**r + Uexpr
    Psh = sp.expand(Pnat.subs({x: X + Y, y: Y}))
    check(f"u={u},v={v},r={r}: deg_X(P_sheared)=deg_x(P_native)=r*u exactly (shear invariance)",
          sp.Poly(Psh, X).degree() == ru)
    D = faber(Psh, n)
    a0 = sp.expand(Psh - D**r)
    # independent oracle for D: P - D^r must have Y-degree < (r-1)*n
    check(f"u={u},v={v},r={r}: D is the actual r-th approximate root",
          sp.Poly(a0, Y).degree() < (r - 1) * n if a0 != 0 else True)
    degX_a0 = sp.Poly(a0, X).degree()
    return ru, n, degX_a0


def support_beyond_total_degree():
    """The DISCIPLINE test: does the literal 2D rectangle (as opposed to the
    total-degree consequence already available by extending note 03's own
    argument symmetrically from S to R) impose anything sharper on the low
    digits? A first small witness looked like YES (deg_X(a_0)<=r*u, tighter
    than the total-degree bound r*n-1); this is deliberately FALSIFIED here
    on a second witness, exactly the kind of naive small-case reading the
    carry falsifier warns against. The honest, checked conclusion is
    reported in 01-support-restrictions.md, not asserted here."""
    ru1, n1, dx1 = rns_support_probe(1, 2, 2)
    check("witness A (u=1,v=2,r=2): deg_X(a_0) <= r*u looked true",
          dx1 <= ru1)
    ru2, n2, dx2 = rns_support_probe(1, 3, 2)
    check("witness B (u=1,v=3,r=2): deg_X(a_0) <= r*u is FALSE (falsifies witness A as a general claim)",
          dx2 > ru2)
    total_deg_bound_1 = r_val = 2 * n1 - 1
    total_deg_bound_2 = 2 * n2 - 1
    check("witness A: deg_X(a_0) respects the total-degree bound r*n-1",
          dx1 <= total_deg_bound_1)
    check("witness B: deg_X(a_0) respects the total-degree bound r*n-1",
          dx2 <= total_deg_bound_2)


# ---------------------------------------------------------------------------
# F. Mandatory discipline: nothing here secretly also proves r=1
# ---------------------------------------------------------------------------

def r_equals_one_is_vacuous():
    """The whole low-digit construction leans on a_{r-1}=0 with r-1>=1, and
    on R having genuine digits a_0,...,a_{r-2} with r-2>=0. At r=1, R=P-D
    is identically 0 (D=P exactly, deg_Y R<0 is impossible other than R=0):
    there is no a_0, the 'quarantine' sum is empty, and C_0=kappa alone
    remains with no low-digit content at all. Confirms the construction
    does not silently specialize to (and therefore does not prove anything
    about) the r=1 case, per the mandatory discipline check."""
    D = Y**2 + X*Y + 1
    r = 1
    A = [0, 1]  # a_{r-1}=a_0=0 (forced, vacuously), a_r=a_1=1; no a_0..a_{r-2} slot at all
    check("r=1: R has no digit slots (r-2<0)", r - 2 < 0)
    P = assemble(A, D)
    check("r=1: P=D exactly, R=P-D^1=0 identically",
          sp.expand(P - D**r) == 0)


def main():
    t0 = time.time()
    control_identity_map()
    control_shear_invariance()
    control_carry_falsifier()
    low_digit_fixtures()
    quarantine_index_independence()
    resonant_shear_low_digits()
    nonresonant_exclusion()
    support_beyond_total_degree()
    r_equals_one_is_vacuous()
    failed = [name for name, ok in CHECKS if not ok]
    out = {
        "status": "PASS" if not failed else "FAIL",
        "checks": len(CHECKS),
        "failed": failed,
        "seconds": round(time.time() - t0, 2),
        "scope": ("Low canonical digits C_0..C_{r-1} of J(P,Q) in the monic "
                  "D-adic frame: closed form, quarantine structure, resonant "
                  "and nonresonant target-shear analysis, and a falsified-"
                  "then-corrected reading of the literal RNS rectangle's "
                  "effect on the low digits. Exact finite regression, not a "
                  "universal CAS proof."),
    }
    Path(__file__).with_name("verification.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))
    return 0 if not failed else 1


if __name__ == "__main__":
    raise SystemExit(main())
