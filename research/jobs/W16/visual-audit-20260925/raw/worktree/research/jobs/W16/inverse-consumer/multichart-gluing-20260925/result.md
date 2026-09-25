# What simultaneous chart membership gives

25 September 2026. Cross-component algebra audit for the reviewed common
source frame and Kummer normalization. The conclusion is a precise
normalization-ring identity and its limit; it does not close W16.

## Theorem: the all-chart intersection is the ordinary source-field normalization

Let an actual hypothetical plane Keller pair have literal rings
`R=C[P,Q] subset S=C[x,y]`, source field `K=Frac(S)`, and nonempty finite
set of actual missing primes `M_i`. Let `A` be the integral closure of `R`
in `K`, and let `E=K(z)` be the common Kummer field from the reviewed
common-frame theorem, with `z^L=x`, `L=lcm(q_i)`. Write `B` for the integral
closure of `A` in `E`; `Yhat=Spec(B)` is the normalization of the actual
normalizer in `E`.

Use the common source embedding `S -> C[z,y]` (`x=z^L`). For each actual
prime, embed its admitted chart ring as
`T_i=C[t_i,c_i] subset E`, where `t_i=z^(-1)` and
`c_i=z^((L/q_i)n_i)*y+beta_i(z^(L/q_i))`. Then, as subrings of `K`,

```text
A = S intersect (intersection over all actual i of (K intersect T_i)).   (1)
```

In words: a source polynomial belongs to the actual normalization of `R`
exactly when it is regular on the source open and on every admitted chart
for every actual missing prime. This is a genuine all-component gluing
criterion. It preserves the literal `R`, all prime labels, and `K` versus
`E`; for `q_i>1`, the intersection `K intersect T_i` is essential.

### Proof

The reviewed common-frame result covers `Yhat` by the source open
`Xhat=Spec C[z,y]` and the deck translates of the chart opens
`U_i=Spec T_i`, over every actual `M_i`. Let `h in S subset K`. If
`h in T_i` for every `i`, then `h` is regular on `Xhat` and every `U_i`.
The deck group `Gal(E/K)` fixes `h`, so regularity on `U_i` also gives
regularity on all of its deck translates. Thus `h` is global on `Yhat`,
so `h in B`. Since `h in K` and is integral over `A`, normality of `A`
gives `h in A`.

Conversely, `h in A` pulls back to a global function on `Yhat`, so it
restricts to the source open and each chart open. Also `A subset S`: every
`h in A` is in `K`, integral over `R subset S`, and `S` is normal. This
proves (1). The finite morphism `Yhat -> Spec(R)` shows that `A` is finite
over `R`, as usual.

## What it does and does not force

For the already-given pair `P,Q`, simultaneous chart membership yields only
that the two elements of `R` are global on `Yhat`, which is automatic from
`R subset A`. More generally, (1) identifies the all-chart polynomial
intersection with the standard normalization `A`; it does not identify
`A` with `S`. The selected common coordinate `x` is in `S` but is not in
any `T_i`: on the `i`th chart, `x=t_i^(-L)`, which has a pole at `t_i=0`.
Thus `A != S` whenever the admitted nonempty boundary data apply. The charts
therefore do not supply a finite-extension theorem for the whole source ring.

If the field degree `[K:Frac(R)]` is greater than one, then `A` contains
some elements outside `R`, since `Frac(A)=K`; by (1), these elements are
source polynomials regular on every actual chart. This is precisely the
ordinary integral closure, not a new contradiction. The chart construction
does not exhibit a particular such element from the coefficient data or
show that these elements generate `S`.

The retained reciprocal is outside the intersection for a simpler reason:
for `q_i=1`, `u_i=1/x` is not in `S`; for `q_i>1`, `u_i` is not in `K`,
while `u_i^(q_i)=1/x` is still not in `S`. Hence no simultaneous chart
membership statement for a source polynomial can place `u_i` in `A` or make
it integral over literal `R`. The chart rings meet on the common principal
open `D(z)` with localizations `C[z,z^(-1),y]`; that shared localization
records compatibility of restrictions, but adds no regularity at the
retained source divisor `z=0`.

## First missing implication

Cross-component gluing has an exact output: the usual finite integral
closure `A` of literal `R` in `K`. To get a source-side exclusion from it,
one still needs a specific element of `S` whose simultaneous chart
membership is proved and whose resulting integral equation contradicts the
literal source data, or a proof that `A=S` (equivalently, source finiteness).
The inputs supply neither. Membership of `P,Q` alone is tautological, and
`x` fails chart regularity at every admitted boundary. Thus no additional
cross-component obstruction to a hypothetical source follows from the
current chart memberships alone.

This result does not repeat the prior retained-pole argument for a single
chart reciprocal or the finite derivation-module no-go. It locates the
multi-chart limitation at the strict inclusion `A subsetneq S`, not at a
missing chart overlap: all actual primes and their quotient/Kummer maps are
already represented in the common normalization.

## Frozen scope

The proof uses the reviewed per-prime source coverage, the reviewed common
linear frame and full Kummer normalization, and the actual-prime overlap
accounting. It assumes no equality of algebras, no single chart selection,
and no literal target-ring stabilizer. No graph, queue, PLAN, promotion,
commit, or push change is made.
