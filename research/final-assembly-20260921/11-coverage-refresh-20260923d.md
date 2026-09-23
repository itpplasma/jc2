# Coverage refresh d (23 September 2026): RED cells after bb3 and the connector row-8c round

Base: `main@7d6dc351` (= origin/main at writing). Predecessor: `10-coverage-refresh-20260923c.md`.
This file is a coverage record. It changes no graph status and promotes only what a scoped review
states. Key: IPWS = INDEPENDENT-PASS-WITH-SCOPE, AP = AUTHOR-PROOF, COND = CONDITIONAL, ECS =
EXACT-COMPUTATION-SCOPED. `R/` = `research/coord-20260922/`, `AU/` = `research/autonomous-20260923/`.
Inputs: FA/08, FA/10, the bb3 packets `R/bb3-*`, the w11r* packets (already absorbed in FA/10) and
commits `35209b2a..origin/main` (282a1d9e, ed46542e, cfc6e091, 42bdf64d). JC2 remains OPEN.

## 1. What moved since FA/10 (reviewed items first)

| item | status | scope actually reviewed | file |
|---|---|---|---|
| R5(ii) hM=1 one-prime solid-torus sector, t<=1 | IPWS (Luna) | actual source, coprime non-special T(r,s) end, residue degree one, one missing prime M=A1, singular normalizer, all D>=2 and degrees; all-degree trace reduction and two Stein contradictions (RP^3 fillings). Includes F1, F2, the edge (1,13,6,2,3,5,15,30) and the mu=10 tuple | `AU/r5-positive-loss-max/review-luna/` |
| row 8c: Fable (B), (O), (J2) | IPWS | (B) for any finite etale cover of A2-D with the big-circle hypothesis; (O) cycle type under L2 centrality; the inequality needs transverse nu, f_j=1 and w10r3 rs=6, L=9. j=2 leaf cut to 2 patterns | `R/bb3-r8c-B-review/review.md` |
| row 8c: orbit bound (L), and (C) at mu=54 | IPWS | single-piece W_k beyond an outer torus; both j=2 patterns excluded at mu=54 only | `R/bb3-r8c-B-orbit-bound/review-opus/` |
| row 8c: Theorem NQ (Keller leading forms) | IPWS | (N) leaf (o,k,c)=(3,7,4), twig Mbar-E1-E2-E3-N; excludes z=z'=0, i.e. (p_N,q_N)=(6,9), and every case where both branches of (Q3) fail. Rests on the bb2 structure lemma (AP, reconstructed by the reviewer) | `R/bb3-r8c-keller-leading-forms/review-opus/` |
| row 8c: marked cusp cycle transport | PASS-WITH-SCOPE (Luna) | restricted monodromy transport; the marked cuspidal (N)/(1,9) o=3 attachment is excluded | `AU/row8c-missing-cycle-transport-low/review-luna/` |
| row 8c: nodal peripheral action | PASS-WITH-SCOPE (Luna) | isolated nodal global (2,3) component: h=lambda*m^4 acts as the meridian 3-cycle; permits the marked nodal o=3 value, no Keller realization | `AU/row8c-nodal-same-cycle-low/review-luna/` |
| row 8c: cusp-only curve-cover inference | RETIRED route (Luna PASS of control) | (u,v)->(u^e,v) loses e sheets at a smooth crossing; the complete-divisor product of bb2 s.2 is unaffected | `AU/row8c-fable-b-route-control-low/review-luna/` |
| R6(b): Lemma W at every type | IPWS | at I=1, Lemma W = SI-bridge-B (Lambda1), no new filter; chirality pinned (complex-oriented ledger); (4,10) I=1 decided for e<=4 | `R/bb3-r6b-lemma-w-all-types/review-opus/` |
| R7 equal-slope sector | IPWS for Lemma E, Lemma G/Cor G, (R) as a reduction | (N) statement holds but its written proof has a gap (invariant lost after an integral-slope shear); reviewer repair for all of Aut(C^2) is unreviewed; S= OPEN | `R/bb3-r7-equal-slope-sector/review-opus/` |
| R7 excess-one S1, S3, G3, L3 | IPWS | S3 (m_i>=2); S3 (m_i=1) after citation repair to Orevkov 5.2; not load-bearing for Theorem P or T* | `R/bb3-s1s3-excess-one-review/` |
| R5(ii) (3,5) mu=10: L5, L7, L8 edge rho | IPWS-ECS | zero transitive nonabelian edge homomorphisms on the puiseux=False presentations; now moot (t<=1 closure) | `R/bb3-r5ii-l5-l7-rerun/review-opus/` |
| R5(ii) hM=2 repaired filter arithmetic | CONFIRMED (independent re-implementation) | 1519 survivors, 68 out, smallest mu=20; the filter itself stays COND (H2/Lemma S on row 8c, and the M=e1+e2 form of Sigma unproved) | `R/bb3-r5ii-hm2-repair-review/` |

