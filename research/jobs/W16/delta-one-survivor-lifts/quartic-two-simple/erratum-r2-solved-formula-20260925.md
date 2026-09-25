# Erratum: [4,1,1] solved R2 formula

This package-level note supersedes only the general-scalar solved `B2` formula
in `continuation-r2-j2-20260925/result.md`. Its printed bracket incorrectly
included `lambda*binom(k,2)*p^2`. Under `lambda*A0^k=B0^h`, the correct formula
has no `lambda` in that bracket:

```text
B2 = (k/h)*(B0/A0)*A2
     + B0/(h*x^4)*(binom(k,2)*p^2 - binom(h,2)*q^2).
```

The correction packet
`correction-r2-solved-formula-20260925/result.md` has a fresh Luna Max
**PASS** review at
`correction-r2-solved-formula-20260925/review-independent-luna-max-20260925/`.
Its exact non-unit example uses `lambda=9/32`: corrected `B2` gives zero
`R2` residual, while the superseded formula gives
`-4140*x^76*(x-1)^20*(x+1)^20`.

The old raw `z^2` coefficient extraction for `R2` and `J2`, and the displayed
`J2` weights and right side, remain valid. The earlier review's endorsement
of the general solved `B2` formula is superseded only on the arbitrary-lambda
claim; retain it as historical evidence for its independent raw-row/J2 audit.
The normalized `lambda=1` sample is unaffected. This correction establishes
no membership, full-array, endpoint, source-admission, or W16 conclusion.
