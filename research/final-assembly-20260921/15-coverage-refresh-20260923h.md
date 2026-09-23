# Coverage refresh h (23 September 2026): RED cells after the bb7 blocker blitz

Base: `main@45a19bdc` (origin/main at writing). Predecessor: `14-coverage-refresh-20260923g.md` with
its post-base corrections (R4 cap cone filter, C3 and shared-end cubic-pair Luna reviews, sole-active
S1/S2/S3 benchmarks); this file supersedes FA/08-14 as the current map. It is a coverage record: it
changes no graph status and promotes only what a scoped review states. Key: IPWS =
INDEPENDENT-PASS-WITH-SCOPE, AP = AUTHOR-PROOF, ECS = EXACT-COMPUTATION-SCOPED, `R/` =
`research/coord-20260922/`, `CN/` = `research/connector-20260923/`. Inputs: FA/14, the nine `R/bb7-*`
packets with their `review-opus/`, `R/dig/crosswalk.md`, `R/cr1-synthesis.md`, the w11r* packets (no
change since FA/10) and the parallel commits `3d949519..45a19bdc` (all already folded into FA/14's
post-base block; no new `CN/` packet). JC2 remains OPEN.

## 1. What moved since FA/14 (reviewed items first)

| item | status | scope actually reviewed | file |
|---|---|---|---|
| Theorem C_cop | IPWS (Opus+Luna; C_20260923_COPRIME_SOURCE_U_DEGREE_INVERSE) | unconditional, general plane: P,Q in C[f,u], J=k in C*, d=deg_u P>=2, Q~=Q-E(P) of least u-degree n; gcd(d,n)=1 => P=h(au+b(f))+lam f, Q=E(P)+s(au+b(f)), an automorphism. Hence deg_u P or deg_u Q prime => automorphism | `R/bb7-c3-faber-prime-degree/` |
| Theorem T | IPWS (Opus+Luna), chart-scoped; C_20260923_ROW8C_COPRIME_DEGREE_FLOOR | exact bb2 chart, E1 pole p1=2: a noninvertible pair has g=gcd(d,n)>=4, r=d/g>=2, 16<=G<=4g+1 (G=gcd(deg P,deg Q~)); residual d = 8,10,12,14,15,16,18,...; d=9 and every prime excluded; smallest d=8: g=4, r=2, n=4 mod 8, G in {16,17}, deg P in {32,34}, A=c alpha(f)^2. s.5 (composite d outside the chart does not reduce) is a planning remark, not reviewed | same |
| Refined d=8 floor | IPWS (Luna; C_20260923_ROW8C_D8_REFINED_DEGREE_FLOOR) | In the same exact chart, G=17 is excluded by primary-checked ABH94 plus C_cop; G=16,s=1 by the reviewed fixed-output <32 theorem; G=16,s=3,5,7 by primary-checked GGHV22. Any remaining d=8 pair has G=16, s=n/4 odd >=9, deg P=32, deg Q~=16s>=144; (32,144) is the first numerical survivor, not a realization | `research/autonomous-20260923/d8-g17-prime-gcd-source-low/`, `research/autonomous-20260923/composite-degree-46-descent-low/`, `research/autonomous-20260923/d8-g16-gghv-bound-low/` |
| Target-only nondividing degree no-go | IPWS (Luna; C_20260923_NONDIVIDING_TARGET_DEGREE_INVARIANCE) | For u-degrees d<N with neither dividing the other, every target polynomial automorphism leaves sorted u-degrees at least (d,N) and divisible by gcd(d,N). Thus the residual (8,4s), odd s>=9, cannot reach C_cop through target-only descent; no Keller exclusion follows | `research/autonomous-20260922/a1-approximate-root-descent-low/`, `research/autonomous-20260923/target-degree-nondividing-review-luna/` |
| E2 extra-leaf contraction | IPWS (Luna; C_20260923_ROW8C_E2_EXTRA_LEAF_CONTRACTION) | In a full actual A2 boundary with M(-1) leaf--E1(-1) valence two--E2, every extra irreducible E2 leaf is a (-1)-curve and, if the Keller target map is resolved with kappa_M=2, is target-contracted. Finite iteration removes k such leaves, preserving X and all other valuations. The bb2/NQ chart consequence still assumes the rest of the corridor and markings; abstract cable admission is OPEN | `research/autonomous-20260923/row8c-actual-chart-admission-low/` |
| Theorem V, Lemma NC | IPWS (Opus+Luna, independent x- and six-strand presentations) | R7 III* stratum (V): ramified part exactly C u D, C={y^2=x^3}, D=C+(0,d), excluded at every mu, excess, Y. No-go: "(*) at the mutual nodes => commuting normal closures" is false on (L) (bb6 mu=6 K1 survivors, image order 48) | `R/bb7-iii-v-nodal-commutation/`, `research/autonomous-20260923/r7-iii-star-v-monodromy-low/` |
| (L) support-only budget control | IPWS (Luna) | Degree-nine transitive two-active representation of the literal (L) presentation satisfies both based mutual-node conditions and the D self-node condition, but support sum is 8<9. Cusp excess >=3 violates the actual-source budget; (L) Keller exclusion remains OPEN | `research/autonomous-20260923/r7-iii-star-l-support-budget-low/` |
| Lemma T, Lemma F, Cor. SF | IPWS (Opus) | exactly two ramified A^1-normalised components with a shared end, C_2 smooth, leading ratios distinct: excluded at any affine contact and Y (Lemma F: pi_1 = pi_1(C^2-C_1) x Z at generic translates; Lemma I contact formula reconstructed). Reach: (2,3)/(1,3) at two components | `R/bb7-r4f2-mu11-shared/` |
| R4 f=2, mu=11, smooth D' | CONDITIONAL (Opus) | closed given bb6 R1-R2 (budget pin, shape of D, D'), which are AP unreviewed; disjoint case vacuous (Lemma T), separated ends SP | same |
| Theorem F6 + quartic orbit Q2 | IPWS (Opus) | F6: finite quotients of pi_1(C^2 - {F(a0,x,y)=0}) constant on Aut(C/Q)-orbits of a0 (F in Q[a,x,y]); finite-image reading of the abelian consumer valid; all 4 Q2 values of the R6(c) (4,14) s=7 family excluded | `R/bb7-r6c-galois-orbits/` |
| Sole-active (V), Lemma MG, Cor. SA1-SA4 | IPWS (Opus), F2 s.1 / Thm 3 package scope | bb6 survivors excluded; every sole-active W has a finite multibranch point, no collapsed coordinate, r(W)>=3; simple branching => mu<=r+1; r=3 => mu!=4,5, and mu=6 forces sigma = one 3-cycle, image A_6, m_W=3=mu/2, every collision an omitted two-branch value | `R/bb7-sole-active-class/` |

