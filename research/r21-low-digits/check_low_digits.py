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
