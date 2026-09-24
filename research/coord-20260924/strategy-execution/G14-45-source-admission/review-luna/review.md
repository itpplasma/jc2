# Independent review: G14 `(4,5)` source-admission audit

**VERDICT: PASS WITH SCOPE for the partial source-degree lemma; actual-source
profile admission remains OPEN.** The numerical Chau consequences and the
identified first gap are correct. This is not a no-go for every possible
source adapter, nor for JC2.

## Freeze and provenance

- The checkout is at the specified base `baabf6758a012b6841e4b931ce729b1131c8a92f`.
- I recomputed every path/hash listed in `freeze.json`; all 15 input hashes
  match. The candidate `result.md` SHA-256 in this worktree is
  `ccfb64c2a0049bd14de012fa2c2258e3286c843850e608f6141872dc0bd5dfe5`.
- The review uses the frozen Chau application and its independent review,
  S10/T05 proofs and reviews, G14 proof and review, and G18 result and review.
  No authority file was changed.

## Chau and S10 arithmetic

Chau's reviewed common-frame conclusion says each actual component has
normalization degree pair `(r_i,s_i)=n_i(d,e)`, with one common coprime
positive pair `(d,e)` and positive integers `n_i`. Thus
`gcd(r_i,s_i)=n_i`. If an actual component has coprime pair `(4,s)`, then
`n_i=1`, so `(d,e)=(4,s)`. In particular, a singleton `(4,5)` component is
fully compatible with Chau and sets the common ratio to `(4,5)`; Chau gives
no profile or cusp restriction.

For S10's literal common-`r=4` carrier, all components have pairs `(4,s_i)`
with pairwise distinct `s_i`. Their ratios must all be the same, hence all
`s_i` must be equal. Therefore this actual-source carrier has at most one
component. The singleton is not removed. This conclusion uses the exact
common target frame and actual-component hypotheses of the reviewed Chau
application.

If a `(4,5)` component is accompanied by components of degrees
`(4n,5n)`, `n>1`, those components are compatible with Chau's common ratio;
Chau supplies no bound on their multipliers. They are outside S10's literal
common-`r=4` carrier. Another component with pair `(4,5)` is also not
excluded by Chau alone, though pairwise-distinct `s_i` rules it out inside
S10. Consequently S10's reviewed action transfer cannot simply be extended
to arbitrary extra support on the same degree ray. In the exact S10 carrier,
Chau implies singleton complete support, so there are no inactive support
components to fill; the S10/G14 composition remains conditional on the
stated source and profile contracts.

## First unsupported source bridge

Neither Chau nor S10/T05 forces a degree-`(4,5)` singleton to have G14's
profile: three simple roots of `p'`, two smooth fold points with equal
`p`-value, one isolated `A4` critical image, and only two-smooth-branch
contacts at other finite intrinsic singularities. S10 controls the degree
class and its source action transfer, not these critical and singularity
data. T05 explicitly records the lack of an admission implication, and the
component curve `(t^4-2t^2,t^5)` is only a component-level control, not an
actual Keller realization. Thus it witnesses the missing implication at the
curve-data level but is neither an actual-source counterexample nor a
refutation of JC2.

If extra support components outside S10's carrier are allowed, a separate
source-preserving marked reduction is also needed to transfer the original
action and based cusp inclusion to the selected component. The result states
this limitation. The precise S10-only consequence is stronger arithmetically:
there Chau already forces complete support to be singleton. Do not conflate
that fact with admission of its G14 profile.

## G18 and retained conditional consumer

G18's distinct-fold-value extension is not usable. Its independent review
identifies the unsupported step: a connected tree of projection
transpositions does not prove that fold relations identify the corresponding
based meridians in one full affine-complement frame. The G14 equal-fold
profile uses its separately reviewed based inclusion; this review does not
borrow G18's bridge.

The conditional G14 consumer is retained at its reviewed scope: if the
actual source satisfies the G14 equal-fold/A4 profile and the full applicable
S10, C126/C168--C170 source-transfer, branch-separation, and saturation
contracts hold for that same support, then the original action factors
through the component complement with the based cusp subgroup preserved;
G14's defect identity contradicts the unchanged saturated-source identity.
This conditional consumer does not prove source admission. For support beyond
the S10 carrier, its marked-action transfer remains unproved.

## Scope conclusion

The established implication is exactly the Chau degree-ratio consequence
plus “actual S10 common-`r=4`, pairwise-distinct-`s_i` support has at most one
component.” The singleton `(4,5)` survives that test. The first gap is actual
source admission to the reviewed equal-fold G14 profile (or another reviewed
quartic consumer); broader same-ray support additionally needs a marked
source-transfer theorem. No result here rules out all source adapters,
excludes every possible `(4,5)` source, or proves/refutes unrestricted JC2.
