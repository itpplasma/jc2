# Coverage refresh 23 (23 September 2026, loop C2): RED cells after the bn2 blitz, C45, (4,14) e=3 and GI3-GI7

Base: `main@aa707509` (= origin/main at writing). Predecessor: `22-coverage-refresh-20260923-loopC1.md` (base 0f1161d3).
This file supersedes FA/08-22 as the current map. It is a coverage record. It changes no graph status and promotes
only what a scoped review states. Key: IPWS = INDEPENDENT-PASS-WITH-SCOPE, AP = AUTHOR-PROOF, ECS =
EXACT-COMPUTATION-SCOPED, `R/` = `research/coord-20260922/`, `A/` = `research/autonomous-20260923/`, `C/` =
`research/connector-20260923/`. Inputs: FA/22; the eight bn2 packets `R/bn2-*` (reviews: `R/bn2-chart-c45-e1-return/
review-opus/`, and `R/bn2-review-d24-cell-list/`, which is itself a review); the untracked boundary-oracle packet
`R/bo1-adm-boundary-oracle-controls-2to4/`; `R/dig/crosswalk.md`; `R/cr1-synthesis.md`; the w11r* packets (unchanged
since FA/21); `C/` (new: `C/r7-mu9-infinity-obstruction/`); and the parallel commits 94a2552d..aa707509 (fd29929c,
e47afe2a, a0d4b370, aa707509; 7a64bc9b changes only a rule). JC2 remains OPEN.

## 1. What moved since FA/22 (reviewed items first)

