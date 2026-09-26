# R6(a') I=2 mu=9 survivor: bb8 E-strata ids 7, 8 excluded off finite exceptional loci; ids 2,3,4,9,10,11 OPEN

    CLAIM      On bb8's genuine E-strata id7 (k=54s^3-30sm) and id8 (k=6s^3-6sm) of the special
               (4,6) two-cusp mu=9 family, each stratum is weighted-homogeneous of grading-degree
               3 under phi_l(s,m,k)=(ls,l^2m,l^3k), hence a cone over the residue curve c=m/s^2;
               pi_1(A^2\C) is constant along s!=0 by the exact phi_l isomorphism (bm2's orbit
               lemma, not Lemma LC). At the generic anchor c=1, pi_1 is a 2-generator (id7) /
               4-generator (id8) nonabelian group, abelianization Z, NOT isomorphic to B_3 (index
               <=9 subgroup-count mismatch: 15 vs 52 for id7's group). id7's group has a UNIQUE
               index-9 subgroup, giving a transitive degree-9 permutation image of order 9
               (nilpotent, a 3-group); by filter F1 this cannot carry mu=9 local source data, so
               id7 is EXCLUDED on the whole residue curve s!=0 off 3 named exceptional c-values.
               id8's index-9 census did not finish inside the 120s budget (index<=8 done, 173
               subgroups, 62s; growth trend forbids index 9 in budget): id8's exclusion is
               therefore NOT reached, only reduced to a well-posed finite GAP question. ids
               2,3,4,9,10,11 were not reached at all (time budget); the same cone/orbit mechanism
               applies formally to each (all 9 genuine ids are weighted-homogeneous by
               construction, being resultants/discriminants of a weighted-homogeneous family)
               but no parametrization or pi_1 point was computed for them.
    STATUS     id7: EXACT-COMPUTATION-SCOPED exclusion (2-engine ZvK match, GAP census exact,
               own-enumerator cross-check corroborating, not exhaustive). id8: EXACT-COMPUTATION-
               SCOPED pi_1 value only, no exclusion (census incomplete). ids 2,3,4,9,10,11: OPEN,
               not attempted.
    BASE       cb36594a (writes only this directory; no other files touched)
    CELL       FA/08 R6(a') I=2 special (4,6) mu=9, bb8's genuine E-strata ids 7,8 (of 2,3,4,7,
               8,9,10,11; id 12 already closed per bm2-r6a-residue-curves-grading-orbits)
    MECHANISM  bb8's stratification (own 2-point multiplicity re-check, s.1) + weighted-grading
               cone/orbit lemma (s.2, reusing bm2's exact phi_l argument, no Lemma LC needed) +
               2-engine sirocco ZvK at generic anchors (s.3) + GAP low-index-9 census / F1 (s.4)
    DEPENDS    bb8-r6a-E-strata-zvk/proof.md (13-factor table, UNREVIEWED, re-checked here s.1);
               bb6-r6a-i2-46-instance/proof.md s.1 (p,q family); bm2-r6a-residue-curves-grading-
               orbits (orbit lemma, reused verbatim); F1 (r30.../01-no-galois...md, reused as in
               bm2-r6a-nonabelian-residue-mu9-census)
    CONTROLS   C*xC, Danielewski A^2->Y_(l+1), fold cusp W=(z^3+wz,w), Briancon, 3D control, RK
               maps: none touches this cell (a plane-curve ZvK input from an exact polynomial
               family, not any of their source shapes) -- same as every prior packet in this
               chain (bb6/bl2/bl3/bl4/bm2 s.4); Luna A4 control (autonomous-20260923/r7-delta-
               components-low): sample-to-COMPONENT extrapolation is false at degenerate points,
               so s.2's exceptional c-list is stated explicitly and NOT crossed by the s.3 anchor
    FIRST GAP  id8's index-9 GAP census exceeds the 120s budget (index<=8 took 62s with 4gen/5rel;
               growth 435ms(<=6)->62s(<=8) forbids <=9 in budget); ids 2,3,4,9,10,11 never reached

## 1. Cheap own re-check of bb8 (unreviewed) at 2 rational points, one engine

bb8 states id7=res_x(lin,f4)~54s^3-30sm-k, id8~6s^3-6sm-k, where lin=x+(s^4+2s^2m) is the always-
present fold-value root of D=disc_y(Res_t(p-x,q-y)) and f4 is D's quartic-in-x factor. The
membership condition "(s,m,k) in id7/id8" should mean: at k=k7(s,m) (resp k8), the fold value
x0=-(s^4+2s^2m) becomes an EXTRA root of D beyond its generic simple lin-root, i.e. the
multiplicity of x0 as a root of D(x) jumps. Own from-scratch elimination (`step1b_mult.sage`,
independent of bb8's script, one engine=Sage), at (s,m)=(1,3) and (2,-1), with k held symbolic:

| (s,m) | k7=54s^3-30sm | D(x0,k7), D'(x0,k7) | k8=6s^3-6sm | D(x0,k8), D'(x0,k8) | k=k7+1/7 (control) |
|---|---|---|---|---|---|
| (1,3) | -36 | 0, 0 | -12 | 0, 0 | D'!=0 |
| (2,-1) | 492 | 0, 0 | 60 | 0, 0 | D'!=0 |

At both points, both k7 and k8 give D'(x0)=0 (multiplicity jump, x0 also a root of f4), while a
generic nearby k does not (D'(x0)!=0). id12's k=6s^3+6sm gives D(x0)=0 but D'(x0)!=0 -- consistent
with the table's different degeneracy TYPE for id12 (leading-coeff-of-f4 vanishing, not a root
collision at x0). This confirms bb8's ids 7,8 membership claim at these 4 sample instances (2
points x 2 ids); it is not a re-proof of bb8's full symbolic factorization, only the checkpoint
sanity check the task requests.

## 2. Weighted-homogeneous cone structure and the residue-curve reduction

k7(ls,l^2m)=54(ls)^3-30(ls)(l^2m)=l^3(54s^3-30sm)=l^3 k7(s,m); identically k8(ls,l^2m)=l^3 k8(s,m)
(direct algebra, exact). So id7, id8 are EXACTLY phi_l-invariant surfaces, precisely as bm2's
id-12 (k=6s^3+6sm) was. bm2-r6a-residue-curves-grading-orbits s.1's proof (F(phi_l(s,m,k'))
identity on p,q, not just F) transfers verbatim with k7/k8 in place of k12: for fixed c=m/s^2,
s!=0, the residue curve {(s,cs^2,k_i(s,cs^2)): s in C^*} = {(s,cs^2,s^3 k_i(1,c)): s!=0} is a
single grading orbit through (1,c,k_i(1,c)) (l:=s), giving an EXPLICIT isomorphism of curves
C_(s,cs^2,k_i(s,cs^2)) = phi_s(C_(1,c,k_i(1,c))), hence pi_1 constant on the whole open ray s!=0.
s=0 (giving k7=k8=0, m free) is NOT in any orbit (l=0 excluded), matching the s=0 control in
bm2/bl4 and is excluded from every claim here.

