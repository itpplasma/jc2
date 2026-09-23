# Coverage refresh e (23 September 2026): RED cells after bb4, the audit and the R5 Stein/L-space round

Base: `main@2ff9328c` (= origin/main at writing). Predecessor: `11-coverage-refresh-20260923d.md`.
Post-base correction (23 September, `04222ede`, fresh Luna IPWS): the all-singular
`H>=3` R5(ii) source is excluded at the irreducible non-special coprime marked-end
contract by `C_20260923_R5_ALL_SINGULAR_MULTIPRIME_LSPACE_EXCLUSION`. The original
source `S3` filling has at most two genuine cone points; every normal filling is
regular, so the *whole* resolved Stein boundary is a lens space. The three-cone
claim and R5 open-cell/next-task entries below describe the earlier base snapshot
and are superseded. Together with the one-prime, mixed and `H=2` results, no R5(ii)
cell remains at that exact contract. Special and reducible ends stay in R6/R7.
This file is a coverage record. It changes no graph status and promotes only what a scoped review
states. Key: IPWS = INDEPENDENT-PASS-WITH-SCOPE, AP = AUTHOR-PROOF, COND = CONDITIONAL, ECS =
EXACT-COMPUTATION-SCOPED. `R/` = `research/coord-20260922/`, `AU/` = `research/autonomous-20260923/`,
`CN/` = `research/connector-20260923/`, `FA/` = `research/final-assembly-20260921/`.
Post-base correction (23 September, fresh Luna IPWS):
`C_20260923_R6_GENERIC_46_I1_FULL_EXCLUSION` closes the complete irreducible
generic-infinity (4,6), I=1 cell by a reviewed e<=9 bound, the bounded e=2,3,4
end census, the reviewed e=5..9 exclusions, and the node-free theorem. The
special-infinity alternative was already closed. The generic (4,6) e=5..9
open entries below are superseded; R6(b) at other degrees, I>=2 and
depth>=2 remain open.
Inputs: FA/08, FA/11, `R/bb4-*` with `review-opus/`, the w11r* packets (absorbed in FA/10, nothing
new), `FA/audit-20260923/audit.md`, and the parallel commits `1e5f3526..bc70f47e`. JC2 remains OPEN.

## 1. What moved since FA/11 (reviewed items first)

| item | status | scope actually reviewed | file |
|---|---|---|---|
| R5(ii) one prime, t=2 | IPWS (Luna) | Theorem R's marked end fibre discharges the old row-8c premise; with t<=1 the whole one-prime singular sector is CLOSED at the non-special coprime contract | `AU/r5-hm1-t2-composition-low/` |
| R5(ii) H=2, one singular + one smooth prime | IPWS (Luna) | all degrees and Seifert patterns; smooth cap violates Stein adjunction | `AU/r5-hm2-t0-stein-low/` |
| R5(ii) H>=3 mixed singular/smooth | IPWS (Luna) | every H>=3 with >=1 singular and >=1 smooth prime, any quotient orders | `AU/r5-hmge3-smooth-cap-low/` |
| R5(ii) H=2, both primes singular | IPWS (Luna) | positive-square class in a same-boundary Stein filling of a lens space vs Ozsvath-Szabo; all t | `AU/r5-two-singular-trace-low/` |
| Irreducible r=1 wall | IPWS (Luna, Opus) | triangular shears descend to a line or to r'>=2 existing cells; an r=1 component of reducible D stays in R7 | `666b06a1`, `ba41d089` |
| R7 attached-collapse trees | IPWS (Luna) | finite rooted trees generating in one frame with parent normal-tube corridors | `AU/r7-tree-corridor-low/` |
| Row 8c E1 face | IPWS (Luna), control | raw lambda=f^3u fails; corrected residue y'/f^2 keeps faces; corner defects >= 0 | `AU/row8c-e1-face-low/` |
| Row 8c P-only critical point | route RETIRED (Luna) | exact z=(0,3,1) P is a global submersion; mates contract a line, not Keller | `AU/row8c-quadratic-critical-low/` |
| bb4 Theorem AM1 (a) Lemma P, (b), (c) | IPWS (Opus) | (N) leaf (3,7,4) in NQ scope: every nonconstant S in O(Y) has an N-pole; in_N P, in_N Q are scalar times proper powers; FA/11 checkpoint z=(0,3,1), p_N=19, deg P\|L0=1 EXCLUDED; the leaf reduces to the AM-stuck sub-cell. s.5 no-go is heuristic, unreviewed | `R/bb4-r8c-am-reduction-twig/` |
| bb4 Theorem SP | IPWS (Opus) | actual Keller map whose ramified part is exactly two components with separated ends at L_inf: excluded, any i_p, tangencies, singular C_i, any Y. FA/11 RED item (d) (mu=27, Y singular at both cusp Z-points) "as recorded is closed". The Corollary on all 60 w11r2 configurations holds only if w11r2's separated-end reading of the (N)/(1,9) leaf is right (unchecked) | `R/bb4-cex-realize-survivors/` |
| bb4 (TL), (Gen), S= | IPWS (Opus) | equal slope, DISTINCT kappa, one coprime (r0,s0), other of type g(r0,s0) A1-normalized, (N)-position; the Keller exclusion holds at T*'s scope (T*.1-3, Theorem P, S1/S3, (B1)) | `R/bb4-r7-sequal-gen/` |
| Row 8c joint mate at z=(0,3,1) | IPWS (Luna), dd72e915 | any Keller pair supplying the marked bb2 plane chart, any lawful beta, all mate degrees: P's u^2 coefficient is a square and joint M-regularity kills its odd part. Universal applicability of the chart to residual row 8c OPEN | `AU/row8c-joint-mate-low/` |
| R7 tube longitude | IPWS (Luna) control, bc70f47e | acquiring meridian and full local groups at every encircled puncture in one frame acquires the tube; tube membership plus retention alone fails (degree-5 node) | `C_20260923_R7_TUBE_LONGITUDE_CONTROL` |
| bb4 hM=2 Sigma identity and corner-2 obstruction | IPWS of the COND implication only | superseded: the Luna H=2 results above close hM=2 without H2/row 8c | `R/bb4-r5ii-hm2-sigma-premise/` |