| item | status | scope actually reviewed | file |
|---|---|---|---|
| **C45 excluded** | AP + Opus IPWS (s.1-3) | exact original-plane common TD/T chart, d=24, cell C45 (90,135), A0=(12,33), chain (11/3,8), E1 contract nu(P)=-2, deg beta<=4, res L transcendental. Lower face forced by GGHV Thm 2.20 (7),(8),(13) at t=0, m_lambda=16 (bn1's exponent 22 refuted); auxiliary F=XYh(X^3Y), deg h=7, st(F)=(2/3)(33,12); Cor 7.4 at theta' gives 6 \| omega(W')=2, contradiction. Trust: [ALG] table for this chain; E1 contract at d=24 imported. s.4 side computation, s.5 (C42/C48 notes) NOT reviewed | `R/bn2-chart-c45-e1-return/` |
| d=24 cell list | bn1 AP + fresh IPWS (s.1, s.2 arithmetic) | only C42, C45, C48a-e survive at d=24 (M=N=1, (p,q)=(1,0), G=G0). Trust: printed [ALG] sec.6 completeness, unchecked by the transport review for G0=48,49. Imported theorem applications in s.1/s.4 not reviewed | `R/bn2-review-d24-cell-list/` |
| (4,14) I=1, e=3 | Luna IPWS (C_20260923_R6_414_E3_ACTUAL_SOURCE_EXCLUSION) | actual complete irreducible (4,14), I=1, e=3: residual j=5,11,17 contradict the actual S3 companion sheet and Euler equations (j=17 via Bridge B's B=0 fibre filling). **Residual drops from 20 to 17 cells, all e>=4** | `A/campaign-r6-414-g3/` |
| GI3-GI7 marked repair | Luna IPWS (C_20260923_ROW8C_GI3_GI7_MARKED_REPAIR) | first-free original-plane carrier a=B^6(B-1)^4: GI3 iff 4j'(0)=[B^3]h^2; h=-(B+3)/2, j=1 admits E/M-preserving polynomial layers solving GI4-GI7. Retires exclusion by finite primitive tests alone; no mate, no all-layer solution | `A/row8c-third-leading-integral-max/` |
| R7(v) mu=9 type 6a | AP, unreviewed | centralizer lemma + same-curve infinity adapter (INF) c^d=1 + nine-sheet splicing: any transitive S_9 action with three 4-cycle fibre meridians and a type-6a (2,n) cusp forces 6 \| d, against 3 not dividing d after triangular reduction. Covers (6a,6a), (6a,6b) if the separate actual-source composition holds (not written) | `C/r7-mu9-infinity-obstruction/` |
| Admission (b), Lemma C chain | AP (K0, A, F) + ECS (two routes) | chain tables on the first-free carrier (m=2, c=1) and bb2; Lemma A: o_D a(D')=a(D) gives the same a-sequence for every m, so chain (V) data cannot prove admission | `R/bn2-adm-b-lemma-c-third-divisor-keller/` |
| Admission (a), Step E | AP (Lemma N, quotes AM) + ECS (R1, R2) | E7 (x=Lz^-2, y=Lz^-3) not admissible; R1 (global J=kappa + a(E)=2 + poles (-2,-3) + k_E=7 => pole-one coordinate) FALSE; Step E reduced to Lemma Z | `R/bn2-adm-a-step-e-global-etale/` |
| Boundary oracle controls | ECS (control (2) two routes; (3),(4) cited only) | stub producer: J=0, Lemma C passes at E (f=G), Lemma T fails at Step 1 (not dominant). Layer-3 "NO" on corrected h: **conflicts with the reviewed GI3 result**, see s.6 | `R/bo1-adm-boundary-oracle-controls-2to4/` (untracked) |
| Nodal Galois / Euler | AP (GS, GF, NG-X) + ECS (sympy, PARI) | disc Phi_F = 108 D, Galois group S_3 forced by etaleness; S_3 closure W etale over A^2_roots. NG-X: every Euler/branch count on X, W, Y is an identity; model M_d passes | `R/bn2-nodal-galois-euler-triple-cover/` |
| Nodal crossing bound | AP (R, R', T, NG-C) + ECS | #ramified crossings <= deg H - c(V(H)) (6G-2 in D2). NG-C: model M'_d with one crossing of local degree d-1 passes every count and pullback-curve intersection | `R/bn2-nodal-keyroot-crossing-bound/` |
| 2k3k e=0 layer | AP (Thm 0, Cor 0.1, N1) + ECS | even-in-x e=0 lemma is EQUIVALENT to (H) (no Keller pair with (2,1)-tops (y^eps X^m)^2, ^3): JC2-type. Uniform layer-(k+2) exclusion retired (N1) | `R/bn2-chart-2k3k-e0-uniform-layer/` |
| Slope-one transfer to C48 | ECS | D18 G3 lemma replayed independently; at C48a-e the transfer gives maxexp b_24=0 formally, but the d=24 coefficient contract is missing; at C45/C42 the precondition 2G=4d fails | `R/bn2-crossfamily-g3-slope-one-c48/` |

## 2. Refreshed status of every open cell

* **R5(ii).** CLOSED at the non-special coprime marked-end contract for every H [Luna, Opus IPWS]. Unchanged.
* **R6(a').** I=1 CLOSED. I=2 special (4,6) two-cusp mu=9 survivor: excluded off E, on the calibration curve, on id-12
  off the 9 curves, on the residue curves c=-2, 4/3, -32, -3/4, 8/81, -12 [IPWS]; id7 closed only on the c=1 orbit.
  Open: id7 elsewhere, id8, ids 2, 3, 4, 9, 10, 11; multiplicity-3 I=2; I>=3; gcd(m',j)>1. No change.
* **R6(b).** (4,6), (4,10) I=1 CLOSED. **(4,14) I=1: G<=2 CLOSED at every j; e=3 CLOSED at every j** [Luna IPWS both];
  j=15, 19 closed at every index; ceilings C414 s.1-3 [Opus IPWS]. The residue is exactly **17 cells, all e>=4**. C414
  s.4 stays CONDITIONAL. Open: those 17 cells, (6,9) and other types, (4,2s) prime s>=7 at other j, I=2.
* **R6 depth>=2, R6(c).** Depth>=2 gated by row 8c. (c): Q2 closed; Q3 (6), Q4 (11), a=28/3 open; Q1, Q5, Q6, Q7
  single-oracle; F6 soundness has one reading. No change.
* **R7.** MT n N1, MT n N2 CLOSED [Lemma LG, Opus IPWS]; exact cubic pair + vertical lines CLOSED [Luna IPWS];
  sole-active r=3 mu=7, 8 CLOSED [IPWS]. **mu=9 type-6a: AP only** (INF obstruction; review and composition owed).
  Other R7 cells unchanged.
* **Row 8c** (o=1, e_j | k_j). OPEN. (b2) chart: even d>=24 [Luna IPWS, printed-table trust]; d=24 cell list now
  IPWS; **C45 excluded [Opus IPWS]**; C42 and C48a-e open, so the chart floor is not yet d>=26. (b1) NQ exact carrier
  h_N>=80 [Luna IPWS]; nodal normal form OPEN, with the Galois, Euler and crossing-count routes retired (AP no-gos).
  Admission: monomial E weights, visible single-root fractional faces, h=-2B at layer 2 excluded [IPWS]; finite
  primitive tests GI1-GI7 cannot exclude the corrected h [IPWS, route retired]; chain (V) data blind to m (Lemma A, AP);
  Step E reduced to Lemma Z (AP). (a), (c), (d) unchanged.
* **R4 f=2.** mu=11: r<=3 closed [Luna IPWS]; r>=4 open; mu>=12 open. No change.

## 3. New exact RED set (smallest instances are record minima, not certified minima)

* **Row 8c.** (a) (N)/(1,9) j=2 leaf, mu>54: pattern (1,2,3) with (U0), (Kc), (Kp); (1,1,4) with (U0), (Kc) at d=1, 4.
  Shared-end two (2,3) cubics in III*: only residual E points, artefact components, the two Z^2 points. k>=3: (B_k).
  (b1) NQ exact same-morphism carrier: smallest **d=24 with h_N>=80**; NQ production from arbitrary row 8c; nodal
  normal form F|L0=(u^2,u^3+eta u) beyond the carrier (S_3 cover W, crossing weight unbounded).
  (b2) exact chart d=24, deg(P,Q)=(2G,3G): smallest **C42, G=42, (84,126), A0=(12,30), chain (16/3,10),(11/6,3)**
  (bn2 s.5 note, unreviewed: clause (13) applies at t=0, face x^4(t-alpha)^20; (m,n) orientation unreconciled); then
  **C48a-e, G=48, (96,144), A0=(12,36)** (C48a/e start (1,0), C48b-d start (4,-1)). d>=26 not listed.
  Admission: multi-root nonmonomial faces (first-free r_P=6, r_Q=9, m=2, c=1); corrected h=-(B+3)/2 beyond GI7;
  Lemma Z at E; arbitrary chart admission. (c) marked nodal (N)/(1,9) o=3, shared end. (d) j>=3.
* **R6(a').** Special (4,6) mu=9 survivor on E: smallest **id7 off the c=1 orbit**, then **id8**, then ids 2, 3, 4,
  9, 10, 11; multiplicity-3 I=2; I>=3; gcd(m',j)>1.
* **R6 depth>=2.** g=2 primitive end; per-piece inequality for level-1 subtrees.
* **R6(b).** (i) (4,14) I=1, the 17 cells (j,e): (1,4),(1,8),(1,12),(3,7),(5,4),(5,6),(5,8),(5,9),(7,5),(9,4),(11,6),
  (13,4),(17,4),(17,5),(17,6),(17,7),(21,4); smallest **e=4: (1,4),(5,4),(9,4),(13,4),(17,4),(21,4)**. The C414
  reviewer's D1 enumeration (CONDITIONAL, unreviewed) finds abstract records only at (1,8),(5,4),(5,8),(11,6),(13,4),
  (21,4). (ii) (6,9) and other types at I=1; (4,2s) prime s>=7 at j other than 2s+1, 2s+5. (iii) I=2; reducible.
* **R6(c).** Q3 (6 values) and Q4 (11) of the (4,14) s=7 family; a=28/3; Q1, Q5, Q6, Q7 single-oracle;
  p=t^4+ct^2+bt; other types; I>=3.
* **R7.** (i) Nodal III* shared ends: remaining E points, **artefact meetings b=0,-1,-2** (not yet run), artefact
  components, Z^2 points (-5,5), (-16/3,4), N1 n N2 (Lemma N note unreviewed); singular partners (nodal (2,4), (3,4)
  with 3A_1, A_3+A_1, A_5, D_4, (2,5)/(2,5), (2,k) k=6 or k>=8, m>=3); (B_k) k>=3; smooth partner at equal ratio;
  active supports beyond cubic pair + vertical lines. (ii) Equal kappa, smallest (2,3) vs (4,6). (iii) E=0 AM chains,
  smallest (k,m,e)=(3,9,3), degrees (18,27). (iv) mu=6, H=S_3, r_0>=3, smallest Gamma_0 (3,4) with an A_2 cusp
  against (2,s). (v) Sole-active: smallest **r=3, mu=9, u=0, 4-cycle meridian, (6a,6a)/(6a,6b)** (AP exclusion
  pending review), then r=3 mu>=10 (INF not yet applied), r>=4.
* **R4 f=2.** mu=11 with D' of vertical degree r>=4, first r=4; mu>=12.

## 4. Hard blockers: mechanisms tried and how each failed

**Row 8c (b2) chart.** FA/09-22 items 1-78 stand. New:
81. Actual E1 return at C45 (bn2, Opus IPWS): **succeeded** at a length-1 chain with b=3a by the split positivity
argument at theta' (the reviewed filter's cone argument is unavailable at b=3a). Not yet run at C42 or C48a-e.
82. Slope-one G3 transfer (ECS): valid at 2G=4d only; at C48 it lacks the d=24 coefficient contract
(maxexp_f b_j, deg beta), so it is a formal consumer without input; at C45, C42 the precondition fails.
83. (2k,3k) e=0 uniform layer (AP): N1 retires any finite top-layer identity; the even e=0 lemma is (H), a
JC2-type claim. Only a chart-coupled (T2) statement (R*=B^2-A^3-eps A-eps0 at every layer + original edge powers
+ a single-root face) can work, and no d=24 cell supplies the single-root face.
**Row 8c admission.** New: 84. Finite primitive tests GI1-GI7 (Luna IPWS): the corrected h=-(B+3)/2, j=1 passes
through GI7 with E/M-preserving layers; retired as a standalone shortcut (route ledger 23 Sep). 85. Lemma C
third-divisor chain route (AP): Lemma A, the a-sequence and (V) are independent of the multiplicity m, so no chain-wise
argument closes; the input must see m (target self-intersections of F_*D', or deg J=0 at L_inf used globally).
86. Step E parity route (AP): Lemma N excludes E7 by AM; R1, R2 show S2 and S3 are indispensable; remaining Lemma Z
((K)+S1+S3 => admissible?) has no control passing S1-S4 with non-admissible E. 87. Boundary oracle control (2)
(ECS): J=0 stub, Lemma T fails at Step 1 (non-dominant), one step earlier than control (1); controls (3), (4) cited,
not recomputed. Items 69-75 (layer bound, mechanism (a), MMP collapse, multi-root scan) stand.
**Row 8c (b1) nodal.** New: 88. Galois/Euler on the triple cover X, closure W, resolvent Y (AP): S_3 is forced by
etaleness; every count is a fibre-product identity (NG-X), M_d passes. 89. Crossing count and key-root pullbacks (AP):
(R) bounds the NUMBER of ramified crossings, but M'_d concentrates all of Prop E's demand in one crossing of local
degree d-1 (NG-C); intersections with pullback curves V(k o F) are tautological (T). Items 79-80 stand.
**R7 sole-active (H3).** Items 1-13 stand. 14. INF (AP): the braid at infinity of the same polynomial curve acts
trivially, so with coprime support the boundary product has order dividing d; kills type 6a at mu=9 by 6 | d vs
3 not dividing d. Not yet applied at mu>=10 or to 6b-only configurations. **R7 shared ends, nodal III*.** Items
1-30 stand; nothing new. **R6(a') I=2.** Items 1-10 stand.
**R6(b).** 11. Small-gcd (IPWS) works for G<=2, fails at G>=3. 12. Actual S3 companion sheet + Euler equations
(Luna IPWS): closes e=3 (only t=1,2 source-star cases; two-companion edge degrees L_i<=3). At e>=4 the number of
source-star cases and companion edge degrees grow; not attempted. No ceiling for (6,9).
**R6(c), R4 f=2.** Unchanged (F6 one reading; for r>=4, R_y=8+r>mu and the two-polar theorem is silent).

## 5. Six most promising next attacks (ranked by reach toward unrestricted JC2)

1. **Row 8c (b2): finish d=24 by the C45 mechanism, then state it d-uniformly (duplicated).** C45 is the first
   reviewed chart cell closed by a d-independent argument (Thm 2.20 lower edge, auxiliary q>1, Cor 7.4 at theta',
   qm | 2 fails). Mechanism: (a) C42: reconcile the (m,n)=(3,2) orientation, confirm clause (13) at t=0 and the face
   x^4(t-alpha)^20, compute the auxiliary start and rerun s.3; (b) C48a-e: recompute t and the last lower corner from
   clauses (7)/(8), then either the C45 split positivity or the reviewed lower-edge filter; (c) write bn2 s.5 as one
   lemma: "genuine swapped lower edge (-a,b), a,2a<b, Cor 7.4 start, q>1, W' off the face => empty", and test it on
   all d<=22 reviewed cells as regression. Controls: multichart unbounded family, quadratic-field bracket -x pair.
   Team: **Claude** (C42 and C48 returns, regression); **connector / Sol / Astra Max** (uniform lemma, its review
   by a fresh agent); **Astra Low** (independent [ALG] Algorithm 8 for G0=42, 48, 49; d>=24 still imports the table).
2. **Row 8c admission: an all-layer or m-sensitive input (duplicated; hardest blocker).** Finite primitive tests
   (GI1-GI7), chain (V) data (Lemma A) and the MMP collapse are all retired. Mechanism: attack Lemma Z by the finite
   jet search at E7 for pairs passing S1-S3 (a hit refutes Lemma Z; none reduces Step E to S1-S3), and in parallel
   build the m-sensitive invariant of bn2 Lemma A (target self-intersections of F_*D' along L_inf..E) on the
   first-free carrier, where the GI1-GI7-surviving corrected h is the hostile control. Any proposal must name its
   use of global etaleness (c3) and of R (cr1 admission rule). Team: **connector / Sol / Astra Max** (Lemma Z or
   the m-sensitive invariant); **Claude** (the E7 jet search, and reconciling bo1 layer-3 against GI3, s.6);
   **Astra Low** (controls (3), (4) fresh two-route dual graphs).
3. **R6(b) (4,14) I=1 e>=4: 17 cells.** Mechanism: extend the reviewed e=3 actual S3 companion sheet + Euler
   equations to e=4 first (six cells (1,4),(5,4),(9,4),(13,4),(17,4),(21,4)), enumerating source-star cases t>=3
   and companion edge degrees with two engines; then rerun D1 for the rest. Team: **Claude** (e=4 theorem, the Luna
   packet as template); **Astra Low** (two-engine enumeration calibrated on e=3); **Sol / Astra Max** (a (6,9) ceiling).
4. **R7(v) and R7(i) by the INF adapter and Lemma LG.** Mechanism: fresh review of INF and write the actual-source
   composition for mu=9 (6a,*); then apply INF (c^d=1 with coprime support) as a filter to every sole-active rho
   search at mu>=10 and to III* shared-end rho searches (with crosswalk F1-F3). In parallel, sirocco + GAP generation
   at the remaining E points and artefact meetings b=0,-1,-2, two-engine Z^2 certificates at (-5,5), (-16/3,4).
   Team: **Astra Low** (INF review, per-point ZvK); **Claude** (composition, INF filter in the rho searches).
5. **Row 8c (b1) nodal normal form: weight bound at a crossing.** Both counting routes are retired; what remains is
   the local degree d_x at one crossing. Mechanism: on the NQ / E1-transport carrier compute the dicritical divisors
   E_h, delta_h=deg(F|E_h) and pi(E_h), and test whether sum_h delta_h (C . pi(E_h)) < d-1 in D2 (kills M'_d); in
   parallel, the sign-isotypic Betti numbers of the double plane Y against the Alexander polynomial of F^-1(Delta)
   at -1 (bn2 GS first gap). Team: **Claude** (dicritical computation); **Astra Low** (Alexander/Betti, exact);
   **Astra Max** (review of Props D, E, R before any consumer uses them).
6. **Cheap finite closures (bundled).** R6(a'): stratify id7, id8 by the bb8 13-component decomposition, then LC +
   grading orbits + index-9 census + F1 with the c=-12 Sims enumerator. R4 mu=11 r=4: a source inequality beyond the
   two-polar equality. R6(c): second oracle on Q1, Q5, Q6, Q7. Team: **Astra Low** (censuses, SNF, CAS);
   **Claude** (consumer reviews).

## 6. Records owed, conflicts, scope notes, and non-claims

* **Conflict (must be reconciled before either is consumed).** `R/bo1-adm-boundary-oracle-controls-2to4/` (ECS,
  unreviewed) reports that the corrected h=-(B+3)/2 with c=B^2(B-1)^2 (j=1) FAILS a layer-3 primitive test (residue
  -2905/11664 at w=-1). The Luna-reviewed GI3 criterion states that the same h, j=1 satisfies GI3 ([B^3]h^2=0,
  j'(0)=0), with explicit layers through GI7. The reviewed result outranks. The likely defect is bo1's reversion
  formula for v_3 or its choice of point and normalization over B=0. Until it is resolved, bo1's layer-3 verdict is
  not evidence.
* **Path defect.** The frontier-index bn2 line for the boundary oracle names `R/bn2-adm-boundary-oracle-controls-2to4/`.
  That directory does not exist; the packet is the untracked `R/bo1-adm-boundary-oracle-controls-2to4/`.
* **Graph/registry owed.** C45 exclusion (Opus IPWS, s.1-3) and the d=24 cell list (IPWS) need registry rows and
  proof-graph nodes. GI3-GI7 and (4,14) e=3 are already recorded (fd29929c, e47afe2a). Also owed from FA/22: Thm C1,
  and the FA/21 owed nodes (Lemma LG, SA8, C414 s.1-3, c=-12, id7 c=1 orbit) if not yet written.
* **Route ledger.** Record as retired at their scopes: the (2k,3k) e=0 uniform-layer mechanism (N1), the triple-cover
  Galois/Euler count (NG-X), and the crossing-count / key-root pullback route (NG-C). Record Lemma A as the reason
  chain-wise admission cannot close. The per-cell E1 return is established for C45 and remains live, not retired.
* **Evidence only (AP/ECS, unreviewed):** every bn2 packet except the C45 exclusion and the d=24 cell-list review;
  bo1; the R7 INF packet; the C414 reviewer's D1 enumeration; the bn2 s.5 notes on C42 and C48.
* **Scope.** d>=24 and h_N>=80 import the printed standard-pair tables, and C45 uses the E1 contract at d=24 as
  imported. E-point and residue exclusions rest on sirocco anchors (ECS). Minima are record minima. Chart and NQ
  statements inherit the open admission adapter. JC2 OPEN.
