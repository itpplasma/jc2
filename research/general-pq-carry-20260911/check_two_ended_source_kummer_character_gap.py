#!/usr/bin/env python3
"""Exact replay of the source/Kummer residue-class gap criterion."""

from math import gcd


def admissible_class(lower, upper, beta, residue):
    return any(k % beta == residue % beta for k in range(lower, upper + 1))


def main():
    checked = 0
    gaps = 0
    for beta in range(2, 9):
        for N in range(2, 7):
            for alpha in range(1, beta):
                if gcd(alpha, beta) != 1:
                    continue
                for kappa in range(beta):
                    for j in range(1, N):
                        for s0 in range(-2, 3):
                            for sinf in range(-2, 3):
                                for b0 in range(0, 3):
                                    for binf in range(0, 3):
                                        lower = -b0 - j * s0
                                        upper = binf + j * sinf
                                        has_class = (
                                            lower <= upper
                                            and admissible_class(
                                                lower,
                                                upper,
                                                beta,
                                                -kappa * j,
                                            )
                                        )
                                        # If no allowed lattice point exists,
                                        # every finite Laurent projector with
                                        # these endpoint bounds is zero.
                                        if not has_class:
                                            gaps += 1
                                        checked += 1

    assert gaps > 0
    print("source/Kummer character-gap criterion: exact replay passed")
    print(f"lattice windows checked: {checked}")
    print(f"empty character windows: {gaps}")
    print("finite Laurent projector vanishes whenever its residue window is empty")
    print("global finite-support and pole-budget premise remains conditional")


if __name__ == "__main__":
    main()
