# Independent Luna Low audit: root incidence

**Verdict: PASS WITH SCOPE.** The rootwise coefficient calculation and its
conditional one-line trigger are correct. This audit establishes no trigger on
the degree-at-least-two/degree-at-least-two residual. The packet applies at a
root only when `rho` is nonconstant; the upstream terminal profile permits
constant `rho`, in which case there is no root and this argument says nothing.

## Freeze and inputs

The candidate SHA-256 is
`62919fe037a9aef4fabad2e6361c31c3bf78bc58a49d2bbe5b45b75d723c57ce`, as
recorded in `freeze.json`. All seven listed input hashes, including the
Gwoździewicz PDF, match the freeze manifest. The recorded base is
`f6d2a1a5e06aa30465aa9f8e92e60f89f881f294`. The candidate is reviewed as the
frozen result; unrelated worktree changes were left untouched.

## Independent calculation

Write the actual source Jacobian as `P_X Q_Y-P_Y Q_X=kappa`, and expand
`P(a+x,Y)=sum U_i(Y)x^i`, `Q(a+x,Y)=sum V_i(Y)x^i`. Differentiating these
arrays in `X` and `Y`, the coefficient of `x^n` is

```text
sum_(i=0)^n ((i+1) U_(i+1) V'_(n-i)
             -(n-i+1) U'_i V_(n-i+1)) = kappa * [n=0].
```

For `n=0` this is precisely `U_1 V'_0-U'_0 V_1=kappa`. Thus constant
restriction is impossible. It does not imply either restricted coordinate is
affine: it only ties the first normal coefficients to the derivatives of the
restrictions.

At a root `a` of multiplicity `m` of a nonconstant `rho`, the coefficient of
`Y^p` in `U_i` is `alpha [x^i]rho(a+x)^h`, and the coefficient of `Y^s` in
`V_i` is `gamma [x^i]rho(a+x)^k`. These vanish respectively for `i<hm` and
`i<km`, and are nonzero at `hm` and `km`. This is a vanishing statement for
the top-in-`Y` coefficients, not for every positive-degree coefficient of
`U_0,V_0`; therefore it gives degree drops from `p,s`, not constancy.

The stated coefficient tests are exact: both restrictions are constant iff
all positive powers vanish in both; both have degree at most one iff all
powers `Y^j`, `j>=2`, vanish in both. Under the latter condition (or if one
coordinate alone has degree exactly one), the restriction is a nonconstant
affine map and is injective. Nonconstancy follows from the `n=0` Jacobian
identity. The primary source PDF, Theorem 1.1, has precisely the needed
hypotheses: an algebraically closed characteristic-zero field, a polynomial
map of the affine plane with nonzero constant Jacobian, and injectivity on an
actual affine source line. It concludes that the map is a polynomial
automorphism.

If the same pair is admitted in the stated `q=2,e=1,beta=w^2` chart, its two
outputs lie in `T=C[u,c]`. Automorphy then expresses the source coordinate
`X` polynomially in the outputs, so its pullback `w^2=u^-2` would belong to
`C[u,c]`, which is impossible. This last contradiction is conditional on that
same actual chart admission. No source/cover field identification is needed.

For the displayed chart rows, substituting `q=2`, `n=3`, and `beta=w^2` in
the source-image membership formula gives exactly
`sum binom(j,ell) f_j(w^2)(-w^2)^(j-ell)w^(3(D-j))`; thus the residual rows
are correctly specialized for the same source coefficients.

## Scope boundary

When `rho` is nonconstant, every root specialization outside the listed
injective cases has `deg U_0>=2` and `deg V_0>=2`. It remains open whether the
full arrays, all exact Jacobian equations, and the q=2 membership rows exclude
that residual or force a degree-one coordinate at some root. A vanishing top
coefficient at a root is not evidence of constancy.

The upstream source-degree result also allows `rho` constant. Such a profile
has no root; the present rootwise calculation neither treats nor excludes it.
The candidate's statements beginning with “Fix any root” are valid
conditionals, but should not be read as asserting a root exists for every
terminal profile. No chart admission, universal source coverage, W16 result,
or JC2 conclusion follows here.
