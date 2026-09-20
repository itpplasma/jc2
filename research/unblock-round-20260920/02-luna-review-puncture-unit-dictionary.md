# Luna Max review: puncture/unit dictionary

Reviewer: Luna Max, 20 September 2026. Frozen base:
`7a5a5880411b27b96b519aeb81dd7828625569af`.

Reviewed packet and exact controls:

- packet `research/unblock-round-20260920/packets/P-S12-unit-fibre.md`
  (SHA-256 `96ef8b636203f647de071a9c3c0cceea1ca7b72914df2a31355b5f76e78f5b21`);
- mate/submersion control `P-S12-unit-fibre-mate.py`
  (SHA-256 `8e2e9018710008937aa549b53a2db3ffe185605c369fd8e9f2824be88a7f6c18`);
- restriction-degree control `P-S12-unit-fibre-deg.py`
  (SHA-256 `031a5942e4321d4f4ffccf209ba76e50f9f59a03d1262c91e48a1f24149840f9`);
- exact-plane-curve control `P-S12-unit-fibre-hyperell.py`
  (SHA-256 `38bd0fe2768318384a6534bf3438eb9f79ad57ba0bd031931289427bbcf21c40`).

## Verdict

**PASS WITH SCOPE.** The puncture/unit dictionary, the one-puncture
consequence, the Keller fibre degree identity at the stated imported Chau
hypothesis, and the unit-power Euler no-go are correct. The packet's main
target—excluding every irreducible Keller fibre carrying a unit power—remains
open. The graph promotion is limited to the dictionary and its scoped
one-puncture/unit-power consequences.

## Independent reconstruction

For a smooth affine curve `C = Cbar minus {p_i}`, a regular unit has divisor
supported on the punctures and degree zero. The divisor map therefore has
kernel `C*` and image the kernel of

    Div_0(punctures) -> Pic^0(Cbar).

This proves the unit dictionary, the one-puncture constant-unit result, and
the rational-curve rank `n-1` statement. It requires no Keller hypothesis.

For a Keller fibre component, `Q` extends to the smooth completion and is
unramified on the affine curve. Riemann--Hurwitz then gives

    deg(Q|C) = chi(C) + (finite-valued puncture ramification).

For every target line `P=c`, the nonproper set has no vertical component under
the recorded Chau parametrization, so a generic target value on the line has
`mu` affine preimages. Summing the component degrees gives the stated
restriction-degree identity at every `c`, including the irreducible
consequence `deg(Q|C)=mu`. The non-Keller `F_m=(x,xy^m+y)` controls fail
exactly at the vertical nonproper line, confirming where the Keller input is
used.

If `Q|C=z^d` for a nonconstant unit, then `dq=d z^(d-1) dz` and the Keller
condition forces `dz` to be nonzero on the affine curve. Applying
Riemann--Hurwitz to `z` shows that the displayed `(FIB)/(ESC)` equality is
equivalent to the same Riemann--Hurwitz identity for `z`; it supplies no
additional contradiction. The only surviving numerical statement is the
restriction-degree relation `mu=d*deg(z)`.

The `P0=x^2 y+x` control is also sound: it is a global submersion, its
nonzero fibres are irreducible `C*` curves carrying the unit `x`, and the
two-prime valuation argument rules out a polynomial Jacobian mate. The
hyperelliptic family controls verify exactness and expose a critical point of
the proposed plane polynomial, so they are not Keller fibres.

## Exact controls

All three scripts exit zero. The mate solver finds no polynomial mate for
`P0` through degree 14, recovers the positive automorphism controls and the
kernel sanity branch, and rejects the right-equivalent mutation. The degree
script passes the Keller/non-Keller value controls and exposes the expected
vertical-line failures. The hyperelliptic script verifies the resultant and
identity checks for genera 1 through 5 and rejects submersion at the explicit
critical point.

## Boundaries and first unresolved ancestor

Do not promote the unit-power target to a universal exclusion. The target
`an irreducible Keller fibre cannot carry a nonconstant unit z with Q=z^d`
remains open; the packet explicitly shows why the Euler package cannot prove
it. The proposed `n_0=0` stratum is only conditional on the old singular-point
escape formula and the scoped E2 hypothesis. The imported Chau statement is
used at repository scope and was not independently re-read here. This packet
does not supply a source-uniform D0 closure or JC2 proof.

Promotion: **INDEPENDENT-PASS-WITH-SCOPE** for
`UNBLOCK_20260920_PUNCTURE_UNIT_DICTIONARY`, restricted to L1, L2/L3 at the
recorded Chau scope, L4/L5, and the named exact controls.
