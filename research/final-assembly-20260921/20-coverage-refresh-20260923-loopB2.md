# Coverage refresh 20 (23 September 2026, loop B2): RED cells after the bm2 blitz and the post-19 closures

Base: `main@19cf64fb` (= origin/main at writing). Predecessor: `19-coverage-refresh-20260923-loopB1.md` (base b454c041).
This file supersedes FA/08-19 as the current map. It is a coverage record: it changes no graph status and promotes
only what a scoped review states. Key: IPWS = INDEPENDENT-PASS-WITH-SCOPE, AP = AUTHOR-PROOF, ECS =
EXACT-COMPUTATION-SCOPED, `R/` = `research/coord-20260922/`, `A/` = `research/autonomous-20260923/`, `C/` =
`research/connector-20260923/`. Inputs: FA/19; the ten bm2 packets `R/bm2-*` (reviews in `review-opus/` or
`review.md`); `R/dig/crosswalk.md`; `R/cr1-synthesis.md`; the w11r* packets (no commit since FA/19); the parallel
commits befbc3aa..19cf64fb (3b450b37, a951f82f, 9a1d5c93, d6673f41, 8405747c, aa72b1bf, 9f503483, 09ff940b,
24ef6c64, a9f96929, 2acd3a84, 1073459e, 7731b2c2, 0b93d505, 304052a5, 54160ece, eea1757b, 81b058d4; Luna reviewed,
registry rows present), notably `C/nq-e1-chart-transport/`. JC2 remains OPEN.

## 1. What moved since FA/19 (reviewed items first)

