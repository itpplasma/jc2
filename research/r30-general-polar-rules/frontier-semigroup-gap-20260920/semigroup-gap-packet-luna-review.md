# Luna Max review: semigroup-gap packet 01--05

20 September 2026. **PASS WITH SCOPE.** This review was frozen against
`main@53c0be089630d18c41a9f323cb5087ee2c2ecb3a`; the current main is a
descendant and the packet inputs are unchanged.

## Frozen inputs

```text
01 083eb4155f56642436bd79262000f91774321b1b2f0dabcf194dd12d408a9b48
02 efde15d573ceaaa47f73399ec14c278d9410a5b978e6d3826ab0d8ffa21aa7f1
03 e434c1495f5a5c6239dee69e47da224fa8e6ff6d518b075ce08ec95d670e964b6
04 7a2f35f7f0d0514eb841c84928397cfe8c7778f4d22c3696f0088d9778835bf3
05 44e793d1c4532abe5cf96d34e8c648bc2a2977c20c7892ce71c587bd1ed55f29
checker ccd70a9cf3f3efb2fb9bdb9ee283ce582924595bee25407c20282d7e277c1462
replay c04a7f06693578f659e2926a69cd162b04c82a032cca2693f7c0de5a8acae348
```

Replay:

```text
PYTHONDONTWRITEBYTECODE=1 python3 \
  research/r30-general-polar-rules/frontier-semigroup-gap-20260920/\
  check_maximal_gap_pencil_algebra.py
```

returns `PASS_SCOPED_ALGEBRA_ONLY` with 302 checks. The checker is an
algebraic control, not a replay of the singularity-theory arguments.

## Reviewed scopes

### Notes 01--03

Under the stated primitive, nonmonomial, coprime signed-face and maximal-gap
hypotheses, the arbitrary polynomial-multiplier identity, source-line
normalization, finite target cancellations, and the construction of the
weight-zero pencil with two rational nodal fibres are coherent. The review
checks the marked source-line value and retains the all-fibre/nonproper
component requirements stated by note 03.

### Note 04

Conditionally on the named Milnor/Picard--Lefschetz, grouped vanishing-cycle,
tensor-Seifert, and cotangent-threshold inputs, the morsification and Seifert
calculation give `1/r + 1/s > 1/2`; the surviving primitive pairs are
`(2,2k+1)`, `(3,4)`, and `(3,5)`, up to interchange. This is a scoped
singularity-theory implication, not a source-realization theorem.

### Note 05

In the `r=2`, odd-`s` sector, the Chebyshev factorization and legal target
normalizations yield the stated `V^2 - T_s(U)` target pencil and the explicit
source-line normalization. This remains target-only and does not extend the
line map to a Keller pair.

## First unsupported bridge and non-claims

The packet does not prove that an arbitrary minimal Keller source supplies the
primitive maximal-gap signed face, the monic target pencil, the required source
line, or the full same-source constant-Jacobian realization. The remaining
obstruction is a global polynomial source-extension theorem for the A-series,
E6, and E8 target pencils (and coverage of all other source strata). No
unrestricted JC2 conclusion follows, and no target pencil alone is a
counterexample or a proof of noninvertibility.
