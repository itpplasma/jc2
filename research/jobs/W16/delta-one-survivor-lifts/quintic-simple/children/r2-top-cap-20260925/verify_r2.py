"""Exact small-slice oracle for the displayed R2/top-cap construction."""
import math
import sympy as s

x = s.symbols("s")
d, h, k = 4, 3, 2
p, q = d * h, d * k
rho = (x - 1) ** 5 * (x - 2)
r = rho ** (d // 2)
A0 = r**h
u, v = math.ceil(5 * p / 4), math.ceil(p / 4)
N = 3 * p - 2 - u - v
A1 = p * (x - 1) ** u * (x - 2) ** v * x**N
C = s.cancel(A1**2 / A0)
assert s.denom(C) == 1

c = s.Rational(h - k, 2 * h)
Klead = s.binomial(p, 2) - c * p**2
K19 = s.symbols("K19")
K = Klead * x ** (3 * q - 4) + K19 * x ** (3 * q - 5)
A2 = s.expand(c * C + r ** (h - k) * K)
V2 = s.expand(x**4 * A2 - (p - 1) * x**2 * A1 + s.binomial(p, 2) * A0)
K19_value = s.solve(s.Poly(V2, x).coeff_monomial(x ** (3 * p - 1)), K19)[0]
K = K.subs(K19, K19_value)
A2 = s.expand(c * C + r ** (h - k) * K)
V2 = s.expand(x**4 * A2 - (p - 1) * x**2 * A1 + s.binomial(p, 2) * A0)
B1 = s.cancel(s.Rational(k, h) * r ** (k - h) * A1)
B2 = s.cancel(r**k * (s.Rational(k, h) * A2 / A0
                         + s.binomial(s.Rational(k, h), 2) * (A1 / A0)**2))
assert s.denom(B1) == 1 and s.denom(B2) == 1
assert s.degree(A1, x) == 3 * p - 2 and s.LC(s.Poly(A1, x)) == p
assert s.degree(A2, x) <= 3 * p - 4
assert s.LC(s.Poly(A2, x)) == s.binomial(p, 2)
assert s.degree(B2, x) == 3 * q - 4
assert s.LC(s.Poly(B2, x)) == s.binomial(q, 2)
assert s.degree(V2, x) <= 3 * p - 2

# Mutate the cancellation coefficient. The same R2 expression then has poles.
A2_bad = A2 + C
B2_bad = s.cancel(r**k * (s.Rational(k, h) * A2_bad / A0
                           + s.binomial(s.Rational(k, h), 2) * (A1 / A0)**2))
assert s.denom(B2_bad) != 1

# Check the degree room over many exact admissible integer slices.
for d0 in range(4, 42, 2):
    for h0 in range(2, 41):
        for k0 in range(2, 41):
            if math.gcd(h0, k0) != 1:
                continue
            p0 = d0 * h0
            w0 = d0 * (h0 * k0 - h0 - k0) + 2
            pos = lambda z: max(z, 0)
            u0 = max(5 * pos(p0 - w0) // 2,
                     5 * d0 * pos(h0 - k0) // 2)
            v0 = max(pos(p0 - w0) // 2,
                     d0 * pos(h0 - k0) // 2)
            U = max(u0, math.ceil(5 * p0 / 4))
            V = max(v0, math.ceil(p0 / 4))
            assert U + V <= 3 * p0 - 2

print("R2/top-cap slice passed; mutated cancellation failed as expected.")
