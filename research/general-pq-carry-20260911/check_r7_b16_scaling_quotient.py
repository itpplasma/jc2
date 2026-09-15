#!/usr/bin/env python3
"""Arithmetic checker for the B16 scaling-quotient reduction.

This does not prove the residual identities.  It checks the integer/weight
claims in r7-b16-scaling-quotient-gpt-5-6-sol-20260915.md:

  p=2d-1, h=2d-2,
  chi = m^p / b^d,
  psi = eta^p / b^h,
  z = m^2 eta / b^2,
  z^p = chi^2 psi,

and the canonical reduction of every degree-zero coefficient monomial to a
K[chi]-multiple of one residue representative after b is inverted.
"""

from math import gcd

COUNT = 0


def check(cond, msg):
    global COUNT
    if not cond:
        raise AssertionError(msg)
    COUNT += 1


def weight(exp_b, exp_m, exp_eta, d):
    p = 2 * d - 1
    h = 2 * d - 2
    return exp_b * p + exp_m * d + exp_eta * h


def one_degree(d):
    p = 2 * d - 1
    h = 2 * d - 2

    check(gcd(d, p) == 1, f"gcd(d,p), d={d}")
    check((2 * d) % p == 1, f"inverse of d mod p, d={d}")

    # chi = m^p b^{-d}
    check(weight(-d, p, 0, d) == 0, f"chi weight, d={d}")
    # psi = eta^p b^{-h}
    check(weight(-h, 0, p, d) == 0, f"psi weight, d={d}")
    # z = m^2 eta b^{-2}; this is the minimal nonnegative-m normalization
    # of eta because 2d+h=2p.
    check(weight(-2, 2, 1, d) == 0, f"z weight, d={d}")
    check((d * 2 + h) == 2 * p, f"eta residue identity, d={d}")

    # Exponent-vector form of z^p = chi^2 psi.
    lhs = (-2 * p, 2 * p, p)
    rhs = (-2 * d - h, 2 * p, p)
    check(lhs == rhs, f"z^p=chi^2 psi exponents, d={d}")

    # General homogeneous generator v of degree e.  Since d^{-1}=2 mod p,
    # n0 is the unique residue 0<=n0<p such that e+n0*d == 0 mod p.
    # Every degree-zero coefficient b^a m^n multiplying v has n=n0+k p,
    # hence differs from the canonical representative by chi^k.
    for e in range(0, 5 * p + 1):
        n0 = (-2 * e) % p
        check((e + n0 * d) % p == 0, f"residue solve d={d},e={e}")
        a0 = -(e + n0 * d) // p
        check(e + a0 * p + n0 * d == 0,
              f"canonical degree zero d={d},e={e}")
        for k in range(5):
            n = n0 + k * p
            a = a0 - k * d
            check(e + a * p + n * d == 0,
                  f"chi shift degree d={d},e={e},k={k}")
            # exponent difference from representative is exactly chi^k:
            check((a - a0, n - n0) == (-k * d, k * p),
                  f"chi shift exponents d={d},e={e},k={k}")


for d in range(3, 151):
    one_degree(d)

print(f"{COUNT} PASS, 0 FAIL")
