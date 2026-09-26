# Correction: the solved `R2` formula retains no `lambda` factor

25 September 2026. This addendum corrects only the solved `R2` expression in
`continuation-r2-j2-20260925/result.md`. It does not change the raw `R2` or
`J2` coefficient extractions, and it supplies no membership or full-array
verdict.

## Corrected solution and exact check

Keep the convention `lambda*A0^k=B0^h`, `A1/A0=p/x^2`, and
`B1/B0=q/x^2`. Solving the already displayed `z^2` power row gives

```text
B2 = (k/h)*(B0/A0)*A2
     + B0/(h*x^4)*(binom(k,2)*p^2 - binom(h,2)*q^2).
```

There is no `lambda` in the bracket: both appearances of `lambda` in the
`A`-terms cancel using `lambda*A0^k=B0^h`.

An exact non-unit specialization isolates the error. Set `d=4`, `h=2`, `k=5`,
`p=8`, `q=20`, `alpha=2`, `beta=3`, hence `lambda=9/32`; take
`A0=2*x^16*(x^2-1)^4`, `B0=3*x^40*(x^2-1)^10`, `A2=0`, and the frozen
`A1,B1`. Then `lambda*A0^5=B0^2`. The corrected solution is
`B2=120*B0/x^4`, and exact substitution in the `z^2` row gives zero. The
previous printed expression gives `B2=-110*B0/x^4`; its `R2` residual is

```text
-4140*x^76*(x-1)^20*(x+1)^20,
```

which is nonzero. `verify_r2_scalar_correction.py` reproduces both results over
the rationals.

## Effect on the preceding review

The raw coefficient-extraction verifier remains valid for its stated check:
it expands the `z^2` coefficient of `R` and the `z^2` coefficient of `J`, but
does not verify the displayed solved expression for `B2`. The `J2` formula is
unaffected. The solved `R2` formula and the independent review's algebraic
confirmation of that formula are valid as printed only when `lambda=1`; the
general-scalar claim requires this correction and fresh independent review.
The correction proves no same-array existence or exclusion, membership result,
endpoint solve, source admission, or W16 conclusion.
