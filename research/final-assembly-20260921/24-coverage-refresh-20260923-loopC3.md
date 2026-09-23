# Coverage refresh 24 (23 September 2026, loop C3): RED cells after the bn3 blitz, root-prime bridge and HPC campaign B

Base: `main@4d437cef` (= origin/main at writing). Predecessor: `23-coverage-refresh-20260923-loopC2.md` (base aa707509).
This file supersedes FA/08-23 as the current map. It is a coverage record. It changes no graph status and promotes
only what a scoped review states. Key: IPWS = INDEPENDENT-PASS-WITH-SCOPE, AP = AUTHOR-PROOF, ECS =
EXACT-COMPUTATION-SCOPED, `R/` = `research/coord-20260922/`, `A/` = `research/autonomous-20260923/`, `C/` =
`research/connector-20260923/`. Inputs: FA/23; the nine bn3 packets `R/bn3-*` with their `review-opus/`; the w11r*
packets (unchanged since dceb9de8, nothing new); `R/dig/crosswalk.md` and `R/cr1-synthesis.md` (unchanged since FA/23);
parallel commits 21e466b8..4d437cef: 45b3fd8d (SA9, `C/r7-mu9-infinity-obstruction/`), 8c98d2f0 (R4 r=4 triad),
d23f3842 (row-8c root-to-prime), e25c225c + 1b498de2 (Theorem E, FF(C)), 21c56e67 (root budgets R4/R7), 079ed549
(HPC campaign B, `R/hpc-monodromy/`). The untracked `R/hpc-algebra/`, `R/hpc-generation/` (GF(p) hints, in progress)
and `R/bo1-*` are not used as evidence here. JC2 remains OPEN.

## 1. What moved since FA/23 (reviewed items first)

