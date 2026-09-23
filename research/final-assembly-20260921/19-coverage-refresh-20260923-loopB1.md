# Coverage refresh 19 (23 September 2026, loop B1): RED cells after the bm1 blitz and the post-18 closures

Base: `main@b454c041` (= origin/main at writing). Predecessor: `18-coverage-refresh-20260923-loop3.md` (base 0bc7d6ac).
This file supersedes FA/08-18 as the current map. It is a coverage record: it changes no graph status and promotes
only what a scoped review states. Key: IPWS = INDEPENDENT-PASS-WITH-SCOPE, AP = AUTHOR-PROOF, ECS =
EXACT-COMPUTATION-SCOPED, `R/` = `research/coord-20260922/`, `A/` = `research/autonomous-20260923/`, `ADJ/` =
`research/final-assembly-20260921/adjudication-20260923/`. Inputs: FA/18; the nine bm1 results (`R/bm1-*`, reviews in
`review-opus/` or `review.md`; the residue-curve and [ALG] packets sit in the untracked twins
`R/bl4-r6a-residue-curves-pi1/` and `R/bl4-r8c-b2-alg8-replication/`); `R/dig/crosswalk.md`; `R/cr1-synthesis.md`;
the w11r* packets (unchanged since dceb9de8); the parallel commits after FA/18 (afb7c112, cd38ce69, 7343ea8f,
98bc6dc2, 75f0d4e8, f64d2345, 76f8ac82, 8d081663; all Luna or Opus reviewed, registry rows present). No new
`research/connector-20260923/` packet since FA/14. JC2 remains OPEN.

## 1. What moved since FA/18 (reviewed items first)

