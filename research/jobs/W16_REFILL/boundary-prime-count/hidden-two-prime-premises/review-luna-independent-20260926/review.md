# Independent review: actual q=2, e=1 prime-count adapter

26 September 2026. **PASS WITH SCOPE.** I reconstructed the frozen result at
base `7807689016905cba70efca78805f1d2d36465573` and checked its three main
bridges against the frozen q>1 chart result and review, the actual-normalization
ramification continuation and review, and the actual-overlap scope review.
The frozen result hash matches `e1708446818578a14a5c0689d4580986deb93ae99d9c5413c8e4c2502413acd3`.
The cited q>1 chart and ramification-continuation hashes also match their
freeze entries.

## Reconstruction

Assume one and the same hypothetical Keller source has an actually admitted
missing prime `D` with chart parameters `q_D=2,e_D=1`. Its target image
`Gamma` is a curve because the normalization map is finite and `D` has
codimension one. Let `h` define `Gamma` in `Spec(R)`. Algebraic independence
of `P,Q` makes `h(P,Q)` a nonconstant polynomial. Its zero locus in the
source plane therefore contains an irreducible curve `C_0`.

The source map `X -> Spec(R)` is etale by the nonzero constant Jacobian,
hence quasi-finite. Every source-curve component in this zero locus maps
into `Gamma` and cannot map to a point, since a positive-dimensional curve
in a fiber contradicts quasi-finiteness. Its closure in the finite
normalization `Y` is a height-one prime `C` over `Gamma`, and `C != D`
since `C_0` is contained in the source open while `D` is missing. At the
generic point of `C`, the map is etale, so its ramification index is one.
The degree formula for the finite extension of target DVRs is

```text
mu = sum_(E over Gamma) e(E/Gamma) f(E/Gamma).
```

Both `D` and `C` occur in this sum and have positive integral residue degrees.
Thus `mu >= e(D/Gamma) f(D/Gamma) + f(C/Gamma) >= 2`. This retains every
other prime and makes no residue-degree-one assumption.

For the chart at `D`, the reviewed q>1 adapter distinguishes the source and
Kummer-cover fields and identifies the exponent in
`Jac_(u,c)(A_D,B_D)=-q_D*kappa*u^(e_D-1)` with the different exponent at the
original normalizer prime. In characteristic zero the residue extension of
the corresponding DVRs is separable, so the different exponent is
`e(D/Gamma)-1`. Hence the chart's `e_D=1` gives actual index one. At q=2
the separately recorded stabilizer condition also yields trivial stabilizer,
but that is not needed for this conclusion or the degree sum.

Since `mu>1`, the independently reviewed normalization argument forces a
ramified height-one prime of `Y`. The Keller source open is etale, so that
prime is missing. It cannot be `D`, which has actual index one; it is a
distinct actual missing prime `D'`. This proves the claimed prime-count
narrowing under the stated admission premise.

## Verdict and scope

**VERDICT: PASS WITH SCOPE.** No invalid bridge found. The result proves a
distinct actual ramified missing prime only conditional on the same source
actually admitting the q=2,e=1 chart. Neither the parameter cell nor a
Kummer deck orbit supplies that premise. No chart admission, source-wide
coverage, W16 promotion, or JC2 conclusion follows.

**First invalid bridge:** none within the frozen conditional scope.

**Evidence:** frozen q>1 source/chart adapter and its independent review;
frozen actual-normalization ramification continuation and its independent
review; frozen actual-overlap review for the source/cover distinction.

**Non-claims:** no second chart is fabricated; no Kummer extension is
identified with `Frac(S)`; no residue degree is set to one; the distinct
prime is obtained in the actual finite normalization.
