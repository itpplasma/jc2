# Coverage refresh f (23 September 2026): RED cells after bb5 and the R6/row-8c connector round

Base: `main@5991d07e` (= origin/main at writing). Predecessor: `12-coverage-refresh-20260923e.md`
with its post-base corrections. This file is a coverage record. It changes no graph status and
promotes only what a scoped review states. Key: IPWS = INDEPENDENT-PASS-WITH-SCOPE, AP =
AUTHOR-PROOF, COND = CONDITIONAL, ECS = EXACT-COMPUTATION-SCOPED. `R/` = `research/coord-20260922/`,
`AU/` = `research/autonomous-20260923/`, `CN/` = `research/connector-20260923/`, `FA/` =
`research/final-assembly-20260921/`. Inputs: FA/08, FA/12, the eight `R/bb5-*` packets with their
`review-opus/`, the w11r* packets (no change since FA/10), and the parallel commits
`67c72709..5991d07e`. JC2 remains OPEN.

Post-base correction (23 September, fresh Luna IPWS):
`C_20260923_R6_SPECIAL_410_A17_E5_EXCLUSION` excludes the actual special
(4,10), I=1, a2=17, e=5, mu=10 marked end by a complete source-S3
cable/companion assembly. The AP/review-owed and RED e=5 entries below are
superseded. A separate fresh Luna review now passes
`C_20260923_R6_SPECIAL_410_A17_FULL_EXCLUSION`: every index in the special
j=3/a2=17 finite-multibranch sector is excluded; the node-free complement
was already separately reviewed. The e>=6 open entry below is superseded
only for this end level. Other special levels, generic infinity and R6 remain open.
The Luna-reviewed R4 f=2 smooth-prime cap adapter now supplies the actual
peripheral lattice and preserves all other source pieces. It is a necessary
interface only: the full covering/filling contradiction is still RED.
The later Luna-reviewed cone-filter continuation forces the actual capped
R4 piece to be planar with at most two coprime exceptional orders, but an
exact six-sheet collar with S3 fillings survives. R4 f=2 remains RED;
the full complementary piece cover and actual meridians are missing.
Fresh Luna reviews now pass the exact-global-chart E1 degree transfer and
its two-output extension. At that chart/twig contract, pN<=47 (including
the pN=38 AM-stuck family) is excluded with arbitrary mate degree, and
pN<=180 together with qN<=176 is excluded by the published 108 bound.
The RED pN=38 entry below is superseded only inside this chart; universal
chart production and sources outside the simultaneous box remain open.
Fresh Luna reviews also pass Theorem SE/Lemma G and the new full
two-active shared-end (2,3)/(2,7) exclusion, including arbitrary affine
contacts and finite normalizer Y. Its fourteen exact global presentation
strata supply the generic commuting-normal-closures hypothesis. The R7
shared-end RED entry below is superseded for this type pair only; other
shared-end pairs and general R7 remain open.

## 1. What moved since FA/12 (reviewed items first)

