# Singleton canonical-class route: scoped no-go

26 September 2026. Consumer `W16_SCOPE_ASSEMBLY`.

**Disposition: no-go for class-only exclusion; source-specific support question remains blocked.**

I checked the exact existing capsule and its frozen independent Astra review. For an actual singleton source the divisor ledger gives

```text
Cl(Y)=Z[M],   [C0]=q[M],   [K_Y]=(e-1)[M].
```

Thus class primitivity selects `q=1,e=2` only if one independently proves that both `[C0]` and `[K_Y]` are primitive positive generators. The identities themselves do not prove either primitivity. In particular, `q=1,e>=3` remains compatible with the class ledger.

The exact family (3)–(8) of `../single-prime-chart-class/astra-xhigh-20260926T013522Z/result.md` is the uniform hostile test. For every `n>=4`, it has a smooth affine finite normalization with one boundary prime, `q=1`, `e=n-1`, and `[K_Y]=(n-2)[M]`. Its full different has support `(n-2)M+H`, where `H` is a nonempty interior divisor with `[H]=0`. The family therefore shows why divisor-class data cannot detect the interior ramification support. It is not a Keller source: the unchanged pair `P=y, Q=x^n y+x` has `J=-(n*x^(n-1)*y+1)`, not a nonzero constant. This explicit failure is essential; it prevents using the family as a counterexample to the source theorem.

The original-source condition `J(P,Q)=kappa in C*` does force the different to have no support on the source plane `X`. With singleton complement `M`, it therefore forces `div_Y(dP wedge dQ)=(e-1)M`. That says the different is supported solely on `M`, but class data only records its class and cannot rule out this divisor. The missing implication is a Keller-specific obstruction to sole-boundary support for `q=1,e>=3`, or a direct source argument making `[K_Y]` primitive when `[C0]` is primitive. No such implication follows from the checked evidence.

The existing exact-array continuation also does not close this branch: for `n=e+1>=4`, it retains every coefficient in both literal membership lists and the full constant-J equations on one pair, but does not uniformly eliminate them. A finite prefix, a different pair, or the above nonconstant-J family would not be a falsifier.

## Next falsifier

On one unchanged polynomial pair `P,Q in C[x,y]` with exact nonzero constant Jacobian and one actually admitted singleton chart, either prove uniform incompatibility of the complete same-array membership, endpoint, and Jacobian equations for all `q=1,e>=3` profiles, or exhibit a complete compatible actual-source array. Preserve all actual missing primes and the source field. A proposed class-only proof must explain how it distinguishes the full family above despite `[H]=0`.

## Evidence and review status

- Exact prior result: `continuation-codex-luna-20260926/result.md`.
- Uniform hostile family and frozen independent review: `astra-xhigh-20260926T013522Z/result.md` and `astra-xhigh-20260926T013522Z/review-astra-xhigh/review.md`.
- This is a scoped no-go report, not a new decisive theorem. It has no fresh independent Luna certification and makes no promotion claim.
