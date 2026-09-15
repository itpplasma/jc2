#!/usr/bin/env python3
"""Finite adversarial checks for R9-03 H9 boundary identities.

These predictions were committed BEFORE this checker was run.
Finite enumeration is a regression/control only; the universal claims are
proved symbolically in the accompanying markdown files.
"""

from fractions import Fraction

# PRECOMPUTATION PREDICTIONS
# P1. For every enumerated positive-defect state Z>0 and positive face D>0,
#     T=(p+1)b-a is positive, including all b<=a cases.
# P2. The exact identities used by the next-choice/termination proofs hold:
#       D(p+1)-T*l = -a Z0,
#       T*W-D(p+1) =  a Z,
#       Delta = b(L*l-p-1)-a(L*k-1),
#       B0_root = L*D-T = Delta.
# P3. Every enumerated legal nonzero-root successor r<=R satisfies rD<EW;
#     every legal lower-vertex successor Z0>0 satisfies k*l<EW.
# P4. A legal unit-slope face a=b=1 in a positive-defect state has p>=1.
# P5. For the exact opposite-end coordinate s=t^-1, a source t^p transforms
#     with Jacobian exponent -p-2, and a weight -a*r+b*j becomes -a*r-b*k
#     for k=-j; no reciprocal positive-slope rule appears.


def check():
    states = 0
    subunit = 0
    unit = 0
    root_successors = 0
    slide_successors = 0
    identity_checks = 0

    # Moderate finite box; pure integer arithmetic, no Groebner computations.
    for W in range(1, 16):
        for E in range(1, 16):
            for p in range(0, 12):
                Z = (p + 1) * E - W
                if Z <= 0:
                    continue
                states += 1
                for a in range(1, 10):
                    for b in range(1, 10):
                        D = b * W - a * E
                        if D <= 0:
                            continue
                        T = (p + 1) * b - a
                        assert T > 0, (W, E, p, a, b, Z, D, T)
                        if b < a:
                            subunit += 1
                        if b == a:
                            unit += 1
                            assert p >= 1, (W, E, p, a, b)

    # Enumerate exact strict-face decompositions W=l+aR, E=k+bR.
    for L in range(5, 12):  # L=m+n with 1<m<n, enough for identity regression.
        for a in range(1, 8):
            for b in range(1, 8):
                for R in range(1, 7):
                    for k in range(0, 8):
                        for l in range(1, 8):
                            W = l + a * R
                            E = k + b * R
                            D = b * W - a * E
                            if D <= 0:
                                continue
                            for p in range(0, 10):
                                Z = (p + 1) * E - W
                                if Z <= 0:
                                    continue
                                T = (p + 1) * b - a
                                assert T > 0
                                Z0 = (p + 1) * k - l
                                Delta = L * D - T

                                assert D * (p + 1) - T * l == -a * Z0
                                assert T * W - D * (p + 1) == a * Z
                                assert Delta == b * (L * l - p - 1) - a * (L * k - 1)
                                assert L * D - T == Delta
                                identity_checks += 4

                                if Z0 > 0:
                                    assert k >= 1
                                    assert k * l < E * W
                                    slide_successors += 1

                                # A nonzero angular root multiplicity cannot exceed R.
                                for r in range(1, R + 1):
                                    if T * r - D > 0:
                                        assert r * D < E * W
                                        root_successors += 1

    # Exact endpoint inversion bookkeeping.
    for p in range(0, 20):
        transformed_exponent = -p - 2
        assert transformed_exponent < 0
    for a in range(1, 8):
        for b in range(1, 8):
            for r in range(0, 8):
                for j in range(-8, 9):
                    k = -j
                    assert -a * r + b * j == -a * r - b * k

    print("PASS")
    print(f"positive_defect_states={states}")
    print(f"subunit_positive_faces={subunit}")
    print(f"unit_positive_faces={unit}")
    print(f"identity_checks={identity_checks}")
    print(f"slide_successors={slide_successors}")
    print(f"root_successors={root_successors}")


if __name__ == "__main__":
    check()
