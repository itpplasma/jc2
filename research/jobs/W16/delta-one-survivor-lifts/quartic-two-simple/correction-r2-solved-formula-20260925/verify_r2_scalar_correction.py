import sympy as sp

x = sp.symbols("x")
h, k, d, p, q = 2, 5, 4, 8, 20
alpha, beta = sp.Rational(2), sp.Rational(3)
lam = beta**h / alpha**k

A0 = alpha * x ** (2 * p) * (x**2 - 1) ** (p // 2)
B0 = beta * x ** (2 * q) * (x**2 - 1) ** (q // 2)
A1 = p * A0 / x**2
B1 = q * B0 / x**2
A2 = sp.Integer(0)

correct = sp.cancel(
    (sp.Rational(k, h) * (B0 / A0) * A2)
    + B0 / (h * x**4)
    * (sp.binomial(k, 2) * p**2 - sp.binomial(h, 2) * q**2)
)
frozen = sp.cancel(
    (sp.Rational(k, h) * (B0 / A0) * A2)
    + B0 / (h * x**4)
    * (lam * sp.binomial(k, 2) * p**2 - sp.binomial(h, 2) * q**2)
)

def r2(B2):
    return sp.factor(
        h * B0 ** (h - 1) * B2
        + sp.binomial(h, 2) * B0 ** (h - 2) * B1**2
        - lam
        * (
            k * A0 ** (k - 1) * A2
            + sp.binomial(k, 2) * A0 ** (k - 2) * A1**2
        )
    )

assert lam == sp.Rational(9, 32)
assert sp.simplify(lam * A0**k - B0**h) == 0
assert sp.simplify(correct * x**4 / B0) == 120
assert sp.simplify(frozen * x**4 / B0) == -110
assert r2(correct) == 0
assert r2(frozen) == -4140 * x**76 * (x - 1) ** 20 * (x + 1) ** 20

print("PASS: corrected R2 solution is exact; frozen generic-lambda formula fails.")
