# Full module / higher-Fitting discriminator: scoped no-go

26 September 2026. Consumer: `W16_SCOPE_ASSEMBLY`. This packet tests whether
source-side exact-J derivation data currently supplies a restriction on the
unsaturated relative differential module that conflicts with the finite
invariant-germ control. It keeps one unchanged polynomial pair
`P,Q in S=C[x,y]`, `J_xy(P,Q)=kappa in C*`, `R=C[P,Q]`, `L=Frac(S)`, and
`A` the integral closure of this literal `R` in `L`. It retains `X=Spec(S)`
open in `Y=Spec(A)`, the complete actual missing-prime set, and every
retained source divisor. Kummer charts are only local quotient covers.

## Result

**Scoped no-go:** the available same-source differential data yields no
incompatibility with the explicit point ideals or joint source module. The
ordinary relative `Fitt_0` has already been computed exactly, including its
point correction, from the full chart Jacobian. For each admitted cyclic
quotient `(g_i,e_i)`,

```text
d_B T_i = (u_i^(e_i-1)) H_(g_i,e_i),
```

with the monomial ideal `H_(g_i,e_i)` determined by the invariant quotient
presentation. This corrects any attempt to recover point data from height-one
orders alone. The finite invariant-germ control `(g,e)=(2,3)`,
`F=c^4+4uc`, `G=c^6+6uc^3+6u^2`, has isolated common zero and exact
`J_(u,c)(F,G)=-48u^2`; its full presentation minors give
`d_B T=(u^2)`, in agreement with the formula. Thus this local exact-J and
finiteness control does not contradict the explicit `Fitt_0` ideal.

The global source derivations also provide a compatible object, not an
obstruction. For the actual normalization, the coefficient pairs of
combinations `a delta_P+b delta_Q` preserving `A` form

```text
G = A^2 intersect (intersection over all height-one p of Lambda_p),
```

where the exact inverse-Jacobian lattices `Lambda_p` are imposed at every
actual missing prime and are `A_p^2` on `X`. Normality gives this
codimension-one criterion, and `G` is realized as the finite `A`-module of
actual derivations of `A`. Its determinant divisor has the already reviewed
orders `e_i-1`; existence of this module imposes no contradiction. In
particular it does not put `(1,0)` or `(0,1)` in `G`, so it does not assert
that either exact-J derivation preserves `A`.

The joint numerator matrix remains list-dependent before saturation. For the
fixed finite generating list `b=(g_alpha)` of the reduced actual boundary
ideal and the common monic-derivative denominator `D_b`, its unsaturated
minors obey

```text
det N_(alpha,beta) = D_b^2 J_xy(g_alpha,g_beta)/kappa.
```

Adding the Leibniz rows for `P g_alpha,Q g_alpha` gives the exact identities
`I_r(N+) = I_r(N) + ... + D_b^r b^r` for `r=1,2`. On the actual source
open, `bS=S`, hence `I_r(N+)S=D_b^r S`; saturation recovers
`D_b^r S intersect A`, and zeros of `D_b` on retained source divisors are
allowed. This preserves the full unsaturated module data but supplies no
source-independent rank defect or conflict with the finite control.

## Scope and next discriminator

This is a no-go for the proposed discriminator from the currently reviewed
`Fitt_0`, derivation-lattice, and common-denominator identities; it does not
claim that higher Fittings or the full relative differential module are
unrestricted. No independent same-source restriction on those higher
invariants has been derived here. To reopen this route, specify a restriction
on a higher Fitting or on the unsaturated joint source module that is forced
by the unchanged polynomial Keller source (including literal membership in
`A`, all actual boundary primes and retained zeros), then test that exact
restriction against the finite `(2,3)` invariant-germ control and the
identities above. Saturation cannot be used to infer erased point data.

No source-to-cover or `q=1`-to-`q>1` transfer is made; the source conditions,
complete `P,Q` arrays and exact nonzero Jacobian are unchanged. This packet
adds no chart admission claim, source construction, W16 exclusion, or status
promotion.

Evidence used: `research/jobs/W16_REFILL/interior-cancellation-obstruction/two-derivation-fitt-saturation/astra-xhigh-20260926T013522Z/result.md`;
`research/jobs/W16/normalization-exact-j-defect/derivation-boundary-lattice/result.md`;
`research/jobs/W16/normalization-exact-j-defect/source-open-ideal-20260925/result.md`;
`research/jobs/W16/normalization-exact-j-defect/ramification-fitting-ideal/children/uniform-quotient-fitt-20260925/result.md`;
`research/jobs/W16/strategy-astra-max-20260925/continuation-c1feaf2/children/finite-quotient-germ/result.md`.
