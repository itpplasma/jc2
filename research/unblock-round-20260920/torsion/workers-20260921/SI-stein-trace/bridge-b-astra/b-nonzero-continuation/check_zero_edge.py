#!/usr/bin/env python3
"""Exact Q arithmetic for the signed zero-edge elimination, not cover realization."""

from fractions import Fraction as Q
from math import gcd
import platform


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def det(v, w):
    return v[0] * w[1] - v[1] * w[0]


def main():
    eliminations = contradictions = 0
    for A in range(2, 16):
        for C in range(A + 1, 18):
            if gcd(A, C) != 1:
                continue
            P, L0 = A * C, A + C
            k = P - L0
            assert k >= 1
            assert 4 * P <= L0 * L0
            for N in divisors(k):
                p = k // N + 1
                assert p >= 2 and N * (p - 1) == k
                for m in range(2, 10):
                    for L in (L0, L0 + 1, L0 + 4):
                        Delta = m * L + p - 1
                        for epsilon in (-1, 1):
                            # Main H in the (lambda,ell_K) basis.
                            H = (-P, epsilon)
                            assert det((0, -1), H) == -P
                            for u in range(4):
                                rhs = P * (1 - 2 * u) + epsilon * k
                                if u:
                                    assert rhs <= -L0 < 0
                                elif epsilon == -1:
                                    assert Q(L0, L) <= 1
                                    assert m * (P + N) > 1
                                else:
                                    assert P - N >= L0
                                    assert m * (P - N) * L >= 2 * L0 * L0
                                    assert 2 * P - L0 < 2 * L0 * L0
                                contradictions += 1
                                for Csum in (Q(0), Q(1, 3), Q(2), Q(7, 2)):
                                    # Solve the actual collar equation for nu;
                                    # substitute into the separate degree partition.
                                    nu = m * (P - epsilon * N) - P * Csum
                                    partition_residual = (
                                        nu * Delta / P - m * (p - 2 * u)
                                        + (p - 1) * Csum
                                    )
                                    eliminated_residual = nu * L - rhs
                                    assert partition_residual == Q(m, P) * eliminated_residual
                                    eliminations += 1

    # A scalar row which would admit positive-torus equality if the common
    # collar equation were omitted: P=6,L0=L=5,N=1,p=2,nu=1,m=7,u=0.
    # The derived equality alone holds; the actual collar requires nu=49.
    P, L0, L, N, p, nu, m, u, epsilon = 6, 5, 5, 1, 2, 1, 7, 0, -1
    assert nu * L == P + epsilon * (P - L0)
    assert nu != m * (P - epsilon * N)

    # Mutations of signs and the same retained companion term.
    P, L, N, p, m, u, epsilon, Csum = 15, 11, 7, 2, 3, 1, 1, Q(2, 3)
    k = P - 8
    assert N * (p - 1) == k
    Delta = m * L + p - 1
    nu = m * (P - epsilon * N) - P * Csum
    residual = nu * Delta / P - m * (p - 2 * u) + (p - 1) * Csum
    expected = Q(m, P) * (nu * L - P * (1 - 2 * u) - epsilon * k)
    assert residual == expected
    assert residual - (p - 1) * Csum != expected  # Omit retained term in partition.
    wrong_nu = m * (P - epsilon * N)               # Omit it only in collar.
    wrong_residual = wrong_nu * Delta / P - m * (p - 2 * u) + (p - 1) * Csum
    wrong_expected = Q(m, P) * (wrong_nu * L - P * (1 - 2 * u) - epsilon * k)
    assert wrong_residual != wrong_expected
    assert det((0, -1), (P, epsilon)) != -P         # Reverse fibre coefficient.
    wrong_epsilon_rhs = P * (1 - 2 * u) - epsilon * k
    assert residual != Q(m, P) * (nu * L - wrong_epsilon_rhs)

    # A solid zero edge forces N(B+1)=1, hence exactly N=1 and B=0.
    solid_rows = 0
    for N in range(1, 41):
        for B in range(-40, 41):
            if N * (B + 1) == 1:
                assert (N, B) == (1, 0)
            solid_rows += 1

    print(f"Python {platform.python_version()}; exact standard-library Fraction arithmetic")
    print("Scalar range: 2<=A<=15, A<C<=17, gcd(A,C)=1; N divides AC-A-C;")
    print("2<=m<=9; L in {A+C,A+C+1,A+C+4}; both epsilon signs; 0<=u<=3")
    print(f"Common-collar/partition elimination rows: {eliminations}")
    print(f"Sign and contradiction rows: {contradictions}")
    print(f"Solid-zero-edge scalar rows: {solid_rows}")
    print("Negative controls: separated positive-torus equality rejected by actual collar;")
    print("four retained-term/sign mutations rejected")
    print("PASS: signed elimination and both epsilon contradictions")
    print("NON-CLAIM: no finite action, target polynomial, source cap, or topology is certified")


if __name__ == "__main__":
    main()
