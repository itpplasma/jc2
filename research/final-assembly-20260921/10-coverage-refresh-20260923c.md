# Coverage refresh c (23 September 2026): RED cells after bb2, w11r3 and connector rounds

Base: `main@f912c443` (= origin/main at writing). Predecessor: `09-coverage-refresh-20260923b.md`.
This file is a coverage record. It changes no graph status and promotes only what a scoped review
states. Key: IPWS = INDEPENDENT-PASS-WITH-SCOPE, AP = AUTHOR-PROOF, COND = CONDITIONAL, ECS =
EXACT-COMPUTATION-SCOPED, QC = QUOTED-CHECKED. `R/` = `research/coord-20260922/`, `CN/` =
`research/connector-20260923/`, `AU/` = `research/autonomous-20260923/`. JC2 remains OPEN.

## 1. What moved since FA/09 (reviewed items first)

| item | status | scope actually reviewed | file |
|---|---|---|---|
| R6 special-infinity (4,6), I=1, whole cell | IPWS (Luna) | irreducible A1-normalized C, degrees (4,6), special infinity, I=1; cusp cutoff 2e-1<=7 plus SI census (multibranch), NODE_FREE (unibranch) | `AU/r6-special-infinity-max/review-luna/` |
| R6(a') SP1/SP3/SP4 composition, I=1 at every infinity type | IPWS | irreducible C, A1 normalization, I=1: Y smooth, M=A1, one prime, f=1, mu=2e, one (2,2e-1) cusp; (4,6) e<=9 via QC Domrina | `R/bb2-r6-sp-composition-review/review.md` |
| R7 attached-collapse corridor | IPWS (Luna) | exactly two active components, separated moving clusters, attached B2 collapse on one B1 normal tube; arbitrary inactive decorations | `AU/r7-reducible-generation-max/review-luna/` |
| R7 Theorem T* (Keller extension of S at any contact) + sector exclusion (D) | IPWS | E=1 structure; S1/S3 and (B1) are AP inputs; all hypotheses in one coordinate system | `R/bb2-r7-theoremS-nontransverse/review-opus/` |
| R4 f=2 collapsed-fibre adapter | REFUTED route (Luna PASS of the control) | degree-12 finite-map control; the actual R6/R7 f=2 cell stays OPEN | `AU/r4-residue-degree-max/review-luna/` |
| row 8c: w11r2 source Bezout (I1'), (E1'), (N)/(1,9) mu=27 structural list | IPWS | k=2, f_j=1, Y normal, disjoint A1 Z; on-curve placements only by reviewer sketch (AP); identities are o-blind | `R/bb2-w11r2-bezout-review/review.md` |
| row 8c: local cusp-orbit lemma LC, LC_PQ, (G) | IPWS | simple (2,3) cusp / unibranch torus-knot points; (c) and (X27) were COND on w11r2 | `R/w11r3-row8c-*/review-opus/` |
| row 8c: smooth-Y (1,9) mu=27 exclusion (X27) | COND discharged by the review above | bezout review s.5: "(X27) loses its w11r2 condition within the scope above"; coordinator to record | as above |
| R5(ii) (3,5) mu=10 census C1 abelian split | IPWS-ECS (partial) | L1-L4, L6, L9 pi_1=Z (two methods x three projections); L5, L7 edge-rho rests on old puiseux=True presentations, not rerun | `R/bb2-r5ii-census-c1-review/review.md` |
| R5(ii) hM=2 Sigma filter (1587 -> 1348) | FAIL | mu depends on (r,s); reviewer repair mu >= n_z + 2(e1+e2) leaves 1519 classes (68 out), COND on H2/Lemma S (row 8c), unreviewed | `R/bb2-r5ii-hm2-survivors/review-opus/` |

Unreviewed (AP/ECS), evidence only:
`R/bb2-r8c-B-cusp-monodromy` ((B) fibre-monodromy product and (O) orbit identity AP; (J2) cuts the
(N)/(1,9) j=2 leaf from 7 degree patterns to 2, AP on IPWS inputs + QC S3 Seifert facts + ECS);
`R/bb2-r8c-A-plumbing-check` (Fable (A) chain determinants ECS-PASS on the 7777-case k>0 subgrid;
k<=0 out of scope; realizes every o, so it cannot exclude o>1 by itself);
`R/bb2-r8c-A-morrow-ramanujam` (REFUTED mechanism: explicit SNC compactification of A2 with the
(N) leaf twig [1;1,2,4], P^3=Q^2, ECS); `R/bb2-r5ii-equivariant-germ` (Lemma E: explicit
Z_g-equivariant germs exist for every F1 tuple, so the local "no germ" route is REFUTED for |x|=1;
every quasi-homogeneous germ excluded at the edge, AP); `R/bb2-r6b-budget-coupling` (Lemma W,
M-sheet winding identity, AP; its (4,6) e=4 target is now covered by the Luna closure);
`R/bb2-r6c-4-14-family` ((4,14) s=7 family pi_1=Z at a3 in {1,2,-3}, ECS, three samples);
`R/bb2-r7-two-active-cex-search` (no common totally ramified fibre on 4 supports under quadratic
shear, ECS; degree-drop loci and cubic shear undecided; mu<=8 pi_1 stage not reached).
Route ledger (bbedbd60) retired twelve row-8c and bypass implications with explicit no-go models.

## 2. Refreshed status of every open cell

* **R4.** Only inside R6/R7. Coprime irreducible part CLOSED [IPWS]. The f=2 cell (e=3, smooth
  Y, mu>=11) stays OPEN; its geometry-only collapse adapter is refuted by a reviewed control.
* **R5(ii) hM=1.** COND-closed modulo row 8c (Cor H1, IPWS implication). Unconditionally: edge
  tuples (2,2,3,1,3,4,3,6), (1,5,4,1,3,4,6,12) excluded AP on inherited ECS; the mu=10 tuple
  (3,3,4,2,3,5,5,10) is excluded on L1-L4, L6, L9 (pi_1=Z, IPWS-ECS) and L8, L9 (w11r1 IPWS), but
  L5, L7 now need an edge-rho rerun on the puiseux=False presentations (records defect, not a
  counterexample). The edge (1,13,6,2,3,5,15,30) is open only for non-quasi-homogeneous
  Z_13-germs (AP). F1: the local germ exists (AP), so exclusion needs global Sigma coupling at z*.
* **R5(ii) hM>=2.** 1587 classes. The bb2 filter FAILED review. The reviewer's repair (unreviewed,
  COND on row 8c) leaves 1519 classes; it excludes the 09 flagship (t=0,1,4,g=2,L0=5,e=(9,1)).
