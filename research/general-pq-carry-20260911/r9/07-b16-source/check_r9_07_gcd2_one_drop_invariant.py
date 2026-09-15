#!/usr/bin/env python3
"""Correct fixed-invariant test for the R9-07 gcd-two one-drop boundary.

This imports the sparse exact reconstruction oracle but DOES NOT impose
c=-3b after the u=1 orbit normalization.  Instead it compares the unique
chi=m^2 forced by the top residual with the actual invariant
psi=c^p/b^(p-1).

Finite d samples are controls only.
"""

from fractions import Fraction
import time

from check_r9_07_gcd2_one_drop_sparse import Quad, reconstruct


def qpow(x, n):
    r = Quad(1, 0, x.s)
    y = x
    while n:
        if n & 1:
            r = r * y
        y = y * y
        n //= 2
    return r


def main():
    started = time.monotonic()
    for d in (5, 7, 9, 11, 13):
        s = Fraction(d, 3)
        zero = Quad(0, 0, s)
        one = Quad(1, 0, s)
        theta = Quad(0, 1, s)

        # u=1.  By parity/weights, b=B*m, c=C and S_(2d)=K*m^2+T.
        b0, c0, T = reconstruct(d, zero)
        B, C, S1 = reconstruct(d, one)
        assert b0.iszero()
        K = S1 - T
        assert not B.iszero(), (d, "B=0")
        assert not C.iszero(), (d, "C=0")
        assert not K.iszero(), (d, "K=0")

        chi_res = -T / K

        p = 2*d - 1
        # For lambda=1/[4(1-2 theta)], the paired source root is
        # xi=(d-theta)/(2p).  Conjugation theta -> -theta covers the
        # other leading/source branch.
        xi = (d - theta) / (2*p)
        psi0 = qpow(Quad(-3, 0, s), p) * xi * xi

        delta = qpow(C, p) - psi0 * qpow(B, p-1) * qpow(chi_res, d-1)
        assert not delta.iszero(), (d, "fixed invariant unexpectedly met")
        print(f"d={d}: PASS; chi_res={chi_res}; delta={delta}")

    elapsed = time.monotonic() - started
    assert elapsed < 10.0, elapsed
    print(f"PASS: corrected fixed-invariant finite controls; elapsed={elapsed:.3f}s")


if __name__ == "__main__":
    main()
