#!/usr/bin/env python3
"""Exact falsification scan for the two-pair Nori-margin mechanism.

This executable checks only algebraic and scalar/source-ledger statements.
It does not construct a Bridge-B cap, a global finite source, or companion
edge data.  All decisive arithmetic is over ZZ/QQ.
"""

from __future__ import annotations

import platform
from dataclasses import dataclass
from math import gcd

import sympy as sp


v, s, t = sp.symbols("v s t")
QQ = sp.Rational


def euclidean_multiplicities(a: int, b: int, scale: int = 1) -> list[int]:
    """Subtractive Euclidean multiplicities, including the equal-order step."""
    assert a > 0 and b > 0
    out: list[int] = []
    while True:
        out.append(scale * min(a, b))
        if a == b:
            return out
        if a < b:
            b -= a
        else:
            a -= b


def characteristic_sequence(m: int, r: int, s_: int, beta: int) -> list[int]:
    """Two characteristic blocks in the marked Bridge-B convention."""
    delta = m * s_ - beta
    assert m >= 2 and 2 <= r < s_ and gcd(r, s_) == 1
    assert beta < m * s_ and gcd(m, beta) == 1 and delta > 0
    return (euclidean_multiplicities(s_ - r, s_, m)
            + euclidean_multiplicities(m, delta))


def ord_and_lead(f: sp.Expr) -> tuple[int, sp.Rational]:
    num, den = sp.fraction(sp.cancel(f))
    pn, pd = sp.Poly(num, v, domain=sp.QQ), sp.Poly(den, v, domain=sp.QQ)
    on = min(mon[0] for mon in pn.monoms())
    od = min(mon[0] for mon in pd.monoms())
    return on - od, sp.Rational(pn.nth(on), pd.nth(od))


def literal_infinity_sequence(p: sp.Expr, q: sp.Expr,
                              max_steps: int = 200) -> list[int]:
    """Resolve (p/q,1/q), retaining the full infinity-boundary flags."""
    degree = max(sp.degree(p, t), sp.degree(q, t))
    x = sp.cancel((p / q).subs(t, 1 / v))
    y = sp.cancel((1 / q).subs(t, 1 / v))
    bd_x, bd_y = False, True
    seq: list[int] = []
    for _ in range(max_steps):
        ox, cx = ord_and_lead(x)
        oy, cy = ord_and_lead(y)
        assert ox > 0 and oy > 0
        if min(ox, oy) == 1 and int(bd_x) + int(bd_y) == 1:
            if (bd_x and ox == 1) or (bd_y and oy == 1):
                assert degree > 0
                return seq
        seq.append(min(ox, oy))
        if ox <= oy:
            y = sp.cancel(y / x)
            bd_x = True
            order, constant = ord_and_lead(y)
            if order == 0:
                y = sp.cancel(y - constant)
                bd_y = False
        else:
            x = sp.cancel(x / y)
            bd_y = True
            order, constant = ord_and_lead(x)
            if order == 0:
                x = sp.cancel(x - constant)
                bd_x = False
    raise AssertionError("literal infinity resolution did not terminate")


def invariant_sums(m: int, r: int, s_: int, beta: int) -> tuple[int, int]:
    seq = characteristic_sequence(m, r, s_, beta)
    return sum(seq), sum(x * x for x in seq)


def predicted_sums(m: int, r: int, s_: int, beta: int) -> tuple[int, int]:
    return (3 * m * s_ - m * r - beta - 1,
            m * m * s_ * (s_ - r) + m * (m * s_ - beta))