* **R6(a').** I=1 CLOSED at every infinity type for the SP1/SP3/SP4 clause [IPWS]. Open: I>=2
  SP1/SP3 at special infinity (needs the Seifert-piece centre in Theorem R); cable ends gcd(m',j)>1.
* **R6 depth>=2.** OPEN, unchanged: descent is a reduction (AP, ledger-retired as an exclusion);
  per-piece inequality w_j+1 > 2tau(K_j) at g=2 missing; row 8c imported at each level.
* **R6(b).** (4,6) I=1 CLOSED [Luna IPWS], by the cusp cutoff and census, not by the edge relation.
  Open: I=1 at special-infinity degree types other than (4,6) (there SP gives mu=2e and one
  (2,2e-1) cusp), and I>=2. Stein trace alone is retired (ledger).
* **R6(c).** (4,10) instance IPWS. (4,14) s=7 two-cusp family: pi_1=Z at three samples (ECS,
  unreviewed); no equisingularity argument; a3=0 and collision values not located.
* **R7.** Closed sectors: R_k (Theorem K), E=1 separated at infinity, product under (N) (Theorem S),
  E=0 e=1 and (10,15) (Theorem P), attached-collapse corridor [Luna IPWS], and the T* sector (D)
  [IPWS, on AP inputs S1/S3]. General non-node contact as pure topology is REFUTED (tacnode D8).
* **Row 8c** (o=1, e_j | k_j). OPEN; still the gate for R5(ii) hM=1, R6 depth>=2 and sole-active
  R7. (N)/(1,9) leaf: degree 27 excluded for every mu [IPWS, Q27]; smooth-Y mu=27 excluded (X27,
  now unconditional within the bezout-review scope); j=2 (degree 54) cut to 2 patterns (AP).
  Source-side data alone cannot decide it: the Morrow/Ramanujam counter-model realizes the (N)
  leaf with Y smooth, Y-X=A1 (ECS). Any proof must use the Keller map itself.

## 3. New exact RED set (smallest instances are record minima, not certified minima)

* **Row 8c** (shared gate). (N)/(1,9) leaf at partner degree 54 (j=2): two patterns, a=3, outer
  base degrees (1,1,4) or (1,2,3), inner tori {retained, retained, e=36 cap}; one outer torus
  must have core order q_k = +-6 mod 13 (bb2 (J2), AP). Also the mu=27 lens-link configurations
  with Y singular at both cusp Z-points (|H_1| = 2 and 11); the local B_3 action with meridian
  (18,1^4) on 22 points EXISTS (w11r3 review), so that case is not locally obstructed.
* **R5(ii) hM=1** (COND-closed modulo row 8c). Unconditional residue: edge (1,13,6,2,3,5,15,30)
  for non-quasi-homogeneous Z_13-germs (action (eps u, eps^-2 c), Jac=u^14 unit, 16<=d_s<=30);
  F1 smallest (1,6,5,1,3,5,7,15), locally realized (d_s=15), needing a global argument; F2;
  mu=10 tuple (3,3,4,2,3,5,5,10) until the L5, L7 edge-rho rerun.
* **R5(ii) hM>=2.** Smallest (class,(r,s)) pair surviving the repaired bound mu >= 2(e1+e2)
  (reviewer's pairs_check enumeration, sorted by mu; unreviewed, COND): mu=20,
  (t,a1,a2,g,L0,e1,e2,r,s) = (0,5,4,4,9,7,2,4,5) and its mirror (0,7,2,4,9,5,4,4,5).
* **R6(a').** I>=2 SP1/SP3 at special infinity (smallest: I=2 (4,6)); cable ends gcd(m',j)>1.
* **R6 depth>=2.** g=2 primitive end; per-piece inequality for level-1 subtrees.
* **R6(b).** I=1 special-infinity types other than (4,6) (mu=2e, one (2,2e-1) cusp); I=2 (4,6).
* **R6(c).** (4,14) s=7 family at generic a3 (and a3=0, collision values); p=t^4+at^2+bt.
* **R7.** (i) multi-active supports outside the attached-collapse corridor without a common fibre
  or generating core; smallest searched: the 4 two-active supports of bb2 at the degree-drop loci
  b=0, g2=0 and under cubic shear. (ii) mutual points that are not ordinary nodes, reduced by T* to
  equal leading slope ((2,3) vs (4,6), or same type and equal kappa) and a steeper component of
  non-coprime type in every coordinate system. (iii) E=0 AM chains of length >=3, smallest
  (k,m,e) = (3,9,3), degrees (18,27). (iv) E=1 datum mu=6, m=2, H=S_3: only the sectors in (ii)
  remain, and T*/Theorem P still consume S1/S3 at AP.
* **R4 f=2** (inside R6/R7): e=3, f=2, smooth Y, mu>=11.

Removed since FA/09: R6(b) and R6(a') at I=1 (4,6) (Luna closure); R6(a') SP clause at I=1, all
types; smooth-Y (1,9) mu=27; the R7 attached-collapse corridor; the R7 T* sector.

## 4. Hard blockers: mechanisms tried and how each failed

**Row 8c (o=1, e_j | k_j).** Items 1-9 of FA/09 s.4 stand (linking transfer, linking positivity,
per-side Euler, source Bezout, local cusp cost and LC, Q27, graph-manifold covers, deck/A1-fibration,
Fable consultation). New this round:
10. Morrow/Ramanujam boundary tree + adjunction + pole orders (bb2, ECS): REFUTED by an explicit
    compactification of A2 carrying the (N) leaf; the model pair P^3=Q^2 passes every valuation test.
11. Fable (A) plumbing chain (bb2, ECS): the dictionary is correct on k>0 but every o is realized
    by some chain, so it restates row 8c and cannot exclude o>1.
12. Fable (B) fibre-monodromy product + orbit identity (bb2, AP): kills 5 of 7 j=2 patterns; the
    other two need control of P_1-side pieces beyond the outer tori (only d_k | 5 o_k is known).
13. Source Bezout reviewed (bb2, IPWS): valid but o-blind.
**R5(ii) uniform bound.** FA/09 items 1-5 stand. New: 6. Z_g-equivariant local germ (bb2):
REFUTED for |x|=1 by explicit germs (Lemma E); at the edge only quasi-homogeneous germs die.
7. Sigma filter at hM=2 (bb2): FAILED review (mu read at one (r,s)); the repair is COND on row 8c.
8. Census C1 rerun (bb2): split confirmed; L5, L7 edge-rho not revalidated.
**R6(b) and R6 depth>=2.** FA/09 items stand (Stein trace retired, descent a reduction). New:
3. M-sheet winding identity Lemma W (bb2, AP): couples the end longitude to (Gbar.M); at (4,6)
   it needed end transitivity and chirality. The Luna (4,6) review proves end transitivity for an
   irreducible polynomial curve (generic projection fibre at large modulus), so gap (ii) of Lemma W
   is discharged in that setting; chirality (e=3) and e>=5 structure remain.
**R7 multi-active.** FA/09 items stand. New: 5. quadratic-shear common-fibre search (bb2, ECS): no
fibre on 4 supports at generic degree; boundary loci and cubic shear open; no pi_1 stage.
6. Attached-collapse corridor (Luna IPWS): closes one geometric configuration, not generation.
**R7 non-(N) contacts.** 1. Topological Theorem S at order-2 contact: REFUTED (tacnode, D8 quotient).
2. Local product criterion (Prop L): valid but empty at the tacnode and the i=2 cusp point.
3. Keller flattening T* (IPWS): works; stops at equal leading slope and non-coprime types.

## 5. Six most promising next attacks (ranked by reach toward unrestricted JC2)

1. **Row 8c through the Keller map at the node (duplicated, two teams).** Mechanism: the
   Morrow/Ramanujam model fails only because P^3=Q^2. Show that s_N = o s_1 with o>1 forces the
   N-leading forms of P and Q to be algebraically dependent, and that dP^dQ = du^df with index e
   along M and the corner term u^k w^e forbid this (a Jacobian-of-leading-forms lemma at the
   node N, in the style of Abhyankar-Moh degree reduction). First checkpoint: the (N) leaf
   (o,k,c)=(3,7,4), where the counter-model gives the exact control. Team: **connector / Sol /
   Astra** as primary; **Claude** as a duplicate on the same checkpoint (licensed: >=2 refuted
   routes). Review by a fresh agent from the other team.
2. **Row 8c via Fable (B), closing the j=2 leaf.** Mechanism: a per-piece orbit bound from
   (B)/(O) on the complementary regions W_k beyond the outer tori, excluding q_k = +-6 mod 13 in
   the two surviving patterns; then iterate to j>=3 as a uniform statement. Also send (B), (O),
   (J2) for a fresh review now. Team: **Claude** (owner).
3. **R6(b) at I=1 for every special-infinity type.** Mechanism: SP composition (IPWS) gives mu=2e
   and one (2,2e-1) cusp; generalize the Luna (4,6) cusp cutoff 2e-1 <= 7 to a type-dependent
   bound, then close the finite range by Lemma W plus the reviewed end-transitivity argument,
   calibrating chirality on SI-bridge-B s.4.2. Team: **connector / Astra** for the cutoff (authors
   of the (4,6) cutoff); **Claude** for Lemma W, with an Astra Low CAS sweep of the end classes.
4. **R7 residual sectors after T*.** Mechanism: equal leading slope by a second-order Keller
   flattening (a translation plus a shear that separates slopes while keeping [0:1:0]
   equisingular), and non-coprime types via Theorem K's R_k splitting; in parallel a fresh review
   of S1/S3 (AP, consumed by Theorem P and T*). Team: **Claude** for the sectors; **Astra Low**
   fresh review of S1/S3.
5. **R7 multi-active beyond the corridor.** Mechanism: orbit transport of the fixed core at index
   >=1+u to a generation producer, extending the attached-collapse corridor to three active
   components and to non-separated clusters. Team: **connector / Sol / Astra** (owner). **Claude**:
   finish the counterexample search (degree-drop loci b=0, g2=0 as their own systems, cubic
   shear, then the mu<=8 sirocco/GAP pi_1 stage) with an independent oracle.
6. **R5(ii) edge by Proposition Q.** Mechanism: prove that the initial weighted part of every
   finite Z_13-invariant germ with Jac = u^14 unit is itself finite and quasi-homogeneous, so
   the AP quasi-homogeneous exclusion closes (1,13,6,2,3,5,15,30); for F1/F2 switch to the global
   per-point Sigma coupling at z* with the realized (p,gp-1) cusp. Team: **connector / Astra**
   (weighted Hamiltonian technique); **Claude** supplies F1/F2 tuples and a CAS oracle.

Lower reach: R6(c) (4,14) equisingularity along a3 plus a fresh review (Astra Low); L5, L7 edge-rho
rerun on puiseux=False presentations (Astra Low); fresh review of the hM=2 repair; E=0 chain
(3,9,3) pi_1 of the (18,27) class (Claude CAS); R6 depth 2 per-piece inequality after 2.

## 6. Records owed, and non-claims

Coordinator nodes: (4,6) I=1 closure and attached corridor (already integrated), SP composition
(IPWS), T* and (D) (IPWS), w11r2 (I1')/(E1') (IPWS), LC/LC_PQ (IPWS), X27 unconditional per the
bezout review s.5, R5(ii) hM=2 filter FAIL. Route ledger: add the Morrow/Ramanujam model (source
data cannot give row 8c), the F1 equivariant germs (no local obstruction at |x|=1), the tacnode D8
control (no topological Theorem S at order-2 contact), and Prop L (empty at the tacnode). Reviews:
bb2 (B)/(O)/(J2), Lemma W, hM=2 repair, (4,14) family, S1/S3. Non-claims: no graph status changes
here; AP/ECS items are evidence only; smallest instances are record minima; the hM=2 mu=20 pair is
this refresh's own sort of the reviewer's enumeration. Unrestricted JC2 remains OPEN.
