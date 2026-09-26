# G18 subset cost audit

24 September 2026. Independent subclaim A for the row-8c continuation.
The checkout is at the assigned base `e6fb098a5fe70c4ef5fcb75f86e20593569e0a4b`.

## Claim

The proposed subset inequality is valid on the reviewed actual-source
carrier. Let `B_i` range over the distinct active image components, let
`w_i` be the support of a positive generic meridian, and put
`Delta = sum_y Delta_y` over the finite singular points of the active
support. The reviewed same-normalizer identity is

```text
sum_i w_i + Delta = mu - 1 - u.                         (1)
```

For a selected generic `P`-fibre set `S`, let `c_i` count its distinct
punctures on `B_i`, and write `kappa(g)` for the number of nontrivial
cycles of `g`, `ind(g)=mu-#cycles(g)`, and
`K_S=sum_{gamma in S} kappa(rho(gamma))`. Inactive nonvertical meridians
act identically and can be discarded. Every selected active meridian on
`B_i` has support `w_i`; this is invariant under its based conjugating
arc, and no supports on different punctures are identified.

For every permutation, support is exactly `ind(g)+kappa(g)`. If `rho(S)`
is transitive, decomposing each selected permutation into `ind(g)`
transpositions gives a connected graph on the `mu` sheets, hence
`sum_S ind(rho(gamma)) >= mu-1`. Therefore

```text
sum_i c_i w_i = sum_S support(rho(gamma))
              >= mu - 1 + K_S.
```

Subtracting the *full* active-support sum in (1) gives

```text
sum_i (c_i - 1) w_i >= u + Delta + K_S.                 (2)
```

This subtraction includes every active component, whether selected or
not. Thus `c_i=0` correctly contributes `-w_i`; no coverage assumption
`c_i>=1` is used.

All chosen fibre punctures are smooth by the common generic-fibre choice,
so their selected defects are zero. The reviewed affordable-core
condition for this `T0` is

```text
sum_i (c_i - 1) w_i <= sum_{y notin T0} Delta_y = Delta.
```

But `K_S>=2`: (1) gives each generic active meridian support
`w_i<=mu-1`, so one such permutation cannot act transitively on `mu>1`
sheets. A transitive selected family must contain at least two
nonidentity permutations, each with at least one nontrivial cycle.
Consequently (2) exceeds the affordability ceiling by at least
`u+2`. Even the weaker `K_S>=1` would already rule affordability out.

## Marked split primes and the minimum cycle count

The split-face application supplies two distinct actual primes `M,N`,
each with `(e,f)=(3,1)`. Each contributes one 3-cycle to a positive
generic meridian of its image. Distinct primes over the same component
give disjoint local cycle clusters. The same-coordinate projection gate
gives `r_i=deg(P|B_i)>=2` for every active component.

* If `M,N` have distinct images, their components each have at least one
  cycle per selected puncture, and the reviewed distinct-image adapter
  forces a third active component. Thus `K_S >= sum_i c_i` (in particular
  `K_S>=2` for transitive `S`). For the complete generic-fibre family,
  the three components contribute at least `r_M+r_N+r_3>=6`, recovering
  G18's `K>=6`.
* If they have the same image component `B_*`, each selected puncture on
  `B_*` has at least two disjoint 3-cycles. Hence
  `K_S >= 2c_* + sum_{i != *} c_i`. For the complete fibre family,
  `r_*>=2` gives `K>=4`, recovering G18's coincident-image bound.

The full-family bounds `6` and `4` do **not** transfer to an arbitrary
subset: it may omit the marked components' punctures. The minimum cycle
count forced for an arbitrary transitive subset by these inputs is
`K_S>=2`; the marked primes strengthen it only when `S` meets their
component(s). No actual-source realization with `K_S=2` is asserted.

## Loophole checks and scope

Index-one missing primes have identity local action (their residue-degree
labels are fixed), contribute no support or nontrivial cycles, and are
counted once each in `u` in (1), even when their residue degree exceeds
one. They therefore strengthen (2), not weaken it. The `w_i` and `c_i`
are indexed by distinct active image components: multiple ramified primes
with one image are summed inside that component's support and cycle
count, not counted as repeated components. This is exactly the coincident
`M,N` case above. Different selected punctures use separate based
meridians; conjugacy preserves each cycle type, while no cross-puncture
cluster identification is needed.

The deduction uses the reviewed active-support budget in the same finite
normalizer, with all index-one omissions retained, and the row-8c
split-first-free source contract. It does not infer transitivity from a
proper subset: transitivity of `rho(S)` is the hypothesis. Inactive
meridians and the full-complement vertical lassos are irrelevant once that
hypothesis is made. The conclusion retires affordability for every such
transitive selected set on this carrier; it does not exclude a row-8c
source or address subsets with an unproved/nontransitive image.

**Disposition:** no defect found in the subset inequality or its use of
the affordable-core condition, including when some `c_i=0`.

## Inputs checked

G18 `result.md` and `review-luna/review.md`; the reviewed
`connector-20260923/multi-active-saturation/{proof.md,review-luna/review.md}`;
the split-face `autonomous-20260923/row8c-index-placement-max/{application.md,review-astra/review.md}`;
the distinct-image `coord-20260924/row8c-actual-adapter/{proof.md,review-luna-low/review.md}`;
and the coincident-image `strategy-execution/G16-coincident-images/{result.md,review-luna-max/review.md}`.
