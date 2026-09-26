# Row-8c orbit join: the minimal connector pattern and its source obstruction

24 September 2026. **AUTHOR-PROOF / NARROWED; independent review pending.**
This packet isolates the lowest-cost nontransitive selected frame on the
literal split first-free carrier. It does not close row 8c or JC2.

## Claim and exact scope

Keep the reviewed split-face actual-source hypotheses: two distinct missing
primes `M,N` with `(e,f)=(3,1)`, complete same-coordinate active
`P`-projection degrees `r_i>=2`, and the same-normalizer identity

```text
sum_i w_i + Delta = mu - 1 - u,
```

where `w_i` is the support of a generic meridian of `B_i`, `Delta>=0` is the
singular branch-defect total, and `u` counts all actual index-one missing
primes. The reviewed split adapter says that distinct images of `M,N` force
a third active component.

The fixed-core consumer plus the reviewed arbitrary-subset inequality gives
for an affordable selected meridian set `S`

```text
b(S)-1 >= u + K_S,
```

where `b(S)` is the number of `S`-orbits and `K_S` is the total number of
nontrivial cycles in its actual based images. It also gives a common
pointwise fixed set `A_*` with `|A_*|>=1+u`. If actual added connector loops
make the augmented action transitive, they must both join all `b(S)` orbits
and move every point of `A_*`:

```text
sum_j ind(rho(c_j)) >= b(S)-1,
union_j (supp(rho(c_j)) intersect A_*) = A_*.
```

These are necessary conditions on the *same based source action*. They are
not charged by the original affordability inequality. Connector paths used
to choose the `K_y` are conjugations, not extra generators; only connector
loops included in the augmented subgroup occur in these two bounds.

## Smallest budget profile

The split primes force support at least six on their common image component.
If their images differ, the reviewed adapter gives two components of support
at least three and a third active component of support at least two. Thus

```text
same image:       mu >= 7+u;
distinct images:  mu >= 9+u.
```

So the least possible field degree is `mu=7`, `u=0`, with `M,N` on the same
component, one active component only, `w=6`, and `Delta=0`. No additional
ramified prime fits the budget. A generic meridian then has cycle type
`(3)(3)(1)` on seven sheets. Take the minimal permitted projection degree
`r=2` and select one of its two fibre meridians. The selected subgroup has
three orbits, `K_S=2`, and `b(S)-1=2=u+K_S`; its one fixed sheet is exactly
the affordable fixed core. A second meridian can, at the level of based
permutations and the local cusp relation, move that sheet and join all three
orbits.

Here is an explicit exact pattern, using right-action multiplication (apply
the left factor first):

```text
a = (1 2 3)(4 5 6),       Fix(a)={7};
b = (2 4 7)(3 5 6),       Fix(b)={1};
d = ab = (1 4 6 7 2 5 3),
tau = d^3 = (1 7 3 6 5 4 2).
```

Direct calculation gives `(ab)^3 a = b(ab)^3`, so this is an action of the
`T(2,7)` cusp group; equivalently `b=tau a tau^{-1}`. The `a`-orbits are
`{1,2,3}`, `{4,5,6}`, `{7}`, while `<a,b>` is transitive. Thus the connector
cost/fixed-core inequalities alone do not rule out the equality case.

## Actual-source obstruction for this exact pattern

For the displayed transitive seven-sheet cusp action, put `x=(ab)^3a`.
The cycle counts are

```text
z(a)=3,  z(ab)=1,  z(x)=5,
```

so the reviewed odd-orbit cusp parity formula gives

```text
dim_F2 H1(M;F2) = z(x)+1-z(a)-z(ab) = 2.
```
The independently reviewed odd-orbit theorem requires this number to be zero
for a connected local cusp orbit of an actual plane Keller normalizer: its
finite local-link homology is cyclic. Consequently this exact connector
pattern is an abstract cusp-group action, but is not an actual Keller-source
local orbit under that one-cusp contract.

This uses more than the local based braid relation: it uses the original
plane normalizer's link constraint. It is not a source-realization theorem
or an exclusion of every affordable augmented frame.

## First remaining gap

The explicit pattern shows why orbit counts and connector costs do not close
the whole residual. For the degree-seven, projection-degree-two subcase, the
next exact target is the finite classification lemma:

> If a transitive `T(2,n)` action on seven sheets has both meridians of type
> `(3)(3)(1)`, then its odd-orbit parity defect is positive.

A bounded exact scan below found only product order seven and defect two for
all relation-compatible pairs, across one full exponent period. This is a
falsifier/search result, not a proof of that classification and not an
all-degree result. A proof would combine with the reviewed parity theorem to
exclude the full `mu=7,r=2` carrier, once the actual projection's unique
critical value is shown to give either a smooth-fold equality (nontransitive)
or its isolated `T(2,n)` cusp relation. For `mu>7`, `r>2`, multiple active
components, or other connector words, the source-admission and transported
cluster problem remains open.

**Missing source premise for a broader criterion:** a theorem controlling the
actual based connector action on the common source-fixed core, or a marked
full-complement/local-link classification forcing a positive odd-orbit
parity defect in every residual equality profile. Local tube membership,
normal generation, and independent cluster transports do not supply it.

## Evidence, controls, and non-claims

- Closest reviewed consumer boundary:
  `research/coord-20260924/row8c-connector-frame/{result.md,review-luna/review.md}`.
  It already separates paths from added loops and records the orbit-join and
  fixed-core movement necessities. This packet adds the exact saturated
  `mu=7` connector pattern and compares it with the reviewed local-link
  obstruction.
- The local-link input is
  `research/connector-20260924/odd-cycle-cusp-obstruction/odd-orbit-parity.md`
  and its independent review. Its scope requires one full local cusp and the
  actual connected sheet orbit; it does not admit an arbitrary row-8c action.
- The bounded scan checks all 280 permutations of type `(3)(3)(1)` after
  fixing `a` by conjugacy, tests all `k` modulo `ord(ab)`, and compares two
  independent orbit computations (generator BFS and transposition-graph
  union-find). It reports 36 transitive relation hits, all `ord(ab)=7` and
  parity defect two. This is exploratory only; the explicit pattern above
  is verified directly and independently by the small checker.
- No source-compatible connector system is constructed. No class beyond the
  exact explicit action is excluded here. No row-8c/Q54 admission or JC2
  conclusion is claimed.

**Disposition: NARROWED.** The smallest cost-saturating frame has been
identified and its explicit local action is ruled out by a reviewed
actual-source obstruction. The degree-seven classification lemma and every
larger connector profile remain open.
