#!/usr/bin/env python3
"""FINITE exact 3-adic reconnaissance for R9-08 v=0 Laguerre contact roots.

This checker works in Q(theta), theta^2=(3k-1)/3, using exact Fraction
arithmetic in the basis 1,theta.  The valuation is normalized by v(3)=2,
so v(theta)=-1.  It verifies only the printed k=2..20 translated Newton
polygons.  It is a regression/falsification oracle, NOT an all-k proof.
"""

from fractions import Fraction
from math import comb

INF = 10**9


def v3_int(n):
    if n == 0:
        return INF
    n = abs(n)
    out = 0
    while n % 3 == 0:
        n //= 3
        out += 1
    return out


def v3_frac(x):
    if x == 0:
        return INF
    return v3_int(x.numerator) - v3_int(x.denominator)


class QT:
    __slots__ = ("a", "b", "t")

    def __init__(self, a=0, b=0, t=Fraction(0)):
        self.a = Fraction(a)
        self.b = Fraction(b)
        self.t = Fraction(t)

    def _coerce(self, other):
        return other if isinstance(other, QT) else QT(other, 0, self.t)

    def __add__(self, other):
        other = self._coerce(other)
        return QT(self.a + other.a, self.b + other.b, self.t)

    __radd__ = __add__

    def __neg__(self):
        return QT(-self.a, -self.b, self.t)

    def __sub__(self, other):
        return self + (-self._coerce(other))

    def __rsub__(self, other):
        return self._coerce(other) - self

    def __mul__(self, other):
        other = self._coerce(other)
        return QT(self.a * other.a + self.b * other.b * self.t,
                  self.a * other.b + self.b * other.a,
                  self.t)

    __rmul__ = __mul__

    def __truediv__(self, other):
        if not isinstance(other, QT):
            return QT(self.a / Fraction(other), self.b / Fraction(other), self.t)
        den = other.a * other.a - other.b * other.b * self.t
        return QT((self.a * other.a - self.b * other.b * self.t) / den,
                  (self.b * other.a - self.a * other.b) / den,
                  self.t)


def val(x):
    """Valuation at the unique ramified prime above 3, v(3)=2."""
    if x.a == 0 and x.b == 0:
        return INF
    va = 2 * v3_frac(x.a) if x.a else INF
    vb = 2 * v3_frac(x.b) - 1 if x.b else INF
    # The finite parities differ, hence there is no hidden cancellation.
    assert va == INF or vb == INF or (va - vb) % 2 == 1
    return min(va, vb)


def translate_at_one(poly):
    """poly(z) -> poly(1+w), coefficients ascending in w."""
    t = poly[0].t
    out = [QT(0, 0, t) for _ in range(len(poly))]
    for j, c in enumerate(poly):
        for i in range(j + 1):
            out[i] = out[i] + comb(j, i) * c
    return out


def lower_hull(values):
    pts = [(i, v) for i, v in enumerate(values) if v < INF]
    hull = []
    for p in pts:
        while len(hull) >= 2:
            x1, y1 = hull[-2]
            x2, y2 = hull[-1]
            x3, y3 = p
            s12 = Fraction(y2 - y1, x2 - x1)
            s23 = Fraction(y3 - y2, x3 - x2)
            if s12 >= s23:
                hull.pop()
            else:
                break
        hull.append(p)
    return hull


def scaled_laguerre_and_contact(k):
    """Build Btilde,Atilde,Ctilde from checkpoint 15 product formulas."""
    t = Fraction(3 * k - 1, 3)
    pi = QT(0, Fraction(3, 3 * k - 1), t)  # theta^{-1}
    s = 2 * k - 2
    B = []
    A = []
    for j in range(s + 1):
        pB = QT(1, 0, t)
        for r in range(0, s - j):
            pB = pB * (1 - r * pi)
        pA = QT(1, 0, t)
        for r in range(1, s - j + 1):
            pA = pA * (1 - r * pi)
        signbin = (-1) ** j * comb(s, j)
        B.append(signbin * pB)
        A.append(signbin * pA)

    C = [QT(0, 0, t) for _ in range(s + 2)]
    const = -1 + 2 * k * pi
    for j, bj in enumerate(B):
        C[j] = C[j] + const * bj + 2 * A[j]
        C[j + 1] = C[j + 1] + 2 * (3 * k - 2) * bj
    return B, A, C


EXPECTED_C = {
    2: [(0, 5), (1, 1), (3, 0)],
    3: [(0, 3), (3, 1), (5, 0)],
    4: [(0, 5), (1, 4), (7, 0)],
    5: [(0, 7), (1, 5), (7, 1), (9, 0)],
    6: [(0, 7), (9, 1), (11, 0)],
    7: [(0, 9), (1, 8), (13, 0)],
    8: [(0, 11), (1, 9), (13, 1), (15, 0)],
    9: [(0, 11), (15, 1), (17, 0)],
    10: [(0, 13), (1, 12), (19, 0)],
    11: [(0, 17), (1, 13), (19, 1), (21, 0)],
    12: [(0, 15), (21, 1), (23, 0)],
    13: [(0, 17), (1, 16), (25, 0)],
    14: [(0, 19), (1, 17), (25, 1), (27, 0)],
    15: [(0, 19), (27, 1), (29, 0)],
    16: [(0, 21), (1, 20), (31, 0)],
    17: [(0, 23), (1, 21), (31, 1), (33, 0)],
    18: [(0, 23), (33, 1), (35, 0)],
    19: [(0, 25), (1, 24), (37, 0)],
    20: [(0, 30), (1, 25), (37, 1), (39, 0)],
}

EXPECTED_B = {
    2: [(0, 1), (2, 0)],
    3: [(0, 4), (1, 2), (4, 0)],
    4: [(0, 4), (6, 0)],
    5: [(0, 5), (6, 1), (8, 0)],
    6: [(0, 10), (1, 6), (10, 0)],
    7: [(0, 8), (12, 0)],
    8: [(0, 9), (12, 1), (14, 0)],
    9: [(0, 12), (1, 10), (16, 0)],
    10: [(0, 12), (18, 0)],
    11: [(0, 13), (18, 1), (20, 0)],
    12: [(0, 16), (1, 14), (22, 0)],
    13: [(0, 16), (24, 0)],
    14: [(0, 17), (24, 1), (26, 0)],
    15: [(0, 24), (1, 18), (28, 0)],
    16: [(0, 20), (30, 0)],
    17: [(0, 21), (30, 1), (32, 0)],
    18: [(0, 24), (1, 22), (34, 0)],
    19: [(0, 24), (36, 0)],
    20: [(0, 25), (36, 1), (38, 0)],
}


if __name__ == "__main__":
    passed = 0
    for k in range(2, 21):
        B, A, C = scaled_laguerre_and_contact(k)
        Bh = lower_hull([val(x) for x in translate_at_one(B)])
        Ch = lower_hull([val(x) for x in translate_at_one(C)])
        assert Bh == EXPECTED_B[k], (k, Bh, EXPECTED_B[k])
        assert Ch == EXPECTED_C[k], (k, Ch, EXPECTED_C[k])
        passed += 2
        print(f"PASS k={k}: C={Ch}; B={Bh}")
    print(f"FINITE RECONNAISSANCE ONLY: {passed} PASS; no all-k inference")
