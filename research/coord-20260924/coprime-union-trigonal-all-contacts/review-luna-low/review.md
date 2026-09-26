# Independent Luna Low composition review: all-contact trigonal unions

Date: 24 September 2026.

## Frozen input and scope

Reviewed `proof.md` at base `64d9bb08ad73d5e51ca739b196fe63312561f139`,
with candidate patch SHA-256
`d0494318b53b5f0c39b462188a1219e9b2012c2601eec53cf596e158926fb453` and
proof SHA-256 `ea32a71dbe97ac47d422750a92525df43ff50ccdb6f897e269dc2faaf0a1195a`.
The dependency hashes in `freeze.json` identify the R reduction and its
review, the trigonal nodal quotient and its algebra/topology reviews, the
saturation/fixed-core results and reviews, C126, and the prior restricted
union-trigonal assembly. I reconstructed the decisive interfaces below;
this is a composition review, not a fresh proof review of those dependencies.

## Verdict

**PASS-WITH-SCOPE** for the exact complete-divisor carrier stated in the
candidate, conditional on the frozen R, T, S, and C126 contracts. I found no
invalid bridge in passing from the complete all-contact union to the active
trigonal curve, retaining the original saturated source, or specializing
the Euler budget. This does not prove unrestricted JC2.

## Reconstructed composition

R applies to the complete same-type coprime union with distinct weighted
ends under its actual-source C126 interface. It yields exactly one component
`B` with nontrivial meridian normal image and factors the same transitive
source action through the original complement of `B`. It does not replace
the original source or finite normalizer. For an inactive component, trivial
generic meridian image means every generic missing-prime inertia cycle over
it is trivial: a missing prime of normal index greater than one would supply
a nontrivial cycle. Thus all ramified support is on `B`; the complete
nonproper divisor remains the full union.

The component `B` retains its own finite birational degree-three projection,
two intrinsically isolated unibranch `A_even` cusps, and only two-smooth-
branch selfcontacts elsewhere. Intrinsic isolation is a property of `B`:
another component through the same target point adds no normalization
preimage to `B` and does not change its analytic germ. T's consumer is
explicitly the sole-active component contract with arbitrary inactive
complete-divisor decorations, so these added incidences do not violate its
curve hypotheses.

At any full-union contact, C126 supplies disjoint supports for the analytic-
branch normal images in the original action. An inactive component's global
normal image is trivial by R, so each of its local branch-factor images is
trivial as well. Deleting those factors in the same original local connector
therefore leaves exactly the original active local image; it does not
rechoose a conjugation or identify previously distinct branch supports.
At a cusp of `B`, this leaves the same cusp subgroup image and defect. At a
two-branch selfcontact of `B`, it leaves exactly its two smooth active
branches. A cusp belonging only to an inactive component contributes no
active cusp term. The candidate's broad allowance of union triple points is
therefore compatible with T: after inactive factors are removed, B itself
has no triple point by its stated component hypotheses.

For the Euler step, S is applied to the same original finite normalizer and
`U=Et(pi)`. Its `u` counts every index-one missing prime, including those
over inactive components; neither R's filling operation nor restriction to
active support removes them from `U`. The active-support stratification is
on the reduced curve `B`, not on the full divisor. Its two intrinsic cusps
are the only nonzero active local defects. Every smooth active branch has
zero defect, including at higher selfcontacts and at intersections with
inactive branches. Hence S gives, with the original support `w`,

```text
w + delta_0 + delta_1 = mu - 1 - u,
(mu - w) - delta_0 - delta_1 = 1 + u > 0.
```

T's marked nodal quotient preserves the same generic meridian support and
both active cusp subgroup images. R's factorization makes this an action of
the active complement, and the local branch argument above ensures that
inactive incidences introduce no additional source relations that obstruct
the quotient. T's all-action result yields
`(mu-w)-delta_0-delta_1 <= 0` on this same transitive action, contradicting
the original-source identity. No Euler data is transferred to the auxiliary
nodal curve.

## Scope and reopening conditions

The conclusion is limited to same-type `(3,s)` complete divisors with
pairwise distinct weighted ends, each component satisfying the stated two-
`A_even`-cusp and smooth-selfcontact hypotheses, and the full reviewed
actual-source C126 / saturation contracts. Mixed or noncoprime types,
coincident weighted ends, components outside the stated curve class, or
missing source hypotheses remain uncovered. The prior assembly's narrower
exclusion of intrinsic-singularity and triple incidences is not used as
evidence for this extension; the all-contact R reduction and the independent
branch-factor/saturation reasoning above supply those bridges.

No concrete defect remains under the frozen contracts. Reopen if the R
factorization ceases to be on the original source action, if T requires the
active curve to be the complete divisor, if C126 no longer gives trivial
inactive local factors and separated retained labels, or if S drops
index-one omissions over inactive components.
