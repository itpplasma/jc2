# Fresh Luna audit: C/31 local retention repair and C/52 composition

## Frozen packet and scope

Research pin: `main@9fc218c26f730a7e47a3457654fce680b5850dbf` (merge
`9fc218c2`). The reviewed blobs are:

| file | blob | SHA-256 |
|---|---|---|
| `frontier-global-20260920/C/31-local-retention-and-source-euler.md` | `63a86c532c783ea0722164d5e3111b27cf0403f5` | `426f1de9af3536a9cdb5ea81b90515ef72b4646d1503dcea19cd3b425bc6e5f0` |
| `frontier-global-20260920/C/52-equivariant-retained-sets.md` | `bdf5877e46d5e9ec46eb20f830135c9030c71cd9` | `aba1b9a1b1655c6470c05c4b481730c8be93edd10dac91ddccda6ce3581d40ab` |
| `frontier-global-20260920/C/62-luna-review-local-source-euler.md` | `6b3b13e6fe272ff5ea883098e5c22f52c8e77745` | `36b9ec530abf2d7c8fde39f2688cbf07c5257d6a168ddb4c2e100039355a459e` |

The C/62 text is treated as a prior review to check, not as an authority.
The affine-open dependency C/03/C/04b is used only for the stated
finite-normalization interface. C/21's peripheral/centralizer word identity
and C/30's global marked paths are explicit external premises here, not
reviewed again; their hashes at this pin are respectively
`74e0e005f1b2b93dbd0a99fa159dd6cc5eef4655d73bfe72e05d936e22eeb3de` and
`ef634b830f326aeac56cb63643951dfbbe867dacb1223eb459b27f1621161b32`.

VERDICT: PASS (conditional scope)

REVIEWED SCOPE: C/31's finite-normalization fixed-sheet extension, constancy
of retention along an irreducible cusp branch, the smooth-stratum and Euler
decomposition, the repaired `R=emptyset` affine-family split, and the logical
composition of those facts with C/52's explicitly stated cusp compatibility
premise. C/21/C/30 global path construction and any universal B4 conclusion
are excluded.

## First bad bridge

FIRST BAD BRIDGE: none in the reviewed conditional scope. The earlier C/62
gap—using the affine-family values `(n_-,n_+,n_0)=(1,1,0)` without handling
`R=emptyset`—is repaired in the frozen C/31 text.

## Evidence: finite normalization and fixed sheets

Let `Y` be the normal finite normalization of `A2` in `C(X)`, with
`X=Y\M` supplied by Zariski--Main plus the affine-open lemma. For a small
analytic ball `B` at `q in D`, the restriction over `B\D` is a finite etale
cover. A sheet fixed by the whole local group is a degree-one connected
component of this cover. Its closure in the normal finite space over `B` is
finite and birational over the normal ball, hence is the ball itself.

This proves the converse direction of C/31 formula (1), not merely a local
monodromy heuristic. A point on this degree-one section can be omitted from
`X` only if it lies on a missing prime divisor. Every missing prime divisor
has one-dimensional image under the finite map, and that image is a branch of
`D`; on the degree-one section it therefore removes the corresponding whole
analytic branch, which is exactly excluded by the intersection of the
retained branch labels. The affine-open lemma rules out a further isolated
codimension-two omission. Distinct degree-one components of a normal local
space are disjoint, so no unrecorded component collision is hidden in this
argument. Thus

```text
#f^(-1)(q) = |Fix(rho(G_q)) intersect intersection_b R_b|
```

is correct under the stated complete finite-cover, normality, affine-source,
and actual-source-label hypotheses. No assertion that a global irreducible
component splits algebraically is used.

## Evidence: constancy on a cusp branch

For a local-group-fixed sheet, the degree-one section is a copy of the full
normal ball. The pullback of the missing divisor to this section is a divisor
whose support maps into `D`. On the section, an irreducible analytic cusp
branch `b` is therefore either contained in that missing support or is absent
from it. Since `b` minus its singular point is connected, the retained label
is constant along the punctured branch. For a genuine cusp with a single
local branch, this also determines the endpoint test at `q`; there is no
other branch capable of deleting only the singular point.