| item | status | scope actually reviewed | file |
|---|---|---|---|
| Common chart first cell | Luna IPWS (C_20260923_ROW8C_COMMON_CHART_D22_FIRST_CELL) | exact original-plane common TD/T chart: noninvertible forces even **d>=22**; d=22 leaves only G=44, u-degrees (22,33), degrees (88,132), predecessor corner (11,33). **No H5-std, no H108, no minimality.** Imports the printed complete standard-pair tables (filtering reviewed, not the source enumeration) | `A/common-chart-first-d22-low/` |
| G44 edges + polynomial reduction | Luna IPWS (C_..._G44_ORIGINAL_EDGES, C_..._G44_POLYNOMIAL_REDUCTION) | at d22/G44: both original sloping faces of P, Q forced; reciprocal substitution gives polynomial A, B, degrees (22,33), J(A,B)=-kappa x, top forms y^6(y-alpha x)^16, y^9(y-alpha x)^24. The published four-corner consumer lacks verified hypotheses. **No G44 exclusion** | `A/row8c-g44-original-frame-low/`, `A/row8c-g44-polynomial-consumer-low/` |
| d=10 corner transfer (bm2) | Opus IPWS | d=10, G=18, 20, 21 excluded by the d22 leading-form lemma + [ALG] corner lookup. Consistent with, and now subsumed by, the d>=22 theorem above | `R/bm2-r8c-b2-d10-corner-transfer/` |
| NQ E2 + E1 transport, h19 | Luna IPWS (C_..._NQ_E2_TRANSPORT_H19_FIRST_TRIPLE, C_..._NQ_E1_TRANSPORT_H19_EXCLUSION) | on the exact same-morphism original-plane NQ/TD carrier: ord_E2=-deg_u; E1 residue + global source shear give deg R<=p+4 deg_u R; TD/T forces deg_u P>=8. **All three h_N=19 triples excluded** | `A/row8c-nq-e2-adapter-low/`, `A/row8c-nq-e1-transport-h19-low/` |
| NQ floors h24/h77 + G44 twig split | Luna IPWS (C_..._NQ_H24_ELEMENTARY_FLOOR, C_..._NQ_COMMON_CHART_H77_FLOOR, C_..._NQ_G44_TWIG_REFINEMENT) | same carrier: E1 transport supplies the full common chart; h_N>=24 without census; with the d22 theorem **h_N>=77**. At d=22 only h_N=77 twig (10,1,0) or h_N=209 twig (10,34,0); d>=24 gives h_N>=80 | `C/nq-e1-chart-transport/` |
| Adjacent-coordinate entrance | Luna IPWS (C_..._ADJACENT_COORDINATE_ENTRANCE) | actual original-A2 source with marked M, adjacent E, E poles (2,3), M-regular outputs: an E-pole-one global coordinate yields the exact E/M chart; monomial E weights (-m,m+2), odd m>=3, excluded. Nonmonomial coordinate production OPEN | `A/row8c-admission-max/` |
| Formal nonstub control; nodal missing-place control | Luna IPWS (controls) | formal Keller functions with nodal (2,3) line image refute local/formal/fixed-jet stub production; an everywhere-etale C* x A1 map realizes the nodal residual curve data, so curve/Euler data alone force nothing | `A/row8c-twoform-boundary-low/`, `A/row8c-nodal-second-component-low/` |
| h19 Suzuki pencil (bm2) | AP (Thm E, Prop K unreviewed); identities ECS 2 engines | the pencil's Euler formula equals the etale count int(d-#F^-1)dchi=d-1: route retired (NG-E). Moot on the exact carrier (h19 excluded above) | `R/bm2-r8c-b1-h19-suzuki-pencil/` |
| Props U, N, S (bm1) | Opus IPWS (bm2 review), no bad bridge | nodal normal form F\|L0=(u^2,u^3+eta u) for 19<=h_N<=28 on the NQ/TD contract. On the exact carrier this range is now empty; U/N/S matter only for a weaker NQ/TD input lacking the E1 transport | `R/bm2-review-r8c-b1-props-uns/` |
| Special (4,10) I=1, all odd j | Luna IPWS (J9, J13, REMAINING_J) + Opus IPWS (bm2 Thm U / Lemma G, e=5, 6 at j>=9) | every literal odd j=1..19 closed at every index; two independent reviewed routes for j>=9. **(4,10) I=1 CLOSED** | `A/r6-j9-cap-low/`, `A/r6-j13-zero-b-low/`, `A/r6-remaining-j-uniform-low/`, `R/bm2-r6b-410-uniform-cap-j-ge-9/` |
| id-12 grading orbits (bm2) | Opus IPWS; exclusion level ECS | phi_l=(l^4x,l^6y) maps C_(s,m,k) to C_(ls,l^2m,l^3k); each residue curve c=m/s^2 (s!=0) is one C*-orbit. **Full curves c=-2, 4/3, -32, -3/4 excluded** (base pi_1=Z is sirocco ZvK, ECS) | `R/bm2-r6a-residue-curves-grading-orbits/` |
| c=8/81 mu=9 census (bm2) | Opus IPWS, c=8/81 only | unique index-9 subgroup, quotient C9 nilpotent; F1 gives mu=1. **Whole curve c=8/81 excluded** (input: bl4 presentation, ECS unreviewed). Reviewer finding: the logged c=-12 presentation also has a unique index-9 class C9 (two oracles), not yet a packet | `R/bm2-r6a-nonabelian-residue-mu9-census/` |
| Delta LC constancy (bm2) | Opus IPWS | MT, N1, N2 minus the 34-point set E: pi_1=Z^2 by Lemma LC along rational parametrizations; N3's consumer (Lemma N at a free self-node) **excludes these components at every mu** (anchor pi_1 by computation) | `R/bm2-r7-delta-lc-stratum-constancy/` |
| Order-4 pair (-4/3,0) | Luna IPWS (C_..._R7_NODAL_III_ORDER4_EXCLUSION); bm2 Opus IPWS for Thm M inapplicability, FAIL for "new local type" | **excluded at every degree**: marked OB support unions sum to mu against the Euler bound mu-1 (a transitive S4 OB action survives without Euler) | `A/r7-order4-pencil-ob-low/`, `R/bm2-r7-order4-point-group/` |
| Delta node-tangency control | Luna IPWS (control) | at b=-8/9, e0=4i/27 (MT n N1, in E) the complement surjects onto A4: sample-to-component extrapolation is false at E | `A/r7-delta-components-low/` |
| Three-active vertical node | Luna IPWS (C_..._R7_VERTICAL_NODE_THREE_ACTIVE_EXCLUSION) | exact support C1, C2 cusp partner, L: x=-1 excluded at every degree via OB commutator + pair centrality | `A/r7-three-active-ob-low/` |
| LAT, multiple missing curves | Luna IPWS (C_20260923_COMPONENTWISE_MULTIPLE_MISSING_LAT) | local discriminant groups on each fixed Z_i embed in Q/Z with other missing curves present | `A/lat-multiple-missing-low/` |
| SA7 + Lemma CB (bm2) | Opus IPWS | no sole-active W with deg x\|W=3 at mu=7; CB: mu<=3s-2c-1-u. **Every 3-cycle meridian datum closed** (mu in {6,7}) | `R/bm2-r7v-sole-active-r3-mu7/` |

