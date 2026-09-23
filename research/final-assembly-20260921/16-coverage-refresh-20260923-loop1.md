# Coverage refresh 16 (23 September 2026, loop 1): RED cells after the bl1 blocker blitz

Base: `main@123b8214` (origin/main at writing). Predecessor: `15-coverage-refresh-20260923h.md` with its
post-base corrections (c492bd5b, 471bded6, 27b255ee, 5808ce0a, 4101a003 were already folded into FA/15).
This file supersedes FA/08-15 as the current map. It is a coverage record: it changes no graph status and
promotes only what a scoped review states. Key: IPWS = INDEPENDENT-PASS-WITH-SCOPE, AP = AUTHOR-PROOF,
ECS = EXACT-COMPUTATION-SCOPED, QC = QUOTED-CHECKED, `R/` = `research/coord-20260922/`. Inputs: FA/15, the
nine bl1 results (`R/bl1-*` with `review-opus/`; three packets sit in the untracked `R/bb8-*` twins),
`R/dig/crosswalk.md`, `R/cr1-synthesis.md`, the w11r* packets (unchanged since FA/10) and the commits
`35209b2a..808de983`; no new `research/connector-20260923/` packet since FA/14. JC2 remains OPEN.

## 1. What moved since FA/15 (reviewed items first)

