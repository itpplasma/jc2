# R6(a') id-12 residue curves: pi_1 at 6 open c-values plus s=0

    CLAIM      On id-12 of the special (4,6) mu=9 family (k=6s(s^2+m)), at a generic point of
               each of the 6 assigned residue curves c=m/s^2 in {-2,8/81,4/3,-32,-3/4,-12} and
               at a generic point of the s=0 stratum, pi_1(A^2\C) is: Z at c=-2, 4/3, -32, -3/4
               (4 curves); a nonabelian 3-generator/4-relator group, abelianization Z, NOT
               isomorphic to B_3 by low-index profile, at c=8/81 and c=-12 (2 curves, identical
               profile at both -> plausibly the same isomorphism type); B_3 (trefoil relation)
               at s=0, m=1, matching the c=0 point exactly. Ids 7, 8 and the other 6 genuine
               E-strata are NOT reached (time budget).
    EVIDENCE   EXACT-COMPUTATION-SCOPED per point (2 independent sirocco ZvK engines agree
               exactly at every point: default vertical projection and genuine shear
               X->X-(1/3)Y); no Lemma-LC constancy claim is made along any curve.
    BASE       6ec31595 (origin/main HEAD at start; writes only this directory)
    CELL       FA/08 R6(a') I=2, id-12 residue curves (bl2-r6a-E-stratum12-pi1's 9-curve
               U12 boundary, 6 of 8 c-values not covered by bl3's c=0 check)
    MECHANISM  Same family construction as bb6/bl2/bl3 (p,q from bb6 s.1, F=Res_t(p-x,q-y));
               numeric (s,m,k) substitution on each residue curve at s=1 (or a smaller-height
               rescaling on the same curve for cD, cF, since the family's (s,m,k)->
               (ls,l^2m,l^3k) grading is a plane automorphism and does not change pi_1's
               isomorphism type); sirocco ZvK at 2 engines per point; GAP group ID by
               simplification, abelian invariants, and low-index-subgroup profile to index 7
               for the 2 nonabelian non-B_3 groups.
    DEPENDS    bb6-r6a-i2-46-instance (family); bb8-r6a-E-strata-zvk (13-factor E census, ids);
               bl2-r6a-E-stratum12-pi1 (U12's 9-curve boundary list, reused unchanged);
               bl3-r6a-u12-independent-check (checkpoint values reproduced, s.2 below)
    CONTROLS   Same 7 controls as bb6/bl2/bl3 s.4 (C*xC, Danielewski, fold cusp, Briancon, 3D
               control, RK maps); none touches this cell (plane ZvK input, not their source
               shape); not re-derived, see FIRST GAP
    FIRST GAP  No Lemma LC constancy check along any of these 6 curves (only 1 point each);
               cB and cF's "other" group not proven isomorphic to each other, only shown to
               share the same low-index profile to index 7 (necessary, not sufficient); ids 7,
               8, and 6 more genuine E-strata never reached; consumer applicability for the
               nonabelian points not analyzed (see s.4)

## 0. Checkpoint (task's mandatory first step)

Reproduced with this packet's own script (`pi1_point.sage`), independent of bl2/bl3's scripts:

| point | (s,m,k) | engine | result |
|---|---|---|---|
| U12 generic D | (1,2,18) | default | `<x0\|>` = Z, 5.2s |
| U12 generic D | (1,2,18) | shear X->X-(1/3)Y | `<x0\|>` = Z, 5.8s |
| residue c=0, E | (1,0,6) | default | trefoil rel, B_3, 3.6s |
| residue c=0, E | (1,0,6) | shear | trefoil rel, B_3, 0.7s |

Both match bl2/bl3 exactly (same isomorphism type; the c=0 relator string
`x1*x0*x1*x0^-1*x1^-1*x0^-1` is letter-for-letter the same as bl3's). Checkpoint passed.

## 1. Sample points

Genericity: for each c, s=1 (or a rescaled s on the same curve for cD/cF to shrink
coefficients — legal since (s,m,k)->(ls,l^2 m,l^3 k) is a linear plane automorphism, so pi_1's
isomorphism type is unchanged), m=c, k=6s(s^2+m). Checked exactly that only the ONE targeted
factor among the 9 U12-boundary curves vanishes at each point (no accidental intersection with
another residue curve).

| tag | c | (s,m,k) used | zero factor (only one) |
|---|---|---|---|
| cA | -2 | (1,-2,-6) | 2s^2+m |
| cB | 8/81 | (1,8/81,178/27) | 81m-8s^2 |
| cC | 4/3 | (1,4/3,14) | 3m-4s^2 |
| cD | -32 | (1/4,-2,-93/32) | 32s^2+m |
| cE | -3/4 | (1,-3/4,3/2) | 3s^2+4m |
| cF | -12 | (1/2,-3,-33/4) | 12s^2+m |
| s0 | (s=0 stratum) | (0,1,0) | s |

## 2. pi_1 results (2 engines each, exact agreement at every point)

| tag/curve | group (default) | group (shear) | agree | GAP ID |
|---|---|---|---|---|
| cA (2s^2+m) | `<x0\|>` | `<x0\|>` | Y | Z |
| cB (81m-8s^2) | 3 gen/4 rel, abinv [0] | 3 gen/4 rel, abinv [0] (relabeled) | Y (isomorphic presentations, gens shifted) | nonabelian, abinv Z, NOT B_3 (low-index profile 2,3,4,6,8,9 to index 7, vs B_3's 2,4,7,9,17,24) -> "other" |
| cC (3m-4s^2) | `<x0\|>` | `<x0\|>` | Y | Z |
| cD (32s^2+m) | `<x0\|>` | `<x0\|>` | Y | Z |
| cE (3s^2+4m) | `<x0\|>` | `<x0\|>` | Y | Z |
| cF (12s^2+m) | 3 gen/4 rel, abinv [0] | 3 gen/4 rel, abinv [0] (relabeled) | Y | nonabelian, abinv Z, NOT B_3; low-index profile 2,3,4,6,8,9 to index 7, IDENTICAL to cB's profile (plausibly same isomorphism type, not proven) |
| s0, m=1 | trefoil rel | trefoil rel | Y | B_3 |

Raw logs: `logs_cA.txt` ... `logs_s0.txt` (stdout of `pi1_point.sage` runs), `gap_id2.g`/
`gap_li.g` (cB simplification and low-index), `gap_cF.g` (cF low-index), `gap_b3.g` (B_3
reference profile for comparison).

## 3. F6 (Galois orbits)

Not invoked. Each of the 6 c-values and s=0 is a single Q-rational point on its own Q-rational
residue curve (a line/plane curve in (s,m), per bl2's 9-curve list, all with rational
coefficients); there is no nontrivial Galois conjugate orbit at a single rational sample point
for F6 to act on. (F6 would matter for R6(c)'s degree-4/6/11 orbits, a different cell.)

## 4. Consumer check (task's explicit require-first step)

The Lemma-LC abelian consumer (UNBLOCK_20260920_ABELIAN_COMPLEMENT_AUTOMORPHISM) needs pi_1
abelian (in fact = Z, using the full abelianization, not a finite quotient — bl3 s.3 already
established F6/finite-quotient methods are orthogonal to this consumer). It therefore applies,
in principle, at cA, cC, cD, cE (all Z) but NOT at cB, cF, or s=0 (nonabelian): matching the
c=0 pattern from bl3, being on the U12 boundary (a further-degenerate stratum) sometimes but
not always breaks the consumer's hypothesis. No exclusion is drawn here (single points only,
no Lemma-LC constancy argument attempted for any curve — that is the FIRST GAP, same caveat as
bl2/bl3).

## Non-claims

No claim about ids 7, 8, or the other 6 genuine E-strata (bb8's ids 2,3,4,9,10,11 not reached).
No claim that cB and cF give isomorphic groups (same low-index profile to index 7 only).
No Lemma-LC constancy verified along any of the 6 curves or s=0 (pointwise ECS only, as at
bl2/bl3). No claim beyond s=1 (or the rescaled s for cD/cF): genericity along each curve beyond
this one sample point per curve is not checked. Controls unchanged from bb6/bl2/bl3, not
re-derived (same failure lines, s.4 of those packets).

## FIRST GAP (repeated from the 15-line card)

Per-curve Lemma-LC constancy (discriminant-degree/distinct-root-count pattern fixed along the
whole open curve, not just at one point) is not checked for any of the 6 curves or s=0; the
6-of-8 c-values done here plus bl3's c=0 leaves only c=1/4 (=s^2-4m, which is id-1, a different
top-level E-component "outside I=2", not part of this task's list) covered among the 8
c-parametrized residue curves. Ids 7, 8 and 6 further genuine E-strata (bb8's ids 2,3,4,9,10,
11) remain completely open for pi_1.