Unreviewed (AP/ECS), evidence only: `R/bb3-r5ii-f1f2-global` (tuple (1,6,5,1,3,5,7,15) excluded by
an independent mechanism, AP; superseded at cell level by ed46542e); `R/bb3-r7-cex-search-finish`
(no progress: at b=0 S1/S2 have only the trivial common fibre at the degenerate coordinate change,
S3/S4 none; at g2=0 and under generic cubic shear no support has one (unit ideals, ECS); pi_1 only
for S3, and the meridian cycle-type filter of budget (B) was not applied to the mu<=8 rho count);
`R/bb3-r7-e0-chain-3-9-3` (the symmetric Henon ansatz for the (3,9,3) chain cannot meet Lemma R's
root pattern, ECS parity check; general existence OPEN).

## 2. Refreshed status of every open cell

* **R4.** Only inside R6/R7. Coprime irreducible part CLOSED [IPWS]. The f=2 cell (e=3, smooth
  Y, mu>=11) stays OPEN; the geometry-only collapse adapter is refuted by a reviewed control.
* **R5(ii) hM=1.** t<=1 CLOSED unconditionally [Luna IPWS], which removes the whole unconditional
  residue of FA/10 (edge, F1, F2, mu=10 tuple). t=2 is COND-closed modulo row 8c (Cor H1). An
  independent test is registered: discharge the row-8c premise at the complete coprime end by
  reviewed Theorem R's central-fibre identity.
* **R5(ii) hM>=2.** 1587 classes unconditionally. The repaired Sigma filter (arithmetic confirmed,
  premises COND on row 8c and on the hM=2 form of Sigma) would leave 1519. The one-prime Stein
  mechanism of ed46542e does not yet cover several missing primes.