Named EXCEPTIONAL c-values (Luna A4 control: list explicitly, do not extrapolate across them),
found by solving the coincidence equations directly (own algebra, `step1_verify.sage` header):
c=0 (m=0, artefact id5/x-proj), c=1/4 (s^2-4m=0, artefact id1), c=-2 (2s^2+m=0, artefact id6),
c=2 (id7=id8 exactly: 48s^3-24sm=0), c=4/3 (id7=id12 exactly: 48s^3-36sm=0). id8=id12 forces
s=0 or m=0, already covered. The anchor c=1 used below avoids all five.

## 3. pi_1 at the generic anchor c=1 (s=1,m=1): two engines agree

`pi1_point.sage id7_c1 1 1 24 1/3` and `pi1_point.sage id8_c1 1 1 0 1/3` (default vertical
y-projection sirocco ZvK, and the genuine shear X->X-(1/3)Y projection, per bl4's method):

| id | (s,m,k) | engine | ngens | nrels | abinv |
|---|---|---|---|---|---|
| 7 | (1,1,24) | default | 2 | 2 | [0]=Z |
| 7 | (1,1,24) | shear 1/3 | 2 | 2 | [0]=Z |
| 8 | (1,1,0) | default | 4 | 5 | [0]=Z |
| 8 | (1,1,0) | shear 1/3 | 4 | 5 | [0]=Z |

Both ids: the two engines return the same generator/relator count and abelian invariant at every
point (exact match, `logs` below). Neither group is literally Z (nontrivial low-index structure,
s.4): both are genuinely nonabelian with abelianization Z, structurally like bl4's c=8/81,-12
points but with a smaller (id7) or larger (id8) presentation; id7's group is NOT isomorphic to
B_3 (index-<=9 GAP subgroup counts: 15 for id7's group vs 52 for B_3, `gap_id7_li9.g`,
`gap_b3_li9.g`).

## 4. GAP census and F1

id7 (`gap_id7_idx9.g`): LowIndexSubgroupsFpGroup to index 9 finds exactly ONE index-9 subgroup;
FactorCosetAction gives a transitive image of order 9, IsNilpotent=true, IsSolvable=true (a
3-group, order 9=3^2). Own (non-GAP) cross-check (`own_enum_id7.py`): a randomized (not
exhaustive: 2,000,001 pairs sampled from S_9 x S_9, NOT a full census) direct search for
permutation pairs satisfying both relators and acting transitively on 9 points finds 57
solutions; every sampled solution generates a subgroup of order exactly 9 (no larger transitive
image seen), corroborating but not independently proving GAP's exact uniqueness claim. By filter
F1 (nilpotent monodromy forces mu=1, as used in bm2-r6a-nonabelian-residue-mu9-census's c=8/81
case) this action cannot supply the mu=9 local source data: id7's survivor is EXCLUDED at c=1,
hence (s.2) on the whole open curve s!=0 off {0,1/4,-2,2,4/3}.

id8 (`gap_id8_idx8.g`, `gap_id8_idx9.g`): LowIndexSubgroupsFpGroup to index 8 completes in 62s
(173 subgroups total, no index restricted to 9 extracted since the target index itself is not
yet reached); to index 9 TIMED OUT at 120s (`gap_id8_idx9.g`, exit via timeout). No F1 verdict is
available for id8: this is the honest first gap, not a claimed exclusion. A cheaper presentation
(fewer than 4 generators/5 relators) or a targeted index-9-only search (e.g. via a permutation
representation seeded from the abelianization, as done ad hoc for id7's own-enumerator) would be
the natural next step and was not attempted here (time budget).

## NON-CLAIMS

- No claim for ids 2,3,4,9,10,11: not parametrized, no anchor point chosen, no pi_1 computed.
- No claim of exclusion for id8: pi_1 was computed and matched at 2 engines, but the F1 census
  is incomplete, so NO verdict (neither excluded nor confirmed as a genuine survivor) is made.
- id7's own-enumerator is a randomized sample, not an exhaustive S_9 x S_9 search (362880^2
  pairs is infeasible under timeout 120); it corroborates but does not independently reprove
  GAP's exact index-9 uniqueness.
- s.1's re-check is a multiplicity-jump sanity check at 4 instances, not a re-derivation of
  bb8's full 13-factor symbolic list; bb8 itself remains unreviewed.
- No claim that ids 7 and 8 exhaust the exceptional set beyond the 5 named c-values; other
  coincidences with unlisted future strata are not ruled out.

## Files

`step1_verify.sage`, `step1b_mult.sage` (s.1 own re-check); `pi1_point.sage` (copied from
bl4-r6a-residue-curves-pi1, unmodified); `gap_id7.g`,`gap_id7_simplify.g`,`gap_id7_li3.g`,
`gap_id7_li9.g`,`gap_id7_idx9.g`,`gap_b3_li9.g`,`gap_id8.g`,`gap_id8_idx7.g`,`gap_id8_idx8.g`,
`gap_id8_idx9.g` (s.3-4); `own_enum_id7.py` (s.4 independent cross-check).
