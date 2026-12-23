# Independent check (plain integer arithmetic, no Groebner bases): the polynomials of
# char_p_points.log satisfy (III) 3(K^2-K-r) = 2U(rU-r)' identically over GF(p),
# with U(0)=K(0)=1, U'(0)=K'(0)=-3 and nonzero leading coefficients.
pts = [(7, [1, -3, 5], [1, -3, 6]), (29, [1, -3, 1, 12], [1, -3, 5, 23]),
       (83, [1, -3, 65, 46, 79], [1, -3, 50, 77, 9])]
def mul(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): c[i + j] += x * y
    return c
def add(*ps):
    n = max(len(q) for q in ps); return [sum(q[i] if i < len(q) else 0 for q in ps) for i in range(n)]
for p, U, K in pts:
    W = [(j + 1) * U[j] for j in range(len(U))]; W[0] -= 1          # (rU - r)'
    lhs = [3 * c for c in add(mul(K, K), [-c for c in K], [0, -1])]
    rhs = [2 * c for c in mul(U, W)]
    res = [(a - b) % p for a, b in zip(add(lhs, [0] * len(rhs)), add(rhs, [0] * len(lhs)))]
    print('p=%d d=%d residual zero: %s, leading coefficients nonzero mod p: %s' % (p, len(U) - 1, all(x == 0 for x in res), U[-1] % p != 0 and K[-1] % p != 0))
