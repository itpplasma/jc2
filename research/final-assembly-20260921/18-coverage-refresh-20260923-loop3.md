# Coverage refresh 18 (23 September 2026, loop 3): RED cells after the bl3 blocker blitz

Base: `main@0bc7d6ac` (origin/main at writing; incoming 6e2b76ea, 0bc7d6ac folded in). Predecessor: `17-coverage-refresh-20260923-loop2.md` (base
f027aad8). This file supersedes FA/08-17 as the current map. It is a coverage record: it changes no graph status
and promotes only what a scoped review states. Key: IPWS = INDEPENDENT-PASS-WITH-SCOPE, AP = AUTHOR-PROOF,
ECS = EXACT-COMPUTATION-SCOPED, QC = QUOTED-CHECKED, `R/` = `research/coord-20260922/`, `A/` =
`research/autonomous-20260923/`. Inputs: FA/17, the nine bl3 results (`R/bl3-*`, reviews in `review-opus/` or
`review.md`), `R/dig/crosswalk.md`, `R/cr1-synthesis.md`, the w11r* packets (unchanged since dceb9de8), and the
parallel commits a184f7e2 to 1e8cc0af (9, all Luna IPWS, registry rows present). No new `research/connector-20260923/`
packet since FA/14. The untracked `R/bb8-*` dirs are bl1 twins. JC2 remains OPEN.

## 1. What moved since FA/17 (reviewed items first)