@dataclass(frozen=True)
class ScalarRecord:
    m: int
    r: int
    s: int
    beta: int
    e: int
    mu: int
    intrinsic_excess: int
    unibranch_count: int

    @property
    def a(self) -> int:
        return self.m * self.s * (self.r - 1) + self.beta

    @property
    def b_infty(self) -> int:
        return self.m * self.r + self.beta - 1

    @property
    def polar_loss(self) -> int:
        return ((self.intrinsic_excess + 1) * (self.e - 1) + 2
                - self.mu)

    @property
    def finite_cost(self) -> int:
        return self.e * (self.intrinsic_excess + self.unibranch_count)

    @property
    def margin(self) -> int:
        return self.b_infty - self.finite_cost


def check_literal_controls() -> None:
    controls = [
        # reviewed nine-sheet positive control
        (t**12 + t**7,
         t**16 + QQ(4, 3) * t**11 + QQ(2, 9) * t**6 - QQ(4, 81) * t,
         (4, 3, 4, -9), [4] * 10 + [1] * 4),
        # B=0 mutation: strict positivity must not be weakened
        (t**4 + t, t**6 + QQ(3, 2) * t**3,
         (2, 2, 3, -3), [2] * 7 + [1] * 2),
        # positive B=2 control
        (t**4 + 4 * t, t**6 + 6 * t**3 + 6 * t**2,
         (2, 2, 3, -1), [2] * 6 + [1] * 2),
        # one-pair/high-beta mutation
        (t**4 + t, t**6 + t**5,
         (2, 2, 3, 5), [2] * 3 + [1] * 2),
        # different outer degree
        (t**4 + 4 * t,
         t**10 + 10 * t**7 + 3 * t**6 + 30 * t**4
         + 18 * t**3 - 2 * t**2 + 20 * t,
         (2, 2, 5, -1), [6, 4] + [2] * 7 + [1] * 2),
    ]
    for p, q, params, expected in controls:
        actual = literal_infinity_sequence(p, q)
        assert actual == expected
        assert invariant_sums(*params) == predicted_sums(*params)
        assert sum(actual) == predicted_sums(*params)[0]


def check_symbolic_range() -> int:
    """Broad exact identity test; not used as a universal cutoff."""
    rows = 0
    for m in range(2, 10):
        for r in range(2, 13):
            for s_ in range(r + 1, 17):
                if gcd(r, s_) != 1:
                    continue
                for beta in range(-40, m * s_):
                    a = m * s_ * (r - 1) + beta
                    if a <= 0 or gcd(m, beta) != 1:
                        continue
                    seq = characteristic_sequence(m, r, s_, beta)
                    linear, square = predicted_sums(m, r, s_, beta)
                    assert sum(seq) == linear
                    assert sum(x * x for x in seq) == square
                    assert 3 * m * s_ - 2 - linear == m * r + beta - 1
                    rows += 1
    return rows