| item | status | scope actually reviewed | file |
|---|---|---|---|
| Lemma SF + Cor EX-all | Opus IPWS (bm1) and Luna IPWS (C_20260923_R7_SOLE_ACTIVE_A6_ALL_DEGREE_EXCLUSION), two independent proofs | T(2,n), n=3 mod 6, transitive 3-cycle rep to S_4: the 4-fold branched cover is Seifert over S^2 with H_1=Z/(2n/3) for every n; 167-value new-code check to n=999. With LAT/EX/PIN: **the sole-active A_6 PIN datum is excluded at every reduced d.** Scope correction: this is not all of R7(v)/H3; supports outside SA3 (r=3 with mu>=7, r>=4) stay OPEN | `R/bm1-r7v-a6-link-h1-all-n/`, `A/r7-a6-all-n-link-low/` |
| Theorem M* | Opus IPWS (sirocco-certified words in two projections vs reviewer float oracle) | nodal III*, b=-2/3, 27e0^2 in {-1,-2}: no Keller map of any mu with ramified part C1uC2 (or an affine image). With Thm M and Thm L, **the whole line b=-2/3 is closed** | `R/bm1-r7-iii-star-e0-special-deck/` |
| id-12 c=0 / s=0 non-birational | Opus IPWS (part (1) ECS, part (2) AP-reviewed) | on k=6s(s^2+m), t->(p,q) fails birationality exactly on {m=0,k=6s^3} u {s=0,k=0}; image is the affine cuspidal cubic. **c=0 and s=0 are not R6(a') cell members**; the B_3 there is a degeneration artefact. Lemma T (B_3 transfer on birational members) needs a one-unibranch-point generation certificate per case | `R/bm1-r6a-c0-trefoil-deck/` |
| U12 constancy | Opus IPWS (independent of the bl3 checker) | for every (s,m) off the 9 curves, pi_1(A^2\C)=Z, so the id-12 mu=9 survivor is excluded there. **U12 is now IPWS**, not only ECS. In-cell residue: c=m/s^2 in {8/81,-2,4/3,-32,-3/4,-12}; c=1/4 is outside (t1=t2) | `R/bm1-review-u12-constancy/` |
| Generic (4,10) j=1 companion | Opus IPWS (bm1) + Luna IPWS full-sector composition (C_20260923_R6_GENERIC_410_J1_FULL_EXCLUSION) | actual complete irreducible A1-normalized (4,10), I=1, j=1 (a2=19), finite multibranch point: no normal index e in 2..9; C410 gives e<=9. **Generic (4,10) I=1 closed** | `R/bm1-r6b-generic-410-companion/`, `A/r6-generic-410-cap-low/` |
| Special (4,10) j=5 and j=7 | Luna IPWS full-sector (C_..._J5_FULL_EXCLUSION, C_..._J7_FULL_EXCLUSION) | literal a2=15 and a2=13 caps, I=1: C410 gives e<=6; the source S3 cap removes e=5, 6; e<=4 reviewed. **j=5, j=7 closed**; j>=9 not claimed | `A/r6-j5-cap-companion-low/composition/`, `A/r6-j7-cap-low/` |
| GGHV22 adjudication + R-NM | adjudicator AP; R-NM Opus PASS | GGHV22 Thm 2.1 is valid only for standard (m,n)-pairs. R-NM: non-minimal reduction gives G'<=G and G'<G => G>=min(2G',G'+a0). (H5-std) is OPEN in the literature (case 75 rests on an unproved section of arXiv:1406.0886). D18's numerical floor is CONDITIONAL on (H5-std); D8 is repaired via G16; **the d=22 filter needs no minimal-pair condition (FA/18 scope note withdrawn)** | `ADJ/adjudication.md`, `ADJ/review-r-nm/` |
| D18 G3 bridge + exact cell | Luna IPWS (C_20260923_ROW8C_D18_G3_SLOPE_ONE_BRIDGE, C_20260923_ROW8C_D18_CHART_CELL_EXCLUSION) | at d=18, G=36, (72,108): beta4=0 and [f^2]b17=0 from GGV's no-slope-one theorem; the G1' original-frame polygon/edge bridge gives the GGHV22 Prop 4.1 to Cor 5.7 contradiction. **The exact admitted (72,108) chart cell is excluded without (H5)**; the numerical first-cell floor is still conditional | `A/big-picture-after-bl2-max/after-bl3/` |
| [ALG] table replication | ECS (unreviewed; two engines, no shared code) | all 24 printed rows of the [ALG] s.5 tables reproduced by the Prop 3.2/Def 3.3 family step (23 verbatim, F6 a paper indexing quirk); F1 (A0=(4,12)) is the unique v11(A0)=16 row. Algorithm 8's chain enumeration (completeness of the final-corner list) is NOT replicated | `R/bl4-r8c-b2-alg8-replication/` |
| Props U, N, S (degree-two line) | AP; identities ECS (sympy 11, Sage 16 PASS) | NQ/TD with 19<=h_N<=28: a noninvertible realization has normal form F\|L0=(u^2,u^3+eta u), eta!=0; F^-1(F(L0))=L0+V(H) with H(0,u)=-kappa(u^2+eta); the u-graded skeleton has no polynomial realization. **One nonexistence theorem for this normal form would close h_N in {19,21,22,24,25,26,28} at once.** h_N=19 itself OPEN | `R/bm1-r8c-b1-degree-two-line/` |
| Delta off b=-2/3 sampling | ECS (unreviewed; 2 points x 2 engines per component) | mutual tangency, C2-through-n1, C1-through-n2 components: pi_1=Z^2 at every sample (matches N3's generic value). Order-4 point (b,e0)=(-4/3,0): 3-generator group, 138 subgroups to index 5, single engine, unidentified | `R/bm1-r7-iii-star-delta-zvk/` |
| U12 residue curves | ECS per point (unreviewed; 2 engines) | pi_1=Z at c=-2, 4/3, -32, -3/4 (one point each, no LC constancy); nonabelian, abelianization Z, not B_3 (low-index profile) at c=8/81 and c=-12, same profile at both. Ids 7, 8 and 6 other genuine strata not reached | `R/bl4-r6a-residue-curves-pi1/` |

## 2. Refreshed status of every open cell

* **R5(ii).** CLOSED at the non-special coprime marked-end contract for every H [Luna, Opus IPWS]. Unchanged.
* **R6(a').** I=1 CLOSED. I=2 special (4,6) two-cusp mu=9 survivor: excluded off E, on the calibration curve, and
  on id-12 off the 9 curves [U12, now Opus IPWS]. c=0 and s=0 are not cell members [non-birational, Opus IPWS].
  Open on id-12: the 6 in-cell residue curves (4 with pointwise Z, 2 nonabelian, all unreviewed ECS without
  constancy); ids 7, 8; the other 6 genuine E strata; multiplicity-3 I=2; I>=3; gcd(m',j)>1.
* **R6(b).** (4,6) I=1 CLOSED. (4,10) I=1: generic j=1 CLOSED [Opus IPWS + Luna IPWS composition]; special j=3,
  5, 7 CLOSED [Luna IPWS]. Open: (4,10) j>=9, (4,14), (6,9) and other types, I=2 of any type.
* **R6 depth>=2, R6(c).** Unchanged (depth>=2 gated by row 8c; (c): Q2 closed, Q3, Q4, 8 values single-oracle).
* **R7.** Nodal III*: U5 u U7 closed [N3, Opus+Luna IPWS]; the whole line b=-2/3 closed [Thm M + Thm M*, Opus IPWS;
  e0=0 by Thm L]. Open: Delta off b=-2/3 (three genuine components sampled Z^2, ECS only; artefact components; the
  order-4 point (-4/3,0)); the two isolated Z^2 points (-5,5), (-16/3,4) (no reviewed consumer recorded).
  Sole-active: the A_6 PIN datum is closed at every reduced d [Lemma SF, Opus IPWS; Luna IPWS]; supports outside
  SA3 (r=3 with mu>=7, r>=4) OPEN. (B_k) k>=3, equal kappa, E=0 chains, mu=6 r_0>=3 unchanged.
* **Row 8c** (o=1, e_j | k_j). OPEN.
  (b1) NQ/TD contract: h_N<=18 excluded [line floor, Luna IPWS; K7/K8/K9, Opus IPWS]. For 19<=h_N<=28 the
  realization is forced into the nodal normal form (u^2,u^3+eta u) [Prop U, AP]; nonexistence OPEN. NQ production
  from an arbitrary row-8c source OPEN (valuation-preserving stub production retired).
  (b2) chart (r,s)=(2,3): reviewed floor **d=10, G=18, (36,54)** [G16 Opus IPWS, [ALG] trust point partly
  replicated as ECS; ABH94 for prime G]. The exact admitted d=18 (72,108) cell is excluded without (H5)
  [Luna IPWS]. Under (H5-std) + R-NM (R-NM reviewed): in-chart 16<=G<=41 forces G=36, so the numerical floor
  moves to G=36 at d>=20, then d=22 G=44 (A1=(19/4,8), filter unconditional). Under MOH83-DEG100 (CONDITIONAL):
  first d=18, (68,102), (70,105). Chart universality OPEN. (a), (c), (d) unchanged.
* **R4 f=2.** mu=11: r<=2 closed [VOB, Luna IPWS]; r>=3 open (orbit counting provably insufficient); mu>=12 open.

## 3. New exact RED set (smallest instances are record minima, not certified minima)

* **Row 8c.** (a) (N)/(1,9) j=2 leaf, mu>54: pattern (1,2,3) with (U0), (Kc), (Kp); (1,1,4) with (U0), (Kc) at
  d=1, 4. Shared-end two (2,3) cubics in III*: only Delta off b=-2/3 (see R7) and the 2 isolated Z^2 points.
  k>=3: (B_k).
  (b1) NQ contract: smallest **h_N=19, (p_N,q_N)=(38,57), triples (0,4,0), (1,2,1), (2,0,2), F|L0=(u^2,u^3+eta u),
  eta!=0**; the same normal form at h_N=21, 22, 24, 25, 26, 28; then h_N=29, 30, all h_N>30; plus NQ production.
  (b2) chart, reviewed floor: smallest **d=10, (deg_u P,deg_u Q)=(10,15), G=18, (deg P,deg Q)=(36,54)**, then
  (40,60), (42,63) at d=10, then d=12. Under (H5-std): G=36, i.e. (72,108), at d=20, then d=22 G=44. Under MOH83-DEG100:
  (68,102), (70,105) at d=18. The exact admitted d=18 cell (72,108) is excluded; (72,108) returns only at d>=20.
  (c) marked nodal (N)/(1,9) o=3 attachment, shared end. (d) j>=3.
* **R6(a').** Special (4,6) mu=9 survivor on E: smallest the id-12 residue curves **c=8/81 and c=-12** (nonabelian
  non-B_3 group, no consumer), then c in {-2, 4/3, -32, -3/4} (pointwise Z, constancy owed), then ids 7, 8, then
  the other 6 genuine strata; multiplicity-3 I=2; I>=3; gcd(m',j)>1.
* **R6 depth>=2.** g=2 primitive end; per-piece inequality for level-1 subtrees.
* **R6(b).** (i) (4,10) I=1 j>=9: smallest **j=9 (a2=11), e=5** (C410 gives e<=6, e<=4 reviewed);
  (ii) (4,14), (6,9), ...; (iii) I=2 of any type.
* **R6(c).** Q3 (6) and Q4 (11) of the (4,14) s=7 family; 8 quadratic-orbit values single-oracle; a=28/3;
  p=t^4+ct^2+bt; other types; I>=3.
* **R7.** (i) Nodal III* shared ends: smallest the **order-4 point (b,e0)=(-4/3,0)** (unidentified group), then the
  three genuine Delta components (mutual tangency 27b^3+108b^2+144b+64+108e0^2=0, C2 through n1 b^3+b^2+4e0^2=0,
  C1 through n2 b^3+2b^2+8e0^2=0; sampled Z^2, constancy owed), the artefact components (b=0,-1,-2, C2 through v1,
  C1 through v2), the isolated Z^2 points (-5,5), (-16/3,4); singular partners (nodal (2,4), (3,4) with 3A_1,
  A_3+A_1, A_5, D_4, deeper (2,5)/(2,5), (2,k) k=6 or k>=8, m>=3); (B_k) k>=3; smooth partner at equal ratio.
  (ii) Equal kappa beyond (2,3): smallest (2,3) vs (4,6). (iii) E=0 AM chains, smallest (k,m,e)=(3,9,3), degrees
  (18,27). (iv) mu=6, H=S_3, r_0>=3, smallest Gamma_0 (3,4) with an A_2 cusp against (2,s). (v) Sole-active
  outside SA3: smallest **r=3, mu=7** (bb7 Cor SA), then r>=4. The A_6 PIN datum is no longer RED.
* **R4 f=2.** mu=11 with D' of vertical degree r>=3, first r=3; mu>=12.

## 4. Hard blockers: mechanisms tried and how each failed

**Row 8c.** FA/09-18 items 1-50 stand (lists in FA/13-18 s.4). New:
51. Nodal normal form + etale pull-back of the image curve (Props U, N, S, AP). Every open h_N<=28 reduces to
F|L0=(u^2,u^3+eta u); F^-1(F(L0))=L0+V(H) with transverse second branches at the node. Fails as an exclusion:
no theorem turns the global data of V(H) (closed curve, meets L0 in exactly 2 points, normalization unramified over
A^1_t, degree d-1 off S_F) into a contradiction; unramified quasi-finite curves over A^1 exist. Gwozdziewicz's
proof uses injectivity once (Abhyankar-Moh on a smooth image line), and the nodal analogue of his Lemma 2.3 passes
the Newton-polygon test ((2,0) -> (3,0)). Controls confirm the gap sits exactly there: the formal h19 pair first
fails at "H in C[f,u]", Morrow J=0 at reducedness, the fold cusp at constant J.
52. [ALG] table as the G16 trust point (replication, ECS): the Prop 3.2/Def 3.3 family step is internally consistent
on all 24 rows. Fails to remove the trust point: Algorithm 8's final-corner enumeration (Thm 2.20, GGV17 regular
corners) is not reproduced, so completeness of the M=35 list is still imported.
53. GGHV22 Thm 2.1 as a per-pair bound (adjudication): valid only for standard (m,n)-pairs; R-NM transfers it to
non-dividing pairs, but its case 75 (G=25) rests on an unproved section of arXiv:1406.0886, so every numerical
chart floor above d=10 stays CONDITIONAL on (H5-std).
54. Exact-cell corner transfer at (72,108) (G3 slope-one bridge + G1' polygon/edge bridge, Luna IPWS): succeeds on
the exact admitted d=18 cell. Does not produce the numerical floor, nor admit an arbitrary row-8c source to the
chart; (36,54) at d=10 has no analogue yet.
**R7 shared ends, nodal III*.** Items 1-23 stand. New:
24. Non-central deck relation at the special points (Thm M*, Opus IPWS): at 27e0^2=-1 (triple point n1) the local
orbit bound (OB) plus ZvK local words replaces central-meridian Lemma N; succeeds on all of b=-2/3.
25. Pointwise ZvK on Delta off b=-2/3 (ECS, 2 engines): Z^2 at 2 points per genuine component. Fails as a theorem:
no Lemma-LC constancy along the components (the discriminant degenerates there, so LC's hypotheses must be
re-established per component); at the order-4 point the group is richer than Z^2 and Z x B_3 (138 subgroups to
index 5), centrality check and transitive-rho enumeration (mu<=10) unfinished, one engine only.
**R7 sole-active (H3).** Items 1-9 stand. New: 10. Seifert pull-back (Lemma SF): the A_6 PIN datum's branched cover
is Seifert over S^2 with H_1=Z/(2n/3) for all n; succeeds at every d. Does not reach supports outside SA3: at
r=3, mu>=7 and r>=4 there is no pinned image group or rep, so the lattice argument has no input.
**R6(a') I=2 residue.** 1. Lemma LC (abelian pi_1 => mu=1) on U12: succeeds off 9 curves (IPWS). 2. Trefoil
transfer at c=0: moot, c=0 and s=0 are non-birational degenerations (IPWS). 3. Pointwise ZvK on the 6 residue curves:
Z at 4 (constancy owed; LC must be redone with the degenerate discriminant), and at c=8/81, -12 a nonabelian
non-B_3 group with abelianization Z: every abelian consumer is dead, and Lemma T needs a one-unibranch-point
generation certificate that was not attempted. 4. Ids 7, 8, other strata: never reached (time budget).
**R6(b) (4,10) j>=9.** C410 ceiling (e<=6 for j>=5) plus source-S3 cap equations closed j=5 and j=7 at e=5, 6. Not
attempted at j=9; the cap slope and companion sheet totals change with a2, so each level needs its own finite
exhaustion unless a uniform-in-j cap lemma is proved. **R4 f=2.** Unchanged: VOB closes r<=2; at r=3 an abstract
transitive action exists, so a complete complement representation is needed.

## 5. Six most promising next attacks (ranked by reach toward unrestricted JC2)

1. **Row 8c (b1): nonexistence of the nodal normal form (duplicated).** Mechanism: Prop U reduces every open
   19<=h_N<=28 to one statement, "no Keller map of the original plane has F|L0=(u^2,u^3+eta u)". Attack the
   second-branch curve V(H) globally: an Euler-characteristic count of F^-1(C)=L0+V(H) over the nodal image C
   (degree d quasi-finite, etale off S_F, chi(L0)=1, exactly two points of V(H) on L0), combined with the
   Abhyankar-Moh/Lin-Zaidenberg classification of V(H)'s places at infinity and the K7 key root R=P^3-lambda Q^2.
   Controls: the formal h19 pair must fail at H in C[f,u], Morrow at reducedness, the 3D control at the divisor
   step. Checkpoint: the three h=19 triples exactly. Team: **Claude** (h=19); **connector / Sol / Astra Max**
   (uniform statement over 19..28).
2. **Row 8c (b2): port the D18 exact-cell mechanism to the reviewed floor (36,54).** Mechanism: the G3 slope-one
   bridge (GGV no-slope-one) plus the G1' original-frame polygon/edge bridge closed (72,108) without (H5); rerun them
   at d=10, G=18 with the Thm D dictionary, then (40,60), (42,63). In parallel remove the [ALG] trust point by an
   independent Algorithm 8 (regular-corner chain) reimplementation, and read arXiv:1406.0886's case-75 section to
   decide (H5-std). Team: **Claude** (d=10 bridges); **Astra Low** (Algorithm 8); **connector / Sol** ((H5-std)).
3. **Row 8c production adapter (duplicated).** Mechanism: admit arbitrary row-8c cable data into the NQ contract and
   the TD chart, with the Keller mate as the valuation-changing input (valuation-preserving production is retired).
   Checkpoint: the J=0 stub-control model must be rejected by the Keller step. Team: **connector / Sol / Astra Max**
   (adapter); **Claude** (hostile controls). Reach: turns (b1), (b2) from contract-scoped into row-8c exclusions.
4. **R7(i) Delta off b=-2/3.** Mechanism: Lemma LC constancy along each genuine Delta component (re-establish LC's
   monic/discriminant hypotheses on the degenerate stratum, then one certified pi_1 per component closes it with the
   N3 abelian consumer); at the order-4 point finish the centrality check and the transitive-rho enumeration
   (mu<=10, with the F1 no-Galois-intermediate filter), and a second engine. Team: **Astra Low** (two-engine ZvK,
   rho search); **Claude** (LC-on-stratum lemma, order-4 consumer). Reach: R7(i), row 8c (a)(c), R4 singular D'.
5. **R6(a') residue curves and ids 7, 8.** Mechanism: LC constancy on the 4 pointwise-Z curves (c=-2, 4/3, -32,
   -3/4); at c=8/81, -12 either a Lemma T one-unibranch-point generation certificate or a direct transitive
   mu=9 rho enumeration with the cusp data; then sirocco on ids 7, 8 with genuine projections. Team: **Astra Low**
   (CAS, ids 7, 8); **Claude** (consumer at the nonabelian curves). Reach: R6(a') I=2.
6. **Cheap finite closures: R6(b) (4,10) j>=9 and R7(v) outside SA3.** Mechanism: a uniform-in-j source-S3 cap
   lemma (C410 gives e<=6 at every j>=5; only e=5, 6 remain per level), checkpoint j=9; and for sole-active r=3,
   mu=7 pin the image group first (bb7 Cor SA), then reuse LAT/EX with Lemma SF-type Seifert link homology.
   Team: **Astra Low** (j=9 exhaustion, rho census); **Claude** (uniform cap lemma, link homology).

## 6. Records owed, scope notes, and non-claims

Graph nodes owed: Lemma SF + Cor EX-all (Opus IPWS; merge with C_20260923_R7_SOLE_ACTIVE_A6_ALL_DEGREE_EXCLUSION),
Thm M* (Opus IPWS), id-12 c=0/s=0 non-birationality (Opus IPWS), U12 upgraded ECS -> IPWS, generic (4,10) j=1
companion (Opus IPWS; merge with C_20260923_R6_GENERIC_410_J1_FULL_EXCLUSION); Props U/N/S (AP), Delta sampling,
residue-curve pi_1 and [ALG] replication (ECS, evidence only). The bl4 residue-curve and [ALG] packets are untracked;
the frontier-index bm1 lines point to `R/bm1-*` paths that do not exist for these two. Carried from FA/18: K8/K9,
Thm M, LAT/CONN/EX, C410, Thm D, Lemma R nodes; the FA/18 d22 scope note is withdrawn (ADJ card 8).
Route ledger: record the Seifert pull-back (SF), non-central deck (M*) and exact-cell corner transfer (D18) as
established; record "support + nodal normal form without global V(H) input" and "pointwise ZvK without constancy"
as insufficient. Non-claims: AP/ECS is evidence only; minima are record minima; chart/NQ statements inherit the
open production adapters. JC2 OPEN.
