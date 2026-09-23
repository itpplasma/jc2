#!/usr/bin/env python3
"""Exact infinity level j of a (4,10) polynomial pair: p = sum a_i w^(4-i),
w = q^(1/10), q monic of degree 10.  Pure Fraction power series in y=1/w.
Usage: functions only; __main__ runs the explicit examples."""
from fractions import Fraction as F
import sys

M = 24  # series precision in y


def mul(a, b):
    c = [F(0)] * M
    for i, x in enumerate(a):
        if x:
            for k, z in enumerate(b[:M - i]):
                c[i + k] += x * z
    return c


def powr(a, r):
    """(a)^r for a[0]=1, rational r, by the ODE/binomial recurrence."""
    assert a[0] == 1
    c = [F(0)] * M
    c[0] = F(1)
    for n in range(1, M):
        s = F(0)
        for k in range(1, n + 1):
            s += (r * k - (n - k)) * a[k] * c[n - k]
        c[n] = s / n
    return c


def compose(a, x):
    """a(x(y)) where x has x[0]=0."""
    out = [F(0)] * M
    pw = [F(1)] + [F(0)] * (M - 1)
    for coef in a:
        if coef:
            out = [o + coef * v for o, v in zip(out, pw)]
        pw = mul(pw, x)
    return out


def level(pc, qc):
    """pc, qc: coefficient lists, index = power of t; deg 4, deg 10, q monic."""
    # x=1/t. q = t^10 Q(x), Q(x)=sum qc[10-i] x^i; y = x Q^(-1/10)
    Q = [F(qc[10 - i]) if 10 - i >= 0 else F(0) for i in range(M)]
    Q = [Q[i] if i <= 10 else F(0) for i in range(M)]
    P = [F(pc[4 - i]) if i <= 4 else F(0) for i in range(M)]
    lead = P[0]
    y_of_x = [F(0)] + powr(Q, F(-1, 10))[:M - 1]
    # invert y(x) -> x(y) by fixed point x = y / (y_of_x/x)(x)
    u = powr(Q, F(-1, 10))            # y = x*u(x)
    x = [F(0), F(1)] + [F(0)] * (M - 2)
    for _ in range(M):
        ux = compose(u, x)
        inv = powr(ux, F(-1))
        x = [F(0)] + inv[:M - 1]      # x = y * u(x)^(-1)
    # p = x^-4 P(x) = y^-4 (y/x)^4 P(x);  y/x = u(x)
    f = mul(powr(compose(u, x), F(4)), compose(P, x))
    return f  # f[i] = a_i (a_0 = lead coefficient of p)


def first_odd(f, upto=M - 1):
    for i in range(1, upto, 2):
        if f[i] != 0:
            return i
    return None


if __name__ == "__main__":
    ex = {
        "j9 (t^4, t^10+t)": ([0, 0, 0, 0, 1], [0, 1] + [0] * 8 + [1]),
        "j15 (t^4+t, t^10+5/2t^7+15/8t^4+5/16t)":
            ([0, 1, 0, 0, 1], [0, F(5, 16), 0, 0, F(15, 8), 0, 0, F(5, 2), 0, 0, 1]),
    }
    for name, (pc, qc) in ex.items():
        f = level(pc, qc)
        print(name, " j =", first_odd(f), " a_j =", f[first_odd(f)],
              " odd a_1..a_13:", [str(f[i]) for i in range(1, 14, 2)])