| item | status | scope actually reviewed | file |
|---|---|---|---|
| Theorem L + Lemma D | IPWS (Opus+fresh Luna; independent upstairs 4-strand ZvK oracle, negative control, Codex degree<=12 census corroboration) | every Keller map C^2->C^2 whose ramified non-proper part is exactly an affine image of C u D_a, C={y^2=x^3}, D_a={y^2=(x-a)(x+a/2)^2}, a!=0: excluded at every mu, excess, Y; extra unramified components allowed. Mechanism: y->-y deck quotient + Reidemeister-Schreier gives u^-1 b0 u = v^-1 b1 v (u,v in the cusp group); with (*) at the D-node the cusp group is fixed-point free, so m_cusp=mu and (B_W) fails. Two non-blocking wording defects | `R/bl1-r7-L-deck-budget-lemma/`, `research/autonomous-20260923/r7-iii-star-l-full-budget-low/` |
| Theorem TD | IPWS (Opus, own Laurent oracle) | NQ contract of the (N) leaf (3,7,4), all z, z', p_N: no valuation on the closed twig [E1,N] lies over v_c; F_* maps the twig into the direction x=lambda=A0(0)^3 at v_c. EXCLUDED: every realisation with 3p_D!=2q_D at some twig vertex. Residual: (2:3)-proportional, Morrow-shaped, in_N P=c m^2, in_N Q=c' m^3, h_N>=7. (iv), chart contract (v_E2=-deg_u, two-output box): (deg_u P,deg_u Q)=h_2(2,3), Q already u-minimal, n=3d/2, g=d/2, r=2; odd d excluded; h_N>=59 | `R/bl1-r8c-b1-valuative-adjacency/` |
| bb7 (O)-check, Thm OC(a)-(c), Cor. | IPWS (bl1 reviewer, then fresh Opus) | same leaf/chart (0), A0(0)!=0: no twig vertex lies over v_c; node-location forcing is equivalent to emptiness of the leaf, so that route is retired as CIRCULAR. Defect: the E1 ray (-1,3) is not universal (registry E1-face control); a(E1)=2 still holds | `R/bl1-review-thm-oc/` |
| Theorem PIN | IPWS (Opus, own braid oracle; two corrections) | bb7 SA3 datum (sole ramified W, W^nu=A^1, r=3, mu=6, image A_6): u=0, two simple critical places are A_2m cusps, 3 does not divide d, rho(g1g2g3) a 5-cycle, 5 \| d. Excluded: every d not divisible by 5, and d=5 (A_4-cusp stratum by theory, generic stratum ECS single engine + numerical oracle) | `R/bl1-r7v-sole-active-a6-curve/` |
| bb6 R1, R2 and Orevkov 5.2 adapter (R4 f=2, mu=11) | IPWS (Opus R1/R2, fresh Luna ZC and direct original-lemma adapter) | boundary exactly E(3,2) over D={x^2=y^3} plus E'(2,1) over one D'!=D, D' A^1-normalised with one place at infinity; ramified part exactly D u D'. Every individual D' branch is smooth: k=1 and b'=0 give ell=e'=2, so Orevkov's original lemma applies on the same finite normalizer. Smooth D' is closed via SP, Lemma T, SF/SE; distinct smooth branches may still meet | `R/bl1-review-bb6-r4f2-r1r2/`, `research/autonomous-20260923/r4-orevkov-l52-adapter-low/` |
| R4 vertical orbit bound | IPWS (fresh Luna; C_20260923_R4_MU11_VERTICAL_ORBIT_BOUND) | on the same actual degree-eleven cusp carrier, every partner D' with 1<=deg(y|D'^nu)<=2 is impossible, including nodal (4,2) and cusp-contact cases. Two D meridians fix the same three sheets outside the eight-sheet cusp summand; at most two D' transpositions cannot connect four orbits. r>=3 and mu>=12 OPEN | `research/autonomous-20260923/r4-vertical-orbit-bound-low/` |
| E2 extra-leaf contraction (post-base, 91e4019c) | IPWS (Luna; C_20260923_ROW8C_E2_EXTRA_LEAF_CONTRACTION) | full actual A2 boundary M(-1)-E1(-1)-E2: every extra irreducible E2 leaf is a (-1)-curve, target-contracted when kappa_M=2; finitely many removable, preserving X and other valuations. Restores the bb2 twig only if corridor, weights and markings already hold; abstract cable admission OPEN | `research/autonomous-20260923/row8c-actual-chart-admission-low/` |
| Short-stub coordinate and E1 transfer | IPWS (Luna; C_20260923_ROW8C_SHORT_STUB_COORDINATE_E1_BOUND) | on a full original-A2 boundary, M(-1) leaf--E1(-1) valence two--E2 already gives a polynomial coordinate f via a rational pencil, regardless of further branches. If kappa_M=2, a lawful complement u gives deg S<=p_E1(S)+4deg_u S. No E3/N twig or target blowdown needed for this degree consumer; the stub itself and N valuation are not produced from abstract cable data | `research/autonomous-20260923/row8c-actual-chart-admission-low/` |
| Short-stub side-branch removal | IPWS (fresh Luna; C_20260923_ROW8C_SHORT_STUB_SIDE_BRANCH_CONTRACTION) | every connected E2 side branch is negative definite and unimodular; the actual pencil forces a (-1)-curve and successive source contractions remove the branch, preserving X and other valuations. A pure E8 side branch is impossible. Reducible-branch target descent and production of the stub from row-8c cable data remain open; the coordinate/E1 bound above already allows branches | `research/autonomous-20260923/row8c-actual-chart-admission-low/` |
| First common-chart degree cell | IPWS (Luna; C_20260923_ROW8C_D18_FIRST_CHART_CELL) | TD(iv) and T share the exact marked original-plane chart. Their reduced degree ratio (2,3), Heitmann lower bound and reviewed GGHV22/ABH94 filters exclude d<18 there. First numerical survivor: u-degrees (18,27), ordinary degrees (72,108), the GGHV exceptional pair. Neither existence nor arbitrary-source chart admission follows | `research/autonomous-20260923/row8c-d18-combination-review-luna/` |
| Odd-s first and radical next coefficients | IPWS (fresh Luna repair and independent next-coefficient review; C_20260923_ODD_S_FIRST_COEFFICIENT_DIVISIBILITY, C_20260923_ODD_S_RADICAL_NEXT_COEFFICIENT_DIVISIBILITY) | on the original plane, deg_u(P,Q)=(8,4s), any positive odd s, nonconstant square leading coefficient alpha^2 of P and J in C* force alpha|p7 and rad(alpha)|4p6-(p7/alpha)^2. The quartic approximate root's u^3 coefficient is polynomial, and its u^2 coefficient is polynomial if alpha is squarefree. A direct-section case split repairs the old ramified-derivative error. No total-degree/chart hypothesis; repeated-root full divisibility and inversion OPEN | `research/autonomous-20260923/composite-degree-46-descent-low/next-coefficient-low/` |
| (L) mu=9 second oracle | REFUTED on review | Sage default vertical projection is non-generic (both mutual nodes on one vertical line); the presentation has index-4 count 9, not 11. The bb7 mu=9,10 GAP runs stay single-oracle ECS; now moot by Thm L | `R/bl1-r7-L-rho-second-oracle/` |

