"""Exact checks for the trinomial resultant and the two-band construction."""

from math import factorial

import sympy as sp


def degree_eight():
    z = sp.Symbol("z")
    x = sp.Symbol("x")
    prime = 59
    sigma = 7
    d = 17
    assert (sigma**2 - 6 * (d + 1)) % prime == 0
    def poly(a):
        return sp.Poly(a, z, modulus=prime)

    shear = sp.Poly((1 + x + z * x**7) ** 2, x)
    e0 = 1 - sigma * pow(3, -1, prime)
    e = [poly(e0 * shear.nth(j)) for j in range(d)]
    p = [poly(1)]
    q = [p[0] - e[0]]
    for j in range(1, d):
        weight = 2 * d + 2 - j
        rhs = sum((3*q[i]*q[j-i] - weight*p[i]*p[j-i] for i in range(1, j)), poly(0))
        p.append((rhs - 2*sigma*e[j]) * pow(2*(weight-sigma), -1, prime))
        q.append(p[j] - e[j])
    a, b, c, t = p[-1:-5:-1]
    f = a * (5*c + 3*e[d-3]) - 12*b**2
    k = 35*a**2*t - 36*a*e[d-3]*b - 261*b**3
    assert f.all_coeffs() == [26, 19, 21, 6, -24]
    assert k.all_coeffs() == [-28, -26, -15, -8, 1, -14, 28]
    assert f.resultant(k) % prime == 21
    assert f.gcd(k).degree() == 0
    assert f.gcd(f*k).degree() == 4
    print("Degree-eight resultant is 21 modulo 59.")


def limiting_multiplier():
    t = sp.Symbol("t")
    root = {(0, 0): sp.Integer(1)}
    for total in range(1, 4):
        for h in range(2):
            i = total - h
            if not 0 <= i <= 2:
                continue
            multinomial = factorial(4) // (factorial(i)*factorial(h)*factorial(4-total))
            square = 28*multinomial / (28 - 4*i - (6-t)*h)
            known = sum(root[a, b]*root[i-a, h-b] for a in range(i+1) for b in range(h+1)
                        if (a, b) not in ((0, 0), (i, h)))
            root[i, h] = sp.factor((square - known) / 2)
    expected = 28*(6-t)*(t+158) / (15*(t+14)*(t+18)*(t+22))
    assert sp.cancel(root[2, 1] - expected) == 0
    print("The limiting multiplier is positive on [0,1].")


if __name__ == "__main__":
    degree_eight()
    limiting_multiplier()
