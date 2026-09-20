# Luna review: `[2,2,1,1]` constant-band Hermite cokernel

20 September 2026. **INDEPENDENT-PASS-WITH-SCOPE.** Review base:
`50cd171e07a0998f36b6d0c71d1b97f9ccca5188`.

Reviewed inputs:

```text
01-2211-constant-band-cokernel.md
  sha256 f026275b1eb6b795cf6ac0d459b01aa073e0ac3bd8a1636b1edd72e58dd4935d
check_2211_constant_band_cokernel.py
  sha256 0cd769e5e891968c88b48c46c4d46b57d500c080e7c8d086cefb92ec2b0404d0
```

The exact replay verifies the two order-six residual values, their nonzero
individual classes modulo `9p^3+13p^2-9p-1`, the nonzero difference, the
degree-one evaluation determinant, and the distinct resonant-value control.
The neighboring R24/R29 controls also replay. The repair added the individual
nonvanishing checks for both residuals; it does not alter the mathematical
scope.

The result is only a degree-zero cokernel obstruction for this literal
`q=3, ell=0, r=2, [2,2,1,1]` system. A degree-one order-six band interpolates
the two values, and the contacts are only `(6,6)`, below the full polar
budget. It therefore does not close the partition, q3, or JC2.

Replay:

```text
PYTHONDONTWRITEBYTECODE=1 python3 \
  research/r30-general-polar-rules/frontier-hermite-absorption-20260920/check_2211_constant_band_cokernel.py
```

Verdict: **PASS WITH SCOPE**; no further repair required.