| item | status | scope actually reviewed | file |
|---|---|---|---|
| R5(ii) all-singular H>=3 | IPWS (Luna) + IPWS (Opus, bb5 duplicate) | whole resolved boundary is a lens space (quotient points interior, t<=2 cones); positive class vs Ozsvath-Szabo. FA/12's "three cone points" line was wrong. Donaldson route retired only for closed manifolds containing the trace | `AU/r5-all-singular-hge3-low/`, `R/bb5-r5ii-all-singular-donaldson/` |
| Generic-infinity (4,6), I=1, full cell | IPWS (Luna) | e<=9 bound, e=2,3,4 census, e=5 and e=6..9 actual-S3 cable/trefoil-cover exclusions; odd-index argument at every odd e>=3 | `AU/r6-generic-46-i1-low/` (+`extension/`, `composition/`) |
| Uniform (4,6) cusp ceiling | IPWS (Luna) | birational (4,6) polynomial curve has no finite (2,N) branch, N odd >=11; (2,9) sharp | `CN/r6-46-uniform-cusp-ceiling/` |
| Row 8c AM-stuck (14,21) face | IPWS (Luna) | exact marked chart, any lawful beta and mate degree | `AU/row8c-am-stuck-quadratic-low/` |
| Lemma QK, Theorem (B), no-go (C) | IPWS (Opus) | (A) plane-wide: P=Au^2+Bu+C in C[f,u] with a Keller mate has A=a^2, odd root multiplicities >=3; (B) every marked-bb2-chart realisation with deg_u P=2 and E1 pole order 2 excluded, all z; (C) graded N/E3 data cannot force a\|c | `R/bb5-r8c-am-stuck/` |
| Quadratic-output inverse | IPWS (Luna) | Keller pair with an output of exact degree two in a global source coordinate: constant quadratic coefficient, explicit inverse | `AU/quadratic-keller-classification-low/` |
| Row 8c j=2 Q-side transport | IPWS (Luna), control | 54-sheet P2 cable cover transports V meridian exactly to (23,15); Q-only mismatch retired | `AU/row8c-two-level-transport-low/` |
| Lemma G, Theorem SE, Cor. CP, Cor. S3, SP_k | IPWS (Opus) | G: affine mutual point + commuting monodromy of N_1, N_2 excludes, no end hypothesis. CP: ramified part exactly a (2,3) and a (2,5) curve sharing [0:1:0], every stratum, contact and Y. S3 excluded as whole ramified part. SP_k: k>=3 ramified components with pairwise distinct ends | `R/bb5-shared-end-product/` |
| S4 via SP; end-pattern reading | IPWS (Opus) for S4; no-status reading for leaves | S4 ends [1:0:0], [0:1:0] separated, excluded (all Aut(C^2) images). Row-8c leaves (a)-(c) split into a separated sub-case (closed by SP/SP_k) and a shared sub-case (OPEN); w11r2's enumeration assumed L=9 (full Bezout), so shared cubic pairs need L<9 | `R/bb5-ends-check-sp-s4/` |
| Equal-kappa (2,3)/(2,3) ZvK, Lemma F | IPWS (Opus) at 17 positions | pi_1 is B_3xB_3 or B_3xZ at 12 positions, NOT a product at strata (V) D=C+(0,d) and (L) y^2=x^3+q1x+q0. Lemma F: mu=6, H=S_3 datum excluded whenever r_0=r_1=2 (all (2,3)/(2,3) pairs). Wider claim COND: bb4's "local T(2,2h+1) => global type (2,2h+1)" is INVALID ((t^2+t^3,t^3+t^4) is type (3,4) with an A_2 cusp) | `R/bb5-r7-equal-kappa-zvk/` |
| (4,14) s=7 family, p=t^4+4t | IPWS (Opus) | pi_1=Z for a outside E (deg-32) and at a=0, 120/23; excluded by the abelian consumer. Coverage of the two-cusp locus rests on bb2 s.1 (AP) | `R/bb5-r6c-class-statement/` |
| R6 I=2 scalar ledger | IPWS (Luna), control | e=4,c=2,J=2,L=0,mu=9 survives all counts; scalar one-prime squeeze does not extend to I=2 | `AU/r6-i2-sp-producer-low/` |
| R7 local fixed-core setwise | IPWS (Luna), control | five-sheet analytic cover near y=0, y=x^2-1 moves the common core; local shortcut retired | `AU/r7-fixed-core-setwise-low/` |
| LC-k residue signature, passports | IPWS (Luna) | necessary signature; index-four components with smooth/ordinary-cusp image branches have f=1, smooth Y | `CN/torus-cusp-residue/` |

Unreviewed, evidence only: `CN/r6-c25-a17-e5/` (AP: special (4,10), I=1, a2=17, e=5, mu=10
end excluded by complete actual-S3 assembly; review owed); `R/bb5-r7-s3-falsifier/` (AP: connector
fixed-core theorems cannot pin Theorem L's local m_i; ECS: bb4's table entry (m_i=4, mu=8) is 1/15
survivors, not 0/15; verdict unchanged); `R/bb5-r6b-small-presentations/` (no progress: 4-generator
braid-monodromy presentation moves the LowIndex wall from index 3 to 6; index 10 unreachable).
Composition reading (not reviewed): in a marked chart that is a global coordinate system C[f,u],
the Luna quadratic-output theorem gives A constant, which already contradicts deg A=8; Lemma QK
and (B) are then special cases. The chart-universality gap is the same for both.

## 2. Refreshed status of every open cell

* **R5(ii)** (singular Y, irreducible non-special coprime marked end). CLOSED [Luna IPWS, Opus
  IPWS duplicate] for every H: one prime (all t), mixed, H=2 and all-singular H>=3. No RED item
  remains at this contract; special and reducible ends are carried by R6/R7.
