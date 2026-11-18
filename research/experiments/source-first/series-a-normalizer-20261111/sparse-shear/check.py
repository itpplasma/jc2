"""Exact sign certificate for the five coefficients in equation (11)."""

import sympy as sp


def sign_certificate():
    sigma = sp.Symbol("sigma")
    normalized_u = [sp.Integer(1)]
    normalized_k = [sigma / 3]
    for j in range(1, 6):
        weight = sigma**2 / 3 - j
        shear = (1 - sigma / 3) * sp.binomial(2, j)
        u_product = sum(normalized_u[i] * normalized_u[j - i] for i in range(1, j))
        k_product = sum(normalized_k[i] * normalized_k[j - i] for i in range(1, j))
        rhs = 3 * k_product - weight * u_product - 2 * sigma * shear
        coefficient = sp.factor(rhs / (2 * (weight - sigma)))
        normalized_u.append(coefficient)
        normalized_k.append(sp.factor(coefficient - shear))

    determinant = sp.factor(normalized_u[4] ** 2 - normalized_u[3] * normalized_u[5])
    numerator, denominator = sp.fraction(determinant)
    t = sp.Symbol("t")
    for substitution in (6 + t, -6 - t):
        for polynomial, degree, minimum in ((numerator, 18, 314928), (denominator, 34, 1)):
            shifted = sp.Poly(polynomial.subs(sigma, substitution), t, domain=sp.ZZ)
            assert shifted.degree() == degree
            assert min(shifted.all_coeffs()) == minimum
    print("The normalized top coefficients satisfy p4^2 > p3*p5 on both rays.")


if __name__ == "__main__":
    sign_certificate()