Unreviewed, evidence only: `R/bb7-iii-rho-search-mu9-12/` (ECS, single oracle GAP low-index + VL8
K0-K3; (L) excluded at mu=9,10 on both projections; the (V) part is superseded by Theorem V; mu>=11
not run; the required second oracle was not built); `R/bb7-shared-end-b-strata/` (ECS: (2,3)/(1,3)
superseded by SF; (2,5)/(2,5) stratum I (c^2!=1) of a restricted one-parameter normal form has
sampled (B)); `R/bb7-r6b-4-10-census/` (ECS: delta_inf(j)=(45+j)/2, finite budget (27-j)/2,
e_max = budget, for odd j; realisability of j>=5 unestablished); `R/bb7-valuative-o-followup/` (AP:
(O) of cr1 re-derived; Thm OC: in every Keller realisation of the (N) leaf (3,7,4) no twig divisor
lies over the central (2,3) node, so the forcing "F_* v_N = o v_c" is equivalent to non-existence of
the leaf and the 3|p_N filter is subsumed; this retires the (O) consumer, not the cell).
Corrections: FA/14 R7(v) "smallest: bb6 supports" is stale; "(V) at mu=9", "(2,3) vs (1,3)" closed.

## 2. Refreshed status of every open cell

* **R5(ii).** CLOSED at the non-special coprime marked-end contract for every H [Luna, Opus IPWS].
* **R6(a').** I=1 CLOSED. I=2 special (4,6) two-cusp mu=9 survivor excluded off E and on the
  calibration curve [Opus IPWS]. Unchanged open list: degenerate strata of E, multiplicity-3 I=2
  branches, I>=3, other types, SP1/SP3 at special infinity, cable ends gcd(m',j)>1.
* **R6 depth>=2.** OPEN, unchanged (g=2 per-piece inequality; row 8c is its gate).
* **R6(b).** (4,6) I=1 CLOSED at both infinity types; special (4,10) I=1 j=3 CLOSED at every index.
  New ECS census (unreviewed): j=1 (generic) e<=13, N<=25; j=5..23: e<=11..2; j>=25 entrance
  impossible. No new exclusion.
* **R6(c).** (4,14) s=7, p=t^4+4t excluded off the 29 bad values [Opus IPWS]; the 4 Q2 values now
  excluded [Opus IPWS]; the 8 quadratic-orbit values have Galois uniformity by F6 [IPWS] but their
  representatives are single-oracle ECS; Q3 (6) and Q4 (11) uncomputed. No class argument.
* **R7.** New closures [Opus IPWS]: equal-kappa III* (V) at every mu; every two-component shared-end
  pair with a smooth partner and distinct leading ratios (includes (2,3)/(1,3)); bb6 sole-active
  survivors and the SA2/SA3 numerics. Earlier closures unchanged (FA/14 s.2). Open: (L) at mu>=9
  (ECS-excluded at mu=9,10, single oracle), nodal III*; singular shared-end partners; k>=3 with a
  shared end; g>=2 and both-noncoprime equal kappa; E=0 chains; mu=6 r_0>=3; sole-active r(W)>=3.
* **Row 8c** (o=1, e_j | k_j). OPEN. Everywhere: deg_u P or deg_u Q prime, or gcd(d,n)=1, is an
  automorphism [C_cop, IPWS]. Inside the exact bb2 chart at p1=2: deg_u P<=7, total degree <32,
  pN<=47, qN<=43, the box pN<=180 & qN<=176 excluded; composite d needs g>=4 [T, IPWS chart]. Chart
  universality OPEN; by Thm OC (AP) the node-location route to it is equivalent to the whole claim.
* **R4 f=2** (inside R6/R7): e=3, f=2, smooth Y, mu>=11. At mu=11: separated ends (SP), disjoint
  (vacuous), smooth D' (CONDITIONAL on bb6 R1-R2) closed; singular D' open.

## 3. New exact RED set (smallest instances are record minima, not certified minima)

* **Row 8c.** RED in realisations with one ramified component, or two or more components of which
  two share a point at infinity (separated ends fall to SP/SP_k).
  (a) (N)/(1,9) j=2 leaf, mu>54: pattern (1,2,3) with (U0), (Kc), (Kp); pattern (1,1,4) with (U0),
  (Kc) at d=1, 4. Shared-end sub-case: two (2,3) cubics in III* now reduce to stratum (L) and nodal
  III* members; a (2,3) cubic with a (1,3) partner is closed at exactly two components (SF) and open
  with k>=3 components ((B_k)).
  (b) (N) leaf (3,7,4), AM-stuck: (b1) chart universality, equivalently the JSJ-adjacency reading of
  w9r3 (S) (Thm OC, AP); (b2) in the chart: composite deg_u P with g>=4; smallest d=8, g=4, r=2,
  n=4 mod 8, G in {16,17}, deg P in {32,34} at Theorem T alone; the reviewed refinement
  forces G=16, deg P=32, n>=36, deg Q~>=144. A=c alpha^2; outside the box (qN>=177 or pN>=181);
  next d=10 (g=5), 12 (g=4 or 6), 14, 15, 16.
  (c) Marked nodal (N)/(1,9) o=3 attachment, shared-end sub-case. (d) j>=3; row 8c off the leaf.
* **R6(a').** Smallest: the special (4,6) two-cusp mu=9 survivor on the degenerate strata of E ((2,5)
  or (2,7) cusp, tacnode, node at infinity k=6s(s^2+m)); then multiplicity-3 I=2, I>=3, gcd(m',j)>1.
* **R6 depth>=2.** g=2 primitive end; per-piece inequality for level-1 subtrees.
* **R6(b).** Smallest: (i) special (4,10), I=1, j=5 (budget e<=11, N<=21 ECS; realisability by an
  actual degree-(4,10) pair unknown); (ii) generic-infinity (4,10), I=1 (e<=13, N<=25 ECS);
  (iii) (4,14), (6,9), ...; (iv) I=2 of any type.
* **R6(c).** The class. Named: Q3 (6 values) and Q4 (11 values) of the (4,14) s=7 family; the 8
  quadratic-orbit values at single-oracle level; a=28/3; p=t^4+ct^2+bt; other types; I>=3.
* **R7.** (i) Shared ends: (L) y^2=x^3-3a^2x/4-a^3/4 against C at mu>=9 (smallest honest: mu=9 at
  reviewed scope, mu=11 at evidence level); nodal III*; two-component singular partners: nodal (2,4)
  x=s^4+a3s^3+a1s, y=s^2 (a1a3!=0), (3,4) with 3A_1, A_3+A_1, A_5 or D_4, deeper (2,5)/(2,5) strata,
  (2,k) k=6 or k>=8, m>=3; k>=3 components with a shared end ((B_k)); a smooth partner at equal
  leading ratio. (ii) Equal kappa beyond (2,3): smallest (2,3) vs (4,6); both-noncoprime pairs.
  (iii) E=0 AM chains, smallest (k,m,e)=(3,9,3), degrees (18,27). (iv) mu=6, H=S_3 datum with
  r_0>=3, smallest Gamma_0 of type (3,4) with an A_2 cusp against a (2,s) partner. (v) Sole-active
  W with r(W)>=3, a finite collision and nonabelian pi_1(C^2\W); smallest r=3, mu=6, sigma a
  3-cycle, image A_6, m_W=3 tight, companion-plus-excess budget exactly 2. No such W built.
* **R4 f=2.** Smallest: mu=11 with D' a nodal cubic in the (L) orbit against D={x^2=y^3} (budget 8+8+4,
  admissible), then nodal quartic partners; the bb6 R1-R2 pin itself is unreviewed; mu>=12.

## 4. Hard blockers: mechanisms tried and how each failed

**Row 8c.** FA/09-14 items 1-33 stand (list in FA/13 s.4, FA/14 s.4). New:
34. Faber expansion over t=P (C_cop, IPWS): decisive whenever gcd(deg_u P, n)=1, in every
coordinate system; silent at g>=2, where the leading relation psi^d=c g0^n has solutions (d=4, n=2,
g0 a square is the AM-stuck mechanism).
35. Newton-polygon similarity + H16 + pole-degree transfer (T, IPWS chart): converts u-degree to total
degree and forces g>=4 in the chart, but gives no upper bound on deg Q~, so d=8 survives with
qN>=177. Outside the chart s.5 shows composite d is at least JC2 at deg P=d (planning no-go).
36. cr1 valuative lead (O) (re-derived, AP): o_N=1 holds, but Thm OC shows no twig divisor lies over the
central node in any Keller realisation, so "N over the central node => 3|p_N" excludes nothing the
forcing would not already exclude in full. The residual content is where the extensions of v_c sit
in the source tree (JSJ adjacency), which Lemma P, the twig and the bb2 structure lemma do not give.
**R7 shared ends and k>=3.** FA/09-14 items 1-14 stand. New:
15. Z/3 cover + Reidemeister-Schreier + node pigeonhole (Theorem V, IPWS): decisive on (V) because
the three mutual nodes are one deck orbit carrying the full cyclic meridian triple of B_3; fails on
(L), which has two mutual nodes and admits mu=6 K1 survivors with noncommuting closures.
16. Pencil fibration (Lemma F, IPWS): decisive for a smooth partner; fails for a singular partner
because a nodal curve is never a regular level (monodromy = product of Dehn twists about
nonseparating vanishing cycles); the x^2-y^3 pencil fails by order-6 Milnor monodromy. Retires only
the pencil route, not (B).
17. GAP low-index + VL8 filter (ECS, single oracle): reaches (L) at mu=9,10; (V) at mu=10 on c2 timed
out twice at 120 s, so mu>=11 is out of reach for this engine; no structural reason for K1 to keep
failing was found.
18. Leading-coefficient stratification + sampled ZvK for (2,5)/(2,5) (ECS): only stratum I of a
restricted normal form; deeper strata and the full versal family (a3!=0) not covered.
**R7 equal kappa, mu=6 datum:** FA/10-14 items stand. **R7 sole-active (H3).** New: 5. MG + HS/F2
(IPWS) force r(W)>=3 and pin r=3 to mu=6, image A_6; A_6 is simple, so F1 is silent and HS is
tight rather than violated. No curve-level input yet.
**R6(b) and H1.** FA/09-14 items 1-12 stand. New: 13. Characteristic-exponent census (ECS): gives a
per-j e-budget, not an exclusion; the j=3 closure also needed the uniform companion bound
D_i<=5L_i/3 and the S3 cable/companion assembly, which have not been run for any other j, and it is
not known which odd j>=5 are realised by an actual (4,10) pair (fractional reparametrisation).
**R6(c).** ZvK + Lemma LC off a degree-32 set; number-field ZvK timed out at orbit degrees 4, 6, 11
(bb6). New: F6 Galois transport (IPWS) removes orbit uniformity and made Q2 feasible through one
certified representative; Q3 and Q4 were not attempted. Still no class argument.
**R6(a') I>=2.** Unchanged. **R4 f=2.** Cap interface, cone filter (a six-sheet collar survives);
at mu=11 SF + SP + Lemma T close all but singular D', conditional on the unreviewed R1-R2 pin.

## 5. Six most promising next attacks (ranked by reach toward unrestricted JC2)

1. **Row 8c chart universality through the source-tree location of v_c (duplicated).** Mechanism:
   locate the extensions of the central (2,3)-node valuation v_c in the source valuative tree of
   an arbitrary residual row-8c source and prove the JSJ-adjacency reading of w9r3 (S) (the node
   nearest to Mbar); by Thm OC this excludes the whole (N) leaf. First: a fresh review of Thm OC.
   Control: graded C x C* pair. Team: **connector / Sol / Astra Max** (adjacency theorem);
   **Claude** (review of Thm OC, then an independent attempt). Reach: row 8c (b), R6 depth>=2 gate.
2. **Composite u-degree beyond C_cop, starting at in-chart d=8.** A reviewed
   nondividing-degree lemma rules out target-only polynomial descent to
   coprime u-degrees at (8,4s), odd s>=9. Seek a polynomial source change
   with chart control, literal-output integrality, or a direct joint-Jacobian
   contradiction. First numerical target: d=8, A=c alpha^2, G=16,
   s=n/4 odd >=9, deg P=32 and deg Q~>=144. Checkpoint: d=8, g=4,
   s=9; prove an actual-source divisibility that the closest controls lack.
   An exact GF(p) mate solve is diagnostic only. Reach: row 8c (b2).
3. **R7 (L) at every mu by the y->-y deck orbit plus a budget input (duplicated).** Mechanism:
   (L) and C are invariant under y->-y and the two mutual nodes form one orbit; run the Theorem V
   pattern on the Z/2 quotient (Reidemeister-Schreier) and retain the full actual-source cusp
   excess in the K3 budget. Both commutation from (*) alone and the stronger support-only
   inequality fail on exact (L) actions (mu=6 and mu=9 respectively). In parallel an
   independent backtracking rho search (with F1, F2)
   replaying mu=9,10 and extending to mu=11,12. Team: **Claude** (lemma); **Astra Max**
   (independent attempt); **Astra Low** (second oracle). Reach: R7(i) III*, row 8c (a) shared
   cubics, and the first open R4 f=2 mu=11 sub-case (same (L) orbit).
4. **(B) for singular shared-end partners and (B_k).** Mechanism: replace Lemma F's pencil by a
   relative argument in which (*) at each partner node kills the Dehn-twist action on the image of
   N_D in any transitive rho; iterate Lemma F when all but one component are smooth (k>=3).
   Checkpoints: nodal (2,4), (3,4) with D_4, deeper (2,5)/(2,5) strata by exact ZvK. Team:
   **connector / Sol / Astra** (general theorem); **Claude** (exact ZvK strata). Reach: R7(i),
   row 8c (a),(c), R4 f=2 at mu=11 after (L).
5. **Sole-active r=3, mu=6, A_6 datum.** Mechanism: HS equality case plus Euler budget 2: enumerate
   plane W with A^1 normalisation, r(W)=3, a finite collision and nonabelian pi_1, and test for
   a transitive A_6 quotient with 3-cycle meridian satisfying (*) at every multibranch point; a
   survivor would be the first genuine H3 candidate. Team: **connector / Astra Low** (CAS);
   **Claude** (curve-level lemma for tight HS). Reach: R7(v).
6. **R6 CAS sweep: (4,10) realisability and the (4,14) orbits.** Mechanism: construct or refute an
   actual special (4,10) pair for each odd j=5..23 and run the j=3 assembly (D_i<=5L_i/3 plus S3
   cable/companion) per realised j and at generic infinity; certified braid monodromy at one
   representative of Q3 and Q4, transported by F6. Team: **connector / Astra Low** (CAS);
   **Claude** (fresh review of the census beta_2=10+j step). Reach: R6(b)(i)-(ii), R6(c) named set.

Lower reach, cheap: review bb6 R1-R2 (R4 f=2 mu=11 smooth D' to IPWS); (Kp), (Kc); (3,9,3); E strata.

## 6. Records owed, and non-claims

Graph nodes owed (IPWS): Lemma T/F/SF, F6 with Q2,
sole-active MG/SA1-SA4, plus FA/14's list. Route ledger: "(*)-only nodal commutation" retired on
(L); pencil mechanism retired for singular partners; (O) consumer subsumed by Thm OC (after review).
Reviews owed: bb7 Thm OC, rho search mu=9,10 (second oracle), census, (2,5)/(2,5) strata, bb6 R1-R2,
bb6 r6c quadratic-orbit representatives. Non-claims: AP/ECS is evidence only; minima are record
minima; every in-chart exclusion inherits the open chart universality. JC2 remains OPEN.