* **R6(a').** I=1 CLOSED at every infinity type for the SP1/SP3/SP4 clause [IPWS]. Open: I>=2
  SP1/SP3 at special infinity; cable ends with gcd(m',j)>1.
* **R6 depth>=2.** OPEN, unchanged: descent is a reduction; per-piece inequality at g=2 missing.
* **R6(b).** (4,6) I=1 CLOSED [Luna IPWS]. (4,10) I=1 decided for e<=4 [IPWS]; at I=1 Lemma W
  adds nothing beyond (Lambda1). Open: (4,10) I=1 e>=5, all other types, I>=2.
* **R6(c).** (4,10) instance IPWS. (4,14) s=7 family: pi_1=Z at three samples (ECS, unreviewed).
* **R7.** Closed sectors unchanged from FA/10 (R_k, E=1 separated at infinity, Theorem S under (N),
  Theorem P at e=1 and (10,15), attached-collapse corridor, T* sector (D)). The S1/S3 inputs of
  T* and Theorem P are now IPWS. Equal-slope pairs: Lemma E/G reduce S= to generation (Gen).
* **Row 8c** (o=1, e_j | k_j). OPEN; the gate for R5(ii) hM=1 t=2, R6 depth>=2, sole-active R7
  and (via Lemma S) the hM=2 filter. On the (N)/(1,9) leaf: degree 27 excluded [IPWS]; smooth-Y
  mu=27 excluded; marked cuspidal o=3 attachment excluded [Luna]; j=2 excluded at mu=54 [IPWS];
  extremal (N)-leaf sub-cell z=z'=0 excluded [IPWS]. The nodal o=3 action is locally permitted.

## 3. New exact RED set (smallest instances are record minima, not certified minima)

* **Row 8c** (shared gate). (a) (N)/(1,9) j=2 leaf at mu>54: pattern (1,1,4) needs multi-piece
  W_k at both d=1 and d=4; pattern (1,2,3) needs multi-piece W_k at d=3 (orbit-bound review s.4).
  (b) the (N) leaf (o,k,c)=(3,7,4) with horizontal twig zeros (H_P.E_i != 0): smallest recorded
  z=(0,3,1), p_N=19, p_3=5, P|L0 of degree 1, N-leading forms forced dependent. (c) the marked
  nodal (N)/(1,9) o=3 attachment (peripheral action permits it). (d) mu=27 with Y singular at both
  cusp Z-points (|H_1| = 2 and 11). (e) j>=3 and row 8c beyond the (N)/(1,9) leaf.
* **R5(ii) hM=1.** Only t=2, COND-closed modulo row 8c; no unconditional instance remains outside it.
* **R5(ii) hM>=2.** Smallest class surviving the repaired bound (COND): mu=20,
  (t,a1,a2,g,L0,e1,e2,r,s) = (0,5,4,4,9,7,2,4,5) and its mirror (0,7,2,4,9,5,4,4,5).
* **R6(a').** I>=2 SP1/SP3 at special infinity (smallest: I=2 (4,6)); cable ends gcd(m',j)>1.
* **R6 depth>=2.** g=2 primitive end; per-piece inequality for level-1 subtrees.
* **R6(b).** Smallest: (4,10), I=1, a_2=17, B=10, e=5, mu=10 (the e=5 transitive S_10 end classes
  with a 5-cycle meridian; (*) passes when rho(h)|M=1). Then other I=1 special-infinity types
  (mu=2e, one (2,2e-1) cusp) and I=2 (4,6).
* **R6(c).** (4,14) s=7 family at generic a3, a3=0 and collision values; p=t^4+at^2+bt.
* **R7.** (i) multi-active supports outside the corridor: smallest undecided are bb2 supports S3
  (pi_1 known; mu<=8 rho count lacks the meridian cycle-type filter) and S4 (pi_1 not computed).
  (ii) equal-slope (N)-pairs: S= under (E*), and equal slope with e*<=max(0,lambda-1) untouched;
  smallest (2,3) vs (4,6) at equal slope, or same type with equal kappa. (iii) E=0 AM chains of
  length >=3, smallest (k,m,e)=(3,9,3), degrees (18,27); symmetric ansatz dead, general open.
  (iv) E=1 datum mu=6, m=2, H=S_3: which types and kappa it realizes is unchecked.
* **R4 f=2** (inside R6/R7): e=3, f=2, smooth Y, mu>=11.

Removed since FA/10: all unconditional R5(ii) hM=1 t<=1 residue (edge (1,13,6,2,3,5,15,30), F1
from (1,6,5,1,3,5,7,15), F2, mu=10 tuple (3,3,4,2,3,5,5,10)); row 8c j=2 at mu=54; the extremal
(N)-leaf sub-cell; the marked cuspidal o=3 attachment; (4,10) I=1 e<=4.

## 4. Hard blockers: mechanisms tried and how each failed

**Row 8c.** FA/09 s.4 items 1-9 and FA/10 items 10-13 stand (linking transfer, linking positivity,
per-side Euler, source Bezout, local cusp cost and LC, Q27, graph-manifold covers, deck/A1
fibration, Fable consultation, Morrow/Ramanujam model, plumbing (A), Fable (B) at j=2, o-blind
Bezout). New:
14. Keller leading forms at N (NQ, IPWS): kills z=z'=0 twice; fails once horizontal twig zeros
    raise p_N+q_N>15, where the N-leading forms are forced dependent (P^3=Q^2-type control).
15. (B)-orbit bound (L) (IPWS): kills single-piece W_k (mu=54); for multi-piece W_k the deeper
    solid tori add exceptional fibres of unknown order |lambda_U.h~_1|. Pure Seifert topology cannot
    finish: S3 = V(13,2) u V(6,-1) realizes Steps 1-4 of (B)/(O)/(J2).
16. Marked cusp cycle transport (Luna): works for the cuspidal attachment only.
17. Nodal peripheral action (Luna): h acts as the meridian 3-cycle, so peripheral data permit o=3
    at a node; ledger-recorded, no obstruction.
18. Cusp-only curve-cover product (Fable (B) reading): retired by an etale control; the product
    must include every cross-component puncture.
**R5(ii) hM>=2.** FA/09 items 1-5 and FA/10 item 7 (Sigma filter FAIL, repair COND) stand. New:
8. One-prime solid-torus Stein adjunction (ed46542e, Luna): closes t<=1 at hM=1; with two missing
   primes its hypothesis "exactly one missing prime" fails; no multi-prime version is written.
9. Lemma Z / two-fibre Seifert H_1 (bb3 f1f2, AP): one tuple, no family closed form; moot at hM=1.
**R6(b) and R6 depth>=2.** FA/09 items 1-2 and FA/10 item 3 stand. New:
4. Lemma W at every type (IPWS): identical to (Lambda1) at I=1, so no new filter.
5. Luna cusp cutoff: no (4,10) analogue, since real (2,9), (2,11), (2,13) special curves exist.
6. Brute-force S_10 end-class enumeration in Python: infeasible at e=5; needs GAP LowIndex or a
   proof that rho(h)|M=1 at mu=2e (observed on every class so far, not proved).
**R7 multi-active.** FA/09 items 1-4 and FA/10 items 5-6 stand. New: 7. cubic-shear and
degree-drop common-fibre search (bb3, ECS): no nontrivial fibre on any support; the pi_1 stage
stops at S3 without the cycle-type filter.
**R7 non-(N) / equal slope.** FA/10 items 1-3 stand. New: 4. separating slopes by translations
and shears: retired at non-integral equal slope ((N), statement holds, proof repaired but
unreviewed). 5. Lemma E translation perturbation: keeps deg h_w only when e* > max(0,lambda-1).
6. Satellite route to S=: needs (Gen), C-meridians along dN generating G_C; tube containment near
the vertex of K' unchecked.
**R7 E=0 chains.** 1. Theorem P: e=1 only. 2. Symmetric Henon ansatz at (3,9,3): parity failure.

## 5. Six most promising next attacks (ranked by reach toward unrestricted JC2)

1. **Row 8c, non-extremal (N) leaf by an Abhyankar-Moh-type reduction (duplicated).** Mechanism:
   NQ leaves only realizations with horizontal twig zeros, where the N-leading forms are dependent.
   Run an AM-type elimination over E1 u E2 u E3: when the N-leading forms are dependent, subtract
   the matching polynomial in the other component to lower (p_N,p_3), tracking the E1-germ of P|L0,
   until the extremal case (excluded) or a smaller leaf occurs. First checkpoint z=(0,3,1), p_N=19, p_3=5, deg P|L0=1. Team: **Claude** (author of NQ)
   and, as a duplicate with a distinct mechanism (Newton polygon of the Jacobian at E3 via
   dP^dQ = du^df), **connector / Sol / Astra**. Fresh cross-team review.
2. **Row 8c, j=2 leaf at mu>54 by the two-level classification (U).** Mechanism: classify P_1
   pieces with several T-lifts, filling the extra lifts from the swapped P_2-side list of (L);
   start with (1,2,3), which needs one multi-piece region (d=3), then (1,1,4). The Seifert
   counter-model forces use of the 4D identity or the Keller map, not Seifert data alone. Then
   state the j>=3 step uniformly. Team: **Claude** (owner of (B)/(O)/(L)).
3. **R5(ii) hM=1 t=2 without row 8c.** Mechanism: the registered composition test, using
   Theorem R's global central-fibre identity at the complete coprime end to discharge the row-8c
   premise of Cor H1, then reconstructing the cable trace and the positive-braid tau input of the
   conditional T2 argument. Closing it removes R5(ii) hM=1 completely. Team: **connector / Astra**
   (Theorem R authors); **Claude** supplies the Cor H1 dependency slice.
4. **R5(ii) hM>=2 by a multi-prime Stein adjunction.** Mechanism: extend the one-prime solid-torus
   argument of ed46542e: at one singular and one smooth missing prime rebuild the simultaneous
   marked trace and test whether the smooth cap is an essential unknot sphere with n+|c1|=0
   (registered hM=2 t=0 test). First checkpoint: the mu=20 pair (0,5,4,4,9,7,2,4,5). Team:
   **connector / Astra** for the adjunction; **Claude** as duplicate on the COND premises of the
   repaired Sigma filter (hM=2 form of Sigma), which would cut the list to 1519 once row 8c falls.
5. **R7 multi-active beyond the corridor.** Mechanism: the registered tree-corridor extension
   (rooted tree of active components, each parent's meridian reused in its own normal tube, each
   branch factor charged once), plus orbit transport of the fixed core at index >=1+u. Team:
   **connector / Sol / Astra** (owner). **Claude**: finish the falsifier on S3 (apply the meridian
   cycle-type filter of budget (B) to the mu<=8 rho count) and compute pi_1 for S4, with an
   independent GAP oracle.
6. **R7 equal-slope sector: S= via (Gen) and the mu=6 datum.** Mechanism: first the cheap
   falsifier, deciding which types and kappa the E=1 mu=6 datum realizes (if (B1) and the Euler
   count force distinct kappa, only S= remains); then prove (Gen), surjectivity of
   pi_1(dN \ C) -> pi_1(C^2 \ (C u K')), with uniform tube containment near the vertex of K'.
   Team: **Claude**; **Astra Low** fresh review of the reviewer's (N) repair.

Lower reach: (4,10) I=1 e=5 end classes by GAP LowIndex, and a proof that rho(h)|M=1 at mu=2e
(Astra Low CAS, then Claude); nodal o=3 attachment by combining NQ leading forms with the nodal
transport (connector); (4,14) s=7 equisingularity along a3 (Astra Low); non-symmetric Henon search
for the (3,9,3) chain (Claude CAS); R6 depth 2 per-piece inequality after attack 2.

## 6. Records owed, and non-claims

Coordinator nodes: t<=1 closure already recorded (ed46542e); bb3 IPWS items above (NQ, (B)/(O)/
(J2), (L) with (C) at mu=54, Lemma W at I=1, Lemma E/G, S1/S3/G3/L3) need graph nodes; the S3
m_i=1 citation repair (Orevkov 5.2) needs a text edit. Route ledger: (N) proof gap after an
integral-slope shear; Seifert counter-model V(13,2) u V(6,-1) for the j=2 survivors; Lemma W
equals (Lambda1) at I=1; symmetric Henon ansatz at (3,9,3). Reviews owed: bb2 structure lemma
(AP, used by NQ), the (N) repair, the bb1 s.1 presentation used by (L), (4,14) family.
Non-claims: no graph status changes here; AP/ECS items are evidence only; smallest instances are
record minima; the hM=2 mu=20 pair is conditional. Unrestricted JC2 remains OPEN.