| item | status | scope actually reviewed | file |
|---|---|---|---|
| NQ source-line floor | Luna IPWS (C_20260923_ROW8C_NQ_LINE_INJECTIVITY_H19_FLOOR) | original-plane NQ/TD (N) leaf: p_N=2h_N<38 forces deg P\|L0<=1, then Q\|L0 affine, the map is injective on the full line L0 and Gwozdziewicz 1993 Thm 1.1 makes it an automorphism. **Noninvertible => h_N>=19.** Supersedes the h>=10 floor | `A/row8c-line-injectivity-floor-low/` |
| Props K8/K9, Lemma W, L0*, PP, h<=30 table | Opus IPWS (own oracle, no shared code) | same NQ/TD contract: h_N=8, 9 excluded by the monomial N/E3 support window; table (ECS) leaves OPEN data only at h=14 (square m_E3), 19, 21, 22, 24-26, 28-30. Twin of Luna's C_..._NQ_H8_H9_SUPPORT_EXCLUSION and of the `bl3-...-hN8-9-twig-oracle` ECS (IPWS); all three are now subsumed by h_N>=19, but K8/K9's table locates the escape mechanism at h=19 | `R/bl3-r8c-b1-keyroot-hN8/`, `R/bl3-r8c-b1-hN8-9-twig-oracle/` |
| Theorem G16 | Opus IPWS; residual trust point the [ALG]=arXiv:1708.07936v1 s.5 computer table (Alg. 8, M=35), imported, unreplicated | every noninvertible Keller pair over C with gcd(deg P,deg Q)=16 has {deg P,deg Q}={16(2j+3),16(3j+4)}. Bridge: B<=16 and GGV17 Cor 6.6 B>=16 make it a GGV17 minimal pair, so Prop 4.7, Prop 5.20, Cor 5.21 apply literally. **Ratio 2:3 is impossible at G=16**: the d=8 chart row and the G=16 branch of the D8 refined floor are empty for every odd s, without (H5) | `R/bl3-r8c-b2-g16-minimal-by-heitmann/` |
| Lemma R (Heitmann/Moh orbit) | Opus: Lemma R PASS (recommend IPWS); cell exclusion CONDITIONAL | source top-form moves drop deg P+deg Q strictly and keep noninvertibility; Heitmann's quantifier is per orbit (PASS); Moh's is not: his condition (6) d_s>=4 holds only for smallest-degree counterexamples. Enlarged condition MOH83-DEG100 = "no counterexample of degrees <=100" (global, upward closed). Under it (2G,3G) is out for G<=33; first chart survivors d=18: (68,102), (70,105), (72,108) | `R/bl3-r8c-b2-heitmann-moh-orbit-minimal/` |
| Theorem D / Cor D | Thm D Opus IPWS; Cor D CONDITIONAL (not FAIL) | exact bb2 E1 p1=2 chart, TD(iv), d=18, deg P=72 assumed (H5): l_11 = b f^54u^18, b' f^81u^27, frame x=u, y=f is a GGV17 standard (2,3)-pair with A0=(9,27), GGHV22's discarded row. Cor D needs (G1'), transfer of GGHV22 Prop 4.1's full corner set to a non-minimal standard pair, and (G3): beta_4=0 and [f^2]b_17=0 in the chart (two coefficient equalities) | `R/bl3-review-thm-d-72-108/` |
| E1 d22 corner filter | Luna IPWS (C_..._D22_STANDARD_CORNER_FILTER) | even d, 2d-2<=G<=2d+1: top forms f^(2G-d)u^d, f^(3G-3d/2)u^(3d/2), A0=(d/2,G-d/2). d=22: G=42, 45 absent from the GGHV17 table, G=44 listed with A1=(19/4,8). See s.6: the table import carries the same minimal-pair scope question as G16/(G1') | `A/row8c-d22-corner-low/` |
| Short-stub production control | Luna IPWS | retained A1 leaf M of an original-A2 completion: every polynomial coordinate has M-pole order divisible by 3, so no M-preserving modification yields the short stub (which needs pole order 1). Retires valuation-preserving stub production | `A/row8c-stub-producer-low/` |
| Odd-s coefficients | Luna IPWS (corrected proof + radical next coefficient) | original plane, deg_u(P,Q)=(8,4s), odd s: alpha \| p7; rad(alpha) \| 4p6-(p7/alpha)^2. Repeated roots, later coefficients, inversion OPEN | `A/composite-degree-46-descent-low/` |
| Theorem M (mixed line b=-2/3) | Opus IPWS (2 engines: sirocco Sage + own float tracker + GAP) | nodal III* normal form al=1, b=-2/3, C2 cuspidal, e0 off E*={0, 27e0^2=-1, 27e0^2=-2}: pi_1(C^2-C1uC2)=Z x B_3 with the C1 meridian central, so Lemma N at the self-node n1 gives rho(m1)=1. e0=0 is Thm L's orbit. **b=-2/3 closed except 27e0^2 in {-1,-2}** | `R/bl3-r7-iii-star-mixed-line-b23/` |
| Nodal III* on U5 u U7 | Luna IPWS (certified topology, no guarded braid) | N3 now Opus+Luna IPWS (C_20260923_R7_NODAL_III_STAR_U5_U7_EXCLUSION) | `A/n3-certified-topology-low/` |
| LAT, CONN, EX (sole-active A_6) | Opus IPWS | PIN datum (r=3, mu=6, image A_6), 3 not dividing d, 5 \| d: Ramanujam's unimodular boundary lattice forces the local discriminant groups of Y into Q/Z (cyclic); the Z-points over the cusps give H_1(link)=Z/(2n/3), n=3 mod 6, 3<=n<=39 (ECS, 3 engines). **A_6 excluded at reduced d=10 and d=20**, case (i) at every d; RF not needed. Reviewer extension to n<=201 (d<=102) single-engine evidence only | `R/bl3-r7v-a6-d10-dual-tree/` |
| Theorem C410 | Opus IPWS | birational (4,10) curve with finite (2,N) branch: N<=17, N<=13 if j>=3, N<=11 if j>=5, all sharp; with entrance relation (5) (degree-free, Luna-reviewed 01 extension) the open indices are e in 2..6 (special j=5) and e in 2..9 (generic) | `R/bl3-review-c410-cusp-ceiling/` |
| U12 independent check | ECS (checker, own elimination + genuine shears x'=x+cy) | U12's 9-curve boundary reproduced EXACTLY; pi_1=Z at a third point (1,2,18) by two genuine projections; the residue point (1,0,6) (c=0) has pi_1=<x0,x1\|x1x0x1=x0x1x0>=B_3, nonabelian, so Lemma LC cannot reach c=0 | `R/bl3-r6a-u12-independent-check/` |
| R4 mu=11 vertical orbit bound | Luna IPWS (C_20260923_R4_MU11_VERTICAL_ORBIT_BOUND) | on D={x^2=y^3}, E'(2,1) carrier, r=deg(y\|D'^nu)<=2 cannot make the 11-sheet monodromy transitive; no smoothness or contact hypothesis; nodal (4,2) partners fall | `A/r4-vertical-orbit-bound-low/` |
| R4 r=3 route control | Luna IPWS (C_20260923_R4_R3_LOCAL_ORBIT_CONTROL) | an abstract transitive 11-sheet action with two 3^2 1^2 cusp meridians and three transpositions exists, so orbit counting alone cannot exclude r=3 | `A/r4-r3-local-orbit-low/` |
| NQ h19 classification + finite-jet control | Luna IPWS (C_20260923_ROW8C_NQ_H19_NODAL_LINE_CONTROL) | at h_N=19 only (0,4,0), (1,2,1), (2,0,2) survive, all p3=10, N-leading monomials u^2, u^3, immersed nodal L0 restriction (u^2, u^3+eta u). An exact C[[f]][u] Keller pair with the same supports, polynomial to every finite jet, shows **support plus finitely many jets cannot decide h19**; not a polynomial realization | `A/row8c-h19-first-survivor-low/` |
| R6 special (4,10) j=5, non-4 indices | Luna IPWS (C_20260923_R6_SPECIAL_410_J5_NON4_INDEX_EXCLUSION) | actual marked-cap contract, I=1, literal j=5 (a2=15): every e not divisible by 4 excluded (S3 source-star equations: odd-degree companion or D_i<=5L_i/3 violated), incl. e=5, 6, without C410; e<=4 already reviewed. With C410's e<=6 [Opus IPWS] the j=5 cell is empty | `A/r6-j5-cap-companion-low/` |

## 2. Refreshed status of every open cell

* **R5(ii).** CLOSED at the non-special coprime marked-end contract for every H [Luna, Opus IPWS]. Unchanged.
* **R6(a').** I=1 CLOSED. I=2 special (4,6) two-cusp mu=9 survivor: excluded off E, on the calibration curve,
  and at three id-12 points [two Opus IPWS + checker ECS]. U12 (id-12 off 9 curves) is now ECS by two independent
  routes (reviewer elimination + checker elimination, genuine projections); the generic-pattern constancy step is
  the reviewer's argument, so U12 is evidence-grade, not IPWS. c=0 residue: pi_1=B_3, LC fails there.
  7 other residue curves + s=0, ids 7, 8, the other 6 genuine E strata, multiplicity-3 I=2, I>=3, gcd(m',j)>1 open.
* **R6(b).** (4,6) I=1 and special (4,10) j=3 CLOSED. Special j=5 CLOSED by composition: C410's e<=6 [Opus IPWS],
  e<=4 and e not divisible by 4 [Luna IPWS]; the fresh Luna-reviewed full-sector composition checks the same
  e=mu/2, cap and finite-cusp contracts. Generic (4,10): e in 2..9 by C410 (e=9 the unique (2,17) curve).
* **R6 depth>=2, R6(c).** Unchanged (depth>=2 gated by row 8c; (c): Q2 closed, Q3, Q4, 8 values single-oracle).
* **R7.** Nodal III* at two components: U5 u U7 closed [N3, Opus+Luna IPWS]; mixed line b=-2/3 closed off
  27e0^2 in {-1,-2} [Thm M, Opus IPWS] (e0=0 is Thm L). With Thm V and Thm L, every III* shared-end pair of two
  ramified components is closed except on the nodal discriminant Delta (off b=-2/3), at the two isolated Z^2
  points ((-5,5), (-16/3,4)) and at the two genuine points of b=-2/3. Sole-active A_6: closed at reduced d=5
  [PIN], 10 and 20 [EX, Opus IPWS]; OPEN at reduced d>=25 (5 \| d, 3 not dividing d). (B_k) k>=3 and the other
  R7 items unchanged.
* **Row 8c** (o=1, e_j \| k_j). OPEN.
  (b1) NQ/TD contract: h_N<=18 excluded [line floor, Luna IPWS; K7/K8/K9, Opus IPWS]; residual h_N>=19.
  Production of the NQ contract from an arbitrary row-8c source is OPEN; valuation-preserving short-stub
  production is retired [stub control, Luna IPWS].
  (b2) chart (r,s)=(2,3), odd d out [TD(iv) IPWS]. Reviewed floor now **d=10, G=18, (36,54)**: G=16 falls at
  every d by G16 [Opus IPWS, [ALG] table trust point], G=17 prime by ABH94; d=8 is empty. (a), (c), (d) unchanged.
  Under MOH83-DEG100 (CONDITIONAL, Moh's computer search unreproduced) the first survivors are d=18,
  G in {34,35,36}. Under (H5) the D18 reading (G=36, composite G>=42) holds, (72,108) is GGHV's discarded (9,27)
  row [Thm D IPWS], and is discarded if (G1') and (G3) hold [Cor D CONDITIONAL]. d=22: G=42, 45 out, G=44 listed
  [Luna IPWS, s.6 scope note]. Chart universality OPEN.
* **R4 f=2** (inside R6/R7). mu=11: boundary pinned [R1], D' branches smooth [Orevkov adapter], ZC [IPWS];
  vertical degree r<=2 closed [VOB, Luna IPWS], including nodal (4,2) partners; smooth, (V)-orbit and (L)-orbit
  D' closed. r>=3 open (orbit counting provably insufficient at r=3); mu>=12 open.

## 3. New exact RED set (smallest instances are record minima, not certified minima)

* **Row 8c.** RED with one ramified component, or two or more components of which two share an end.
  (a) (N)/(1,9) j=2 leaf, mu>54: pattern (1,2,3) with (U0), (Kc), (Kp); (1,1,4) with (U0), (Kc) at d=1, 4.
  Shared-end two (2,3) cubics in III*: nodal Delta (off b=-2/3), 2 isolated Z^2 points, 27e0^2 in {-1,-2} on
  b=-2/3. k>=3: (B_k).
  (b1) NQ contract: smallest **h_N=19, (p_N,q_N)=(38,57), twig data (0,4,0), (1,2,1), (2,0,2), m_N=u**, where
  (P,Q)|L0 is the immersed nodal cubic (u^2, u^3+eu) (line floor stops; support+finite jets provably insufficient);
  next h_N=21, 22, 24-26, 28-30 (K8/K9 table), all h_N>30; plus NQ production from an arbitrary source.
  (b2) chart, reviewed floor: smallest **d=10, (deg_u P,deg_u Q)=(10,15), G=18, (deg P,deg Q)=(36,54)**, then
  (40,60), (42,63) at d=10, then d=12. Under MOH83-DEG100: d=18, (68,102), (70,105), (72,108). Under (H5):
  (72,108) [discarded if (G1'),(G3)], then d=20, G in {38,39,40}, d=22 G=44 (A1=(19/4,8)), composite G>=46.
  (c) marked nodal (N)/(1,9) o=3 attachment, shared end. (d) j>=3.
* **R6(a').** Special (4,6) two-cusp mu=9 survivor on E: smallest the c=0 residue of id-12 at (s,m,k)=(1,0,6)
  (pi_1=B_3), then the other residue curves c in {-2, 8/81, 4/3, -32, -3/4, -12} and s=0, then ids 7, 8, then the
  other 6 genuine strata; multiplicity-3 I=2; I>=3; gcd(m',j)>1.
* **R6 depth>=2.** g=2 primitive end; per-piece inequality for level-1 subtrees.
* **R6(b).** (i) special j=5: CLOSED by fresh Luna-reviewed full-sector composition; (ii) generic (4,10), I=1, e in 2..9, smallest e=2;
  (iii) (4,14), (6,9), ...; (iv) I=2 of any type.
* **R6(c).** Q3 (6) and Q4 (11) of the (4,14) s=7 family; 8 quadratic-orbit values single-oracle; a=28/3;
  p=t^4+ct^2+bt; other types; I>=3.
* **R7.** (i) Shared ends, nodal III*: on b=-2/3 only 27e0^2=-1 (C2 through n1, triple point, m1 not central)
  and 27e0^2=-2 (cusp on C1, profile matches Z x B_3 to index 7); on Delta off b=-2/3: artefact components
  b=0, -1, -2, C2 through v1, C1 through v2, then genuine: mutual tangency 27b^3+108b^2+144b+64+108e0^2=0,
  C2 through n1 (b^3+b^2+4e0^2=0), C1 through n2 (b^3+2b^2+8e0^2=0), the order-4 point; singular partners
  (nodal (2,4), (3,4) with 3A_1, A_3+A_1, A_5, D_4, deeper (2,5)/(2,5), (2,k) k=6 or k>=8, m>=3); (B_k), k>=3;
  smooth partner at equal leading ratio. (ii) Equal kappa beyond (2,3): smallest (2,3) vs (4,6).
  (iii) E=0 AM chains, smallest (k,m,e)=(3,9,3), degrees (18,27). (iv) mu=6, H=S_3, r_0>=3, smallest
  Gamma_0 (3,4) with an A_2 cusp against (2,s). (v) Sole-active A_6: smallest **reduced d=25**, where a cusp
  may have n>39 (n=3 mod 6); then d=35, 40, 50, ... (EX closes every d whose cusps satisfy n<=39).
* **R4 f=2.** mu=11 with D' of vertical degree r=deg(y|D'^nu)>=3, first r=3; mu>=12.

## 4. Hard blockers: mechanisms tried and how each failed

**Row 8c.** FA/09-17 items 1-44 stand (lists in FA/13-17 s.4). New:
45. Monomial support window at N and E3 (Lemma W, K8/K9, Opus IPWS): p_N/19<=j<=p_2-z3 with j=-p_N mod 4.
Decisive at h=8, 9 and for every datum with h<=13 or 15<=h<=18; fails when m_E3 is a proper power (h=14,
m_E3=(f^3u psi(f^5u))^2, successor key polynomial needed) and when the (2,3) L0 restrictions cancel (h=19).
46. Full-line injectivity + Gwozdziewicz (Luna IPWS): P|L0 of degree <=1 makes the map injective on a complete
coordinate line, hence an automorphism. Stops exactly at p_N=38, where (u^2, u^3+eu) is a nodal, non-injective
L0 image; the graded C x C* control (u^2, u^3+lam f/u) has the same (p_3,p_N)=(10,38) and R0(0,u)=0.
47. Minimal-pair bridge + [ALG] chain table (G16, Opus IPWS): gcd G equal to the GGV17 lower bound B>=16 makes
the pair minimal. Fails for G>16: minimality needs B=G, and Cor 6.6 gives only B>=16. Trust point: [ALG] v1's
Algorithm 8 output at M=35 is unreplicated.
48. Orbit minimality via source top-form moves (Lemma R) + Moh's degree<=100 search: Lemma R is sound, but Moh's
search condition (6) d_s>=4 is derived via Cor 6.1 only for smallest-degree counterexamples, and Cor 6.1
controls only pi-degrees. Usable only as the global CONDITIONAL MOH83-DEG100 (search unreproduced, OCR text).
49. Corner transfer at (72,108) (Thm D IPWS, Cor D CONDITIONAL): the frame and A0=(9,27) are exact, but GGHV22
Prop 4.1's upper corners are proved for minimal pairs; (G1') is open and (G3) is an unchecked in-chart
coefficient condition.
50. Valuation-preserving short-stub production (Luna IPWS control): the retained A1 leaf has 3 | every M-pole
order, so a pole-order-one coordinate never appears. Production must change the valuation or use Keller data.
**R7 shared ends, nodal III*, k>=3.** FA/09-17 items 1-21 stand. New:
22. Central meridian in Z x B_3 (Thm M, Opus IPWS): a central C1 meridian identifies the two branch meridians at
n1 even though pi_1 is nonabelian. Fails at 27e0^2=-1 (n1 becomes a triple point, Lemma N's hypothesis fails,
m1 not central by an index-4 witness) and is unproved at 27e0^2=-2 (cusp on C1; profile agrees with Z x B_3 to
index 7 only).
23. Certified real wiring (N3, Luna IPWS): removes N3's numerical braid premise on U5 u U7; no reach on Delta.
**R7 sole-active (H3).** Items 1-8 stand. New: 9. Unimodular boundary lattice (LAT) + even-order local
discriminant groups at the Z-points (EX, Opus IPWS): decisive whenever every cusp (2,n) of W has n<=39 (computed,
3 engines). Fails as a theorem beyond: needs "H_1(link_n) finite of even order" for all n=3 mod 6; the transfer
sketch (odd-degree map onto the A_1 germ) gives nonzero H^1(link;F_2) but not finiteness.
**R6(a') I=2.** New: U12 boundary and pi_1=Z at a third point confirmed independently. Fails at c=0: pi_1=B_3, so
every abelian consumer (LC) is dead there; a Thm L style deck/RS relation with the cusp group is untried.
**R6(b), R6(c).** C410 ceiling alone excludes no cell (final determinant has roots); j=5 needed the S3 companion
equations. (c) unchanged. **R4 f=2.** Vertical orbit count (VOB) closes r<=2; at r=3 an abstract transitive
action exists (control), so a complete complement representation is needed.
## 5. Six most promising next attacks (ranked by reach toward unrestricted JC2)

1. **Row 8c (b1): h_N=19 and the induction h_N>=19 (duplicated).** Mechanism: at p_N=38 the L0 restriction is
   the immersed nodal cubic (u^2, u^3+eu), e!=0. The h19 control proves that supports plus finitely many jets
   cannot decide, so the input must be global: a one-double-point version of the Gwozdziewicz line argument (the
   node's two preimages on L0 against global polynomiality), fed by the K7 key root R=P^3-lambda Q^2 with
   R|L0=-e u^2(2u^2+e); then Lemma PP's successor key polynomial for proper powers.
   Controls: the graded C x C* pair must fail at polynomiality, Morrow (J=0) at the Jacobian step. Checkpoint:
   the three h=19 data (0,4,0), (1,2,1), (2,0,2) exactly. Team: **Claude** (h=19 instances);
   **connector / Sol / Astra Max** (general h with successor key roots). Reach: (b1) at the NQ contract, R6 depth>=2.
2. **R7(v) sole-active A_6 at every d.** Mechanism: EX needs only "H_1(link_n) finite of even order" for n=3 mod 6.
   The link is the branched cover of S^3 over T(2,n) given by the transitive 3-cycle representation on 4 points,
   hence a Seifert fibred space; compute its Seifert invariants and H_1 symbolically in n (the observed answer is
   Z/(2n/3)). Cheap and decisive: it closes R7(v) and audit hole H3. Team: **Claude** (Seifert proof);
   **Astra Low** (two-engine falsifier to n<=1000).
3. **Row 8c (b2): make the [ALG] chain table per-pair.** Mechanism: re-derive [ALG] s.2-3 (Thm 2.20, Prop 3.2,
   GGV16 s.2) for a standard (m,n)-pair without Cor 5.21's minimality, reimplement Algorithm 8 independently
   (removes G16's trust point), and decide (G3) (beta_4=0, [f^2]b_17=0) in the d=18 chart. If the table is
   per-pair, A0=(d/2,G-d/2) with v11(A0)=G not in {16,21,24,25,28,30,32,33} kills G=18, 20 at d=10 at once and
   settles (H5), (G1'), H108 and the d22 scope together. Fallback: attack (36,54) by the Thm D dictionary.
   Team: **Astra Low** (Algorithm 8 replication); **Claude** (minimality audit of [ALG], (G3)).
4. **Row 8c production adapter (duplicated).** Mechanism: produce the NQ contract / TD chart from arbitrary row-8c
   cable data with the Keller mate as the valuation-changing input (the stub control proves that
   valuation-preserving modifications cannot). First checkpoint: the control model of A/row8c-stub-producer-low
   (J=0) must be rejected by the Keller step. Team: **connector / Sol / Astra Max** (adapter);
   **Claude** (hostile controls). Reach: turns (b1) and (b2) from contract-scoped into row-8c exclusions.
5. **R7 nodal III* residue and (B_k).** Mechanism: certified ZvK on each Delta component and at 27e0^2=-1, -2
   with the Thm M central-meridian or N3 abelian consumer; where m1 is not central (27e0^2=-1, triple point), use
   the Thm L deck/RS relation with the cusp group. For k>=3, seek an abelianness/centrality criterion for
   arrangements sharing one point at infinity. Team: **Astra Low** (two-engine ZvK); **Claude** (non-central
   deck lemma); **connector / Sol** (criterion). Reach: R7(i), row 8c (a)(c), R4 singular D'.
6. **Trefoil-group sweep in R6/R4.** Mechanism: the c=0 id-12 residue has pi_1=B_3, the (L) group; transfer Thm L's
   deck/RS relation plus the empty cusp fibre to the mu=9 action there, then the other residue curves and ids 7,
   8 with genuine projections; for R4 mu=11, r=3, compute a complete complement representation and test the r=3
   control against it; R6(b) cover/cap at e=2. Team: **connector / Astra Low** (CAS); **Claude** (c=0 lemma).

## 6. Records owed, scope notes, and non-claims

Graph nodes owed (IPWS): Thm G16 ([ALG] trust point), K8/K9 + Lemma W/L0*/PP (merge with C_..._H8_H9_...), Thm M
(b=-2/3 off E*), LAT/CONN/EX (A_6 at d=10, 20), Thm C410, Thm D (Cor D CONDITIONAL on (G1'), (G3)), Lemma R
(reviewer recommends IPWS; Moh cell exclusion CONDITIONAL on MOH83-DEG100), U12 as ECS. Carried from FA/17: K7 and
N3 nodes, ZC and Orevkov L2.1 rows, D18/D8 reconciliation.
Scope note (coordinator): C_20260923_ROW8C_D22_STANDARD_CORNER_FILTER imports the GGHV17=[ALG] table; the G16
review finds that table's chain theory assumes "(P,Q), m, n as in GGV17 Cor 5.21", i.e. a minimal pair. At d=22
the pair is minimal only if B=G. The d22 row should carry the same (H5)/(G1') condition until attack 3 settles it.
Route ledger: record the line-injectivity, support-window, minimal-pair (G16), central-meridian (M) and
lattice (EX) mechanisms as established; retire "Moh's search as a per-pair quantifier", "orbit counting at R4 r=3".
Non-claims: AP/ECS is evidence only; minima are record minima; chart/NQ statements inherit open adapters. JC2 OPEN.
