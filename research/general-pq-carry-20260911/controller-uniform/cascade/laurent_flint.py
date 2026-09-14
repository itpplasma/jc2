#!/usr/bin/env python3
"""Exact Laurent arithmetic in python-flint and the general (m,n) residual-system
builder of `finite-moment-coordinates-all-m.md` equations (4)+(5).

Scope. This module builds a *finite* polynomial system for one fixed (m, n) and
one fixed set of pole/degree bounds. Nothing here is a proof of anything about
another (m, n); see `cascade-howto.md`.

Coefficient ring choice (documented as required).
------------------------------------------------
Laurent polynomials in v are represented as a pair ``(p, k)`` meaning ``p / v^k``
with ``p`` an ``flint.fmpq_mpoly`` in the variables ``(v, x_1, ..., x_N)``, where
``x_i`` are the unknowns.  ``fmpq_mpoly`` is used rather than ``fmpz_mpoly`` with
a hand-maintained denominator because FLINT's ``fmpq_mpoly`` *is* exactly that:
internally it stores one ``fmpz_mpoly`` together with a single ``fmpq`` content
factor, so we get integer-sized coefficient storage and exact rational arithmetic
without writing (and having to trust) a denominator bookkeeping layer.  The
msolve export clears the denominators explicitly, per equation.

The unknown ``v`` is carried as an ordinary ring variable; the separate integer
shift ``k`` supplies the negative powers.  All arithmetic is exact; no floating
point, no series truncation beyond the exact finite order that the residue
extraction needs.

Mathematical content.
---------------------
F = s^m + sum_{j=0}^{m-2} D_j(v) s^j,   u = 1/s,
S = sum_k c_k F^{k/m}   (k = n with c_n = 1, plus the lower modes k < n, m nmid k),
t_l = [s^{-l}] S = [u^{k+l}] (1 + sum_j D_j u^{m-j})^{k/m} summed over k with c_k.

Moments (finite-moment-coordinates-all-m.md, (5)): with T = S - [S]_+,

    I_j = -Res_s(T F_s F^{-j/m})
        = -( m sum_{l=1}^{m-j} t_l W^{(-j)}_{m-j-l}
             + sum_{i=1}^{m-2} i D_i sum_{l=1}^{i-j} t_l W^{(-j)}_{i-j-l} ),

where W^{(-j)}_p = [u^p] (1 + sum_i D_i u^{m-i})^{-j/m}.  Because W^{(-j)}_0 = 1
this is I_j = -m t_{m-j} + (polynomial in D_i, t_1..t_{m-j-1}), which is (5).

Rows (equation (4)), with K = a s + b the required J_{s,w}(F,G):

    I_1' = b,    I_2' = a,    I_j' = 0 (3 <= j <= m-1),
    a = -kappa / M^2,   b = -kappa (w/M - T_0/M^2),   M = -v^3,  w = v + alpha.

Integrating in v and indexing the rows by l = m - j so that row l is the row of
the tail t_l, the residual system is

    Eq_l := (-1/m) ( I_{m-l} - Prim(source_{m-l}) ) - a_l = 0,   l = 1..m-1,

one Laurent identity in v per l, with a_l a free integration constant; plus, for
each l, the residue condition [v^{-1}] source_{m-l} = 0 (a logarithm would make
the row unsolvable in rational functions).  Every coefficient of v is one
equation; equation ids are (l, j) = "coefficient of v^j in row l" and
(l, "res") for the residue condition.

For m = 3 this is exactly the pair of rows of `s-coordinate-reduction.md`
section 6 (t_1 = a_1 - kappa v^-5/15 and the t_2 row), which is checked against
`collapsed_endgame_m3.py` by ``cascade.py --preset m3-collapsed --n N
--compare-legacy``.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from fractions import Fraction

from flint import Ordering, fmpq, fmpq_mpoly, fmpq_mpoly_ctx

__all__ = [
    "LaurentRing",
    "Lau",
    "series_coeffs",
    "Problem",
    "Equation",
    "build_residual_system",
    "preset_m3_collapsed",
    "generic_problem",
    "msolve_text",
]


# --------------------------------------------------------------------------
# Laurent polynomials in v over Q[unknowns]
# --------------------------------------------------------------------------
class LaurentRing:
    """Q[v, x_1..x_N] with a Laurent layer in v."""

    def __init__(self, unknowns):
        self.unknowns = list(unknowns)
        if "v" in self.unknowns:
            raise ValueError("'v' is reserved for the Laurent variable")
        self.names = ["v"] + self.unknowns
        self.ctx = fmpq_mpoly_ctx.get(self.names, Ordering.degrevlex)
        gens = self.ctx.gens()
        self.gens = dict(zip(self.names, gens))
        self.v = gens[0]
        self.zero_poly = self.ctx.constant(fmpq(0))
        self.one_poly = self.ctx.constant(fmpq(1))
        self.nvars = len(self.names)

    # -- constructors ------------------------------------------------------
    def c(self, q) -> fmpq_mpoly:
        """Constant polynomial from an int/Fraction/fmpq."""
        if isinstance(q, Fraction):
            q = fmpq(q.numerator, q.denominator)
        return self.ctx.constant(fmpq(q))

    def lau(self, poly, shift: int = 0) -> "Lau":
        return Lau(self, poly, shift)

    def zero(self) -> "Lau":
        return Lau(self, self.zero_poly, 0)

    def var(self, name) -> "Lau":
        return Lau(self, self.gens[name], 0)

    def monomial_lau(self, coeff, power: int) -> "Lau":
        """coeff * v^power with coeff a ring polynomial or a rational."""
        if not isinstance(coeff, fmpq_mpoly):
            coeff = self.c(coeff)
        if power >= 0:
            return Lau(self, coeff * self.v**power, 0)
        return Lau(self, coeff, -power)


class Lau:
    """Laurent polynomial: ``poly / v**shift``."""

    __slots__ = ("R", "p", "k")

    def __init__(self, R: LaurentRing, poly: fmpq_mpoly, shift: int = 0):
        self.R = R
        self.p = poly
        self.k = shift

    # -- basics ------------------------------------------------------------
    def is_zero(self) -> bool:
        return self.p.is_zero()

    def normalized(self) -> "Lau":
        """Strip the common power of v (keeps the value).  C-level: the monomial
        content and an exact division."""
        if self.p.is_zero():
            return Lau(self.R, self.p, 0)
        lo = self.p.term_content().monoms()[0][0]
        if lo == 0:
            return self
        return Lau(self.R, self.p / self.R.v**lo, self.k - lo)

    def __add__(self, other: "Lau") -> "Lau":
        k = max(self.k, other.k)
        return Lau(
            self.R,
            self.p * self.R.v ** (k - self.k) + other.p * self.R.v ** (k - other.k),
            k,
        )

    def __sub__(self, other: "Lau") -> "Lau":
        k = max(self.k, other.k)
        return Lau(
            self.R,
            self.p * self.R.v ** (k - self.k) - other.p * self.R.v ** (k - other.k),
            k,
        )

    def __neg__(self) -> "Lau":
        return Lau(self.R, -self.p, self.k)

    def __mul__(self, other):
        if isinstance(other, Lau):
            return Lau(self.R, self.p * other.p, self.k + other.k)
        if isinstance(other, fmpq_mpoly):
            return Lau(self.R, self.p * other, self.k)
        return Lau(self.R, self.p * self.R.c(other), self.k)

    __rmul__ = __mul__

    def __pow__(self, e: int) -> "Lau":
        if e < 0:
            raise ValueError("negative powers of a Laurent polynomial are not supported")
        return Lau(self.R, self.p**e, self.k * e)

    def shift(self, d: int) -> "Lau":
        """Multiply by v^d."""
        if d >= 0:
            return Lau(self.R, self.p * self.R.v**d, self.k)
        return Lau(self.R, self.p, self.k - d)

    # -- coefficient access ------------------------------------------------
    def v_coeffs(self) -> dict:
        """{ v-power : coefficient polynomial in the unknowns }.

        Extracted at C level: c_j = q(v=0), q <- (q - c_j)/v, exact division."""
        out = {}
        if self.p.is_zero():
            return out
        lo, hi = self.v_range()
        q = self.p / self.R.v ** (lo + self.k) if lo + self.k else self.p
        v = self.R.v
        for j in range(lo, hi + 1):
            c = q.subs({"v": fmpq(0)})
            if not c.is_zero():
                out[j] = c
            if j < hi:
                q = (q - c) / v
        assert (q - c).is_zero()
        return out

    def v_coeff(self, j: int) -> fmpq_mpoly:
        if self.p.is_zero():
            return self.R.zero_poly
        lo, hi = self.v_range()
        if j < lo or j > hi:
            return self.R.zero_poly
        d = {}
        for mon, co in self.p.terms():
            if mon[0] - self.k == j:
                d[(0,) + tuple(mon[1:])] = co
        return self.R.ctx.from_dict(d) if d else self.R.zero_poly

    def v_range(self):
        """(lowest, highest) v-power present; None for zero."""
        if self.p.is_zero():
            return None
        lo = self.p.term_content().monoms()[0][0]
        hi = self.p.degrees()[0]
        return (lo - self.k, hi - self.k)

    def v_support(self):
        return sorted(self.v_coeffs().keys())

    def primitive(self) -> "Lau":
        """Antiderivative in v.  Raises if the residue [v^-1] is not zero."""
        res = self.v_coeff(-1)
        if not res.is_zero():
            raise ValueError("nonzero residue: no Laurent primitive")
        d = {}
        for mon, co in self.p.terms():
            j = mon[0] - self.k
            d[(mon[0] + 1,) + tuple(mon[1:])] = co / fmpq(j + 1)
        if not d:
            return self.R.zero()
        return Lau(self.R, self.R.ctx.from_dict(d), self.k).normalized()

    def __str__(self):
        return f"({self.p}) / v^{self.k}"


# --------------------------------------------------------------------------
# fractional power series (1 + sum_j D_j u^{m-j})^q
# --------------------------------------------------------------------------
def _binom(q: Fraction, r: int) -> Fraction:
    out = Fraction(1)
    for i in range(r):
        out *= (q - i) / (i + 1)
    return out


def _weight_vectors(m: int, w: int):
    """All (e_0..e_{m-2}) >= 0 with sum_j e_j (m-j) = w.  D_j has weight m-j."""
    weights = [m - j for j in range(m - 1)]  # m, m-1, ..., 2
    out = []

    def rec(idx, rest, acc):
        if idx == len(weights):
            if rest == 0:
                out.append(tuple(acc))
            return
        wt = weights[idx]
        for e in range(rest // wt + 1):
            rec(idx + 1, rest - e * wt, acc + [e])

    rec(0, w, [])
    return out


def series_coeffs(q: Fraction, m: int, upto: int) -> dict:
    """[u^w] (1 + sum_{j=0}^{m-2} D_j u^{m-j})^q for w = 0..upto.

    Returns {w: [(exponent tuple over j=0..m-2, Fraction coefficient)]}.
    Exact and finite: only the multinomials of total u-weight w occur.
    """
    out = {}
    for w in range(upto + 1):
        terms = []
        for e in _weight_vectors(m, w):
            r = sum(e)
            coeff = _binom(q, r)
            if coeff == 0:
                continue
            mult = math.factorial(r)
            for ej in e:
                mult //= math.factorial(ej)
            terms.append((e, coeff * mult))
        out[w] = terms
    return out


# --------------------------------------------------------------------------
# problem definition and the residual system
# --------------------------------------------------------------------------
@dataclass
class Problem:
    R: LaurentRing
    m: int
    n: int
    modes: list            # lower modes k < n with m nmid k (c_n = 1 is implicit)
    D: dict                # j -> Lau,  j = 0..m-2
    T0: "Lau"
    a_names: list          # integration constants a_1..a_{m-1}
    kappa: str = "kappa"
    alpha: str = "alpha"
    label: str = ""
    extra: dict = field(default_factory=dict)

    def c_name(self, k: int) -> str:
        return f"c{k}"


@dataclass
class Equation:
    row: int               # l = 1..m-1
    key: object            # v-power (int) or the string "res"
    poly: fmpq_mpoly

    @property
    def id(self):
        return [self.row, self.key]


def _eval_dmonomials(pb: Problem, terms, dpow):
    """sum over (exps, coeff) of coeff * prod_j D_j^{e_j}, using cached powers."""
    R = pb.R
    acc = R.zero()
    for e, coeff in terms:
        term = R.lau(R.c(coeff), 0)
        for j, ej in enumerate(e):
            if ej:
                term = term * dpow[j][ej]
        acc = acc + term
    return acc.normalized()


def _dpower_cache(pb: Problem, maxdeg):
    R = pb.R
    cache = {}
    for j in range(pb.m - 1):
        lst = [R.lau(R.one_poly, 0)]
        for _ in range(maxdeg[j]):
            lst.append((lst[-1] * pb.D[j]).normalized())
        cache[j] = lst
    return cache


def build_tails(pb: Problem, verbose=False):
    """t_l for l = 1..m-1 as Laurent polynomials in v."""
    m, n = pb.m, pb.n
    ks = list(pb.modes) + [n]
    ls = list(range(1, m))
    gen = {k: series_coeffs(Fraction(k, m), m, k + m - 1) for k in ks}
    maxdeg = [0] * (m - 1)
    for k in ks:
        for l in ls:
            for e, _ in gen[k][k + l]:
                for j, ej in enumerate(e):
                    maxdeg[j] = max(maxdeg[j], ej)
    dpow = _dpower_cache(pb, maxdeg)
    tails = {}
    for l in ls:
        acc = _eval_dmonomials(pb, gen[n][n + l], dpow)
        for k in pb.modes:
            ck = pb.R.gens[pb.c_name(k)]
            part = _eval_dmonomials(pb, gen[k][k + l], dpow)
            acc = acc + pb.R.lau(part.p * ck, part.k)
        tails[l] = acc.normalized()
    return tails, dpow


def moment(pb: Problem, j: int, tails: dict, dpow: dict):
    """I_j = -Res_s(T F_s F^{-j/m}), exactly."""
    m = pb.m
    R = pb.R
    W = series_coeffs(Fraction(-j, m), m, max(m - j - 1, 0))
    acc = R.zero()
    for l in range(1, m - j + 1):
        p = m - j - l
        acc = acc + pb.R.lau(R.c(m), 0) * tails[l] * _eval_dmonomials(pb, W[p], dpow)
    for i in range(1, m - 1):
        for l in range(1, i - j + 1):
            p = i - j - l
            acc = acc + pb.R.lau(R.c(i), 0) * pb.D[i] * tails[l] * _eval_dmonomials(
                pb, W[p], dpow
            )
    return (-acc).normalized()


def sources(pb: Problem):
    """a = -kappa/M^2 and b = -kappa (w/M - T_0/M^2) with M = -v^3, w = v+alpha."""
    R = pb.R
    kap = R.gens[pb.kappa]
    al = R.gens[pb.alpha]
    # a = -kappa * v^-6
    a = R.lau(-kap, 6)
    # w/M = (v+alpha)*(-v^-3);   T_0/M^2 = T_0 * v^-6
    wM = R.lau(-(R.v + al), 3)
    T0M2 = pb.T0.shift(-6)
    b = (R.lau(-kap, 0) * (wM - T0M2)).normalized()
    return a, b


def build_residual_system(pb: Problem, verbose=False):
    """The m-1 rows as coefficient equations.  Returns (equations, info)."""
    m = pb.m
    R = pb.R
    tails, dpow = build_tails(pb, verbose=verbose)
    a_src, b_src = sources(pb)
    src = {1: b_src, 2: a_src}
    eqs = []
    info = {"tail_support": {l: tails[l].v_range() for l in tails}}
    for l in range(1, m):
        j = m - l
        I = moment(pb, j, tails, dpow)
        s = src.get(j, R.zero())
        res = s.v_coeff(-1)
        if not res.is_zero():
            eqs.append(Equation(l, "res", res))
            s = s - R.monomial_lau(res, -1)
        P = s.primitive()
        E = (R.lau(R.c(Fraction(-1, m)), 0) * (I - P)).normalized()
        E = E - R.lau(R.gens[pb.a_names[l - 1]], 0)
        E = E.normalized()
        for vp, co in sorted(E.v_coeffs().items()):
            if not co.is_zero():
                eqs.append(Equation(l, vp, co))
    info["tails"] = tails
    return eqs, info


# --------------------------------------------------------------------------
# presets
# --------------------------------------------------------------------------
def preset_m3_collapsed(n: int) -> Problem:
    """The m=3 collapsed family of `s-coordinate-reduction.md` section 6,
    identical to `collapsed_endgame_m3.py`:

      A = rM + N,  N = -v^2 + alpha v + H;  M = -v^3
      B = r B1 + B0, B1 = z v^2 + p1 v + p0, B0 = z v + c0
      C = r^2 C2 + r C1 + C0, C2 = q2 v^2+q1 v+q0, C1 = z0 v^2+r1 v+r0, C0 = z0 v+e0
      F2 = 3M^2 N + M B1 + C2,  F1 = 3M N^2 + M B0 + N B1 + C1,  F0 = N^3 + N B0 + C0
      T0 = F2/(3 M^2) = F2 v^-6 / 3
      D1 = -F1 v^-3 - F2^2 v^-12/3,  D0 = F0 + F1 F2 v^-9/3 + 2 F2^3 v^-18/27
    """
    m = 3
    modes = [k for k in range(1, n) if k % m]
    fam = ["alpha", "H", "z", "p1", "p0", "c0", "q2", "q1", "q0", "z0", "r1", "r0", "e0"]
    names = fam + [f"c{k}" for k in modes] + ["a1", "a2", "kappa"]
    R = LaurentRing(names)
    g = R.gens
    v = R.v
    al, H, z, p1, p0, c0 = (g[x] for x in ("alpha", "H", "z", "p1", "p0", "c0"))
    q2, q1, q0, z0, r1, r0, e0 = (g[x] for x in ("q2", "q1", "q0", "z0", "r1", "r0", "e0"))
    M = -(v**3)
    N = -(v**2) + al * v + H
    B1 = z * v**2 + p1 * v + p0
    B0 = z * v + c0
    C2 = q2 * v**2 + q1 * v + q0
    C1 = z0 * v**2 + r1 * v + r0
    C0 = z0 * v + e0
    F2 = 3 * M**2 * N + M * B1 + C2
    F1 = 3 * M * N**2 + M * B0 + N * B1 + C1
    F0 = N**3 + N * B0 + C0
    # D1 = -F1/v^3 - F2^2/(3 v^12);  D0 = F0 + F1 F2/(3 v^9) + 2 F2^3/(27 v^18)
    D1 = (R.lau(-F1, 3) + R.lau(F2 * F2 * R.c(Fraction(-1, 3)), 12)).normalized()
    D0 = (
        R.lau(F0, 0)
        + R.lau(F1 * F2 * R.c(Fraction(1, 3)), 9)
        + R.lau(F2 * F2 * F2 * R.c(Fraction(2, 27)), 18)
    ).normalized()
    T0 = R.lau(F2 * R.c(Fraction(1, 3)), 6).normalized()
    return Problem(
        R=R, m=3, n=n, modes=modes, D={1: D1, 0: D0}, T0=T0,
        a_names=["a1", "a2"], label=f"m3-collapsed n={n}",
        extra={"F2": F2, "F1": F1, "F0": F0, "family": fam},
    )


def generic_problem(m: int, n: int, pole_bounds: dict, t0_bounds=None) -> Problem:
    """General residual system with symbolic D_j(v) = sum_i d_{j,i} v^i.

    pole_bounds: {j: (lo, hi)} for j = 0..m-2 (inclusive v-exponent range).
    t0_bounds:   (lo, hi) for T_0 = sum_i T0_i v^i, or None for T_0 = 0.
    """
    modes = [k for k in range(1, n) if k % m]
    names = []
    for j in range(m - 1):
        lo, hi = pole_bounds[j]
        for i in range(lo, hi + 1):
            names.append(_dname(j, i))
    if t0_bounds is not None:
        lo, hi = t0_bounds
        for i in range(lo, hi + 1):
            names.append(_t0name(i))
    names += [f"c{k}" for k in modes]
    names += [f"a{l}" for l in range(1, m)]
    names += ["alpha", "kappa"]
    R = LaurentRing(names)
    D = {}
    for j in range(m - 1):
        lo, hi = pole_bounds[j]
        acc = R.zero()
        for i in range(lo, hi + 1):
            acc = acc + R.monomial_lau(R.gens[_dname(j, i)], i)
        D[j] = acc.normalized()
    if t0_bounds is None:
        T0 = R.zero()
    else:
        lo, hi = t0_bounds
        acc = R.zero()
        for i in range(lo, hi + 1):
            acc = acc + R.monomial_lau(R.gens[_t0name(i)], i)
        T0 = acc.normalized()
    return Problem(
        R=R, m=m, n=n, modes=modes, D=D, T0=T0,
        a_names=[f"a{l}" for l in range(1, m)],
        label=f"generic m={m} n={n}",
        extra={"pole_bounds": pole_bounds, "t0_bounds": t0_bounds},
    )


def _dname(j, i):
    return f"d{j}_{i}".replace("-", "m")


def _t0name(i):
    return f"T0_{i}".replace("-", "m")


# --------------------------------------------------------------------------
# msolve export
# --------------------------------------------------------------------------
def poly_to_msolve(poly: fmpq_mpoly, names) -> str:
    """Integer-coefficient msolve term string (denominators cleared).

    `names` is the full ring name list (with 'v' first); v must not occur."""
    L = 1
    for co in poly.coeffs():
        L = math.lcm(L, int(fmpq(co).q))
    out = []
    for mon, co in poly.terms():
        assert mon[0] == 0, "v must not occur in an exported equation"
        c = fmpq(co) * L
        assert c.q == 1
        mons = "*".join(
            (f"{x}^{e}" if e > 1 else x) for x, e in zip(names, mon) if e
        )
        out.append(f"{c.p}" + ("*" + mons if mons else ""))
    return "+".join(out).replace("+-", "-")


def msolve_text(polys, names, char=0, saturate=None) -> str:
    """msolve input text.  `names` is the full ring name list (v first, dropped).
    `saturate` = (u, kappa) appends u*kappa-1 with the new variable u."""
    vs = [x for x in names if x != "v"]
    body = [poly_to_msolve(p, names) for p in polys]
    if saturate:
        vs = vs + [saturate[0]]
        body = body + [f"{saturate[0]}*{saturate[1]}-1"]
    return ",".join(vs) + "\n" + str(char) + "\n" + ",\n".join(body) + "\n"