| item | status | scope actually reviewed | file |
|---|---|---|---|
| **C42 excluded** | AP + Opus IPWS (s.1-3) | exact original-plane common TD/T chart, d=24, C42 (84,126), A0=(12,30), chain from A1=(16/3,10); printed (3,2) is the swapped (2,3) orientation; clause (8), t=0; auxiliary start q=3 checked by two routes; C45 s.3 pole argument rerun. Lemma SLE (s.5) passes as a CONDITIONAL lemma; regression table is consistency data only. Trust: [ALG] chain (A0, A1 only), E1 contract at d=24 imported | `R/bn3-chart-c42-swapped-edge-return/` |
| **C48a-e excluded** | AP + Opus IPWS (s.1-3) | same chart, G=48, (96,144), A0=(12,36), all five GGHV p.28 chains (checked against the PDF); Thm 2.20 (7),(8),(13) fix corners and faces; mechanism (i) closes all five. Trust: [ALG] completeness for max deg <=150, E1 contract at d=24. s.5 (C42 hint) not reviewed | `R/bn3-chart-c48-lower-corner-return/` |
| **=> every d=24 cell of the exact chart is excluded** | C42, C45, C48a-e each IPWS; cell list IPWS (bn2) | exact chart floor is **even d>=26** at the printed-table trust and the imported d=24 E1 contract. d=26: G<=50 empty by the printed tables; **G=51, 52, 53 are outside [ALG] scope** (need Algorithm 8 to max degree 159) | bn2 review of d=24 list, s.26 row |
| bo1 vs GI3 conflict | **resolved**, Opus IPWS | bo1's "reversion" v_3 is the Taylor coefficient of P^(1/6), not a reversion coefficient; the true v3=u^3(p2/6-p1^2/24) matches reviewed GI3. bo1's layer-3 NO is not evidence; GI3-GI7 stand | `R/bn3-adm-bo1-gi3-layer3-reconcile/` |
| Lemma Z c7-shape no-go (Thm NG) | Opus IPWS, scope non-Keller test models | for P=xU^2, Q=yU^3 with v_E7(U)=0: J=U^4(U+DU), U+DU regular at E7, so S2 forces v_M(J)>=4 and S3 fails at every degree. Retires the "perturb c7's U" branch. Lemma Z itself untouched and OPEN | `R/bn3-adm-e7-lemma-z-jet-search/` |
| Root-to-missing-prime | Luna IPWS (C_20260923_ROW8C_ROOT_TO_ACTUAL_MISSING_PRIME) | original Keller pair in t=xy, B=x^(m+1)y^m: each distinct nonzero root of a polar D0-leading coefficient gives a distinct actual missing prime, index e>=2 (full-J base-point / unit two-form argument). GI1/GI2 alone do not suffice (non-Keller control, also IPWS). Row 8c permits several primes, so admission stays OPEN | `A/astra-row8c-global-bridge/` |
| Root budgets, R4 and R7 | Astra IPWS (two consumers) | R4 mu=11, f=2, r=4: at most two nonzero root pairs over all toric slopes. R7 sole-active: at most c roots per chart (c = nontrivial meridian cycles), so single-cycle sectors cannot enter the GI visible-root contract. Closes no sector | `A/r4-root-prime-crosslane-low/`, `A/astra-root-prime-r7-soleactive/` |
| R4 r=4 triad reduction | Luna IPWS (C_20260923_R4_MU11_R4_TRIAD_REDUCTION) | mu=11, r=4 forces R_y=12, a rational generic source fibre with exactly three mate poles, and the reviewed unit-ideal triad; all three coordinate cases already excluded. Open: the all-noncoordinate triad | `A/campaign-r4-f2-highr/` |
| Prop D (nodal) | Opus IPWS | Keller F on C[f,u], F\|L0 in Prop U normal form, ordinary degrees (2G,3G), G>=2: deg H in {8G-1, 6G-1, 4G-1, r-1}. Consumers must supply the (2G,3G) hypothesis (NQ/TD gives only v_N weights). Props E, NG-B, R, R', T, NG-C unreviewed | `R/bn3-review-nodal-props-d-e-r/` |
| Nodal dicritical oracle | Opus: **FAIL** at s.4 (l.64-67); IPWS salvage s.1-3 | s.4's "second base point" at M4 is false (the whole Bezout drop 9=6+3 sits at [1:0:0]). s.1-3 are exact statements about the explicit maps only; the target inequality is not tested | `R/bn3-nodal-dicritical-oracle/` |
| R7(v) mu=9 SA9 composition | AP + two exact code paths | INF + actual-source composition exclude the r=3, mu=9 sole-active cell, with SA8's reviewed (6b,6b) lattice exclusion. Review contract written, review not yet run | `C/r7-mu9-infinity-obstruction/` |
| Step E, embedded A1 fibre | AP, no computation | (G) embedded A1 components of F^-1(T), T=F(M), are the proper smooth sheets; (D) T is smooth, a cuspidal or a nodal (2,3) cubic. S4 is impossible for smooth or cuspidal T; nodal T needs property (P) | `R/bn3-adm-step-e-embedded-a1-fibre/` |
| m-sensitive projection | AP + ECS (two routes per table) | on SNC completions a, o, A(D'), R are m-independent along L..E, M; only b=m, D11^2=-(m+1) and the pairings alpha(D) see m. Lemma S (projection identity), Cor S1, no-go N. E_m admission for m>=2 OPEN | `R/bn3-adm-m-sensitive-projection-formula/` |
| Lemma W, crossing weight | AP + ECS | nu d_x - beta_x <= (m_i-1)(pi^*C.Z_i)_x; the version without (m_h-1) is false (cyclic germ (z1^3,z2)). Sharp: model M''_d attains it, so no dicritical weight bound kills the nodal case | `R/bn3-nodal-dicritical-crossing-weight/` |
| Theorem E, FF(C) | Astra IPWS (6b65ff22, after base) + ECS scans | any generating tube frame forces D(rho)<=0, while a Keller rho has D=1+u>=1; the covering bypass reduces to FF(C). N37/N49/N411s2/N413s8 have pi_1=Z; max D=0 on every nonabelian curve scanned (bounded index) | `R/existential-generation/` |
| HPC campaign B | ECS only (22:40 collect, no SEED) | III* nodal: no rho through mu<=20 at all 35 points, both projections; (-5,5), (-16/3,4) are Z^2 by two projections; open points 6, 20 clean to mu=24, point 13 to mu=22. Sole-active: mu=9 only (6b,6b), excluded by SA8; mu 10-11 only 7.7.7+7.7.7; 25 PRE-LAT orbits mu 8-14. R6(a') index 9: ids 1-7, 9-12 only C9 (F1); id8 10 classes fail only the unreviewed ledger FC | `R/hpc-monodromy/README.md` |

## 2. Refreshed status of every open cell

* **R5(ii).** CLOSED at the non-special coprime marked-end contract for every H [Luna, Opus IPWS]. Unchanged.
* **R6(a').** I=1 CLOSED. I=2 special (4,6) two-cusp mu=9 survivor: excluded off E, on the calibration curve, on id-12
  off the 9 curves, on the residue curves c=-2, 4/3, -32, -3/4, 8/81, -12 [IPWS]; id7 closed only on the c=1 orbit.
  HPC B (ECS, 2 samples x 2 shears, stratum constancy not proved): ids 1-7, 9-12 carry only C9 at index 9 (F1 kills);
  id8 has 10 index-9 classes passing F1+FB and failing only the unreviewed ledger FC. **No status change**: open id7
  off c=1, id8, ids 2, 3, 4, 9, 10, 11; multiplicity-3 I=2; I>=3; gcd(m',j)>1.
* **R6(b).** (4,6), (4,10) I=1 CLOSED. (4,14) I=1: G<=2 and e=3 CLOSED at every j [Luna IPWS]; j=15, 19 closed at
  every index; C414 s.1-3 [Opus IPWS], s.4 CONDITIONAL. Residue **17 cells, all e>=4**. Unchanged.
* **R6 depth>=2, R6(c).** Depth>=2 gated by row 8c. (c): Q2 closed; Q3 (6), Q4 (11), a=28/3 open; Q1, Q5, Q6, Q7
  single-oracle. Unchanged.
* **R7.** MT n N1, MT n N2 CLOSED [LG, Opus IPWS]; cubic pair + vertical lines CLOSED [Luna IPWS]; sole-active r=3
  mu=7, 8 CLOSED [IPWS]. **mu=9: AP (SA9 composition + INF) and ECS (HPC B: only (6b,6b), which SA8 excludes); review
  owed, not promoted.** Root capacity (Astra IPWS): single-cycle sole-active sectors cannot enter the GI visible-root
  contract; closes nothing. III* shared ends: no rho through mu<=20 at any of the 35 points (ECS), which is not a
  closure at unbounded mu.
* **Row 8c** (o=1, e_j | k_j). OPEN. (b2) exact chart: **every d=24 cell excluded [C42, C45, C48a-e each Opus IPWS]**,
  so the chart floor is **even d>=26** at the printed-[ALG]/imported-E1 trust; d=26 cells G=51-53 need a census.
  (b1) NQ exact carrier h_N>=80 [Luna IPWS]; with d>=26 the bn1 arithmetic (d=2+2m1, h_N=3+7m1+4m2+m3) gives
  h_N>=87, a consumer step not yet reviewed. Nodal normal form OPEN; Prop D IPWS; Lemma W (AP) is sharp, so the
  dicritical-weight route cannot kill. Admission: root-to-missing-prime [Luna IPWS] gives an actual e>=2 prime per
  nonzero polar root, but row 8c allows several primes; GI3-GI7 stand (bo1 conflict resolved IPWS); chain data blind to
  m (Lemma A, AP), and the m-sensitive invariants are now tabulated (Lemma S, AP); Step E -> Lemma Z (OPEN; the c7
  shape is retired, IPWS) plus S4, now closed-negative for smooth/cuspidal T (AP) and OPEN for nodal T.
* **R4 f=2.** mu=11: r<=3 closed; **r=4 reduced to the all-noncoordinate unit-ideal triad [Luna IPWS]**, at most two
  root pairs [Astra IPWS]; r>=5 open; mu>=12 open.
* **Covering bypass.** Theorem E (Astra IPWS, 6b65ff22) reduces generation to FF(C); FF(C) is OPEN for nonabelian class curves at
  unbounded mu (max D=0 in every scan so far, ECS).

## 3. New exact RED set (smallest instances are record minima, not certified minima)

* **Row 8c.** (a) (N)/(1,9) j=2 leaf, mu>54: (1,2,3) with (U0), (Kc), (Kp); (1,1,4) with (U0), (Kc) at d=1, 4 (HPC
  item 3 not launchable: no multi-piece enumerator, no degree bound). Shared-end two (2,3) cubics in III*: residual
  E points, artefact components, Z^2 points now two-projection certified (ECS). k>=3: (B_k).
  (b1) NQ exact carrier: smallest **h_N>=80** reviewed (h_N>=87 pending the consumer step); NQ production from
  arbitrary row 8c; nodal normal form F\|L0=(u^2,u^3+eta u) with property (P) for nodal T.
  (b2) exact chart: smallest **d=26, G=51, 52, 53** (undecided: outside printed [ALG] scope); then d>=28.
  Admission: multi-root nonmonomial faces (first-free r_P=6, r_Q=9, m=2, c=1); corrected h=-(B+3)/2 beyond GI7;
  Lemma Z at E7 for pairs not of shape (xU^2, yU^3); S4 at nodal T; E_m for m>=2; arbitrary chart admission;
  placement/index control of the several actual missing primes. (c) marked nodal (N)/(1,9) o=3. (d) j>=3.
* **R6(a').** Smallest **id8** (10 classes, FC only) and **id7 off the c=1 orbit**; then ids 2, 3, 4, 9, 10, 11
  (ECS-clean at 2 samples, constancy unproved); multiplicity-3 I=2; I>=3; gcd(m',j)>1.
* **R6 depth>=2.** g=2 primitive end; per-piece inequality for level-1 subtrees.
* **R6(b).** (4,14) I=1, the 17 cells (j,e): (1,4),(1,8),(1,12),(3,7),(5,4),(5,6),(5,8),(5,9),(7,5),(9,4),(11,6),
  (13,4),(17,4),(17,5),(17,6),(17,7),(21,4); smallest **e=4: (1,4),(5,4),(9,4),(13,4),(17,4),(21,4)**. (6,9) and other
  types at I=1; (4,2s) prime s>=7 at other j; I=2; reducible.
* **R6(c).** Q3 (6 values), Q4 (11), a=28/3; Q1, Q5, Q6, Q7 single-oracle; p=t^4+ct^2+bt; other types; I>=3.
* **R7.** (i) Nodal III* shared ends at mu>20 (point 13 at mu>22, points 6, 20 at mu>24); artefact components;
  singular partners (nodal (2,4), (3,4) with 3A_1, A_3+A_1, A_5, D_4, (2,5)/(2,5), (2,k) k=6 or k>=8, m>=3); (B_k)
  k>=3; smooth partner at equal ratio; active supports beyond cubic pair + vertical lines. (ii) Equal kappa, smallest
  (2,3) vs (4,6). (iii) E=0 AM chains, smallest (k,m,e)=(3,9,3), (18,27). (iv) mu=6, H=S_3, r_0>=3, smallest
  Gamma_0 (3,4) with A_2 cusp against (2,s). (v) Sole-active: **r=3, mu=9** (AP+ECS, review owed), then smallest
  genuinely open **r=3, mu=10, cusp pair 7.7.7+7.7.7** (PRE-LAT, LAT not computed), mu 11-14 (25 PRE-LAT orbits
  in total), r>=4 (no local filter).
* **R4 f=2.** mu=11, r=4 all-noncoordinate triad; r>=5; mu>=12.
* **FF(C).** Smallest: nonabelian class curves beyond the scanned index (see `R/existential-generation/`).

## 4. Hard blockers: mechanisms tried and how each failed

**Row 8c (b2) chart.** FA/09-23 items 1-83 stand. New: 90. E1 return at C42 (IPWS): **succeeded** after the (3,2)
orientation was identified as the swapped (2,3) pair; clause (8) at t=0, auxiliary q=3. 91. Lower-corner E1 return at
C48a-e (IPWS): **succeeded** for all five chains by mechanism (i); the reviewed filter and C45 split positivity were
not needed. 92. Lemma SLE (swapped lower edge + pole 2, contains the filter's b>3a and C45's b=3a cases): conditional
lemma passes review; it is the candidate d-uniform statement, but its hypotheses are not produced at d>=26. What now
blocks: no printed standard-pair census past max degree 150 (d=26 needs 159), and the E1 contract is imported at d=24.
**Row 8c admission (hardest).** Items 84-87 stand. 93. Lemma Z jet search (IPWS for NG): the only concrete test shape
(xU^2, yU^3) can never pass S2+S3 (J=U^4(U+DU)); no S1-S3 pair of another shape exists yet, so Lemma Z has neither a
proof nor a hostile control. 94. S4 via embedded A1 (AP): proper smooth sheets; impossible for smooth/cuspidal T, so
route (a) needs a separate exclusion of cuspidal F(M); for nodal T, Theorem A, S5 and budget (B) cannot decide (P).
95. m-sensitive projection (AP): tables exact, but m enters Lemma S only through the E-row entries b_E b_j alpha(E^v_j);
forcing m=1 needs a classification of the c!=0 divisors S(E'_7). 96. Root-to-prime (IPWS): produces actual e>=2
primes, but row 8c allows several; the GI visible-root corollary does not apply to the repaired a=B^6(B-1)^4 face.
97. bo1 layer-3 oracle: its NO was a misidentified coefficient (IPWS); no finite primitive test at layer 3 survives.
**Row 8c (b1) nodal.** Items 79-80, 88-89 stand. 98. Dicritical crossing weight (AP): true only with factor (m_i-1)
and sharp (M''_d attains it), so no local dicritical bound kills M'_d; a global inequality for a nodal A1-curve with
delta_i=1 is needed. 99. Explicit nodal-form oracle (Opus FAIL at s.4): the base-point bookkeeping was wrong; the
inequality table was never built. 100. Prop D (IPWS): degree of H determined, but its (2G,3G) hypothesis is not
supplied by NQ/TD (only v_N weights).
**R7 sole-active (H3).** Items 1-14 stand. 15. HPC B hurwitz + INF + F1 (ECS): mu=9 reduced to (6b,6b); mu 10-11
only 7.7.7+7.7.7; the link-H1 lattice test (LAT/MLAT) is not implemented at scale, so 25 orbits stay PRE-LAT.
16. Root capacity (IPWS): c-bounded root count, no sector closed. **R7 III*.** 31. HPC rho search with K0-K3, F1 and
LOC node filter (ECS): clean to mu=20-24 at all points; no mu-uniform bound, so exhaustiveness is only per mu.
**R6(a') I=2.** 11. Index-9 census + F1 (ECS): kills all but id8 only if stratum constancy holds; id8 depends on FC.
**R6(b).** Items 11-12 stand (e>=4 not attempted). **R4 f=2.** 1. Two-polar theorem silent at r>=4 (R_y=8+r>mu).
2. Triad reduction (IPWS): r=4 -> unit-ideal triad; coordinate cases dead, all-noncoordinate case has no tool.
3. Root budget (IPWS): <=2 root pairs, but mate-polar sections are not source roots (bridge OPEN).
**Covering bypass.** Local (NG) data provably cannot give FF(C) (Theorem E s.4); needs thimble relations.

## 5. Six most promising next attacks (ranked by reach toward unrestricted JC2)

1. **Row 8c admission: decide Lemma Z / S4 at nodal T with actual Keller input (duplicated; hardest).** Every
   finite-test and chain-data route is retired; what is left needs the global Keller equation. Mechanism: combine
   the reviewed root-to-prime theorem (each polar root => actual e>=2 prime) with the m-sensitive Lemma S to bound
   the c!=0 set S(E'_7), forcing m=1 and then S1-S3 => admissible (Lemma Z); in parallel decide property (P) on nodal
   T by sheet monodromy over T~ minus the collision set, and exclude cuspidal F(M) separately. Hostile controls:
   c3, c7, the GI1-GI7 corrected h, the non-Keller root control. Team: **connector / Sol / Astra Max** (Lemma Z
   with root-to-prime input); **Claude** (property (P) and cuspidal F(M)); **Astra Low** (fresh reviews of Step E
   (G,D) and Lemma S before any consumer uses them).
2. **Row 8c (b2): d-uniform chart closure via Lemma SLE plus a d=26 census (duplicated).** d=24 is closed cell by cell
   with three variants of one mechanism. Mechanism: (a) Algorithm 8 standard-pair census to max degree 159 (G=51-53)
   with two independent implementations, then the E1 return per cell; (b) produce SLE's hypotheses from Thm 2.20
   clauses (7),(8),(13) for every even d, and re-derive the E1 contract d-uniformly instead of importing it at d=24;
   regression on C42, C45, C48a-e and d<=22. Team: **Astra Low / HPC** (census, Slurm); **Claude** (per-cell E1
   returns, regression); **connector / Astra Max** (uniform SLE producer and E1 contract). Also owed: review of the
   h_N>=87 consumer step.
3. **FF(C) for nonabelian class curves (covering bypass).** Theorem E (Astra IPWS) makes FF(C) the single statement that
   would bypass most rho searches. Mechanism: a G-level generating frame per
   equisingular stratum from thimble relations (as W2 Thm T for 19 no-fold types), tested against the fold W (D=0)
   and the 3D control; HPC campaign C scans for a D>=1 counterexample. Team: **Astra Max** (thimble
   proof); **Claude / HPC** (campaign C scan, two engines).
4. **R7(v): promote mu=9 and run LAT at mu 10-14.** Mechanism: fresh review of SA9 + INF (contract in
   `C/r7-mu9-infinity-obstruction/README.md`); implement LAT/MLAT on the cusp-pair link H1 for the 25 PRE-LAT orbits,
   starting with mu=10 7.7.7+7.7.7; apply INF to mu>=10. Team: **Astra Low** (SA9 review); **Claude** (LAT engine,
   two routes); **Sol** (a mu-uniform statement for the 7.7.7 pair).
5. **R6(b) (4,14) I=1 e=4.** Extend the reviewed e=3 actual S3 companion sheet + Euler argument to the six e=4 cells,
   enumerating source-star cases t>=3 with two engines; then the other 11 cells. Team: **Claude** (theorem);
   **Astra Low** (two-engine enumeration calibrated on e=3).
6. **Cheap closures (bundled).** R6(a'): prove stratum constancy of the index-9 census (or a third sample per id) and
   review the FC ledger to settle id8; R4 mu=11 r=4 all-noncoordinate triad with the root-budget bridge; R6(c) second
   oracle on Q1, Q5, Q6, Q7. Team: **Astra Low** (censuses, reviews); **Claude** (consumers).

## 6. Records owed, scope notes, non-claims

* **Graph/registry owed.** C42 and C48a-e exclusions (Opus IPWS s.1-3), the d=24 closure (chart floor even d>=26),
  the bo1/GI3 reconciliation, Thm NG (c7 shape), Prop D; still owed from FA/23: C45, the d=24 cell list, Thm C1.
* **Route ledger.** Retire at scope: "perturb c7's U" for Lemma Z (NG); local dicritical weight bounds for the nodal
  form (Lemma W sharp); smooth/cuspidal-T S4 as an admission producer. Record the per-cell E1 return as established
  for all d=24 cells. The frontier-index path `R/bn2-adm-boundary-oracle-controls-2to4/` is still wrong (untracked
  `R/bo1-...`).
* **Evidence only (AP/ECS, unreviewed):** SA9 + INF, Step E (G,D), Lemma S, Lemma W, the FF scans, HPC campaign B, the
  C42 regression table, the C48 s.5 hint, h_N>=87, the C414 D1 enumeration, Props E, R, R', T.
* **Scope.** The d>=26 floor imports the printed standard-pair tables and the d=24 E1 contract. HPC rho searches are
  exhaustive per mu only. Minima are record minima. Chart and NQ statements inherit the open admission adapter.
  JC2 OPEN.
