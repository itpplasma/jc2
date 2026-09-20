# Luna Max review: maximal-gap target-algebra normal form

20 September 2026. **PASS WITH SCOPE.** Frozen against
`main@4ee0aa709c1a1de45c0e796b7fb03a8e3d253d43` (the current `main` is a
descendant).

## Frozen inputs

Note SHA256:
`bb9be10167333169db6602636de3d5b0375ee0bd35e4ac5dd482e87d7b816100`

Checker SHA256:
`ccd70a9cf3f3efb2fb9bdb9ee283ce582924595bee25407c20282d7e277c1462`

Replay record SHA256:
`c04a7f06693578f659e2926a69cd162b04c82a032cca2693f7c0de5a8acae348`

Replay:

```text
PYTHONDONTWRITEBYTECODE=1 python3 \
  research/r30-general-polar-rules/frontier-semigroup-gap-20260920/\
  check_maximal_gap_pencil_algebra.py --output /tmp/maximal-gap-algebra.json
```

returns `PASS_SCOPED_ALGEBRA_ONLY` with 302 checks.

## Passed scope

Assume `P` and `Q` are algebraically independent, their top parts are
`P_top = H^r` and `Q_top = beta H^s`, and a monic target polynomial
`T = W(P,Q)` of degree `r` in the second target variable has a nonconstant
source-weight-zero top part `S`. Monicity gives the free
`C[U,T]`-basis `1,V,...,V^(r-1)`. Reduced pairs `(i,j)` with `0 <= j < r`
have distinct weights because `gcd(r,s)=1`, and every nonzero coefficient
`a(T)` has nonzero top part `a(S)`. Therefore the exact nonzero target-weight
spectrum is `D<r,s>`, and the weight-zero subalgebra is `C[T]`. A polynomial
target multiplier cannot fill a numerical-semigroup gap after the weight-zero
pencil has been obtained.

## Scope and first unsupported bridge

This is a conditional target-algebra theorem, not a source-extension result.
The proof does not produce the monic weight-zero `T` or its nonconstant top
part from an arbitrary hypothetical Keller source; those inputs remain at the
author-level scope of the maximal-gap packet. No global source obstruction,
noninvertible Keller pair, or JC2 conclusion follows.