def check_hostile_target() -> ScalarRecord:
    """Exact actual-target/local-ledger control with negative margin."""
    p = t**4 + t**3
    q = (t**6 + QQ(3, 2) * t**5 + QQ(3, 8) * t**4
         - QQ(1, 16) * t**3)
    assert sp.gcd(sp.Poly(sp.diff(p, t), t),
                  sp.Poly(sp.diff(q, t), t)).as_expr() == t**2

    # Remove the diagonal from the exact normalization-pair equations.
    fp = sp.cancel((p.subs(t, s) - p) / (s - t))
    fq = sp.cancel((q.subs(t, s) - q) / (s - t))
    resultant = sp.factor(sp.resultant(sp.together(fp), sp.together(fq), s))
    quartic = 192*t**4 + 480*t**3 + 408*t**2 + 168*t + 49
    assert sp.cancel(resultant / (t**6 * quartic)) == -QQ(1, 4096)
    assert sp.gcd(sp.Poly(quartic, t), sp.Poly(sp.diff(quartic, t), t)).degree() == 0

    partner = -144*t**3 - 204*t**2 - 85*t - 35
    assert sp.rem(sp.together(fp.subs(s, partner)).as_numer_denom()[0], quartic, t) == 0
    assert sp.rem(sp.together(fq.subs(s, partner)).as_numer_denom()[0], quartic, t) == 0
    assert sp.rem(sp.expand(partner.subs(t, partner) - t), quartic, t) == 0
    assert sp.gcd(sp.Poly(partner - t, t), sp.Poly(quartic, t)).degree() == 0

    # Tangent wedge at each off-diagonal pair is a unit modulo the quartic.
    wedge = sp.expand(sp.diff(p, t) * sp.diff(q, t).subs(t, partner)
                      - sp.diff(q, t) * sp.diff(p, t).subs(t, partner))
    assert sp.gcd(sp.Poly(wedge, t), sp.Poly(quartic, t)).degree() == 0

    # At zero the intrinsic branch is (3,4), and the other pairs give two nodes.
    assert sp.LT(p, t) == t**4  # mutation guard: do not use LT for local order
    assert sp.expand(q + p / 16).coeff(t, 3) == 0
    assert sp.expand(q + p / 16).coeff(t, 4) == QQ(7, 16)
    assert sp.degree(quartic, t) == 4
    infinity = literal_infinity_sequence(p, q)
    assert infinity == [2] * 5 + [1] * 2
    finite_cusp = euclidean_multiplicities(3, 4)
    assert finite_cusp == [3, 1, 1, 1] and sum(finite_cusp) == 6

    rec = ScalarRecord(2, 2, 3, 1, 2, 5, 2, 1)
    assert rec.a == 7 and rec.b_infty == 4
    assert rec.polar_loss == 0
    assert rec.finite_cost == sum(finite_cusp) == 6 and rec.margin == -2
    assert rec.mu - 1 == rec.e + 2  # total finite source defect = 2
    assert rec.mu == (rec.intrinsic_excess + 1) * (rec.e - 1) + 2
    assert 3 * 6 - 2 - sum(infinity) - rec.finite_cost == rec.margin
    return rec


def main() -> None:
    check_literal_controls()
    rows = check_symbolic_range()
    record = check_hostile_target()

    # Symbolic stop rule for the signed infinity term: B=-1 is impossible.
    # If B=-1, beta=-mr, contradicting gcd(m,beta)=1 for m>=2.
    for m in range(2, 20):
        for r in range(2, 30):
            beta = -m * r
            assert gcd(m, beta) != 1

    # Deliberate mutations: omitting the terminal finite blowups or replacing
    # strict positivity by nonnegativity would misclassify the controls.
    assert record.b_infty - 3 == 1
    assert record.margin < 0
    assert 3 * 6 - 2 - sum([2] * 7 + [1]) == 1  # omitted terminal infinity blowup
    assert 3 * 6 - 2 - sum([2] * 7 + [1] * 2) == 0  # B=0 is not strict

    print(f"Python {platform.python_version()}; SymPy {sp.__version__}; exact ZZ/QQ")
    print("PASS: 5 literal infinity resolutions, including nine-sheet [4]^10[1]^4")
    print(f"PASS: {rows} admissible symbolic parameter rows satisfy both sum formulas")
    print("FORMULAS: sum(m_b)=3ms-mr-beta-1; sum(m_b^2)=m^2*s(s-r)+m(ms-beta)")
    print("IDENTITY: infinity-only margin = mr+beta-1 = B_infty")
    print("HOSTILE ACTUAL TARGET: p=t^4+t^3; q=t^6+3/2t^5+3/8t^4-1/16t^3")
    print("FINITE DATA: one (3,4) cusp, two ordinary nodes, no other singularities")
    print("SCALAR RECORD: (m,r,s,beta;e,mu,I,h)=(2,2,3,1;2,5,2,1)")
    print("COST/MARGIN: B_infty=4, E_fin=6, M=-2")
    print("STOP: exact target plus local/source scalar ledger refutes scalar-forced positivity")
    print("NON-CLAIM: no global finite source, cap, all-X companion passport, or Keller map")


if __name__ == "__main__":
    main()