Unreviewed, evidence only. S0 (ECS) + mechanism A (CONDITIONAL on QC GGV17 Prop 5.20, Cor 7.9, Thm 7.11,
Prop 6.1(9)), `R/bl1-r8c-composite-udegree-corner/`: in-chart d<=16 residual table; u-reduced pairs with
deg_f A>d (orientation I) are GGV (r,s)-pairs, so g<=2 in orientation I is invertible at every d; the
neither-orientation class is open. Scope audit: GGV17-C79 "B!=p,2p" and GGV17-B16 bound only the global
minimum, not a given pair, so bb7 s.4(iii) "G!=22" is a scope slip (G=22 stays at d=12, g=6).
Literature check (QC items i-ii), `R/bb8-lit-ggv-abh-quote-check/`: ABH94-T36 second reading agrees with the
yaml; GGV17 definitions and Cor 7.9 quoted; the (a,b)<->(u,v)/Pi corner translation is OPEN; Nagata and
Appelgate-Onishi sources unavailable (not guessed). R6(a') bad-locus census (ECS, author only),
`R/bb8-r6a-E-strata-zvk/`: E is 13 absolutely irreducible surfaces over Q (two oracles), 4 artefacts
(s, m, s^2-4m, 2s^2+m), 9 genuine strata; no pi_1 step run.

**Coordinator combination (fresh Luna IPWS; C_20260923_ROW8C_D18_FIRST_CHART_CELL).** TD(iv) (IPWS, chart) gives
(r,s)=(2,3) for every in-chart pair, so deg P=2G, deg Q~=deg Q=3G. With Theorem T (G<=2d+1, IPWS chart),
HEIT90 (G>=16), GGHV22-125 (3G<125 impossible unless (2G,3G)=(72,108)) and ABH94-T36 (G not prime), the
in-chart survivors are G=36 or composite G>=42, so d>=18. At d=8, TD(iv) forces n=12 (s=3), which the
reviewed refined floor (s odd >=9) already excludes. The fresh Luna review verifies that the chart contracts coincide (T: exact bb2
E1 p1=2 chart; TD(iv): v_E2=-deg_u plus the two-output box), the first in-chart cell is d=18, g=9,
(deg_u P,deg_u Q)=(18,27), (deg P,deg Q)=(72,108): the GGHV exceptional pair. This is a necessary numerical floor on the common chart, not a realization or arbitrary-source admission.

## 2. Refreshed status of every open cell

* **R5(ii).** CLOSED at the non-special coprime marked-end contract for every H [Luna, Opus IPWS].
* **R6(a').** I=1 CLOSED. I=2 special (4,6) two-cusp mu=9 survivor excluded off E and on the calibration
  curve [Opus IPWS]. E now has an exact 13-component census (ECS, unreviewed), 9 genuine strata undecided.
  Also open: multiplicity-3 I=2 branches, I>=3, other types, SP1/SP3 at special infinity, gcd(m',j)>1.
* **R6 depth>=2.** OPEN, unchanged (g=2 per-piece inequality; row 8c is its gate).
* **R6(b), R6(c).** Unchanged from FA/15 ((b): (4,6) I=1 and special (4,10) j=3 CLOSED; (c): Q2 closed).
* **R7.** New closures [Opus IPWS]: stratum (L) at every mu when the ramified part is exactly C u D_a
  (Thm L); sole-active A_6 datum at every d not divisible by 5 and at d=5 (PIN). With Thm V, both
  equal-kappa III* strata with cuspidal C are now closed at two ramified components. Open: nodal III*;
  singular shared-end partners; k>=3 components with a shared end; g>=2 and both-noncoprime equal
  kappa; E=0 chains; mu=6 r_0>=3; sole-active W with 5 | d, d>=10, 3 not dividing d.
* **Row 8c** (o=1, e_j | k_j). OPEN. Everywhere: prime or coprime u-degree is an automorphism [C_cop].
  (N) leaf: every realisation that is not (2:3)-proportional on the twig is excluded [TD, IPWS]; the
  node-location route is circular [OC, IPWS]. Chart: odd d excluded and (r,s)=(2,3) [TD(iv), IPWS chart];
  refined d=8 floor [IPWS chart]; first numerical common-chart cell d=18, (72,108) [fresh Luna IPWS].
  Chart universality OPEN; extra E2 leaves and larger side branches contract on the source
  [Luna IPWS], but reducible-branch target descent, corridor, weights and markings remain open.
* **R4 f=2** (inside R6/R7). mu=11: boundary pinned [R1 IPWS]; every D' branch smooth
  [Orevkov 5.2 adapter, Luna IPWS], so cuspidal branches are excluded; globally smooth D' closed
  [IPWS]; D' in the (V) or (L) orbit against D closed [Thm V, Thm L, IPWS].
  Collisions and tangencies of distinct smooth D' branches remain open; mu>=12 open.

## 3. New exact RED set (smallest instances are record minima, not certified minima)

* **Row 8c.** RED in realisations with one ramified component, or with two or more components of which
  two share a point at infinity (separated ends fall to SP/SP_k).
  (a) (N)/(1,9) j=2 leaf, mu>54: pattern (1,2,3) with (U0), (Kc), (Kp); pattern (1,1,4) with (U0), (Kc)
  at d=1, 4. Shared-end sub-case: two (2,3) cubics in III* at exactly two components now reduce to
  nodal III* only ((V) Thm V, (L) Thm L); (2,3) with a (1,3) partner closed at two components (SF),
  open at k>=3 ((B_k)).
  (b) (N) leaf (3,7,4), AM-stuck. (b1) chart universality: only the (2:3)-proportional Morrow-shaped
  twig data survive TD, in_N P=c m^2, in_N Q=c' m^3, h_N>=7 (h_N>=59 in the chart); smallest honest
  instance h_N=7 off the chart. (b2) in the chart: even d>=8, (r,s)=(2,3), n=3d/2, g=d/2;
  reviewed-level record: d=8 needs G=16, deg P=32 and s odd >=9 while TD(iv) gives s=3, i.e. d=8 is
  empty once the two chart contracts are matched [fresh Luna IPWS]; smallest numerically possible: d=18, g=9,
  G=36, (deg P,deg Q)=(72,108), leading u-coefficients c phi(f)^2, c' phi(f)^3; next G>=42 at d>=22.
  (c) Marked nodal (N)/(1,9) o=3 attachment, shared-end sub-case. (d) j>=3; row 8c off the leaf.
* **R6(a').** Smallest: the special (4,6) two-cusp mu=9 survivor on the 9 genuine strata of E; first
  candidate id 12 (k=6s(s^2+m), node at infinity, rational over (s,m)), then ids 7, 8 (fold value on
  a finite node); then multiplicity-3 I=2, I>=3, gcd(m',j)>1.
* **R6 depth>=2.** g=2 primitive end; per-piece inequality for level-1 subtrees.
* **R6(b).** (i) special (4,10), I=1, j=5 (ECS budget e<=11, N<=21; realisability open); (ii) generic
  (4,10), I=1 (e<=13, N<=25); (iii) (4,14), (6,9), ...; (iv) I=2 of any type.
* **R6(c).** The class. Named: Q3 (6) and Q4 (11) of the (4,14) s=7 family; the 8 quadratic-orbit values
  at single-oracle level; a=28/3; p=t^4+ct^2+bt; other types; I>=3.
* **R7.** (i) Shared ends: nodal III*; singular two-component partners: nodal (2,4) x=s^4+a3s^3+a1s,
  y=s^2 (a1a3!=0), (3,4) with 3A_1, A_3+A_1, A_5 or D_4, deeper (2,5)/(2,5) strata, (2,k) k=6 or k>=8,
  m>=3; (B_k) for k>=3 components, including (L) or (V) plus a third ramified curve; a smooth partner
  at equal leading ratio. (ii) Equal kappa beyond (2,3): smallest (2,3) vs (4,6); both-noncoprime.
  (iii) E=0 AM chains, smallest (k,m,e)=(3,9,3), degrees (18,27). (iv) mu=6, H=S_3, r_0>=3, smallest
  Gamma_0 of type (3,4) with an A_2 cusp against a (2,s) partner. (v) Sole-active A_6 datum: smallest
  d=10, W=(t^3-3t,q), q'=(t^2-1)h, deg h=7, 4 parameters after moves, two A_2-type cusps at t=+-1,
  transverse two-branch collisions, rho(g1g2g3) of type (1,5); then d=20, 25, ...; r(W)>=4.
* **R4 f=2.** Smallest: mu=11 with D' having intersecting smooth branches, beginning with nodal
  quartic partners against D={x^2=y^3}; mu>=12. Cuspidal individual branches are excluded
  by the reviewed original-lemma adapter.

## 4. Hard blockers: mechanisms tried and how each failed

**Row 8c.** FA/09-15 items 1-36 stand (lists in FA/13-15 s.4). New:
37. Twig path in the source valuative tree + (V) in log form + twig pole bounds (TD, IPWS): decisive
on every non-proportional realisation; silent on the (2:3)-proportional shape because both closest
controls (graded C x C*, Morrow/Ramanujam) realise it; the plane control P=t^2+u^3, Q=t^3 escapes only
at the Jacobian step, so the Keller input is used but exhausted.
38. Node location / JSJ adjacency of v_c (OC, TD, IPWS): proved false in every Keller realisation, so
the adjacency route is circular, not merely open.
39. GGV corner dictionary in the u-degree frame (S0/A, CONDITIONAL): works only in orientation I
(deg_f A>d); the only u-height-preserving changes f->lam f+mu, u->au+b(f) leave both tests unchanged,
and GGV reach normal form through Prop 4.7's existence step, which does not track the chart.
40. Per-pair literature filters: HEIT90, GGHV22-125, ABH94-T36 apply per pair; GGV17-C79/B16 do not.
With TD(iv) these filters, not new mathematics, carry the in-chart floor to (72,108) (unreviewed).
**R7 shared ends, k>=3, nodal III*.** FA/09-15 items 1-18 stand. New:
19. Deck quotient + RS + empty cusp fibre (Thm L, IPWS): decisive when a symmetry of the arrangement
yields a relation conjugating the two partner meridians inside the local cusp group, plus (*) at one
partner node; untested on nodal III*, singular partners and k>=3 (no such involution identified).
20. Independent Sage ZvK second oracle (REFUTED): the default projection was non-generic; any ZvK
oracle must shear first and cross-check index profiles. Moot for (L).
**R7 sole-active (H3).** Items 1-5 stand. New: 6. Fibrewise Riemann-Hurwitz on the pencil {x=c}
plus orbit counting and local 3-strand braid types (PIN, IPWS): pins 5 | d; at d=5 the A_4-cusp stratum
carries an A_6 rep passing every group filter and dies only by the Euler budget E=3>2. Silent at d=10.
**R6(a') I=2.** New: exact primary decomposition of E (ECS) gives the strata; F6 cannot be used on
a component directly (it needs a curve inside it), and no Lemma LC/ZvK step was attempted.
**R6(b), R6(c).** Unchanged from FA/15 s.4 (census gives budgets, not exclusions; number-field ZvK
timed out at orbit degrees 4, 6, 11; F6 only transports).
**R4 f=2.** The germ w^2=x^2-y^3 (e=2, k=1, ell=2, b=0 over a cusp) shows that finite
normality and zero correction alone do not force a smooth branch. The reviewed ZC proof uses
the actual plane endpoint input; the independent R4 adapter invokes Orevkov's original
ell=e lemma on the same finite normalizer. Neither excludes collisions of smooth branches.

## 5. Six most promising next attacks (ranked by reach toward unrestricted JC2)

1. **Row 8c (b1): the (2:3)-proportional Morrow residual (duplicated).** Mechanism: TD gives
   w(P^3-lambda Q^2)>3w(P) along the whole twig; pass to the next approximate root / key polynomial
   R=P^3-lambda Q^2 (and its successors) and run TD's twig-path + (V) argument on the new pair
   (P,R), seeking either a strict descent of h_N or a twig vertex over a node of the next curve with
   a(D)!=o a(D'). Decisive check: the argument must fail on graded C x C* and on Morrow/Ramanujam
   (no mate) at a named line. First checkpoint: h_N=7 off the chart; in parallel, chart admission
   (corridor, weights, markings after the reviewed E2-leaf contraction). Team: **connector / Sol / Astra
   Max** (general descent); **Claude** (independent attempt plus the h_N=7 exact instance).
   Reach: row 8c (b) entire, R6 depth>=2 gate.
2. **Row 8c (b2): certify the combination, then attack (72,108) in the chart.** First a fresh review
   (not the coordinator) of s.1's combination: do TD(iv) and Theorem T share one chart contract, and
   does GGHV22-125 apply to (P,Q) as a pair? If it passes, the in-chart cell is exactly the GGHV
   exceptional pair with (deg_u P,deg_u Q)=(18,27) and leading coefficients c phi^2, c' phi^3; then
   test the proportional leading form against GGV's (72,108) analysis (primary text) and against the
   GGV corner in orientation I. Team: **Claude** (review, cheap and decisive for the table);
   **Astra Low** (GGV/GGHV (72,108) primary-text check; exact leading-form solve as a diagnostic).
   Reach: row 8c (b2); makes the chart part of row 8c equal to one literature case.
3. **R7 nodal III* and singular shared-end partners by the Thm L pattern (duplicated).** Mechanism:
   Lemma D needs only a relation u^-1 b0 u = v^-1 b1 v with u, v in the local cusp group plus (*) at
   one partner node. Look for such a relation from a tangency, a fixed-line point or a deck symmetry
   in nodal III*, nodal (2,4) and (3,4) with D_4; where none exists, compute sheared ZvK index
   profiles and search for rho with a cusp-fibre point. Team: **Claude** (lemma generalisation);
   **Astra Max** (independent attempt); **Astra Low** (sheared ZvK profiles, two engines).
   Reach: R7(i), row 8c (a)(c), R4 f=2 mu=11 singular D'.
4. **(B_k) for k>=3 components with a shared end.** Mechanism: iterate Lemma F when all but one
   component are smooth, and combine it with the empty-cusp-fibre budget of Thm L when the singular
   pair is (L) or (V). Smallest: (L) or (V) pair plus one smooth third curve. Team: **connector /
   Sol / Astra**; **Claude** (review). Reach: R7(i) k>=3, row 8c (a) at k>=3.
5. **Sole-active A_6 datum at d=10.** Mechanism: PIN reduces to a 4-parameter family
   W=(t^3-3t,q), q'=(t^2-1)h, deg h=7; stratify by collision type, run sheared ZvK per stratum and
   test transitive A_6 reps with rho(g1g2g3) of type (1,5) against the Euler budget E<=2 (the d=5
   killer). Seek a structural lemma bounding the collisions so that 5 | d forces E>2 at every d.
   Team: **connector / Astra Low** (CAS); **Claude** (structural lemma). Reach: R7(v), audit hole H3.
6. **R6 CAS sweep: E strata, (4,10) realisability, (4,14) orbits.** Mechanism: pick one rational
   curve inside each of the 9 genuine E strata (id 12 first), run Lemma LC/ZvK there and transport
   by F6 along Galois orbits of the curve; construct or refute actual special (4,10) pairs for odd
   j=5..23 and rerun the j=3 assembly; certified braid monodromy at one representative of Q3 and Q4.
   Team: **connector / Astra Low**; **Claude** (review of the E census and of the beta_2=10+j step).
   Reach: R6(a') I=2, R6(b)(i)-(ii), R6(c) named set.

## 6. Records owed, and non-claims

Graph nodes owed (IPWS): Thm L + Lemma D, TD (i)-(iv), OC with Corollary, PIN, bb6 R1 and R2 (minus
branch smoothness), plus FA/15's list. Route ledger: node-location / JSJ-adjacency route to chart
universality RETIRED as circular (OC, TD); group-only (L) searches superseded by Thm L; "Sage default
projection as an independent ZvK oracle" retired (non-generic projection); GGV17-C79/B16 are not
per-pair filters (bb7 s.4(iii) G!=22 corrected). Wording fixes owed: OC s.3 (A is the whole leaf) and
the E1 ray; Thm L s.1 chi(K^nu)=1; PIN corrections 1-2. Reviews owed: s.1 combination, S0/A, E census,
ZC (cheap: closes the R4 mu=11 cuspidal-branch D'), census and quadratic-orbit representatives.
Non-claims: AP/ECS is evidence only; minima are record minima; every in-chart statement inherits the open chart universality. JC2 remains OPEN.
