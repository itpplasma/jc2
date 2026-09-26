# R7 orbit 1806: local ramification homogeneity

24 September 2026. Focused source-adapter audit. Base at start:
`ac36b41d138a18c1bd7b271cf16a739c26e01915`.

## Result

**AUTHOR-PROOF, scoped to the item-2 sole-active `r=3`, `mu=10`, generic
meridian type `[3,2]` carrier.** The orbit-1806 pair cannot be the local
meridian pair of an actual cusp normalizer-point orbit. The obstruction is
the mixed cycle lengths `3` and `2` on one connected local orbit: an actual
normalizer point has at most one missing analytic branch, hence all
nontrivial cycles of a meridian there have one common length `e`.

This excludes the actual-source placement of orbit 1806 under the stated
item-2 source contract. It leaves intact the abstract seven-sheet
`T(2,n)` cover and its reviewed integral-homology survivor. It gives no
general R7 or JC2 conclusion.

## Source-to-cusp assignment

The source-side input is the general `r=3` geometry in Lemma CB, §2 of
`research/coord-20260922/bm2-r7v-sole-active-r3-mu7/proof.md`, not the
separate `mu=7` conclusion called Theorem SA7. For a sole-active source,
CB's cubic-normalization argument gives two distinct simple critical
places. Its local cases leave two unibranch multiplicity-two `(2,n)` cusps.
At either cusp, (Z) chooses one geometric basis of a nearby generic fibre
so the two entering strands are consecutive. Their images `a,b` are the
local meridians in that **same based frame**, and generate the based local
cusp group. The independent review of CB checks this local construction
and its `U >= mu-s+c` bound for every `r=3` sole-active datum.

For type `[3,2]`, `mu=10`, `s=5`, `c=2`. CB gives `u=0`; the saturated
source budget gives total cusp excess `mu-1-u-s=4`. Each cusp has
`U >= mu-s+c=7` and excess `U-s >= 2`, so both actual cusp pairs have
`U=7`. Thus the relevant pair is not an arbitrary adjacency selected
from a braid orbit: a hypothetical source supplies an actual adjacent
pair in a source-adapted geometric basis, with the local cusp relation.

The item-2 engine enumerates every transitive triple of the fixed meridian
type up to simultaneous conjugacy, and records adjacent-pair data over
every tuple in each Hurwitz orbit. Hence the source-adapted triple and its
cusp-adapted basis occur in that census if its orbit is 1806. The frozen
`h_10_3_3-2.txt.flt` row has one orbit (1806), 2,160 classes,
`missing_moves=0`, and the budget pair code `7.7.7 + 7.7.7`. The reviewed
consumer independently reconstructed all-mode pair witnesses. One is

```text
a = (1 2 3)(5 6),   b = (0 1)(2 4 5),   c=ab is a 7-cycle.
```

Both restrictions to the seven-sheet orbit have cycle type
`(3,2,1,1)`. Since `c` is a 7-cycle, `<a,b>` is transitive there. The
pair occurrence therefore has one connected seven-letter orbit. If it is
realized by the source-adapted cusp frame, this is the local orbit indexed
by one point `y` over the cusp, as shown below; it is not a union of points
over the cusp. The census is exact-computation-scoped evidence; the
source/cusp assignment comes from CB's geometric-basis argument.

## Normalizer-point obstruction

Let `pi:N -> A^2` be the finite normalizer of an actual plane Keller pair,
with the original `A^2` as a dense open subset and missing curve
`Z=N\A^2`. The reviewed Theorem A applies to this normalizer: the
components of `Z` are pairwise disjoint and analytically unibranch at every
point. Its scope is met because `N` is the integral closure in the source
function field, hence normal and irreducible, and the original plane is
dense.

Fix a cusp value `p` and a small ball, using the actual connector paths
from one reference fibre to define the local monodromy frame. Finiteness
splits the preimage into neighborhoods of points `y` over `p`. Each normal
irreducible local germ with the proper inverse divisor deleted is
connected, so local monodromy orbits correspond to these points `y`.
This is the local-orbit argument in C/126 §§114-126, derived here from
normality and finiteness; C/126's separate boundary-homology hypothesis is
not used.

If `y` lies in the original plane, the map is etale there and its orbit is
a singleton. If `y` is missing, Theorem A leaves exactly one missing
analytic source branch through `y`. Its image is one target branch `beta`.
Every other local target branch has only retained source primes through
`y`, with ramification index one, so its meridian is trivial on this orbit.
Over `beta`, the unique missing source branch has one generic index `e`;
any other prime through `y` is retained and has index one. Consequently
the cycle lengths of the `beta` meridian on this orbit are all in `{1,e}`.
There may be several `e`-cycles; the claim needed here is only that two
different nontrivial lengths cannot occur. This is the retained-label
argument recorded in C/126 §§128-145, with Theorem A supplying the
actual-source branch separation.

The cusp pair `a,b` consists of meridians of this one cusp branch in the
common source-adapted frame, and generates its local branch-group image.
Take the full local orbit `O_y` containing a connected `<a,b>` orbit. If
`a,b` act nontrivially there, `y` cannot be retained and its unique missing
branch must map to this cusp branch `beta`. If other target branches pass
through `p`, their meridians act trivially on `O_y`: only the image of the
one missing branch can ramify there. Hence the full local monodromy group
restricted to `O_y` is generated by the cusp branch group `<a,b>`. Since
`O_y` is transitive under the full local group, `<a,b>` is transitive on
`O_y` too. Every connected `<a,b>` orbit is therefore exactly one full
local orbit `O_y`; it cannot combine distinct normalizer points.
For the seven-letter orbit the cusp meridian has both a 3-cycle and a
2-cycle, contradicting the `{1,e}` restriction. This also rules out
mixing meridians of distinct target components to manufacture the pair.

## Scope and status

- The source adapter is the reviewed general `r=3` sole-active cusp
  construction in SA7/CB §2; SA7's `mu=7` exclusion is not being extended.
- The local normalizer input is Theorem A, independently reviewed with
  scope. C/126's orbit/retained-label reasoning is used only in the local
  form rederived above, not with its separate full-SNC boundary contract.
- The named orbit is excluded as an actual source candidate conditional
  on the frozen item-2 exact census. The abstract pair and the integral
  link calculation remain valid.
- No inference is made for non-sole-active or higher-`r` sources, other
  local passports, or unrestricted JC2.

**First gap:** none in the cusp-to-local-orbit implication under the exact
item-2 source contract. The boundary to broader R7 is source admission
outside that contract, which this packet does not address.