* **R6(a').** I=1 CLOSED for SP1/SP3/SP4 [IPWS]. Open: I>=2 SP1/SP3 at special infinity; the
  scalar one-prime inference is retired at I=2 [Luna control]; cable ends with gcd(m',j)>1.
* **R6 depth>=2.** OPEN, unchanged (g=2 per-piece inequality missing; row 8c is its gate).
* **R6(b)** (I=1, m'>=2, every infinity type). The whole (4,6), I=1 profile is CLOSED at both
  infinity types [Luna IPWS], and the uniform (4,6) cusp ceiling [Luna IPWS] shortens it. (4,10)
  special I=1: e<=4 decided [IPWS]; e=5 (a2=17) excluded at AP level only (connector, review owed).
  Open: (4,10) e>=6, generic-infinity (4,10), all other degree types, I=2 of any type.
* **R6(c)** (protected-rigid nonprimitive I>=2, as a class). (4,10) instance IPWS; (4,14) s=7,
  p=t^4+4t family excluded for a outside the 29 irrational roots of rad(E) [Opus IPWS]; family
  coverage of the two-cusp locus AP (bb2 s.1). No class argument.
* **R7.** New closures [Opus IPWS]: any Keller map with ramified part exactly a (2,3) and a (2,5)
  curve sharing their end (CP); S3 as the whole ramified part; S4 (SP instance); k>=3 ramified
  components with pairwise distinct ends (SP_k); mu=6, H=S_3 datum on every pair with r_0=r_1=2.
  Earlier sectors (R_k/Theorem K, S under (N), P at e=1 and (10,15), T*, one-fibre and generating
  cores, SP, S= at distinct kappa, tree corridors) unchanged. Open: shared-end pairs other than
  (2,3)/(2,5); k>=3 with some shared end; equal kappa; both-noncoprime pairs; E=0 chains; mu=6
  datum with r_0>=3; sole-active supports (H3).
* **Row 8c** (o=1, e_j | k_j). OPEN. New: AM-stuck deg_u P=2 excluded in the marked chart for all z
  [Opus IPWS], including (14,21) [Luna IPWS]; Q-only transport retired for (Kp) [Luna control];
  multi-component separated-end realisations of every leaf closed by SP/SP_k [Opus IPWS reading].
  Gate for R6 depth>=2; necessary, not sufficient, for sole-active R7.
* **R4 f=2** (inside R6/R7): e=3, f=2, smooth Y, mu>=11, unchanged (LC-k passports cut index four).

## 3. New exact RED set (smallest instances are record minima, not certified minima)

* **Row 8c.** Each item is RED in realisations with one ramified component (the R6 depth>=2 and
  sole-active consumers) or with two or more ramified components of which two share a point at
  infinity; separated ends fall to SP/SP_k. The leaves carry no absolute P^2 embedding, so the
  shared sub-case must be built from an actual source.
  (a) (N)/(1,9) j=2 leaf, mu>54: pattern (1,2,3) with (U0), (Kc), (Kp) [d=3: Lam=<(9,0),(1,3)>, F
  mu_K=(23,15); Q-side transport now shown consistent, so (Kp) needs the complementary P1/P2 cover];
  pattern (1,1,4) with (U0), (Kc) at d=1, 4. Smallest: two shared-end cubics with L<9 (the w11r2
  enumeration must be redone at L<9).
  (b) (N) leaf (3,7,4), AM-stuck with deg_u P>=3 (or a deg_u-2 component with E1 pole order != 2).
  Smallest: m=u, p_N=38, z=(1,6,1) (p_2=3), then z up to (4,0,4). Plus: universality of the marked
  bb2 original-plane chart for residual sources (all chart-scoped exclusions inherit it).
  (c) Marked nodal (N)/(1,9) o=3 attachment, shared-end sub-case.
  (d) j>=3, and row 8c outside the (N)/(1,9) leaf.
* **R6(a').** I>=2 SP1/SP3 at special infinity. Smallest: I=2, (4,6), e=4, c=2, J=2, L=0, mu=9
  (survives every scalar count; special (4,6) curve with two cusps, four nodes). Cable ends gcd(m',j)>1.
* **R6 depth>=2.** g=2 primitive end; per-piece inequality for level-1 subtrees.
* **R6(b).** Smallest: (i) special (4,10), I=1, a2=17, e=5, mu=10 until the connector AP is reviewed;
  (ii) special (4,10), I=1, e=6 (no cusp ceiling: real (2,9), (2,11), (2,13) special (4,10) curves
  exist); (iii) generic-infinity (4,10), I=1; then other types ((4,14), (6,9), ...) and I=2 (4,6).
* **R6(c).** The class. Named: the 29 irrational bad values of the (4,14) s=7 p=t^4+4t family and
  a=28/3 (single-oracle Z, outside the reviewed scope); p=t^4+ct^2+bt; other types; any I>=3 member.
* **R7.** (i) Shared-end pairs outside CP: general distinct leading forms ((B) unproved), equal
  leading forms ((A) fails; parallel parabolas are the control); k>=3 with a shared end.
  Smallest: two shared-end cubics (the row-8c shape), and (2,3) vs (2,7). (ii) Equal kappa: smallest
  (2,3) vs (2,3) in strata (V) D=C+(0,d) and (L) y^2=x^3+q1x+q0, q1!=0, where pi_1 is not a product;
  the 12 product positions are sample evidence, not a stratum theorem; both-noncoprime pairs.
  (iii) E=0 AM chains of length >=3; smallest (k,m,e)=(3,9,3), degrees (18,27). (iv) mu=6, H=S_3
  datum with r_0>=3 and r_0+r_1>=5 at a shared end; smallest Gamma_0 of type (3,4) with an A_2 cusp
  against a (2,s) partner; and g>=2 at equal kappa, smallest (2,3) vs (4,6). (v) Sole-active
  supports outside Theorem K, the one-fibre and generating cores (H3).
* **R4 f=2** (inside R6/R7): e=3, f=2, smooth Y, mu>=11.

## 4. Hard blockers: mechanisms tried and how each failed

**Row 8c.** FA/09-12 items 1-23 stand (linking, per-side Euler, source Bezout, LC, Q27, covers,
deck/A1, Fable (A)/(B), Morrow/Ramanujam, o-blind Bezout, NQ, orbit bound, cusp/nodal transport, E1
face count, P-only critical point, AM elimination, two-level (U), SP). New:
24. Lemma QK / quadratic output (IPWS): kills deg_u P=2; no cubic-fibre analogue; chart gap inherited.
25. Graded E3 forcing of a|c (no-go (C), IPWS): J(m^a,m^(1-a)Y)=aJ(m,Y); FA/12 attack 2 retired.
26. Q-side transport mismatch for (Kp) (Luna control): an honest 54-sheet cover hits (23,15).
27. End-pattern forcing from the identity systems (reading): no absolute position on L_inf is encoded.
28. SE/CP (IPWS): (B) unproved for the leaves' cubic pairs; w11r2's L=9 input fails for shared ends.
**R6(b) and H1.** FA/09-12 items 1-8 stand. New: 9. Braid-monodromy presentation (bb5): wall at index 6.
10. Cusp ceiling (IPWS): decisive at (4,6) only; special (4,10) curves carry (2,9), (2,11), (2,13).
11. Actual-S3 cable/companion-cover assembly (Luna IPWS at generic (4,6) e=5..9; connector AP at
(4,10) e=5): works cell by cell through H1=Z, orbifold Euler and root constraints; no form stated
for arbitrary type and e.
**R6(a') I>=2.** Scalar one-prime squeeze (Luna control) fails at the mu=9 ledger survivor.
**R6(c).** ZvK plus Lemma LC (IPWS): abelian off a degree-32 set; 29 irrational values; no class form.
**R7 shared ends and k>=3.** FA/09-12 items 1-10 stand. New: 11. Theorem SE (IPWS): needs (A)
constant contact at q under translation and (B) commuting N_1, N_2 for a generic translate; (B) is
known only at (2,3)/(2,5); (A) fails at equal leading forms. 12. m_i pinning from the connector
fixed-core theorems (bb5 AP): structurally inapplicable (common finite fibre / global support w_i,
not local m_i); moot for S3, now excluded. 13. Local setwise fixed core and tube membership (Luna
controls): both local shortcuts fail; global plane-complement input is required.
**R7 equal kappa and the mu=6 datum.** FA/10-12 items 1-8 stand. New: 9. Product route (IPWS):
fails at (V), (L). 10. Lemma F (IPWS): decisive only for r_0+r_1<=4. 11. bb4 Gamma_0 typing: invalid.
**R7 E=0 chains.** Unchanged (Theorem P e=1 only; Henon parity; mod-p slices; elimination timeout).

## 5. Six most promising next attacks (ranked by reach toward unrestricted JC2)

1. **General shared-end product (B), then the row-8c shared-end leaves (duplicated).** Mechanism:
   prove (B) for every pair with distinct leading forms at q by a degeneration of the generic
   translate C_2+w (w -> infinity along the common asymptotic direction) that separates the curves
   through an equisingular family, giving a product by Oka-Sakamoto at the limit and constancy by
   Lemma I; handle equal leading forms by Lemma G directly on the actual pair. First checkpoint: two
   shared-end cubics, the leaf shape, with the w11r2 enumeration redone at L<9. Team: **Claude**
   (L<9 enumeration, exact ZvK on cubic pairs, Lemma G per stratum); **connector / Sol / Astra**
   (general (B) theorem, SP_k with shared ends). Reach: row 8c (a)-(c), R7(i).
2. **Row 8c AM-stuck deg_u P>=3 and chart universality (duplicated).** A cubic-fibre
   analogue of Lemma QK would need an extra marked E1/N input: the general claim that a
   cubic Keller output has square u-discriminant is false even for P=f+u^3+u,Q=u
   (Luna-reviewed control). Checkpoint m=u, p_N=38, z=(1,6,1). In parallel,
   prove that every residual row-8c source supplies the marked bb2 original-plane chart;
   a separate degree producer is still needed before the quadratic-output theorem applies,
   since the chart permits deg_u P>=3. Team: **Claude** (marked cubic analogue);
   **connector / Sol / Astra** (chart and degree producer). Reach: row 8c (b), hence
   the R6 depth>=2 gate.
3. **R6(b) by the actual-S3 assembly as a class.** Mechanism: abstract the generic (4,6) odd-index
   argument and the connector a17 e5 assembly into one lemma on (2,2e-1) cable ends inside S3 with
   H1=Z and fixed orbifold Euler characteristic, then apply to special (4,10) e>=6, generic (4,10)
   and (4,14). Team: **connector / Sol / Astra** (author the lemma); **Claude** (fresh independent
   review of the a17 e5 AP, not the author; Astra Low census of (2,N) branches on (4,10) curves).
4. **R7 equal kappa by strata.** Mechanism: turn the 12 product samples into a stratum theorem
   (equisingular triviality of C u D u L_inf over each stratum, as in CP) and exclude those strata
   by Lemma G; then attack (V) and (L) with a Keller-specific filter: Lemma F's budget at general
   mu, plus rho search in S_mu for mu<=8 through the 52 and 10 noncommuting quotients. Also repair
   the mu=6 typing for r_0>=3 (smallest (3,4) A_2 cusp vs (2,s)). Team: **Claude**; fresh Astra Low
   review. Reach: R7(ii), R7(iv).
5. **R7 sole-active (H3) and global fixed-core invariance.** Mechanism: both Luna controls fail only
   because their nonabelian local action cannot extend over the full plane complement; use that rho
   factors through pi_1(C^2 minus W) and that the meridians of one sole active component normally
   generate, to prove tau(X)=X from the global group (Theorem K product plus Lemma G). Team:
   **connector / Sol / Astra** (owners); **Claude** falsifier by exact ZvK on explicit sole-active
   supports with inactive companions.
6. **R6(c) class and R6(a') I>=2 via same-frame monodromy.** Mechanism: for (4,14) s=7, run exact
   number-field ZvK at the 29 bad values (or justify a surjection from a known cyclic
   group onto each special complement group; the opposite direction proves nothing),
   review bb2 s.1 coverage, then state the protected-rigid class
   through Lemma LC plus abelian degeneration; for I=2 build the same-frame global monodromy of the
   e=4, c=2, mu=9 ledger survivor. Team: **connector / Astra Low** (CAS); **Claude** (review).

Lower reach: (Kp) P1/P2 cover, (Kc); gauge-fixed (3,9,3) elimination; R4 f=2 by LC-k; R6 depth>=2.

## 6. Records owed, and non-claims

Graph nodes owed (IPWS): bb5 CP/S3/SP_k/Lemma G, S4 instance, QK/(B)/(C), equal-kappa (A) and Lemma
F, (4,14) s=7 family. Route ledger: graded E3 a|c forcing retired; equal-kappa product route
retired at (V)/(L); bb4 Gamma_0 global typing invalid; Donaldson retired at closed-manifold scope.
Reviews owed: connector a17 e5 (AP), bb5 s3-falsifier (1), bb4 two-level-u, bb2 s.1 (4,14)
coverage. Corrections: bb4 s3-s4 table (m_i=4, mu=8) is 1/15; frontier-index bb5 shared-end line
("unreviewed") is stale, it is Opus IPWS; bb2/bb3 S4 common-fibre tests used the 2:1
parametrization (moot, S4 is excluded). Non-claims: no status changes; AP/ECS is evidence only;
minima are record minima; the QK/quadratic-output composition is a reading. JC2 remains OPEN.
