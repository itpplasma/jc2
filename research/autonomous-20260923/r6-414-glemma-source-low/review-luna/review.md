# Independent Luna review: actual (4,14) small-gcd exclusion

23 September 2026. Fresh independent review of the frozen Astra Low proof.

## Freeze and verdict

The candidate is pinned to base `ef5437ca228b6cdd1581662823d130f71e40a428`.
The patch SHA-256 is
`e728bf40b8d88888c09c3ca7e59fceb278d7fb3bea0a9dcdd18952ff46f6ce41`, and
the proof SHA-256 is
`bab8e62146d0124fc99c3b343ac63d4c0a47d6b0f13ac09702112d02fe677f59`.
Both match `freeze.json`. All eight listed dependency proof/review hashes
also match the manifest.

**VERDICT: PASS**
**STATUS: INDEPENDENT-PASS-WITH-SCOPE**

**REVIEWED SCOPE:** For an actual plane Keller source whose complete
irreducible nonproper divisor has finite birational normalization degrees
`(4,14)` and intrinsic finite branch excess `I=1`, the claimed exclusion
holds when `G=gcd(e,17-j)<=2`, with the normal index `e` supplied by the
actual-source entrance and `j` the literal first odd index. Here `e>=2`
and the reviewed C414 range gives odd `1<=j<=21`. This includes both signs
of `B=17-j` and the fibre case `B=0` at `(j,e)=(17,2)`. No claim is made
for `G>=3`, other profiles, `I>=2`, or unrestricted JC2.

**FIRST BAD BRIDGE:** none in this scope.

## Actual-source composition

The source adapter's independently reviewed Theorem A explicitly covers
the entrance for every odd literal `1<=j<4s`, not just its two-level
Corollary C. Thus setting `s=7` is legitimate for every C414 level
`j<=21`. The C414 review independently passes its level range. Its
complete-source hypotheses match: actual Keller source, complete
irreducible divisor, birational `(4,14)` normalization, and `I=1`.
The adapter splits off the reviewed node-free case and otherwise supplies
on the same normalizer the smooth `Y`, unique omitted `M=A1`, residue one,
`Y-M=X`, `mu=2e`, and the CAP-SI literal marked cap. In particular it
provides the original source `S3`, all retained ends, and the entire
Bridge B covering star. It does not infer the source cap merely from
curve degrees or from the earlier narrow two-level corollary.

The cable coefficient is `a=28-j>0`, and `gcd(2,j)=1` for every allowed
odd `j`, so the reviewed adapter's cable recognition applies. Its
peripheral data give `B=2a-(39-j)=17-j` and the primitive fibre
`h_*=(B/G)m_M-(e/G)lambda` in the prescribed cap frame. This matches the
consumer's sign, longitude, and normal-index conventions. No re-twisting
or relabelling is used.

## Nonzero B composition

The independently reviewed Theorem P is a conditional consumer under the
literal smooth one-prime residue-one marked-cap contract. Its proof and
review cover all odd prime companions `s>=5`, all `e>=2`, signed nonzero
`B`, and `G<=2`; regular signed orders `+/-1` add no cone. The actual-source
adapter supplies precisely this contract for `s=7`. Therefore every
nonzero `B` case in the claimed range composes directly.

I checked the companion calculations needed again at `B=0`. The full-star
degree identities retain all companion pieces and leaves, with
`D_i=n_i(q_i+r_i)`, `L_i=n_i q_i`, `sum L_i=N(G+k)`, and `sum D_i=2e`.
For the `T(2,7)` companion, the reviewed homology and regular-fill
calculation yields `9r=5q+E`, `E in {14,7,2,-5}`. If `r>=q`, writing
`r=q+z` gives `E=4q+9z`, impossible: at `z=0` no listed value is a
positive multiple of four; at `z>=1`, the only possible magnitude/value
candidate is `E=14,z=1`, which would force `4q=5`. Hence `r<q` and
`D_i<2L_i`. The ordinary `r=0` case has `q=1`; its regular fibre is a
full `D_i`-cycle, and `x^2=h_0` in the torus-knot group excludes even
`D_i` by permutation sign. These are exactly the bounds the endpoint
argument uses; it does not import the false stronger `5/3` estimate.

## Fibre-cap endpoint

At `B=0`, `G=e`; the claimed `G<=2` and source bound `e>=2` force `e=2`,
so `N=1` and `mu=4`. The cap slope is the fibre slope
`lambda=-h_*`. The reviewed Bridge B Section 5 applies to this same
source sphere and same full star. Its van Kampen free-product formula
forces base genus zero and no genuine cones on the distinguished cable
piece. The resulting Euler equation is `2(t-1)=2-k`; for integers
`0<=k<=2`, `t>=1`, its only solutions are `(k,t)=(0,2)` and `(2,1)`.

For `(0,2)`, the sheet sums give `sum L_i=2`, `sum D_i=4`. Each actual
companion has `D_i<2L_i`, contradicting these sums. For `(2,1)`, they give
one companion with `r=0`, `q=1`, and `D=L=4`; the ordinary-companion
parity result just checked excludes this even full cycle. The `B=0`
argument therefore closes the only endpoint allowed by `G<=2` without
dividing by `B` or treating zero as a cone order.

## Novelty and evidence boundary

The nonzero signed consumer and the actual-source entrance are previously
reviewed results. The `j=15,19` exclusions also pre-exist. The useful
addition here is their application across the full reviewed `(4,14)` level
range together with the actual-source `B=0`, `j=17,e=2` closure. This is
an application/composition result, not a new general cap classification
or an unrestricted Keller result. The polynomial-curve controls and
finite arithmetic do not establish Keller sources; no such evidence is
used as a substitute for the geometric composition above.