Consequently, if the two slice meridians in C/52 are transported by the
actual marked paths, their retained tests agree on
`Fix(rho(<s,t>))`. This is exactly C/52 premise (C), restricted to the local
fixed set. The argument does not identify labels outside that fixed set, and
does not replace the separately supplied C/30 path calculation. It also does
not apply unchanged to a cusp point where additional components pass through
the same point; C/52's canonical quartic cusps are single-branch points.

## Smooth strata and Euler equation

At a smooth point of an irreducible component `D_i`, the local group is cyclic
and its fixed cycles are precisely the degree-one sections. The preceding
normal-component argument makes the retained degree constant on the connected
smooth locus `D_i^o`; a retained section cannot disappear at an isolated
smooth value. Hence the decomposition into the finite cover of `A2\D`, the
degree-`d_i` covers of `D_i^o`, and the exact finite fibers over `Sing(D)` is
legitimate:

```text
chi(X) = mu*chi(A2\D) + sum_i d_i*chi(D_i^o) + sum_q n_q.
```

For an actual Keller source `chi(X)=1`. If each component normalization is
`A1` and `beta_i` counts normalization points over the singular set, then
`chi(D_i^o)=1-beta_i` and the displayed C/31 complement Euler formula follow
by additivity. No ramification-index substitution is made at singular fibers.

## Repaired affine-family branch

For the `(Z/n)^2` action, `mu=n^2`, `Fix(a)={(0,y)}`, and `c` acts on this
set by the transitive translation `y -> y-1`. If `R=emptyset`, all retained
local counts vanish and C/31's Euler equation gives `1=mu=n^2`, impossible
for `n>=2`. If `R` is nonempty, peripheral invariance forces
`R=Fix(a)`, and direct permutation calculation gives

```text
(n_-,n_+,n_0)=(1,1,0),
1=n^2-3n+2=(n-1)(n-2),
```

which has no integer solution `n>=2`. The modulus-one identity action is a
separate consistency case. The case split is complete and fixes C/62's only
identified C/31 suffix gap.

## Applicability to C/52

Under C/52's stated premises—actual source labels, the C/21 centralizer
identity, actual C/30 connectors, and cusp compatibility (C)—the composition
is valid:

1. `R_s=rho(g)R` is independent of the conjugator because two conjugators
   differ by the supplied centralizer/peripheral subgroup preserving `R`.
2. `R_s subset Fix(rho(s))` and equivariance follow directly from the
   definition.
3. Every pair intersection `R_s intersect R_t` lies in the local fixed set;
   C/31's formula and premise (C) identify it with the actual cusp retained
   count. At the node, the two branch labels are used separately.
4. The braid generators fixing a sheet force a global fixed sheet; transitivity
   with `mu>1` makes the triple intersection empty. Inclusion--exclusion then
   gives C/52 equations (5)--(6).

No circularity appears: C/31 supplies the local source-to-count bridge, while
C/52 explicitly assumes the marked cusp compatibility needed to apply it.
The C/52 result must remain conditional until the separately assigned C/21
and C/30 review establishes those global inputs.

CONDITIONAL SUFFIX THAT SURVIVES: the exact local count (1), constant smooth
retained degree, source Euler equation, the repaired affine-family exclusion,
and C/52's at-most-one-sheet consequence all survive under the listed source,
centralizer, connector, and cusp-compatibility premises.

UNNECESSARY DEPENDENCIES: C/29's character argument and any global C21/C30
path reconstruction are not needed to validate the local adapter once their
explicit premises are frozen. No finite action enumeration is needed for the
`R=emptyset` repair.

NON-CLAIMS: this is not a review of C/21 or C/30, does not certify the
centralizer word equality or global connector paths, and does not prove a
universal quartic obstruction or JC2.

REOPENING CONDITION: reopen if a counterexample exhibits a fixed local sheet
whose finite-normalization closure is not the normal degree-one section, a
missing divisor intersects that section without containing a local branch, or
the marked cusp paths do not transport the same source label. Otherwise the
next gate is the separately assigned C/21/C/30 applicability review.
