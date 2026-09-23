# Coverage refresh 17 (23 September 2026, loop 2): RED cells after the bl2 blocker blitz

Base: `main@f027aad8` (origin/main at writing). Predecessor: `16-coverage-refresh-20260923-loop1.md`, whose
post-base commits (91e4019c, c02cd9fd, ffe85616, 16d879d4, f14524d1, e183ba18, 53cf1978) were already folded
into FA/16. This file supersedes FA/08-16 as the current map. It is a coverage record: it changes no graph
status and promotes only what a scoped review states. Key: IPWS = INDEPENDENT-PASS-WITH-SCOPE, AP =
AUTHOR-PROOF, ECS = EXACT-COMPUTATION-SCOPED, QC = QUOTED-CHECKED, `R/` = `research/coord-20260922/`.
Inputs: FA/16, the nine bl2 results (`R/bl2-*`, reviews in `review-opus/` or `review.md`), `R/dig/crosswalk.md`,
`R/cr1-synthesis.md`, the w11r* packets (unchanged since dceb9de8), commits `35209b2a..f027aad8`; no new
`research/connector-20260923/` packet since FA/14; the untracked `R/bb8-*` dirs are bl1 twins. JC2 remains OPEN.

## 1. What moved since FA/16 (reviewed items first)

| item | status | scope actually reviewed | file |
|---|---|---|---|
| Prop K7 (h_N=7) | IPWS (fresh Opus, own GF(p) oracle) | actual Keller pair on bb2 plane coords (f,u) realising the (N) leaf (3,7,4) at the NQ/TD contract (twig M(-1)-E1(-1)-E2(-2)-E3(-4)-N, L0={f=0}); the chart identity v_E2=-deg_u is NOT used. EXCLUDED: h_N=7, (p_N,q_N)=(14,21). Mechanism: target key root R=P^3-lambda Q^2; J(P,R)=-2 lambda kappa Q gives v_N(R) in {-22,-28,-35}; the L0 monomial u^2 of R gives -42<v_N(R)<=-38. Lemma L0 (general h) valid but CONDITIONAL (m not a proper power, 19D>5h) | `R/bl2-r8c-b1-target-keyroot-descent/` |
| h_N=7 graded oracle | ECS (independent of K7) | exactly two twig data m=(0,0,4), (0,1,0) satisfy TD(iii) (two methods agree); for both, the TD-forced leading forms c m^2, c' m^3 have identically vanishing Jacobian for every common generator m. Leading forms alone can never exclude the (2:3) residual | `R/bl2-r8c-b1-hN7-graded-oracle/` |
| Theorem N3 (nodal III*) | IPWS (fresh Opus; sirocco-certified Sage ZvK at 5 points, negative controls, Delta recomputed) | ramified part exactly C1 u C2 in bb6 III* normal form, al=1, (b,e0) in U5 u U7 (off the explicit discriminant Delta and the mixed line b=-2/3), every mu, excess, Y: pi_1(C^2-C1uC2)=Z^2, so the branch meridians at the transverse self-node n1 coincide and (*) forces rho(g0)=1. Independent route: abelian => Galois => Campbell | `R/bl2-r7-nodal-iii-star-deck-lemma/` |
| Theorem ZC | IPWS re-confirmed (fresh Opus, GAP+Singular oracles) | as in FA/16 (b=0 => smooth cyclic germ). No blocker; editorial l.68 must cite separation; registry lacks ZC and Orevkov L2.1 rows | `R/bl2-review-thm-zc/` |
| R6(a') E-stratum id-12 | IPWS at two samples (own braid oracle, no Sage ZvK) | id-12 (k=6s(s^2+m), one finite node runs to infinity): pi_1(A^2-C)=Z at (s,m,k)=(1,1,12), (2,-1,36), so the mu=9 action is excluded there via Lemma LC. Extension to U12 = id-12 off 9 explicit curves is REVIEWER-authored ECS (two elimination routes agree), fresh check owed. Defects: the "second projection" y->y+cx keeps the x-projection; c=7/3 vs 3/2 misreport | `R/bl2-r6a-E-stratum12-pi1/` |
| (72,108) chart combination (FA/16 s.1) | FAIL at (c) (fresh bl2 review) | (a) chart contracts coincide, (b) exact (2G,3G), (d) HEIT90/ABH94 per pair: PASS. (c) GGHV22 Thm 2.1 read per pair is contradicted by the paper's own open case: (P0+Q0,Q0) turns a (72,108) counterexample into (108,108). The proven route is GGV17 Prop 4.7, whose degree equality uses minimality (gcd=B). Same defect in the s=3,5,7 step of the d=8 refined floor and in H108 | `R/bl2-review-chart-combination-72-108/` |

Unreviewed, evidence only. **Thm D** (AP + ECS two engines), `R/bl2-r8c-72-108-leading-form/`: in the
exact bb2 E1 p1=2 chart at d=18 the (1,1)-leading forms are b f^54u^18, b' f^81u^27, [u^18]P=c phi^2,
[u^27]Q=c' phi^3, deg phi=27; in the frame x=u, y=f the pair is a GGV17 (2,3)-pair with A0=(9,27), i.e.
the GGHV22 row that s.4-5 DISCARD, not the open row (8,28). Cor D is CONDITIONAL on (G1): [5]=arXiv:1708.07936
tables (GGHV22 Prop 4.1's corner list) may assume minimality; [5] is not in the repo. **Lemma RF** (AP) +
Step A (QC, author only), `R/bl2-r7v-rational-fibre-adapter/`: no primary text proves rational-P Keller
invertibility without irreducible fibres (Chau p.5 states it open; arXiv:0801.4138v1 withdrawn); in the
A_6 datum at every d the reducible fibres of P are exactly P=+-2, each C1 u C5, with C1=A^1 or C*. Not an
exclusion. **Theorem C410** (AP + ECS), `R/bl2-r6b-410-cusp-ceiling/`: a birational (4,10) curve with a
finite (2,N) branch has N<=17 (N<=13 if j>=3, N<=11 if j>=5), all sharp; N=17 is one curve, j=1.

**Status reconciliation owed (coordinator).** C_20260923_ROW8C_D18_FIRST_CHART_CELL (Luna IPWS) and the
s=3,5,7 step of C_20260923_ROW8C_D8_REFINED_DEGREE_FLOOR (Luna IPWS) both read GGHV22-125 as universal over
counterexamples. The bl2 review gives a concrete counter-model to that reading (shear, s.3.2 there), so by
the audit rule both are reopened at that step. This map uses the reviewed scope that survives: in-chart
G in [16,2d+1], G composite, G!=4; first cell **d=8, G=16, (deg_u)=(8,12), (deg)=(32,48)**. Under (H5)
("[5]'s tables hold for every (m,n)-pair") the reviewer's salvage restores d=18, G=36, (72,108) as first
cell, with G in {36,38,39,40} at d=20; Thm D then places (72,108) in the discarded (9,27) row.

## 2. Refreshed status of every open cell

* **R5(ii).** CLOSED at the non-special coprime marked-end contract for every H [Luna, Opus IPWS]. Unchanged.
* **R6(a').** I=1 CLOSED. I=2 special (4,6) two-cusp mu=9 survivor: excluded off E and on the calibration
  curve [Opus IPWS]; now also at the two id-12 sample points [Opus IPWS]. U12 extension reviewer-authored
  (ECS, check owed). 8 other genuine E strata undecided; multiplicity-3 I=2, I>=3, gcd(m',j)>1 open.
* **R6 depth>=2.** OPEN, unchanged (g=2 per-piece inequality; row 8c is its gate).
* **R6(b).** (4,6) I=1 and special (4,10) j=3 CLOSED (unchanged). C410 (AP, unreviewed) would cut the
  open indices to e in 2..6 (j=5) and e in 2..9 (generic; e=9 the unique (2,17) curve), CONDITIONAL on
  the (4,6) entrance relation (5) holding for (4,10) (its line A1). No cell excluded.
* **R6(c).** Unchanged from FA/15-16 (Q2 closed; Q3, Q4, 8 quadratic values single-oracle).
* **R7.** New [Opus IPWS]: nodal III* at two components excluded off Delta and b=-2/3, every mu (N3). With
  Thm V and Thm L, every III* shared-end pair of two ramified components is closed except on Delta, on
  b=-2/3 with e0!=0, and at two isolated Z^2 points on Delta ((-5,5), (-16/3,4); checked, no stratum
  argument). Sole-active A_6: fibres pinned by RF (AP), still OPEN at 5|d, d>=10. Other items unchanged.
* **Row 8c** (o=1, e_j | k_j). OPEN. (N) leaf (b1): at the NQ/TD contract h_N=7 excluded [K7, Opus IPWS];
  residual h_N>=8, (2:3)-proportional, Morrow-shaped. (b2) chart: (r,s)=(2,3), odd d out [TD(iv) IPWS];
  numerical floor REOPENED to d=8, (32,48) by the bl2 FAIL (s.1); d=18/(72,108) survives only under (H5),
  and there Thm D (AP) reads it as GGHV's discarded (9,27) case. TD's h_N>=59 in the chart uses H108,
  which carries the same (H5) condition; K7's h_N>=8 does not. Chart universality OPEN.
* **R4 f=2** (inside R6/R7). mu=11 unchanged: boundary pinned [R1], every D' branch smooth [Orevkov
  adapter], ZC re-confirmed [IPWS]; smooth, (V)-orbit and (L)-orbit D' closed. N3 does not reach R4: D is
  cuspidal, and N3 excludes the cusp + nodal line b=-2/3. Collisions and tangencies of smooth D' branches
  open; mu>=12 open.

## 3. New exact RED set (smallest instances are record minima, not certified minima)

* **Row 8c.** RED with one ramified component, or two or more components of which two share an end.
  (a) (N)/(1,9) j=2 leaf, mu>54: pattern (1,2,3) with (U0), (Kc), (Kp); (1,1,4) with (U0), (Kc) at d=1, 4.
  Shared-end two (2,3) cubics in III*: only Delta and b=-2/3, e0!=0 remain ((V), (L), N3). k>=3: (B_k).
  (b1) NQ contract, (2:3)-proportional twig data, in_N P=c m^2, in_N Q=c' m^3: smallest **h_N=8,
  (p_N,q_N)=(16,24)**; plus producing the NQ contract from an arbitrary row-8c source (open adapter).
  (b2) chart, reviewed floor: smallest **d=8, (deg_u P,deg_u Q)=(8,12), (deg P,deg Q)=(32,48)**; next
  d=10, G in {16,18,20,21}. Under (H5): d=18, (72,108) [= (9,27), discarded if (G1)], then d=20, G in
  {38,39,40}, then composite G>=42. (c) marked nodal (N)/(1,9) o=3 attachment, shared end. (d) j>=3.
* **R6(a').** The special (4,6) two-cusp mu=9 survivor on E: id-12 residue (8 curves, c=m/s^2 in
  {0,-2,8/81,4/3,-32,-3/4,-12} and s=0; U12 pending check), then ids 7, 8 (fold value on a finite node),
  then the other 6 genuine strata; multiplicity-3 I=2; I>=3; gcd(m',j)>1.
* **R6 depth>=2.** g=2 primitive end; per-piece inequality for level-1 subtrees.
* **R6(b).** (i) special (4,10), I=1, j=5, e in 2..6 if C410 passes (else e<=11); (ii) generic (4,10),
  I=1, e in 2..9 if C410 passes (else e<=13), smallest e=2; (iii) (4,14), (6,9), ...; (iv) I=2 of any type.
* **R6(c).** Q3 (6) and Q4 (11) of the (4,14) s=7 family; 8 quadratic-orbit values single-oracle; a=28/3;
  p=t^4+ct^2+bt; other types; I>=3.
* **R7.** (i) Shared ends: nodal III* on Delta, first the projection-artefact components b=0 (nodal (V)
  translate), b=-1, b=-2, C2 through v1, C1 through v2 (sheared projection only), then the genuine ones:
  mutual tangency 27b^3+108b^2+144b+64+108e0^2=0, C2 through n1 (b^3+b^2+4e0^2=0), C1 through n2
  (b^3+2b^2+8e0^2=0), the order-4 point, and b=-2/3 with e0!=0 (mixed nodal/cuspidal); singular partners:
  nodal (2,4) x=s^4+a3s^3+a1s, y=s^2, (3,4) with 3A_1, A_3+A_1, A_5, D_4, deeper (2,5)/(2,5), (2,k) k=6 or
  k>=8, m>=3; (B_k), k>=3, first (L), (V) or a nodal III* pair plus a smooth third curve; smooth partner at
  equal leading ratio. (ii) Equal kappa beyond (2,3): smallest (2,3) vs (4,6); both-noncoprime.
  (iii) E=0 AM chains, smallest (k,m,e)=(3,9,3), degrees (18,27). (iv) mu=6, H=S_3, r_0>=3, smallest
  Gamma_0 (3,4) with an A_2 cusp against (2,s). (v) Sole-active A_6: smallest d=10, W=(t^3-3t,q),
  q'=(t^2-1)h, deg h=7, fibres P=+-2 each C1 u C5 with C1=A^1 (case i) or C* (case ii); then d=20, 25.
* **R4 f=2.** mu=11 with D' having colliding or tangent smooth branches outside the III* orbits of D
  (first: nodal quartic D' against D={x^2=y^3}); mu>=12.

## 4. Hard blockers: mechanisms tried and how each failed

**Row 8c.** FA/09-16 items 1-40 stand (lists in FA/13-16 s.4). New:
41. Target key-root descent R=P^3-lambda Q^2 + source L0 monomial window (K7, IPWS): decisive at h_N=7
because the E3 pole bound forces m=gamma f^3u (not a proper power) and R(0,u) keeps u^2; the level-2
target reading ((V), delta>=0 at the (7,20) divisor) is SILENT at every candidate. Fails to extend when m
is a proper power or deg_u R(0,u) cancels (19D<=5h): Lemma L0 is conditional exactly there.
42. Graded leading-form tests (hN7 oracle, ECS): J(c m^2, c' m^3)=0 identically, so no argument on
TD-forced initial forms alone can exclude the residual; the Keller input must enter below the leading form.
43. Per-pair GGHV22 Thm 2.1 (bl2 FAIL): the literal quantifier is refuted by the shear (P0+Q0,Q0); the
proven content is a statement about GGV17-normalised (m,n)-pairs, reached by Prop 4.7 only for minimal
pairs. This retires the GGHV part of item 40 until [5]'s standing hypotheses are read.
44. GGV corner dictionary at (72,108) (Thm D, AP): works in orientation I and lands in the discarded (9,27)
row, but the import of GGHV22 Prop 4.1's corner list is blocked by the same unread [5] hypothesis (G1).
**R7 shared ends, nodal III*, k>=3.** FA/09-16 items 1-20 stand. New:
21. Abelian pi_1 + (*) at a transverse self-node (N3, IPWS): decisive wherever pi_1(C^2-C1uC2) is
abelian (off Delta); fails on genuine degenerations (tangency, curve through the partner's node, order-4
point), where pi_1 can grow, and on cuspidal members, whose local group contains B_3 (as it must, since
the Thm L/V mechanism is needed there). Artefact components of Delta fail only through a non-generic
x-projection. No mechanism yet for the mixed line b=-2/3 or for three components.
**R7 sole-active (H3).** Items 1-6 stand. New: 7. Rational-generic-fibre theorem (Step A, QC): does not
exist; Chau states the rational-P-only case open, and the one claim was withdrawn. 8. Fibre pinning by
polar branches + Riemann-Hurwitz on fibre components (RF, AP): both cases (i) C1=A^1, (ii) C1=C* at c=+-2
pass every fibre-level test (chi=-1, Suzuki sum 4, degree sums 6); fibre topology + Q-degrees cannot
finish; a global input (SNC boundary dual tree, or the C*-fibration of case ii) is required.
**R6(a') I=2.** New: Lemma LC at sample points with an own braid oracle (IPWS) plus the generic
discriminant pattern (deg_x D=13, roots 1+2+3) as the extension device (reviewer ECS). Failure modes: a
y->y+cx shear is not a second projection; the residue curves where the pattern degenerates are not run.
**R6(b).** New: Puiseux-order ceiling F7 transported to (4,10) (C410, AP): sharp N<=17 with a root of
the final determinant, so it shrinks both cells but excludes neither; entrance relation (5) unconfirmed.
**R6(c).** Unchanged (census budgets only; number-field ZvK timed out at orbit degrees 4, 6, 11).
**R4 f=2.** Unchanged; ZC re-confirmed. No mechanism constrains how distinct smooth branches meet.

## 5. Six most promising next attacks (ranked by reach toward unrestricted JC2)

1. **Row 8c (b1): K7 to all h_N>=8 (duplicated).** Mechanism: key-root descent R=P^3-lambda Q^2 with the
   source L0 window; remove L0's two hypotheses by (i) when m=g^k is a proper power, rerun on the root g
   (next approximate root, h replaced by h/k) and (ii) when R(0,u) cancels, pass to the successor key
   polynomial R_2 and its L0 restriction. Decisive checks: fail on the graded C x C* pair at step (a) and
   on Morrow (J=0) at step (c). First checkpoint: exact twig enumeration at h_N=8, 9 plus K7's window.
   Team: **Claude** (h_N=8, 9 exact instances and the proper-power case); **connector / Sol / Astra Max**
   (general induction on h_N). Reach: row 8c (b1) at the NQ contract, R6 depth>=2 gate.
2. **Row 8c (b2): read [5]=arXiv:1708.07936 s.5-6 and settle (H5)/(G1)/H108 at once.** If the tables hold
   for every (m,n)-pair, verify the non-minimal Prop 4.7 reduction (steps 4.6-4.11), close G=38, 39, 40 at
   ratio 2:3 and discard (72,108) via Thm D + Cor D; if they need minimality, attack d=8, (32,48) directly
   by the Thm D dictionary (corner data in orientation I) plus the odd-s coefficient divisibility. Team:
   **Astra Low** (primary-text QC of [5], store PDF in literature/); **Claude** (fresh review of Thm D and
   the (32,48) dictionary); coordinator reconciles D18/D8 registry rows. Reach: the chart part of row 8c.
3. **R7 nodal III* on Delta and the mixed line b=-2/3.** Mechanism: sheared projection x'=x+eps y on the
   five artefact components (cheap; N3 extends verbatim if pi_1 stays Z^2); on genuine components sample
   pi_1 with a certified oracle, extend by a Lemma-LC generic-pattern argument, and where pi_1 is
   nonabelian use the Thm L deck/RS relation plus the empty cusp fibre; b=-2/3 combines N3 (node) with
   Thm L (cusp group). Team: **Astra Low** (two-engine sheared ZvK); **Claude** (b=-2/3 lemma).
   Reach: R7(i) at two components, row 8c (a)(c), R4 singular D'.
4. **(B_k), k>=3, and singular partners by abelianness (duplicated).** Mechanism: N3 needs only abelian
   pi_1 near a transverse node plus (*); seek a Zariski/Nori-type abelianness criterion for the affine
   complement of arrangements sharing one point at infinity with transverse finite crossings, and use the
   Thm L deck relation for the cuspidal pair. Smallest: (V), (L) or nodal III* pair plus a smooth third
   curve; nodal (2,4) and (3,4) with D_4. Team: **connector / Sol / Astra Max** (criterion);
   **Claude** (controls: must fail on (L) with its B_3 cusp group). Reach: R7(i) k>=3, row 8c (a) k>=3.
5. **Sole-active A_6 at d=10 via a global input after RF.** Mechanism: case (ii) C1=C* gives a C*-fibre
   mapped onto {x=+-2} minus the cusp; use the SNC dual tree of Xbar-C^2 (Abhyankar-Moh/Suzuki boundary)
   to bound fibres of P with a C* component, or kill case (i) by the coordinate line C1 and Lemma MG;
   run a sheared ZvK stratification of the 4-parameter d=10 family as a falsifier. Team: **Claude**
   (dual-tree argument); **Astra Low** (CAS strata, two engines). Reach: R7(v), audit hole H3.
6. **R6 CAS sweep.** Fresh check of the U12 extension, then pi_1 on the 8 id-12 residue curves and on ids
   7, 8 with a genuinely different projection; fresh review of C410 and of entrance line A1 for (4,10),
   then cover/cap exclusion for e in 2..6 (j=5) and 2..9 (generic); certified braid monodromy for Q3, Q4.
   Team: **connector / Astra Low**; **Claude** (review of C410 and U12). Reach: R6(a') I=2, R6(b)(i)-(ii).

## 6. Records owed, and non-claims

Graph nodes owed (IPWS): Prop K7 (NQ/TD contract, cites C_20260923_ROW8C_AM_STUCK_14_21_EXCLUSION), Thm N3
+ Lemma N + Prop S on U5 u U7, id-12 two-point pi_1=Z; ZC and Orevkov L2.1 registry rows (from FA/16).
Status reconciliation: C_20260923_ROW8C_D18_FIRST_CHART_CELL and the s=3,5,7 step of
C_20260923_ROW8C_D8_REFINED_DEGREE_FLOOR to CONDITIONAL on (H5), and TD(iv)'s h_N>=59 (H108) likewise;
GGHV22-125 in docs/literature-statements.yaml needs the minimality/normal-form scope note. Route ledger:
retire "per-pair literal GGHV22 Thm 2.1" and "leading-form-only exclusion of the (2:3) residual" (hN7
oracle); record N3's abelian mechanism as established off Delta. Wording fixes owed: ZC l.68 (separation);
id-12 packet (c=3/2, second projection); K7 sign J(Q,R)=-3 kappa P^2. Reviews owed: Thm D, Lemma L0, RF,
C410, U12 extension, S0/A, E census, quadratic-orbit representatives.
Non-claims: AP/ECS is evidence only; minima are record minima; every in-chart statement inherits the open
chart universality; K7 lives at the NQ contract, whose production from an arbitrary row-8c source is open. JC2 remains OPEN.
