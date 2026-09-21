# Repair of Theorem 2 step (a): arms in the complement of the full discriminant, compact vertical tube

Author: Fable/Claude (coordinator), 21 September 2026, on the exact repair
requested by `review-luna-41a2251a/review.md` ("First bad bridge",
`02-result.md:201--214`). AUTHOR-PROOF; re-review of this file only is
requested. It replaces the flagged paragraph 2.3(a); nothing else in
`02-result.md` changes.

## 1. What was wrong

Paragraph (a) said "over the arms and the small circles all `x` are
non-critical, so the `n` fibre points are distinct smooth points of `C`".
The word "critical" was used as shorthand for "in the discriminant of the
`x`-projection". A node value `x_z` (the `x`-coordinate of an ordinary node
`z` of `C`) is not a critical value of `p` (both branches have `p' != 0`),
yet the fibre over `x_z` has only `n-1` distinct points and `z` is a
singular point of `C`. Arms passing through a node value therefore do not
give distinct smooth fibre points, and the vertical circles there are not
a normal tube. The shorthand was false; the intended geometry is repaired
below.

## 2. Repaired statement of step (a)

Let `Disc_x` be the FULL discriminant of the `x`-projection of `C`: the
finite set of `x` over which the fibre `p(t)=x` has fewer than `n` distinct
image points on `C`, i.e. the union of the critical values of `p` (bad
values and fold values) and the node values `x_z`. Choose the base value
`x_0` and the standard arms `beta_t` (one per black vertex `t`, bad or
fold) in the complement `A^1_x \ Disc_x`, ending on the small circle
around the value of `t`; the small circles are chosen to enclose no other
point of `Disc_x`. Let `K` be the compact union of the arms and circles.

(a') For every `x in K`, the fibre of `C` over `x` consists of `n` distinct
points, each a smooth point of `C` with `p'(t) != 0`. Proof: `x` is not a
node value, so the `n` parameter roots of `p(t)=x` have distinct images
(a coincidence of images of distinct roots is a node or worse, whose value
lies in `Disc_x`); `x` is not a critical value, so `p'(t) != 0` at every
root; a singular point of `C` is either a unibranch point (then `p'=0`
there: a unibranch singular point of a parametrized curve has `p'=q'=0`) or
a multibranch point (a node value): both are excluded.

(a'') At each such point the vertical line `{x = const}` is transverse to
`C` (`p' != 0` means the tangent is not vertical), so for a sufficiently
small radius `r(x)`, continuous in `x`, the vertical circles
`{(x, y): |y - y_j(x)| = r(x)}`, `j = 1..n`, form a circle bundle
`P_vert|_K` over the compact set `K` lifted to `C^o`, disjoint from `C`
except along the core, with the vertical disks as transverse fibres. This
is a normal tube in the sense of C/284 section 2 and C/285 section 1
(tube over a compact neighbourhood of the projections of the connector
paths in `C^o`), because near every point of `K` the pair `(A^2, C)` is a
product of a neighbourhood of the base point with the transverse vertical
disk, which is all C/284 Lemma 3 uses. The tube-model review
`R1-nofold/review-fable-tube-model-20260921.md` (a) reconstructs exactly
this adapter (horizontal lift at `b_0` in the rigid trivialisation over a
base path in `A^1_x \ Disc`; far lift trivial since `F` is monic in `y`) and
records that fold values enter only as avoided points of `Disc_x`: the
adapter is fold-safe.

(a''') Consequently, for every black vertex `t`, the C/284 transport
description gives W1 (1.1),

    K_t(tube) = c K_t^{(j')} c^{-1},   c = c_{beta_t, j_0},  j' = pi_{beta_t}(j_0),

where `beta_t` is the (repaired) arm in `A^1_x \ Disc_x`, `c` its monodromy
cocycle and `j_0` the base sheet. The remaining steps (b)--(d) of the proof
of Theorem 2 are unchanged: they use only the Artin action of the fold and
bad braid factors on the fibre group and the identity `g_0`-containment of
Lemma F.

## 3. Consequences for the packet's claims

* Theorem 2 (fold-inclusive tube realization) holds as stated with the
  arms and tube of section 2; the frozen word files were computed with
  arms in the complement of the full sirocco discriminant (which includes
  the node values: sirocco factors are one per discriminant point, node
  values included as `sigma_i^2` factors), so no recomputation is needed
  for the instances; the receipt records the discriminant sets.
* Theorem 3's transport along equicritical strata must be read with the
  full discriminant: the stratum condition is constancy of the number of
  distinct points of `Disc_x` (critical values AND node values) together
  with the singularity profile. The parameter-range statements of
  Theorem 3 that only counted critical values are to be read with this
  tightened condition; the closed strata in `02-result.md` section 3 were
  certified with the full discriminant of each member.
* The individual `G = Z` and index-one exclusions remain model-scope until
  the frozen braid presentations are certified as the actual complement
  presentations (review's last scope-table line); this repair does not
  change that status.

## 4. Non-claims

No universal fold-clean-chain producer; no change of the residual class;
no promotion. The C/284 tube hypotheses (normal circle bundle over a
compact subset of `C^o`, basepoint on one normal circle, connectors inside
the bundle) are exactly what section 2 verifies.
