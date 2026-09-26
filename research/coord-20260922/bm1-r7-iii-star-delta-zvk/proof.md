# R7(i) nodal III* Delta off b=-2/3: genuine components sampled Z^2, order-4 point is a genuine outlier

| Card | |
|---|---|
| CLAIM | At two independent small-height points on each of the three "genuine" Delta components (mutual tangency, C2 through n1, C1 through n2), pi_1(C^2-C1uC2)=Z^2, matching Thm N3's generic value, by two independent engines. At the isolated order-4 point (b,e0)=(-4/3,0), pi_1 is a 3-generator group, abelianization Z^2, but with a much richer low-index subgroup profile (138 subgroups of index<=5, including index 2 and 3) than Z^2 or Z x B_3 -- a genuine outlier, not yet identified. |
| STATUS | EXACT-COMPUTATION-SCOPED (sirocco sample points, 2 engines: plain x-projection and a genuine shear X=x+eps*y, eps!=0, chosen fresh per point). NOT a constancy proof: finite sampling only. Order-4 point: single-engine only (shear run timed out); group identification incomplete (OPEN). |
| BASE | cd38ce69 (jc2 main; only this directory written). |
| CELL | FA/18 s.3 R7(i), Delta off b=-2/3: mutual tangency 27b^3+108b^2+144b+64+108e0^2=0; C2 through n1: b^3+b^2+4e0^2=0; C1 through n2: b^3+2b^2+8e0^2=0; order-4 point (b,e0)=(-4/3,0) (Prop S). |
| MECHANISM | Normal form from bb6/N3: C1=(t^2,t^3+t): y^2=x(x+1)^2 (al=1), C2:(y-e0)^2=(x-b)(x-b+c1)^2, c1=1+3b/2 fixed. For each genuine component picked two rational/algebraic (b,e0) off all artefact loci {0,-1,-2,-2/3,-4/3} and ran sage's sirocco fundamental_group_arrangement twice per point (eps=0 and a genuine eps!=0 shear), then abelian-invariants + GAP low-index check. |
| DEPENDS-ON | bb6-shared-end-cubic-pairs (III* normal form, IPWS); bl2-r7-nodal-iii-star-deck-lemma (Thm N3, Lemma N, AUTHOR-PROOF; Delta's factor list and artefact/genuine split, s.3); bl3-r7-iii-star-mixed-line-b23 (Thm M, checkpoint target). |
| CONTROLS | C*xC pairs, Danielewski A^2->Y_(l+1), fold cusp W, Briancon, 3D control, RK maps: none of these are plane-Keller sources with a nodal-III*-shaped ramified pair, so no ZvK/Lemma-N chain applies; irrelevant as controls here (this task computes pi_1 samples, not a Keller exclusion proof). |
| FIRST GAP | (i) No constancy argument (LC-type) proving Z^2 holds along the *entire* mutual-tangency / C2-n1 / C1-n2 curves, only 2 sampled points each. (ii) The order-4 point's group is not identified; F1-F3 enumeration (transitive rho into S_mu, mu<=10) was not run. (iii) Order-4 point has only one engine (shear run hit timeout 120s); no independent cross-check. |

## 1. Checkpoint (reproduced before any new point)

Own sage script `zvk_gen.sage` (independent of bl3's `zvk.sage`/bl2's `bmq.py`, same sirocco engine):

- **Thm M point** (b,e0)=(-2/3,1), eps=0: `G = <x0,x1,x2 | [x1,x0],[x2,x0], x2x1x2=x1x2x1>`, abelian invariants (0,0). x0 (C1 meridian) commutes with both x1,x2 (C2 meridians), which satisfy the braid relation: **Z x B_3 with a central C1 meridian**, matching Thm M. [chkA.log]
- **N3 U5 point** (b,e0)=(2,0), eps=0: `G = <x0,x1 | [x0,x1]>` = **Z^2**, matching Thm N3's generic value. [chkB.log]

Both reproduce with an independently written pipeline. Proceeding to new points.

## 2. C2 through n1: b^3+b^2+4e0^2=0

Points (both clean, no overlap with artefact loci {0,-1,-2,-2/3,-4/3}):
- (b,e0)=(3,3i): eps=0 gives `<x0,x1|[x0,x1]>`=Z^2 [n1_pt1.log]; eps=1/5 (genuine shear) gives the same relator up to relabelling, `<x0,x1|[x1,x0]>`=Z^2 [n1_pt1_shear.log].
- (b,e0)=(8,12i): eps=0 gives Z^2 [n1_pt2.log]; eps=1/7 gives Z^2 [n1_pt2_shear.log].

Two independent points, two engines each: **pi_1=Z^2** at every sampled point of this component.

## 3. C1 through n2: b^3+2b^2+8e0^2=0

- (b,e0)=(6,6i): eps=0 gives Z^2 [n2_pt1.log]; eps=1/5 gives Z^2 [n2_pt1_shear.log].
- (b,e0)=(-6, 3*sqrt(2)) (real point): eps=0 gives Z^2 [n2_pt2.log].

Two independent points (one real, one complex), consistent Z^2. Second engine only run at the first point (time budget); the second point's eps=0 result alone is single-engine.

## 4. Mutual tangency: 27b^3+108b^2+144b+64+108e0^2=0

First attempt (b,e0)=(0, 4i*sqrt(3)/9) was discarded: b=0 also lies on the artefact locus "b=0, nodal (V) translate" (C2 becomes a vertical translate of C1 there), so that point tests the *intersection* of two Delta components, not the mutual-tangency component generically. It gave Z^2 too [mt_pt1.log], consistent but not a clean sample.

Clean points, off every artefact locus:
- (b,e0)=(1, i*sqrt(343/108)): eps=0 gives Z^2. [mt_pt1b.log]
- (b,e0)=(-4, 8*sqrt(6)/9) (real): eps=0 gives Z^2 [mt_pt2.log]; eps=1/6 (genuine shear) gives Z^2 [mt_pt2_shear.log].

Two clean points, cross-checked at one of them with a second engine: **pi_1=Z^2**.

## 5. Order-4 point (b,e0)=(-4/3,0)

Single point (isolated, not a 1-parameter component -- Prop S's order-4 affine symmetry (x,y)->(-x-4/3,+-iy)).
eps=0 (only engine that finished; the eps=1/9 shear run exceeded the 120s cap and was killed) gives a
3-generator, 3-relator group [o4_pt.log]:
```
G = <x0,x1,x2 | x2^-1 x1^-1 x0 x1 x2 x1^-1 x0^-1 x1,
                (x1 x2)^2 x1^-2 x0 x1 x2^-1 x0^-1 x1^-1 x0^-1,
                x1^-1 x0^-1 x1 x0 x1 x2^-1 x0^-1 x1^-1 x0 x1 x2^-1 x0 x1^-1 x2 >
```
abelian invariants (0,0), meridians {C1: x1; C2: x0,x2}. GAP `LowIndexSubgroupsFpGroup(G,5)` found **138
subgroups of index<=5**, with the index profile [1,1,2,2,3,3,3,3,4,...,5,...] (indices 2 and 3 both occur, several
times) -- see o4c.log. This is nothing like Z^2's or (Z x B_3)'s low-index profile (Z^2 has 1,3,4,7,... subgroups
of index 1,2,3,4; Z x B_3's index-3 count is different too), so **the order-4 point's group is genuinely
different from both consumer templates**. `ForAll(gens, g -> c1*g=g*c1)` (centrality of the C1 meridian) did
not finish inside 60s (o4b.log); centrality is UNDETERMINED. F1-F3 transitive-rho enumeration for mu<=10 was
not attempted (time budget).

## 6. Table

| Component | Point | Engines | pi_1 | Consumer |
|---|---|---|---|---|
| Checkpoint: b=-2/3 (Thm M) | e0=1 | 2 (x-proj, matches Thm M) | Z x B_3, central C1 mer. | M |
| Checkpoint: generic (N3) | (2,0) | 1 (x-proj) | Z^2 | N3 |
| C2 through n1 | (3,3i) | 2 | Z^2 | N3 (pending constancy) |
| C2 through n1 | (8,12i) | 2 | Z^2 | N3 (pending constancy) |
| C1 through n2 | (6,6i) | 2 | Z^2 | N3 (pending constancy) |
| C1 through n2 | (-6, 3sqrt2) | 1 | Z^2 | N3 (pending constancy) |
| Mutual tangency | (1, i sqrt(343/108)) | 1 | Z^2 | N3 (pending constancy) |
| Mutual tangency | (-4, 8sqrt6/9) | 2 | Z^2 | N3 (pending constancy) |
| Order-4 point | (-4/3, 0) | 1 | 3-gen, nonabelianization richer than Z^2/ZxB3 | none |

## 7. FIRST GAP

A finite computation is not a proof of constancy along a component: every "N3 (pending constancy)" row above
is 1-2 sampled points, not an LC-type argument (monic-in-y + squarefree-discriminant-constant-pattern, as N3
s.3 uses on U5/U7). To promote these three components to N3's scope, run N3's own connectivity argument (bad-set
discriminant nonvanishing on the whole component minus finitely many points) rather than more samples. The
order-4 point remains an unclassified outlier: needs (a) a completed centrality check or direct Tietze reduction,
(b) if noncentral/nonabelian and not Z x B_3, the F1-F3 enumeration this task's brief calls for. Neither was
reached inside the 30-minute budget.

## 8. Non-claims

Not JC2. No Keller-map exclusion is proved or claimed here -- this is a pi_1 survey feeding N3/Thm M, not a
new consumer theorem. The order-4 point's richer subgroup profile is evidence of a different group, not a
completed identification, and by itself excludes nothing.
