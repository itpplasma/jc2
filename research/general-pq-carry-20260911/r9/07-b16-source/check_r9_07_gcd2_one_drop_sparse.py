#!/usr/bin/env python3
"""Sparse exact oracle for the R9-07 gcd-two one-active-drop boundary.

Coefficient field: Q(theta)/(theta^2-d/3).  No Groebner basis, no explicit
radicals, no global factorization.  The code replays the registered descending
high reconstruction directly from the corrected square for

    q = y^d + y^(d-2) + m,

then imposes the actual-source equation eta=-3b and checks the single top
residual S_(2d).  Samples are finite controls only.
"""

from fractions import Fraction
import time


class Quad:
    __slots__ = ("a", "b", "s")

    def __init__(self, a=0, b=0, s=Fraction(1)):
        self.a = Fraction(a)
        self.b = Fraction(b)
        self.s = Fraction(s)

    def coerce(self, other):
        return other if isinstance(other, Quad) else Quad(other, 0, self.s)

    def __add__(self, other):
        other = self.coerce(other)
        assert other.s == self.s
        return Quad(self.a + other.a, self.b + other.b, self.s)

    __radd__ = __add__

    def __neg__(self):
        return Quad(-self.a, -self.b, self.s)

    def __sub__(self, other):
        return self + (-self.coerce(other))

    def __rsub__(self, other):
        return self.coerce(other) - self

    def __mul__(self, other):
        other = self.coerce(other)
        assert other.s == self.s
        return Quad(
            self.a * other.a + self.b * other.b * self.s,
            self.a * other.b + self.b * other.a,
            self.s,
        )

    __rmul__ = __mul__

    def inv(self):
        den = self.a * self.a - self.b * self.b * self.s
        if den == 0:
            raise ZeroDivisionError
        return Quad(self.a / den, -self.b / den, self.s)

    def __truediv__(self, other):
        return self * self.coerce(other).inv()

    def __rtruediv__(self, other):
        return self.coerce(other) * self.inv()

    def iszero(self):
        return self.a == 0 and self.b == 0

    def __repr__(self):
        return f"({self.a}) + ({self.b})*theta"


def padd(P, Q):
    R = dict(P)
    for k, v in Q.items():
        R[k] = R.get(k, Quad(0, 0, v.s)) + v
        if R[k].iszero():
            del R[k]
    return R


def pscale(P, c):
    out = {}
    for k, v in P.items():
        w = v * c
        if not w.iszero():
            out[k] = w
    return out


def pmul(P, Q):
    if not P or not Q:
        return {}
    s = next(iter(P.values())).s
    R = {}
    for i, a in P.items():
        for j, b in Q.items():
            k = i + j
            R[k] = R.get(k, Quad(0, 0, s)) + a * b
    return {k: v for k, v in R.items() if not v.iszero()}


def pder(P):
    return {k - 1: v * k for k, v in P.items() if k > 0}


def pshift(P, n):
    return {k + n: v for k, v in P.items()}


def pcoeff(P, k, s):
    return P.get(k, Quad(0, 0, s))


def reconstruct(d, mval):
    s = Fraction(d, 3)
    one = Quad(1, 0, s)
    theta = Quad(0, 1, s)
    lam = one / (4 * (one - 2 * theta))
    q = {d: one, d - 2: one, 0: mval}

    def H(A):
        q2 = pmul(q, q)
        q3 = pmul(q2, q)
        q4 = pmul(q2, q2)
        out = pscale(pmul(A, A), 6)
        out = padd(out, pscale(pshift(pmul(A, pder(A)), 1), -4))
        out = padd(out, pscale(pmul(q2, A), -3))
        out = padd(out, pscale(pmul(q, A), 3 * mval))
        out = padd(out, pscale(q4, Fraction(3, 8)))
        out = padd(out, pscale(q3, -Fraction(3, 4) * mval))
        return out

    A = {2 * d: lam}
    for r in range(2 * d - 1, 1, -1):
        coeff = pcoeff(H(A), 2 * d + r, s)
        alpha = (12 - 8 * d - 4 * r) * lam - 3
        a_r = -coeff / alpha
        if not a_r.iszero():
            A[r] = a_r

    beta_pivot = (6 - 8 * d) * lam - Fraction(3, 2)
    b = -pcoeff(H(A), 2 * d + 1, s) / beta_pivot
    eta = pcoeff(A, 2, s)

    Af = dict(A)
    Af[1] = Af.get(1, Quad(0, 0, s)) + b
    Af[0] = Af.get(0, Quad(0, 0, s)) - mval * mval / 4

    E = H(Af)
    E = padd(E, pscale(pshift(Af, 1), -2 * b))
    E = padd(E, pscale(pshift(pmul(q, q), 1), Fraction(3, 2) * b))
    E = padd(E, pscale(pshift(q, 2), mval * eta))
    E = padd(E, {3: 2 * b * eta})
    return b, eta, pcoeff(E, 2 * d, s)


def main():
    started = time.monotonic()
    for d in (5, 7, 9, 11, 13):
        one = Quad(1, 0, Fraction(d, 3))
        B, C, _ = reconstruct(d, one)
        assert not B.iszero(), (d, "B=0")
        assert not C.iszero(), (d, "C=0")

        # Weighted homogeneity predicts b=B*m and eta=C at u=1.
        mstar = -C / (3 * B)
        bstar, cstar, top = reconstruct(d, mstar)
        assert (cstar + 3 * bstar).iszero(), (d, "source relation failed")
        assert not top.iszero(), (d, "top residual unexpectedly zero")
        print(f"d={d}: PASS; top residual = {top}")

    elapsed = time.monotonic() - started
    assert elapsed < 55.0, elapsed
    print(f"PASS: all finite one-drop controls; elapsed={elapsed:.3f}s")


if __name__ == "__main__":
    main()
