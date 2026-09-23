# R6(a') I=2, mu=9 survivor: id-12 residue curve c=-12 excluded (nilpotent-monodromy, F1)

    CLAIM      The last open id-12 residue curve c=m/s^2=-12 of the special (4,6) two-cusp
               mu=9 survivor (e=4,c=2,J=2,L=0) is EXCLUDED at every point. On the RECONCILED
               presentation (the exact 4 relators logged by bl4's own sirocco run at the
               c=-12 sample, not the mismatched gF.g/gap_cF.g transcription), pi_1 has, up to
               conjugacy, EXACTLY ONE index-9 subgroup class; it is NORMAL with quotient C9.
               Transitive degree-9 monodromy therefore factors through C9 (nilpotent), F1
               forces mu=1, contradicting mu=9. The grading-orbit lemma extends the point
               exclusion to the whole curve.
    EVIDENCE   EXACT-COMPUTATION-SCOPED. Two independent oracles (GAP LowIndexSubgroupsFpGroup;
               an own from-scratch Sims-style C/Python enumerator) agree exactly on the
               RECONCILED, logged presentation: class counts by index 1..9 =
               1,1,1,1,2,2,1,1,1; the index-9 class is normal, image order 9, abelian (=C9),
               all three generator images equal (the same 9-cycle). Provenance of the mismatch
               is documented (s.1). The orbit lemma (bm2-r6a-residue-curves-grading-orbits) is
               AUTHOR-PROOF and reused unchanged.
    BASE       f6baa25b729faa3033433da76438b4936438d6ed (git status showed only pre-existing
               untracked sibling dirs; writes only this directory)
    CELL       FA/08 R6(a') I=2, (4,6) mu=9 two-cusp survivor (e=4,c=2,J=2,L=0), id-12 residue
               curve c=-12 (k=6s(s^2+m), nonabelian 3-gen/4-rel pi_1)
    MECHANISM  Regenerate/verify the exact sirocco relators at (s,m,k)=(1/2,-3,-33/4)
               (on id-12 and on c=-12, checked exactly); run index<=9 LowIndexSubgroupsFpGroup
               census with GAP and with an independent own enumerator on that exact
               presentation; identify the unique index-9 class as normal with quotient C9;
               apply F1 (nilpotent transitive monodromy => mu=1); apply the grading-orbit
               lemma phi_l=(l^4x,l^6y), C_(s,m,k)->C_(ls,l^2m,l^3k), to cover the whole c=-12
               orbit (s!=0) from the one sample point.
    DEPENDS    bl4-r6a-residue-curves-pi1 (logged sirocco presentation at the c=-12 sample,
               logs_cF.txt, reused unchanged); bm2-r6a-residue-curves-grading-orbits
               (AUTHOR-PROOF orbit lemma, already states c=-12 is orbit-constant but
               nonabelian); bm2-r6a-nonabelian-residue-mu9-census + its review-opus/review.md
               (F1 argument template R1-R2, applied here to c=8/81; R4 flagged the c=-12
               provenance gap and gave an unpromoted cFD hybrid result, corroborated here);
               bb6-r6a-i2-46-instance (family, mu=9 ledger); research/r30-general-polar-rules/
               frontier-monodromy-global-20260920/01-no-galois-intermediate-and-nilpotent-
               exclusion.md (F1, Luna IPWS)
    CONTROLS   Same 7 as bb6/bl2/bl3/bl4/bm2 s.4 (C*xC, Danielewski, fold cusp, Briancon, 3D
               control docs/control-normalization.md, RK maps): none touches this cell (finite
               census on an already-computed plane pi_1); see s.4 for the (x,y)->(x^9,y) control
    FIRST GAP  The reconciled presentation is verified only at the one sample point
               (s,m,k)=(1/2,-3,-33/4); the orbit lemma (already AUTHOR-PROOF, s.3) supplies the
               rest of the curve without a second census. gF.g/gap_cF.g's actual provenance
               (which run, which simplification) is still unrecorded, only shown inequivalent
               to the logged output as presented

## 1. Provenance reconciliation (step 1)

`bl4-r6a-residue-curves-pi1/logs_cF.txt` logs, for the exact sample point
`(s,m,k)=(1/2,-3,-33/4)`, the default (y-projection) sirocco run's 4 relators
(`default(y-proj): rels=[...]`, first relator `x1*x3^-1*x1^-1*x3^-1*x1*x3`). Checked
`(1/2,-3,-33/4)`: `s^2+m = -11/4`, `6s(s^2+m) = -33/4 = k` (on id-12), `c=m/s^2=-3/(1/4)=-12`
(on the c=-12 curve). `bl4-r6a-residue-curves-pi1/gap_cF.g`, and the bm2 packet's identical
`gF.g`, use a DIFFERENT 4-relator set: it is missing the logged first relator entirely, has a
4th relator absent from the log, and its 3rd relator does not match the logged 4th relator as a
string. This is the mismatch flagged (unpromoted) by `bm2-.../review-opus/review.md` R4. We do
not re-run sirocco (2 min budget; bl4's own run is the primary record and is directly usable):
instead we build `gap_cF_logged.g` / `own_lowindex.py` from the exact 4 relators AS LOGGED, and
census that presentation directly, reconciling by using the authoritative source (the log) over
the unexplained transcription. (`own_lowindex.py`'s adaptation of the reviewer's C/Python
Sims-backtracker is the only text edit; the algorithm itself is untouched.)

The review's own `review-opus/gap_cFD.g` is a hybrid (logged relator 1 + gap_cF.g's relators
1-3, dropping gap_cF.g's 4th and the logged relators 2-4) that happened to give the same answer;
it is not the logged presentation. Below we run the exact logged 4-relator presentation, not the
hybrid, closing that residual gap.

## 2. Two-oracle census on the exact logged presentation (step 2, first checkpoint)

`gap_cF_logged.g` (GAP `LowIndexSubgroupsFpGroup`, index<=9, `timeout 120`, `logs_gap_cF_
logged9.txt`):

    classes by index: [ 1, 1, 1, 1, 2, 2, 1, 1, 1 ]
    img size 9 abelian true normal true
    abinv G: [ 0 ]

`own_lowindex.py` -> C port `lowindex_cF_logged` (own from-scratch Sims-style coset-table
backtracker, independent of GAP; `words_cF_logged.h` generated mechanically from the same
relator strings; `timeout 120`, 7,422,475 search nodes, `raw_cF_logged9.txt` post-processed by
`analyze.py`, `logs_own_lowindex_cF_logged9.txt`):

    index 1: subgroups 1, classes 1, cumulative 1
    index 2: subgroups 1, classes 1, cumulative 2
    index 3: subgroups 1, classes 1, cumulative 3
    index 4: subgroups 1, classes 1, cumulative 4
    index 5: subgroups 6, classes 2, cumulative 6
    index 6: subgroups 7, classes 2, cumulative 8
    index 7: subgroups 1, classes 1, cumulative 9
    index 8: subgroups 1, classes 1, cumulative 10
    index 9: subgroups 1, classes 1, cumulative 11
      perms [(1,3,0,5,2,7,4,8,6),(1,3,0,5,2,7,4,8,6),(1,3,0,5,2,7,4,8,6)] all-equal True abelian True

Both oracles agree exactly, on the exact logged (reconciled) presentation: class-by-index
profile `1,1,1,1,2,2,1,1,1`; a unique index-9 class; it is normal (GAP `IsNormal`); the
quotient/image has order 9 and is abelian (own oracle: all 3 generators act as the SAME 9-cycle
`(1,3,0,5,2,7,4,8,6)`, so the image is the cyclic group C9 generated by that one permutation).
This reproduces the reviewer's unpromoted cFD finding (R4) and the c=8/81 profile, now on the
authoritative logged relators rather than a hybrid. Checkpoint reached.

## 3. F1 and the grading-orbit lemma (step 3)

Exactly as `review-opus/review.md` R1 applies at c=8/81: over T\C the Keller map is finite étale
of degree mu=9, source connected, so pi_1(A^2\C) acts transitively on 9 sheets; transitive
degree-9 actions correspond to index-9 subgroup classes up to conjugacy. Here there is exactly
one, normal with quotient C9, so the monodromy image G=C9 is nilpotent. F1 (nilpotent monodromy
forces N=1) then gives a Keller degree of 1, contradicting mu=9. (Second route, independent of
F1: the ledger's d=mu-e=5 retained sheets are unramified, so a generic meridian fixes 5 of 9
points; but every meridian maps to a generator of the C9 quotient, i.e. a fixed-point-free
9-cycle — contradiction on its own.) So the survivor is excluded at the sample point.

`bm2-r6a-residue-curves-grading-orbits` (AUTHOR-PROOF, reused unchanged) already proves, from
the weighted-homogeneity of p',q' in (t,s,m,k) with weights (1,1,2,3) and c=m/s^2 weight 0, that
(s,m,k) -> (l s, l^2 m, l^3 k) is realized by the explicit plane automorphism
phi_l(x,y)=(l^4 x, l^6 y), carrying C_(s,m,k) to C_(ls,l^2m,l^3k); for fixed c and s!=0 the
residue curve is exactly the single C^*-orbit through (1,c,6(1+c)). That packet's own text
already records "c=8/81,-12 are likewise constant along their curves, but nonabelian, so the
consumer still does not apply" — i.e. pi_1's isomorphism type (indeed the whole conjugacy-class
structure, since phi_l is a plane automorphism carrying the curve-complement pi_1 isomorphically)
is constant along the whole c=-12 curve. Combined with s.2, the index-9-class-is-normal-C9
property, hence the F1 contradiction, holds at every point of c=-12, s!=0. The point k=6s(s^2+m)
with s=0 is not on this orbit (l=0 excluded; s=0 is the separately-treated stratum, matching the
grading-orbit packet's control) and is a NON-CLAIM here.

## 4. Controls

- `(x,y)->(x^9,y)`, `C={x=0}`: pi_1(A^2\C)=Z, C9 action, genuine degree-9 étale cover exists.
  This is not a counterexample to F1's hypotheses: the map has Jacobian identically constant
  (J=0 on C, no Keller mate at all — it is not itself a Keller pair of the relevant kind), so
  F1's "N=1 for a genuine plane Keller pair" premise is vacuous here, matching the c=8/81
  review's R5. Same as in that review, restated for this packet's self-containedness.
- Danielewski étale A^2->Y_(l+1) (review-luna/review.md): different target, not this plane
  complement; not touched.
- Fold cusp W=(z^3+wz,w); Briancon (no mate): different singular germs; not touched.
- 3D control (`docs/control-normalization.md`): F1/nilpotent-monodromy is dimension-free but is
  applied here only to this specific plane curve's pi_1 and ledger; nothing 3D-specific enters,
  so the 3D control is not engaged and gives no contradiction.
- RK maps: different construction; not touched.
- sirocco anchor: ECS, as stated — the underlying presentation (bl4's logged run) is itself an
  unreviewed 2-min-budget exact computation, not a formal derivation; this packet's contribution
  is the reconciliation and the two-oracle census on top of it, not a re-verification of sirocco
  itself.

## Non-claims

Nothing here concerns ids 7 or 8, the other 6 genuine E-strata, R6 depth>=2, R6(b)/(c), or any
claim that the c=8/81 and c=-12 groups are isomorphic to EACH OTHER (only that each, separately,
has the normal-C9-index-9 property forcing its own F1 contradiction). The gF.g/gap_cF.g
provenance is documented as a mismatch, not traced to its origin.
