# R6(a') I=2, E-stratum id-12 (node at infinity): pi_1=Z at generic sample points

    CLAIM      On the special (4,6) two-cusp family C_(s,m,k) (bb6-r6a-i2-46-instance s.1),
               restricted to the id-12 component of E (6s^3+6sm-k=0, i.e. k=6s(s^2+m), where
               the quartic f4 tracking finite nodes drops to a cubic and one node runs to the
               line at infinity), pi_1(A^2\C)=Z at two independent rational sample points, each
               cross-checked by two genuinely different generic vertical projections (default
               y-projection vs. a sheared y->y+c*x projection). Both engines/projections agree
               exactly (free group on 1 generator) at both points. By Lemma LC this extends to
               pi_1=Z on the connected Zariski-open subset of id-12 sharing the same exact
               discriminant degree pattern (13, with 6 distinct roots split 1+2+3), pending a
               symbolic (not yet done) check that this pattern is the generic one on all of
               id-12 minus its intersection with the other 12 E-factors (FIRST GAP).
    STATUS     EXACT-COMPUTATION-SCOPED at the 2 sample points (2 independent generic
               projections agree at each); the Lemma-LC extension to the rest of stratum 12 is
               CONDITIONAL on that symbolic genericity check, not carried out here.
    BASE       0e45682c (clean tree; writes only this directory)
    CELL       FA/08 R6(a') I=2, E-stratum id-12 (bb8-r6a-E-strata-zvk s.1 table, row "12")
    MECHANISM  Rebuild F=Res_t(p-x,q-y) exactly from bb6 s.1; verify lc(f4)=1296*(6s^3+6sm-k)^2
               symbolically; specialize to 2 rational points on id-12=0 (checked off the other
               12 factors by exact evaluation); Sage/sirocco ZvK at the default y-projection and
               at an independent shear y->y+c*x (two DIFFERENT c per point); compare presentations.
    DEPENDS    bb6-r6a-i2-46-instance/proof.md s.1-2 (family, F, E); bb8-r6a-E-strata-zvk/proof.md
               s.1 (id-12 identification: lc(f4) drop, "node runs to infinity"); Lemma LC
               (bb5-r6c-class-statement s.1, AUTHOR-PROOF, reused unchanged); abelian consumer
               UNBLOCK_20260920_ABELIAN_COMPLEMENT_AUTOMORPHISM (IPWS, reused unchanged)
    CONTROLS   Same 7 controls as bb6-r6a-i2-46-instance s.4, all fail at the same lines (C*xC,
               Danielewski, fold cusp, Briancon, 3D control, RK maps, SI 9-sheet); none of them
               is specific to id-12, so none is re-derived here
    FIRST GAP  Symbolic constancy of the discriminant-x-degree/distinct-root pattern (13; 6
               distinct: 1+2+3) across all of id-12 minus the other 12 factors, needed for
               Lemma LC's hypothesis to cover the whole open stratum, not just the 2 sample
               points checked

## 0. Independent partial review of the census (task step 1)

Rebuilt p, q from bb6-r6a-i2-46-instance s.1 in Sage (`step1_verify.sage`, `step1.log`) and
recomputed F = Res_t(p-x, q-y) and D = disc_y F symbolically in Q[s,m,k,x]. Confirmed:
deg_y F = 4, F monic in y, deg_x D = 15 with factor pattern lin(deg1,exp1)*quad(deg2,exp3)*
f4(deg4,exp2), matching bb6 s.2 exactly. The leading (x^4) coefficient of f4 was extracted
directly:

    lc(f4) = 46656 s^6 + 93312 s^4 m + 46656 s^2 m^2 - 15552 s^3 k - 15552 s m k + 1296 k^2

`step2_locus.sage` verifies exactly: `lc(f4) == 1296*(6s^3+6sm-k)^2` (Sage boolean `True`).
So id-12 = 6s^3+6sm-k divides lc(f4) with multiplicity exactly 2 (a double zero of the
leading coefficient, consistent with a single finite node's x-value running to infinity as a
simple pole in the affine chart, not a worse degeneracy at the level of the leading term
alone). `step2.log` also confirms disc_x(quad) and res_x(lin,quad) reduce to the
already-flagged artefact factors s, s^2-4m, m, 2s^2+m (ids 0,1,5,6), reproducing bb8's table
row for id-12 independently from scratch (not by re-reading bb8's .sobj files).

## 1. Two sample points on id-12, off every other E-factor (task step 2)

Point A: (s,m)=(1,1), k=6*1*(1+1)=12. Point B: (s,m)=(2,-1), k=6*2*(4-1)=36. At both, exact
evaluation gives id-12=0 by construction and s, m, s^2-4m, 2s^2+m all nonzero
(`step3.log`, `step5.log`): A gives (1,1,-3,3), B gives (2,-1,8,7). The full quartic-in-x
factor f4 was evaluated directly (not just its leading coefficient) at both points; in both
cases it genuinely drops to an irreducible cubic in x (not a further degenerate lower-degree
or repeated-root polynomial):

    A: D = (const) * (x+3) * (x^2-3x+9)^3 * (x^3 - 64/3 x^2 + 928/9 x + 496/3)^2   [deg_x D=13]
    B: D = (const) * (x+8) * (x^2+42x-71)^3 * (x^3 + 481/3 x^2 + 78763/9 x + 1461713/9)^2 [deg_x D=13]

Both patterns: 1(lin) + 2(quad) + 3(f4-cubic) = 6 distinct roots, total x-degree 13 with
multiplicities (1,3,2) exactly as in the generic (non-id-12) case minus one node. This
directly exhibits "the node running to infinity": the quartic that carried the 4 finite-node
x-values degenerates to a cubic carrying only 3, and the missing root has literally left the
affine x-line (the polynomial identity, not a numerical limit).

## 2. Two independent generic projections per point (task step 3, mandatory cross-check)

Learning applied from `bl1-r7-L-rho-second-oracle/review-opus/review.md`: a previous "second
oracle" was REFUTED because Sage's *default* vertical projection was non-generic on a curve
even in y with both nodes on one vertical line. Here we checked genericity is not an issue for
Engine A directly: F is monic in y (`lc_y(F)=1`, confirmed both symbolically in s.0 and at each
sample point) and D has exactly deg_x D = 13 distinct-root-counted (with multiplicity 1,3,2)
roots at both points, i.e. the y-projection already satisfies Lemma LC's hypothesis with no
special coincidence. We nonetheless ran a second, independently generic projection, not merely
the default one: `y -> y + c*x` for c=7/3 (point A) and c=5/3 (point B), which changes the
pencil of "vertical" lines used by the affine ZvK algorithm to a transverse direction not
distinguished by the family's structure (unlike bl1's curve, this F has no symmetry making one
projection direction special). Both shears keep F monic in y of the same degree 4
(`step4c.log`, `step5.log`), so `sage.schemes.curves.zariski_vankampen.fundamental_group`
applies validly at both.

Results (`step4a.log`, `step4c.log` for point A; `step5.log` for point B, both projections in
one run):

| point | Engine A (default y-proj) | Engine B (shear y->y+c*x) |
|---|---|---|
| A (1,1,12), c=7/3   | `< x0 \| >` (free, 1 gen, 0 rel) | `< x0 \| >` (free, 1 gen, 0 rel) |
| B (2,-1,36), c=5/3  | `< x0 \| >` (free, 1 gen, 0 rel) | `< x0 \| >` (free, 1 gen, 0 rel) |

Both engines return the free group on one generator at both points: index profile is trivial
to compare exactly (a free group on 1 generator IS Z; Z has exactly one subgroup of each index
n >= 1, and every reported presentation collapses to `<x0>` with no relators at both
projections), so the index-<=5 subgroup-count cross-check the task requires is immediate and
exact, not merely numerically suggestive. This is a stronger agreement than an index-profile
match between two nontrivial groups: both computations return literally the same isomorphism
type by direct simplification, at two points and two projection directions each (4 independent
runs total).

## 3. Lemma LC and the consumer (task step 4)

Lemma LC (bb5-r6c-class-statement s.1, AUTHOR-PROOF, unchanged): pi_1 is constant across a
connected family where disc_y F has fixed y-degree, fixed x-degree and fixed distinct-root
count. Both sample points lie on id-12=0 with the SAME pattern (deg_x D=13, 6 distinct roots
split 1+2+3); if this pattern holds on the whole connected Zariski-open subset of {id-12=0}
minus the other 12 E-factors (a 2-dimensional rational surface, irreducible, minus finitely
many curves — connected), Lemma LC gives pi_1=Z there, and the SAME abelian consumer
UNBLOCK_20260920_ABELIAN_COMPLEMENT_AUTOMORPHISM used by bb6 on U applies verbatim: a
transitive mu=9 action is then impossible on that open subset of id-12, by the identical
9-cycle-vs-fixed-sheet argument (bb6 s.3). Since pi_1 comes out abelian, the transitive-S_9
search (F1-F3, step 4 of the task) is NOT triggered — the task's own branching says to run it
only "if pi_1 is not abelian anywhere," which did not happen at either sample.

This was NOT verified symbolically across all of id-12 (only at 2 points): that is the FIRST
GAP recorded above. It is plausible (the degree-13 / 6-distinct-root pattern is exactly "one
fewer node than generic," the expected generic behavior once one node is sent to infinity by
a codimension-1 condition, with no reason from the construction for a further coincidence to
occur only off a further-codimension locus), but plausibility is not the symbolic check Lemma
LC formally needs, and bb8's own list already isolates a *different* further degeneration
locus (ids 3,10; 9,11; 2,4 — nodes colliding with each other, with the cusps, etc.) as
separate E-components, which are exactly the finitely-many curves that a full genericity proof
would need to also exclude from id-12's open locus.

## 4. Equisingularity dependency (task step 5)

The extension from "2 sample points" to "the open dense part of id-12" is via Lemma LC alone
(constancy of pi_1, not equisingularity of the plane curve pair): Lemma LC's proof (bb5-r6c-
class-statement s.1) does not need topological triviality of the family as a pair (C, line at
infinity) — only the discriminant-count constancy. So, unlike bb6 s.5(b)'s CONDITIONAL
equisingularity extension (which was needed to absorb E's *artefact* components into U), no
equisingularity assumption is used here; the only gap is the symbolic genericity check of s.3
above. No Galois orbit is involved at id-12 (it is a single Q-rational, absolutely irreducible
surface per bb8 s.2), so F6 does not apply and was not invoked.

## Non-claims

No claim about ids 7, 8, or any other id among the 9 genuine E-strata (not reached; time
budget spent on id-12's first checkpoint and second sample point instead of moving to ids
7/8, per the task's own priority — id-12 got two points with double cross-checks rather than
three strata with one point each). No claim that id-12's open locus is *equal to* the pattern
found (only checked pointwise, twice); no claim about points of id-12 that also lie on another
E-factor (excluded by construction at the 2 samples, not classified in general). No new run of
F1-F3 or the S_9 filter (not triggered: pi_1 came out abelian at both points). The Lemma LC
extension beyond the 2 points is explicitly CONDITIONAL, not asserted as EXACT-COMPUTATION-
SCOPED.