## 2. Refreshed status of every open cell

* **R5(ii).** CLOSED at the non-special coprime marked-end contract for every H [Luna, Opus IPWS]. Unchanged.
* **R6(a').** I=1 CLOSED. I=2 special (4,6) two-cusp mu=9 survivor: excluded off E, on the calibration curve, on
  id-12 off the 9 curves [U12 IPWS], and now on the full residue curves c=-2, 4/3, -32, -3/4 [grading orbits, IPWS,
  ECS base] and c=8/81 [IPWS]. c=0, s=0 are not members. Open: c=-12 (reviewer-found C9 witness, no packet); ids 7,
  8; the other 6 genuine E strata; multiplicity-3 I=2; I>=3; gcd(m',j)>1.
* **R6(b).** (4,6) I=1 CLOSED; (4,10) I=1 CLOSED at every literal odd j [Luna IPWS; Opus IPWS for j>=9].
  Open: (4,14), (6,9) and other degree types; I=2 of any type; reducible support.
* **R6 depth>=2, R6(c).** Unchanged (depth>=2 gated by row 8c; (c): Q2 closed, Q3, Q4, 8 values single-oracle).
* **R7.** Nodal III*: U5 u U7 [N3], b=-2/3 [Thm M+M*], the three genuine Delta components off E [N3-Delta, Opus
  IPWS] and the order-4 point [O4, Luna IPWS] CLOSED. Open: the 29 other points of E (incl. MT n N1 b=-8/9 with an
  A4 quotient, MT n N2 b=-8/3, N1 n N2 (0,0) with C1=C2, meetings with artefact loci); the artefact components
  (b=0,-1,-2, C2 through v1, C1 through v2); the isolated Z^2 points (-5,5), (-16/3,4). Three-active: one exact
  vertical-node support CLOSED. Sole-active: A_6 PIN and all 3-cycle data CLOSED; r=3 with a 4-cycle (mu=8) and
  higher, r>=4 OPEN. (B_k) k>=3, equal kappa, E=0 chains, mu=6 r_0>=3 unchanged.
* **Row 8c** (o=1, e_j | k_j). OPEN.
  (b1) NQ, exact same-morphism carrier: h_N<=76 excluded [h19 E1 transport, h24, h77, Luna IPWS]; d=22 leaves
  h_N=77 (twig (10,1,0)) or h_N=209 (twig (10,34,0)); d>=24 needs h_N>=80. NQ production from arbitrary row 8c OPEN.
  (b2) chart: exact common TD/T chart floor **d>=22, first cell d=22, G=44, (88,132), (11,33)** without H5-std
  [Luna IPWS; printed-table trust point]; G44 edges and polynomial reduction IPWS, no exclusion. Admission: the
  adjacent-coordinate entrance closes monomial E weights; nonmonomial coordinate production OPEN. (H5-std) is no
  longer on the critical path for the chart floor. (a), (c), (d) unchanged.
* **R4 f=2.** mu=11: r<=2 closed [VOB, Luna IPWS]; r>=3 open; mu>=12 open. Unchanged.

## 3. New exact RED set (smallest instances are record minima, not certified minima)

* **Row 8c.** (a) (N)/(1,9) j=2 leaf, mu>54: pattern (1,2,3) with (U0), (Kc), (Kp); (1,1,4) with (U0), (Kc) at
  d=1, 4. Shared-end two (2,3) cubics in III*: only the residual E points, artefact components and 2 isolated Z^2
  points (see R7). k>=3: (B_k).
  (b1) NQ, exact carrier: smallest **h_N=77, d=22, G=44, (deg P,deg Q)=(88,132), twig (10,1,0), (p_N,q_N)=(154,231),
  top monomials f^66u^22, f^99u^33**; then h_N>=80 at d>=24; then h_N=209, twig (10,34,0), (418,627) at d=22.
  Plus NQ production from arbitrary row 8c.
  (b2) chart: smallest **d=22, (deg_u P,deg_u Q)=(22,33), G=44, (88,132), predecessor corner (11,33)**, reduced to a
  polynomial pair A, B of degrees (22,33) with J(A,B)=-kappa x; then d=24. Plus nonmonomial coordinate production
  and arbitrary chart admission. (c) marked nodal (N)/(1,9) o=3 attachment, shared end. (d) j>=3.
* **R6(a').** Special (4,6) mu=9 survivor on E: smallest the id-12 residue curve **c=-12** (nonabelian, unique
  index-9 class C9 found by the c=8/81 reviewer on the logged presentation; provenance of gF.g unresolved), then
  ids 7, 8, then the other 6 genuine strata; multiplicity-3 I=2; I>=3; gcd(m',j)>1.
* **R6 depth>=2.** g=2 primitive end; per-piece inequality for level-1 subtrees.
* **R6(b).** (i) (4,14), (6,9), ... at I=1, smallest (4,14); (ii) I=2 of any type; reducible support.
  (4,10) I=1 is no longer RED.
* **R6(c).** Q3 (6) and Q4 (11) of the (4,14) s=7 family; 8 quadratic-orbit values single-oracle; a=28/3;
  p=t^4+ct^2+bt; other types; I>=3.
* **R7.** (i) Nodal III* shared ends: smallest **(b,e0)=(-8/9, 4i/27) = MT n N1** (A4 quotient, Luna control), then
  MT n N2 (b=-8/3), N1 n N2=(0,0) (C1=C2, degenerate), the remaining E points on artefact loci, the artefact
  components (b=0,-1,-2, C2 through v1, C1 through v2), the isolated Z^2 points (-5,5), (-16/3,4); singular
  partners (nodal (2,4), (3,4) with 3A_1, A_3+A_1, A_5, D_4, deeper (2,5)/(2,5), (2,k) k=6 or k>=8, m>=3);
  (B_k) k>=3; smooth partner at equal ratio. (ii) Equal kappa beyond (2,3): smallest (2,3) vs (4,6).
  (iii) E=0 AM chains, smallest (k,m,e)=(3,9,3), degrees (18,27). (iv) mu=6, H=S_3, r_0>=3, smallest Gamma_0 (3,4)
  with an A_2 cusp against (2,s). (v) Sole-active: smallest **r=3, mu=8, meridian a 4-cycle (e=4, f=1), u<=1**
  (CB survivor), then r=3 mu>=9, r>=4. Other three-active supports.
* **R4 f=2.** mu=11 with D' of vertical degree r>=3, first r=3; mu>=12.

## 4. Hard blockers: mechanisms tried and how each failed

**Row 8c.** FA/09-19 items 1-54 stand (families: monomial support windows and key roots K7-K9/Lemma W; full-line
injectivity + Gwozdziewicz; minimal-pair bridge + [ALG] tables (G16); orbit minimality Lemma R + MOH83; GGHV22
per-pair bound, blocked by (H5-std); valuation-preserving stub production; nodal normal form U/N/S; exact-cell corner
transfer at (72,108)). New:
55. Suzuki/Fubini pencil Euler (bm2 Thm E, AP): identical to the etale count, adds nothing (NG-E retired).
56. Curve/Euler data of the nodal residual V(H) (Luna control): an everywhere-etale C* x A1 map realizes all of it;
curve data alone never force properness. Retired as an exclusion input.
57. Marked-divisor transport E2 then E1 (Luna IPWS): succeeds, h19 -> h24 -> h77 on the exact carrier. Fails to
admit an arbitrary row-8c source (needs the same-morphism NQ reconstruction) and stops at the G44 twigs.
58. Printed standard-pair tables + original u-degree transport (d22, Luna IPWS): succeeds to d>=22 without (H5-std);
stops at G44, whose (11,33) row is present. Trust point: completeness of the printed tables (Alg 8 unreplicated).
59. G44 original edges + Laurent shear to a polynomial pair (Luna IPWS): reduces G44 to A, B with J=-kappa x and known
top forms. Fails as exclusion: the published four-corner consumer's hypotheses are not verified for this pair.
60. Adjacent-coordinate entrance (Luna IPWS): succeeds for monomial E weights. Fails for nonmonomial E coordinates;
the formal nonstub control shows local/formal/fixed-jet production cannot be the missing input.
**R7 shared ends, nodal III*.** Items 1-25 stand. New: 26. Lemma LC along parametrized Delta components (Opus IPWS):
succeeds off the 34-point E; fails on E, where the discriminant degenerates and the group jumps (A4 control at
b=-8/9). 27. Thm M centrality at the order-4 point: fails (index-4 witness, C1 meridian noncentral). 28. Marked OB
support unions + source Euler bound mu-1 (O4, Luna IPWS): succeeds at the order-4 point with a nonabelian group;
not yet run at the other E points or artefact components.
**R7 sole-active (H3).** Items 1-10 stand. New: 11. MG + saturated budget cusp counting (SA7, Lemma CB, Opus IPWS):
closes every 3-cycle meridian. At a 4-cycle, mu=8, the Delta lower bound no longer exceeds the budget 3-u; a
T(2,n) relation census on 4-cycle pairs (support 5, 6) and a Hurwitz/infinity census in S_8 are needed.
**R6(a') I=2 residue.** Items 1-4 stand. New: 5. C*-grading orbit lemma (IPWS): turns pointwise pi_1 into full-curve
statements; succeeds on 4 abelian curves. 6. Index-9 census + F1 (IPWS at c=8/81): at c=-12 the author's census
timed out twice and gF.g does not match bl4's logged presentation; the reviewer's C9 finding needs its own packet.
7. Ids 7, 8, other strata: never reached.
**R6(b) other types.** C410 ceiling + actual S3 cap + uniform signed small-gcd cap closed (4,10) I=1. No ceiling
theorem of C410 type exists yet for (4,14) or (6,9). **R4 f=2.** Unchanged (VOB r<=2; r=3 needs a complement rep).

## 5. Six most promising next attacks (ranked by reach toward unrestricted JC2)

1. **Row 8c: exclude the G44 cell (duplicated).** One cell now carries both the chart's first survivor (88,132) and
   both NQ d=22 twigs (h_N=77, 209). Mechanism: on the reviewed polynomial pair A, B (degrees (22,33),
   J(A,B)=-kappa x, top forms y^6(y-alpha x)^16, y^9(y-alpha x)^24) either verify the four-corner consumer's
   hypotheses or run the Jacobian-x Newton-polygon descent directly (the next edge after the reviewed lower/upper
   faces, then the GGV17 regular-corner test at (11,33)); use the NQ twig (10,1,0) coefficient constraints as extra
   input on the h77 branch. Controls: the 3D control and the formal nonstub pair must survive every step that does not
   use polynomiality. Team: **Claude** (consumer hypotheses, twig (10,1,0)); **connector / Sol / Astra Max** (uniform
   G44 argument); **Astra Low** (exact CAS of the edge-constrained coefficient system). Checkpoint: G44 with twig
   (10,1,0) excluded or an explicit consistent next edge.
2. **Row 8c production adapter (duplicated).** Mechanism: nonmonomial E-coordinate production for the reviewed
   adjacent-coordinate entrance (the Keller mate as the valuation-changing input), and arbitrary row-8c to the
   same-morphism NQ carrier. Controls: the formal nonstub control, the J=0 stub model and the etale C* x A1 map must
   each be rejected at a named Keller step. Team: **connector / Sol / Astra Max** (adapter); **Claude** (hostile
   controls). Reach: converts every chart/NQ floor into a row-8c exclusion; without it (b1), (b2) stay contract-scoped.
3. **R7(i) residual E points and artefact components by OB + Euler.** Mechanism: generalize O4 (marked OB support
   unions against the source Euler bound mu-1) into a lemma keyed only on local node/tangency data, then apply it at
   MT n N1 (b=-8/9, A4 quotient), MT n N2 (b=-8/3), the artefact meetings and the artefact components; N1 n N2 (0,0)
   with C1=C2 is a degenerate single-curve case for LAT/Lemma N. Isolated Z^2 points (-5,5), (-16/3,4): record the
   N3 abelian consumer if it applies. Team: **Astra Low** (two-engine ZvK per point, OB census); **Claude**
   (uniform OB+Euler lemma). Reach: R7(i), row 8c (a)(c), R4 singular D'.
4. **Row 8c chart continuation and trust removal.** Mechanism: rerun the d22 raw-table + u-degree filter at d=24..32
   toward a uniform statement for all d, and remove the printed-table trust point by an independent Algorithm 8
   regular-corner chain enumeration (the [ALG] replication reproduced rows, not the enumeration). Team:
   **Astra Low** (Algorithm 8, d=24 cells); **Claude** (uniform-in-d filter lemma).
5. **R6(a') last residue curve and remaining strata.** Mechanism: write the c=-12 packet (reconcile gF.g with bl4's
   logged presentation, then the index-9 C9 census + F1 with two oracles and the grading orbit lemma); then ids 7, 8
   and the 6 other genuine strata with LC constancy + grading orbits + the index-9 census. Team: **Astra Low** (CAS,
   ZvK, census); **Claude** (review of the consumer chain). Reach: R6(a') I=2 on E.
6. **Cheap finite closures.** R7(v) r=3, mu=8, 4-cycle meridian: T(2,n) relations on 4-cycle pairs with union support
   5 or 6, a Hurwitz/infinity census in S_8, then LAT on the cusp links (u=1 first). R6(b) (4,14) and (6,9) at I=1:
   a C410-type cusp ceiling plus the uniform signed small-gcd S3 cap. R4 f=2, r=3: complete complement representation.
   Team: **Astra Low** (censuses); **Claude** (ceiling and link lemmas).

## 6. Records owed, scope notes, and non-claims

Graph nodes owed (bm2, Opus IPWS): N3-Delta (Delta components off E), grading-orbit full-curve exclusion (ECS base),
c=8/81 census exclusion, Thm U/Lemma G (merge with C_20260923_R6_SPECIAL_410_REMAINING_J_EXCLUSION), SA7 + Lemma CB,
d=10 corner transfer (subsumed by C_20260923_ROW8C_COMMON_CHART_D22_FIRST_CELL), Props U/N/S review; Thm E/Prop K (AP,
evidence only). Carried from FA/19: Lemma SF, Thm M*, id-12 non-birationality, U12, generic (4,10) j=1. The bm2 c=8/81
card's CLAIM text must be restricted to c=8/81; the order-4 review's claim (3) FAIL leaves O4 (Luna IPWS) untouched.
Route ledger: record marked-divisor transport (E2/E1), the d22 u-degree table filter, LC along parametrized strata,
C*-grading orbits and OB + Euler budget (O4) as established; record the Suzuki pencil Euler count (NG-E) and curve-only
Euler/properness inference as retired. Scope: the h77 floor imports the d22 theorem, which imports the printed
standard-pair tables; every Delta/residue exclusion rests on sirocco anchors (ECS). Non-claims: AP/ECS is evidence
only; minima are record minima; chart/NQ statements inherit the open production adapters. JC2 OPEN.