Unreviewed (AP/ECS), evidence only: `R/bb4-r8c-two-level-u` ((S), (K)); `R/bb4-r7-s3-s4-falsifier`
(pi_1(S4)=Z^2; order filter at m_i in {2,3,4} excludes neither S3 nor S4); `R/bb4-r7-mu6-datum-types`
(Gamma_0 of type (2,2h+1), h = 1 mod 3); `R/bb4-r7-chain-3-9-3-henon` (22-variable elimination
unfinished); `R/bb4-r6b-4-10-gap` (no progress); `CN/torus-cusp-residue/` (LC-k, residue passports).

## 2. Refreshed status of every open cell

* **R5(ii)** (singular Y, non-special coprime marked end). CLOSED [IPWS] for hM=1 (all t), hM=2 (all
  corner types) and hM>=3 with at least one smooth prime. OPEN: all-singular H>=3. Special and
  reducible ends belong to R6/R7. Row 8c is no longer a premise of any R5(ii) cell.
* **R6(a').** I=1 CLOSED at every infinity type for SP1/SP3/SP4 [IPWS]. Open: I>=2 SP1/SP3 at special
  infinity; cable ends with gcd(m',j)>1.
* **R6 depth>=2.** OPEN, unchanged (descent is a reduction; g=2 per-piece inequality missing).
* **R6(b)**, redefined per audit H1 as "I=1, m'>=2, every infinity type, except the special (4,6) cell".
  Special (4,6) I=1 CLOSED [Luna IPWS]. (4,10) special I=1 decided for e<=4 [IPWS]. Open: (4,10) e>=5,
  generic-infinity (4,6) e=5..9, other types, and I=2 (4,6). bb4 made no progress.
* **R6(c)**, restored per audit H2 as the class "protected-rigid nonprimitive I>=2" (absorbs R4 with e>=4
  and singular Y at I>=2). (4,10) instance IPWS; (4,14) s=7 pi_1=Z at 3 samples (ECS, unreviewed).
* **R7.** New closures: two ramified components with separated ends, any Y and any contacts (SP,
  IPWS); equal slope with distinct kappa at T*'s scope (S=, IPWS); finite corridor trees (IPWS).
  Earlier sectors (R_k, Theorem S under (N), Theorem P at e=1 and (10,15), T* sector (D), one-fibre
  and generating active cores) unchanged. Open: shared-end pairs, >=3 ramified components outside the
  tree contract, equal kappa, non-coprime pairs, E=0 chains, and sole-active supports (audit H3).
* **Row 8c** (o=1, e_j | k_j). OPEN. Gate for R6 depth>=2 and necessary, not sufficient, for
  sole-active R7. New exclusions on the (N)/(1,9) leaf: mu=27 with Y singular at both cusp Z-points
  [IPWS via SP]; primitive in_N forms, including the FA/11 checkpoint [IPWS]. By SP, every row-8c
  pattern realised by exactly two ramified components with distinct points at infinity is excluded.
  Whether the (N)/(1,9) and j=2 leaves force separated or shared ends is unchecked.
* **R4 f=2** (inside R6/R7): e=3, f=2, smooth Y, mu>=11; unchanged; CN LC-k (AP) is a candidate filter.

## 3. New exact RED set (smallest instances are record minima, not certified minima)

* **Row 8c.** SP removes from every item below each realisation with exactly two ramified
  components and separated ends; which end pattern the leaves force is unchecked.
  (a) (N)/(1,9) j=2 leaf at mu>54. Pattern (1,2,3) at the +-6 region: (U0) K unknotted, W_k a solid
  torus; (Kc) R^+ collapses; (Kp) knotted with pinned data d=3: Lam=<(9,0),(1,3)>, F mu_K=(23,15), or
  d=2: Lam=<(18,0),(8,1)>, F mu_K=(16,11) (AP, unreviewed). Pattern (1,1,4): (U0) and (Kc) at d=1, d=4
  (the knotted Seifert case is excluded there, AP).
  (b) (N) leaf (3,7,4), AM-stuck sub-cell: minimal a_N+b_N over tau o F has in_N A=alpha m^a and
  in_N B=beta m^c, a,c>=2, neither dividing the other. Smallest: shape (a,c)=(2,3) (realised by the
  bb2 J=0 model), with deg A|L0>=2 or a_N>19 deg A|L0.
  (c) Marked nodal (N)/(1,9) o=3 attachment (peripheral action permits it).
  (d) j>=3, and row 8c beyond the (N)/(1,9) leaf.
  Removed: FA/11 (d) mu=27 singular-Y (SP review); the (N)-leaf checkpoint z=(0,3,1), p_N=19 (AM1),
  and z=(0,3,1) in the marked bb2 chart for every mate degree (joint mate, Luna).
* **R5(ii).** All-singular, H>=3 missing primes, non-special coprime end. Smallest: H=3, three
  singular quotient caps (g_i, e_i) with 2<=g_i<=e_i-1; the outer boundary has three cone points and
  need not be a lens space, so the H=2 L-space argument does not apply as written.
* **R6(a').** I>=2 SP1/SP3 at special infinity (smallest I=2 (4,6)); cable ends gcd(m',j)>1.
* **R6 depth>=2.** g=2 primitive end; per-piece inequality for level-1 subtrees.
* **R6(b).** Smallest: (i) special (4,10), I=1, a_2=17, B=10, e=5, mu=10 (transitive S_10 end classes
  with a 5-cycle meridian; (*) passes when rho(h)|M=1); (ii) generic-infinity (4,6), I=1, one (2,2e-1)
  cusp, e=5, mu=10 (audit H1). Then e=6..9 at generic (4,6), other I=1 types, I=2 (4,6).
* **R6(c).** Protected-rigid nonprimitive I>=2 as a class. Named instances: (4,14) s=7 family at
  generic a3, a3=0 and collision values; p=t^4+at^2+bt; any I>=3 member or I=2 member of another type.
* **R7.** (i) Multi-active, shared end or >=3 ramified components outside the tree contract.
  Smallest: bb2 support S3 = {(t^2,t^3+t), (t^2+t,t^3)}, both ends [0:1:0], pi_1 = Z^2, mu<=8 rho
  count not excluded by the order filter at m_i in {2,3,4}. S4 = {(t^3-t,t^2), (t^2,t^4-t^2)} has ends
  [1:0:0] and [0:1:0], so SP applies to it directly (coordinator reading; the application is
  unreviewed). (ii) Equal slope with EQUAL kappa (including the (E*) cases k=1, ee=5), and pairs
  with both components non-coprime; smallest (2,3) vs (2,3) at equal kappa. (iii) E=0 AM chains of
  length >=3; smallest (k,m,e)=(3,9,3), degrees (18,27). (iv) E=1 datum mu=6, m=2, H=S_3: Gamma_0 of
  type (2,2h+1), h = 1 mod 3 (AP); distinct-kappa partners fall under S= at T*'s scope, so the residue
  is the equal-kappa case of (ii) (composition not reviewed). (v) Sole-active supports outside
  Theorem K, the one-fibre and the generating cores (audit H3; any Y, any f, any type).
* **R4 f=2** (inside R6/R7): e=3, f=2, smooth Y, mu>=11.

## 4. Hard blockers: mechanisms tried and how each failed

**Row 8c.** FA/09-11 items 1-18 stand (linking, per-side Euler, source Bezout, LC, Q27, covers, deck/A1,
Fable (A)/(B), Morrow/Ramanujam, o-blind Bezout, NQ, orbit bound (L), cusp/nodal transport). New:
19. E1-face count (Luna control): the raw E1 parameter and the defect-free horizontal-zero counts fail.
20. P-only critical point at z=(0,3,1) (Luna control): an exact marked P is a submersion; retired.
21. AM elimination at v_N (AM1, IPWS): stops at the AM-stuck state. Lemma P, the twig relations,
    NQ (Q1)-(Q3) and P_E1^3 ~ Q_E1^2 are all compatible with it; the bb2 J=0 model realises (2,3).
    Source data plus target automorphisms cannot finish; J=const must enter again.
22. Two-level classification (U) (AP): the knotted case is pinned to one lattice/meridian at d=2,3;
    (U0) and (Kc) are untouched, and Seifert data alone cannot decide (counter-model V(13,2) u V(6,-1)).
23. Separated-end product (SP, IPWS): works; it fails only at a shared point at infinity (no
    Oka-Sakamoto) and with >=3 ramified components (induction unwritten).
**R5(ii) all-singular H>=3.** 1. Sigma filter (FAIL; repair COND, now moot). 2. One-prime solid-torus
Stein adjunction: needs one prime. 3. Smooth-cap adjunction (H=2 and H>=3 mixed): needs a smooth
cap. 4. Lens-space L-space filling (H=2 all singular): the cable matrix diag(g_i/a_i)-Pi v v^T is
positive on ker v^T for every H, but with three cone points the outer boundary is a Seifert space,
and it is an L-space only under extra conditions; no whole-boundary adapter is written for H>=3.
**R6(b) and H1.** FA/09 items 1-2, FA/10 item 3, FA/11 items 4-6 stand (Lemma W = (Lambda1) at I=1;
no cusp cutoff at (4,10); Python end-class enumeration infeasible). New: 7. GAP LowIndex on the
Wirtinger presentation of pi_1(S^3 \ C_{2,17}(T(2,5))) (bb4): 31 generators hit the index-3 wall;
the 4-generator reduction has a 651,951-letter relator. 8. The SI bounded end-cover exclusion
reaches mu<=8 only; the special (4,6) closure uses special infinity (audit H1).
**R6(c).** Instance pi_1 samples (ECS) only; no class argument. **R7 multi-active and sole-active.** FA/09-11 items 1-7 stand (fixed core, common fibre, cubic shear,
degree drop, corridor). New: 8. Meridian-order filter on S3/S4 (bb4, ECS): regular abelian rho forces
ord = m_i, which excludes neither support at m_i in {2,3,4}; m_i not pinned. 9. Tree corridor (IPWS):
needs whole-cluster generation in one frame, not automatic. 10. For sole-active supports, row 8c
gives o=1 only; w9r2 Step 3 fails at tau(X)=X (audit H3).
**R7 equal slope.** FA/10-11 items 1-6 stand. New: 7. (Gen)/S= (IPWS): needs distinct kappa; at equal
kappa deg h_w drops (10 in the (2,3)/(4,6) sample) and parallel parabolas remain a failing control.
8. mu=6 datum typing (AP): collapses to the equal-kappa case, no new filter.
**R7 E=0 chains.** 1. Theorem P: e=1 only. 2. Symmetric Henon ansatz: parity failure. 3. Mod-p
slices (bb4): unit ideals on slices of expected dimension -1, hence no information; the full
22-variable elimination times out without gauge fixing.

## 5. Six most promising next attacks (ranked by reach toward unrestricted JC2)

1. **Shared-end product theorem, plus the end-pattern check (duplicated).** Mechanism: SP's
   translation argument fails only at a common point p of L_inf. Blow up p (weighted by the two
   Puiseux types) and prove the local product at the resulting boundary divisor, using Theorem A's
   abelian local image; then induct on the number of ramified components. Cheap first step: decide
   whether the (N)/(1,9) leaf, the j=2 leaf and the nodal attachment force separated ends (then SP
   closes them now), and record the SP application to S4. Reach: row 8c (a)-(c), R7(i). Team:
   **Claude** (end check, S4); **connector / Sol / Astra** (shared-end product). Fresh Luna review.
2. **Row 8c AM-stuck sub-cell by the Jacobian at E3 (duplicated).** Mechanism: in the stuck state use
   (Q1)-(Q2) on L0 (a | d, c | d') with the E3-form dependence (weights (1,-5), J weight shift +4)
   to force a | c; first checkpoint (a,c)=(2,3), deg A|L0=2; reuse the joint-mate leading-u Jacobian
   descent (dd72e915). Team: **Claude**; **connector / Sol / Astra** duplicate via the Newton polygon
   of dP^dQ = du^df at E3 and N, plus the universality of the marked bb2 chart.
3. **R5(ii) all-singular H>=3.** Mechanism: extend the lens-space argument. Either show the resolved
   normalizer core's outer boundary is still an L-space (a small Seifert space; the L-space criterion
   used must be quote-checked), or replace it by the
   H-1 dimensional positive subspace against b2+ of a Stein filling after capping (Donaldson
   diagonalization on the closed negative-definite complement). First checkpoint: an explicit integral
   positive class orthogonal to the rank-one direction at H=3, with cap framing signs verified.
   Team: **connector / Astra** (L-space authors); **Claude** duplicate on the Donaldson route.
4. **R6(b)/H1 by a small presentation from braid monodromy.** Mechanism: replace the Wirtinger satellite
   by sirocco/ZvK on concrete (4,10) e=5 and generic (4,6) e=5 curves (few generators), then GAP
   LowIndex for transitive degree-10 classes with a 5-cycle meridian; in parallel try to prove
   rho(h)|M=1 at mu=2e, which would make (*) decisive. Team: **Claude** (Astra Low CAS, then proof).
5. **R7 sole-active and multi-active shared-end supports.** Mechanism: pin m_i, r_x, eps_x for S3
   from the connector fixed-core construction, rerun the order filter at that single value, and state
   R7(v) as a theorem target: one active component B with arbitrary inactive components, using
   Theorem K's product plus the tau(X)=X gap of w9r2. Team: **connector / Sol / Astra** (owners);
   **Claude** falsifier with an independent GAP oracle.
6. **R7 equal kappa (absorbs the mu=6 datum).** Mechanism: explicit ZvK at equal kappa, (2,3) vs a
   translate and (2,3) vs (4,6), testing whether the S= product survives when deg h_w drops (it held in
   one sample); if yes, prove (Gen) with the dropped degree; if no, build the mu=6, H=S_3 datum on the
   failing pair as a counterexample probe. Team: **Claude**; fresh Astra Low review.

Lower reach: row 8c (Kp) at d=3 (compute F mu_K from the actual Q~ transport against +-(23,15)) and a
review of bb4 two-level-u; the (3,9,3) chain elimination with x-, y'-, s-scale gauge fixed (Claude
CAS); (4,14) s=7 equisingularity along a3 (Astra Low); review of CN LC-k and its residue passports
(may cut R4 f=2); R6 depth>=2 per-piece inequality once row 8c moves.

## 6. Records owed, and non-claims

Frontier index: the bb4 r5ii line "corner-2 obstr excl 1587 IPWS" overstates it; its review passes only
the conditional implication "H2 + ed46542e s.3 => exclusion", now superseded. Graph
nodes owed: AM1 (a)-(c), SP, (TL)/(Gen)/S= (all IPWS). Route ledger: AM elimination stops at the stuck
state (bb2 J=0 model, (a,c)=(2,3)); Seifert-only two-level (U) insufficient; mod-p slices of negative
expected dimension carry no information. Reviews owed: bb4 two-level-u, bb4 mu6 typing, CN LC-k and
source-applications, the SP application to S4, the (N) repair. Non-claims: no status changes; AP/ECS
is evidence only; minima are record minima; S4 and mu=6 compositions are readings. JC2 remains OPEN.
