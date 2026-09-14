from fractions import Fraction


def add(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, Fraction(0)) + v
    return {k: v for k, v in out.items() if v}


def scale(a, c):
    return {k: v * c for k, v in a.items() if v * c}


def mul(a, b):
    out = {}
    for i, av in a.items():
        for j, bv in b.items():
            out[i + j] = out.get(i + j, Fraction(0)) + av * bv
    return {k: v for k, v in out.items() if v}


def deriv(a):
    return {k - 1: k * v for k, v in a.items() if k and k * v}


def power(a, n):
    out = {0: Fraction(1)}
    for _ in range(n):
        out = mul(out, a)
    return out


def row(a, b, p, q, delta, n):
    u, v = p * delta, q * delta
    out = {}
    for i, ai in a.items():
        j = n - i
        if j not in b:
            continue
        out = add(
            out,
            add(
                scale(mul(ai, deriv(b[j])), i - u),
                scale(mul(deriv(ai), b[j]), -(j - v)),
            ),
        )
    return out


cases = 0
for delta in range(1, 6):
    for p in range(1, 5):
        for q in range(p + 1, 7):
            K = {0: Fraction(1), 2: Fraction(1), 3 + delta: Fraction(1)}
            K0 = {0: Fraction(1), delta: Fraction(1)}
            n = p * delta + 1
            a = {0: Fraction(2), 1: Fraction(1)}
            b = scale(mul(power(K0, q - p), a), Fraction(q, p))
            A = {0: power(K0, p), n: a}
            B = {0: power(K0, q), n: b}
            assert row(A, B, p, q, delta, n) == {}

            hostile = row({0: power(K0, p), n: {0: Fraction(1)}},
                          {0: power(K0, q)}, p, q, delta, n)
            assert hostile == scale(mul(power(K0, q - 1), deriv(K0)), q)
            assert hostile
            cases += 1

print(f"first nonscalar hatted row: exact replay passed ({cases} cases)")
