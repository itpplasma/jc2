"""Exact normal-form arithmetic for B_n = Q[q,w,r]/(w^2-w-q^n*r)."""
from __future__ import annotations

from fractions import Fraction


ZERO = Fraction(0)


def clean(p):
    return {k: v for k, v in p.items() if v}


def add(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, ZERO) + v
    return clean(out)


def neg(a):
    return {k: -v for k, v in a.items()}


def sub(a, b):
    return add(a, neg(b))


def scale(a, c):
    c = Fraction(c)
    return clean({k: c * v for k, v in a.items()})


def mul(a, b):
    out = {}
    for (i, j), av in a.items():
        for (k, l), bv in b.items():
            key = (i + k, j + l)
            out[key] = out.get(key, ZERO) + av * bv
    return clean(out)


def dq(a):
    return clean({(i - 1, j): i * c for (i, j), c in a.items() if i})


def dr(a):
    return clean({(i, j - 1): j * c for (i, j), c in a.items() if j})


def pair_add(a, b):
    return (add(a[0], b[0]), add(a[1], b[1]))


def pair_sub(a, b):
    return (sub(a[0], b[0]), sub(a[1], b[1]))


def pair_scale(a, c):
    return (scale(a[0], c), scale(a[1], c))


def pair_mul(a, b, n):
    """Multiply normal forms, reducing w^2 to w+q^n*r."""
    a0, a1 = a
    b0, b1 = b
    qnr = {(n, 1): Fraction(1)}
    return (
        add(mul(a0, b0), mul(qnr, mul(a1, b1))),
        add(add(mul(a0, b1), mul(a1, b0)), mul(a1, b1)),
    )


def pair_dq(a):
    return (dq(a[0]), dq(a[1]))


def pair_dr(a):
    return (dr(a[0]), dr(a[1]))


def pair_dw(a):
    return (a[1], {})


def bracket(f, g, n):
    """Return the exact normal form of the R14-X2 Poisson bracket."""
    f_q, f_r, f_w = pair_dq(f), pair_dr(f), pair_dw(f)
    g_q, g_r, g_w = pair_dq(g), pair_dr(g), pair_dw(g)
    qn = {(n, 0): Fraction(1)}
    nrq = {(n - 1, 1): Fraction(n)}
    two_w_minus_one = ({(0, 0): Fraction(-1)}, {(0, 0): Fraction(2)})
    first = pair_mul(two_w_minus_one, pair_sub(pair_mul(f_q, g_r, n), pair_mul(f_r, g_q, n)), n)
    second = pair_mul((qn, {}), pair_sub(pair_mul(f_q, g_w, n), pair_mul(f_w, g_q, n)), n)
    third = pair_mul((nrq, {}), pair_sub(pair_mul(f_w, g_r, n), pair_mul(f_r, g_w, n)), n)
    return pair_add(pair_add(first, second), third)


def basis(qdeg, rdeg, wpart):
    return ({(qdeg, rdeg): Fraction(1)} if not wpart else {},
            ({(qdeg, rdeg): Fraction(1)} if wpart else {}))


def add_term(pair, qdeg, rdeg, wpart, coeff=1):
    out = [dict(pair[0]), dict(pair[1])]
    target = out[wpart]
    target[(qdeg, rdeg)] = target.get((qdeg, rdeg), ZERO) + Fraction(coeff)
    out[wpart] = clean(target)
    return (out[0], out[1])


def pair_rows(pair):
    return {(part, q, r): coeff for part, poly in enumerate(pair) for (q, r), coeff in poly.items()}


def pair_is_zero(pair):
    return not pair[0] and not pair[1]
