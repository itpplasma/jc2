# Coverage refresh b (23 September 2026): RED cells after bb1, w11 and connector rounds

Base: `main@7795f65c` (= origin/main at writing) plus the untracked `R/w11r3-*` packets on disk.
Predecessor: `08-coverage-refresh-20260923.md` (RED R4-R7). This file is a coverage record; it
changes no graph status. Promotions below repeat what a scoped review states, nothing more.
Key: IPWS = INDEPENDENT-PASS-WITH-SCOPE, AP = AUTHOR-PROOF, COND = CONDITIONAL, ECS =
EXACT-COMPUTATION-SCOPED, QC = QUOTED-CHECKED. `R/` = `research/coord-20260922/`,
`CN/` = `research/connector-20260923/`. JC2 remains OPEN.

## 1. What moved since FA/08 (reviewed items first)

| item | status | scope actually reviewed | file |
|---|---|---|---|
| R4 coprime irreducible: every residue degree is one (Theorem R) | IPWS | complete irreducible coprime C; R4 inside R6/R7 not covered | `CN/y-normalizer-constraints/review-opus/` |
| R5 cuspidal missing M (w8r2 Theorem G) | closed, premise empty | BGV Cor 11.4(1): every actual M_j is A1; GL 1987/1989 QC | frontier l.28-33, `literature-t3/gordon-luecke-1989-qc.md` |
| R5(ii) Lemma S + Cor H1: hM=1, t<=1 impossible | IPWS of a COND implication | needs row 8c (o=1, e\|k), Seifert pull-back rule (not QC), w8r3 s.2 (AP) | `R/bb1-r5ii-multiprime-singular/review-opus/` |
| R5(ii) edge (3,5) mu=10: L4, L5, L7 no edge rho | IPWS as ECS | only these presentations, type 5+1^5 | `R/w10r3-edge-mu10-meridian-enumeration/review-opus/` |
| R5(ii) edge (3,5) mu=10: L8, L9 no edge rho | IPWS as ECS | two named curves; census C1 (9 classes, pi_1=Z classes) unreviewed; L9 puiseux=True presentation defective, verdict survives | `R/w11r1-edge35-mu10-census-review/review-opus/` |
| R6(c) (4,10) two-cusp rigid member, pi_1=Z | IPWS | instance only; membership in R6(c) (nonshear(V)=0) unrun | `R/bb1-r6c-protected-rigid/review-opus/` |
| R7 Theorem S, Cor S, Cor S_k (steepest-slope product) | IPWS | Keller (K3) COND on (N) (all mutual points ordinary nodes) and common-coordinate coprime types | `R/bb1-r7-product-bypass/review-opus/` |
| R7 E=0 U1* Theorem P: e=1 forces (k,m)=(3,3) | IPWS | covers m prime, hence (10,15); AM chains e>=3 out of scope; Fatou quoted | `R/bb1-r7-u1star-uniform/review-opus/` |
| R7 multi-active: fixed core, saturated weighted core, collapsed active fibre, one-fibre core | IPWS (Luna) | generation / global invariance and existence of a common fibre OPEN | `CN/multi-active-*/`, `CN/one-fibre-active-core/` |
| row 8c (N) leaf: linking transfer, partner o_2=9, degree divisible by 27 | IPWS | (N) leaf only | `R/w10r3-row8c-source-linking-transfer/review-opus/` |
| row 8c (N) leaf: Q27, no partner piece of degree 27, any mu | IPWS | Y smooth, f=1, coprime (2,3) corner over C_2; (S=T) AP only | `R/bb1-r8c-linking-uniform/review-opus/` |
| R7 no-common-fibre census | FAIL | identity (*) false for a!=0; reviewer repair unreviewed | `R/bb1-r7-no-common-fibre-census/review-opus/` |

Unreviewed (AP/ECS), recorded as evidence only: `R/bb1-r6-sp-producers` (SP1, SP3, SP4 for every
I=1 source at any infinity type, clause match of two frozen reviews; needs a composition check);
`R/bb1-r6-depth-descent-bypass` (depth g -> g-1 is a reduction, not an exclusion);
`R/bb1-r5ii-nonedge-uniform` (Theorem F: survivors = families F1, F2; numeric route exhausted);
`R/bb1-r6b-edge-relation` (Stein trace cannot give B!=0: Y-side realization meets the bound with
equality); `R/bb1-r8c-graph-manifold-covers` ("S3 + JSJ-compatible cover => o=1" REFUTED by the
S3/O* counter-model; uniformly capped covers never close, AP); `R/bb1-r8c-bezout-size-dup` (Y-side
A1-fibration: o=1 under trivial base action; faithful action not excluded, model M);
`R/bb1-r5ii-edge-mu30` (meridian search infeasible at mu=30 by ~1e19); `R/bb1-cex-smallest-instances`
((4,6) p=t^4+4t pi_1=Z rechecked; w8r2 (10,15) build has extra double points);
`CN/local-cusp-ramification/` (e=(s+1)l, local degree (2s+1)l; excludes smooth (N)/(1,9) mu=27;
index-three singular surplus: single-prime e=3, f=1, mu=6 R5 case excluded at the ADM contract);
`R/w11r2-*` (source-Bezout: (1,9) mu=27 feasible as integers; Lemma U shape only; L4, L9 abelian
low-index signature); `R/w11r3-*` (cusp-orbit LC: smooth Y forces e=2a at simple cusps, the
smooth mu=27 survivor dies, 30 lens-link survivors need singular Y of orders 2 and 11; oracle
refutes the c-free LC formula at (6,3), (8,4); reviews in progress, no review.md yet).

## 2. Refreshed status of every open cell

* **R4.** Coprime irreducible part CLOSED [IPWS]. Remaining R4 lives only inside R6 (special
  infinity) and R7 (reducible C). Index-three bound (Luna IPWS): e=3 forces f<=2, f=2 forces
  smooth Y and mu>=11. No separate R4 cell is carried below; it is a clause of R6/R7.
* **R5(i)/cuspidal M.** Closed (zero loss forces smooth Y; cuspidal-M premise empty).
* **R5(ii) hM=1** (Y singular, positive loss). t=2 excluded COND (w9r1); t<=1 excluded COND by
  Cor H1 [IPWS implication]. The cell is therefore **conditional on row 8c** (plus the Seifert
  pull-back QC and w8r3 s.2). Unconditionally: the edge tuples (2,2,3,1,3,4,3,6) and
  (1,5,4,1,3,4,6,12) are excluded AP on inherited ECS; (3,3,4,2,3,5,5,10) at mu=10 is excluded on
  L4, L5, L7, L8, L9 [IPWS-ECS] and on L1-L3, L6 by pi_1=Z (census C1, AP); the fourth edge tuple
  (1,13,6,2,3,5,15,30) is undecided; the non-edge families F1, F2 are infinite and undecided.
* **R5(ii) hM>=2.** Lemma S gives the hM=2 data (H2, IPWS restatement); 1587 arithmetic survivors
  (reproduced by the reviewer). Blocked where P2's annulus-sphere argument meets the cable handle.
* **R6(a').** End clauses at all depth IPWS (CAP-SI audit, Lemma A' for gcd(m',j)=1). SP1/SP3
  producers: I=1 at every infinity type AP (bb1), needs a composition check; I>=2 at special
  infinity OPEN (needs the Seifert-piece centre in Theorem R). Cable ends gcd(m',j)>1 OPEN.
* **R6 depth>=2.** OPEN. Descent to depth g-1 is a reduction (AP); the per-piece inequality
  w_j+1 > 2tau(K_j) at g=2 is missing, and row 8c is imported at each level.
* **R6(b).** OPEN. The Stein-trace mechanism is shown insufficient (AP): the missing input couples
  the degree-mu map to Y (budget (B), finite branch data), not a property of Y or the end.
* **R6(c).** OPEN. (4,10) two-cusp member excluded [IPWS, instance]; (4,6) p=t^4+4t has pi_1=Z
  [ECS twice]. Next rigid members: the s=7 two-cusp family and p=t^4+at^2+bt.
* **R7.** R_k sector CLOSED (Theorem K). E=1 separated at infinity closed (FA/08). Product sector
  closed under (N) + common-coordinate coprime types (Theorem S, IPWS; Keller use COND). E=0
  joint reflection: all e=1 members dead, (10,15) excluded [IPWS]. Open: multi-active supports
  without a common fibre or generating core; mutual points that are not ordinary nodes, equal
  type with equal kappa, mixed types; E=0 AM chains of length >=3; E=1 datum mu=6, H=S_3.
* **Row 8c** (central fibre degree o=1, e_j | k_j). OPEN. It is now the gate for R5(ii) hM=1
  (via Cor H1), R6 depth>=2 and the sole-active R7 sector. On the (N) leaf with partner (1,9),
  degree 27 is excluded for every mu [IPWS, Y smooth over C_2]; so the leaf needs mu>=54, or a
  singular Y at the cusp Z-points (w11r3 lens survivors, AP), which is R5 territory.

## 3. New exact RED set (smallest undecided instances are the smallest in the records, not certified minima)

* **Row 8c** (shared gate). Smallest: the w9r3 (N) leaf ((2,3)|(2,3), e=3, o=3, c=4) with partner
  (1,9) at partner degree 54 (j=2, mu>=54; seven degree patterns from the Euler count), and the
  mu=27 lens-link configurations with Y singular at both cusp Z-points (|H_1| = 2 and 11, w11r3 AP).
* **R5(ii) hM=1** (COND-closed modulo row 8c). Unconditionally undecided: edge tuple
  (A,g,D,|x|,r,s,e,mu) = (1,13,6,2,3,5,15,30); non-edge families F1, F2, smallest listed member
  (1,6,5,1,3,5,7,15) of the explicit family (1,g,g-1,1,3,g-1,g+1,3g-3), g>=6, g!=1 mod 3.
* **R5(ii) hM>=2.** Smallest of 1587 survivors: (t=0, a_1=1, a_2=4, g=2, L0=5, e_1=9, e_2=1).
* **R6(a')** I>=2 SP1/SP3 at special infinity; cable ends gcd(m',j)>1. Smallest: I=2 (4,6) class.
* **R6 depth>=2.** Smallest: g=2 primitive end; per-piece inequality for level-1 subtrees.
* **R6(b).** B!=0 edge relation n = e S_edge/(B S_edge - m e). Smallest: I=1 (4,6).
* **R6(c).** Protected-rigid nonprimitive I>=2. Smallest: the s=7 two-cusp (4,14) family; p=t^4+at^2+bt.
* **R7.** (i) multi-active supports without a common fibre / generating core (connector);
  (ii) mutual points not ordinary nodes, equal type and equal kappa, mixed types; (iii) E=0 AM
  chains of length >=3, smallest (k,m,e) = (3,9,3), degrees (18,27); (iv) E=1 shared-infinity
  datum mu=6, m=2, H=S_3, meridian types 2 1^4 and 2 1^4.
* **Records** (no new mathematics): section 6.

Removed since FA/08: standalone R4, R5 cuspidal M, (10,15) E=0, (N)/(1,9) degree-27 partner.

## 4. Hard blockers: mechanisms tried and how each failed

**Row 8c (o=1, e_j | k_j).**
1. Source linking transfer (w10r3, IPWS): kills the (N) leaf only below mu=27; says nothing uniform.
2. Linking positivity (w11r1, AP): summed sign only; no componentwise upper bound on windings.
3. Per-side 4D Euler identity (w11r1, AP): every term vanishes on product collars (Z); no content.
4. Source-Bezout size (w11r2, AP+ECS): (1,9) at mu=27 is feasible as an integer system.
5. Local cusp analytic cost (CN, AP) and cusp-orbit LC (w11r3, AP): kill smooth-Y mu=27, push the
   survivor into singular Y (R5); LC is only necessary, realizability of (18,1^4) on 22 points open.
6. Q27 Seifert degree lemma (bb1, IPWS): j=1 only; j>=2 needs outer tori control and the S3
   exceptional-fibre bound (receipt missing).
7. Graph-manifold cover combinatorics (bb1, AP): "S3 + JSJ-compatible => o=1" REFUTED by S3/O*;
   3D covering data alone cannot decide, so a proof must use "every C_i in D", the 4D identity or (B).
8. Central deck transformation / Y-side A1-fibration (w10r1, w10r2, bb1): o=1 under trivial base
   action; faithful action survives model M, which fails only at a tau-invariant Keller pair.
9. Fable consultation (`R/fable-row8c/advice.md`, author reading): every (d,o) compatible with the
   boundary lattices occurs in covers; no 3-manifold obstruction exists; retire that search.

**R5(ii) uniform bound (edge and non-edge).**
1. Meridian enumeration (w10r3, w11r1): closes mu=10; infeasible at mu=30 by ~1e19 (bb1).
2. Omitted-node Lemma U (w11r2, AP): shape only; numerics consistent with Sigma in every count.
3. Numeric lens + B3 + Lemma C + Sigma (bb1 Theorem F, AP): exhausted, F1/F2 infinite.
4. Per-corner lens slope Lemma S (bb1, IPWS implication): closes hM=1 t<=1 but only through row 8c.
5. Stein trace at hM=2 (P2 annulus-sphere): blocked by the cable handle along K_cap,1.
**R6(b) and R6 depth>=2.**
1. Stein trace with special-infinity corner data (bb1, AP): refuted as closing; Y-side model meets
   n+e <= 2tau(K_cap)-1 with equality and matches the nine-sheet control.
2. Depth descent (bb1, AP): a reduction; per-piece Euler equation of the filled C_1-lift missing.

**R7 multi-active without a common fibre.**
1. Fixed core, saturated weighted core, collapsed fibre, one-fibre core (CN, IPWS): need generation
   or a collapsed fibre; neither is produced for general supports.
2. No-common-fibre census (bb1): FAILED review (wrong identity; linear coordinates only).
3. Product bypass Theorem S (bb1, IPWS): needs (N). 4. Sole-active Stein trace (w9r2): row 8c.
**R7 E=0 U1*.** Theorem P closes e=1 (IPWS); for e>=3 g(x,0) is a Henon-type orbit coordinate.

## 5. Six most promising next attacks (ranked by reach toward unrestricted JC2)

1. **Row 8c via the global cusp-monodromy product (Fable (B)) + plumbing chain (Fable (A)).**
   Mechanism: on O_c = {P^s = c Q^r}, rho(h_1) = prod over O_c n D of Keller meridian conjugates
   (rs of them on C_1), glued to the w11r3 local cusp-orbit factors gamma_p; on the source side
   o_j = det of the Hirzebruch-Jung chain from Mbar_j to its node, confined by Morrow/Ramanujam.
   First checkpoint: the (N)/(1,9) leaf at mu=54 (Q27 extended to j=2 as the control). Team:
   **Claude** (row 8c owner). Row 8c gates R5(ii) hM=1, R6 depth>=2 and sole-active R7.
2. **Row 8c by a different mechanism (duplication licensed: >=2 refuted routes).** Mechanism:
   exclude the faithful base action of the deck transformation tau on the Y-side A1-fibration
   using target data only: a tau-invariant Keller pair on X = A2_(b,t), the coprime branch curve B
   and budget (B) (the one datum model M fails). Team: **connector / Sol / Astra**. Fresh Luna
   review; if both 1 and 2 succeed keep the stronger scope.
3. **R5(ii) unconditional, via the Z_g-equivariant local germ.** Mechanism: show no finite germ
   phi:(C^2,0)->(C^2,0) invariant under (u,c)->(eps u, eps^-e c) has critical locus {u=0} of index
   e=g+|x| and degree g(e+c_s) with a singular discriminant branch (Theorem F gap), by the weighted
   Hamiltonian image and DVR-norm technique of `CN/local-cusp-ramification`. This closes hM=1
   (edge and non-edge, including mu=30) without row 8c. Team: **connector / Astra** (author of the
   technique), with Claude supplying the F1/F2 tuples and a CAS oracle; duplication allowed.
4. **R7 multi-active generation producer.** Mechanism: global invariance of the reviewed fixed
   core (orbit transport at index >=1+u) to produce generating cores for active supports without
   a common fibre; feed the saturated weighted-core budget. Team: **connector / Sol / Astra**
   (owner). Claude: an exact counterexample search over small two-active supports (mu<=8) with an
   independent behavioural oracle, replacing the failed census (free-a system, all automorphisms
   of bounded degree, not only affine-linear coordinates).
5. **R7 product sector beyond (N).** Mechanism: extend Theorem S to non-transverse mutual contacts
   (the reviewer's i=2 cusp example already gives a product) by a local product criterion plus an
   equisingular deformation that stays in the stratum, then check whether the actual residual
   data (E=1 mu=6 H=S_3) meet the extended hypothesis. Team: **Claude** (licensed duplication on
   R7 no-common-fibre supports; distinct mechanism from 4).
6. **R6(b), R6(a') I>=2 and R6 depth>=2 through budget (B).** Mechanism: couple the degree-mu map
   to Y at special infinity (budget (B) plus finite branch data, the input bb1 shows the Stein
   trace lacks) and replace the knot-group centre in Theorem R by the Seifert-piece centre for
   I>=2; at depth 2, prove the per-piece Euler equation of the filled C_1-lift. Team: **Claude**,
   with an Astra Low CAS sweep of the I=1/I=2 (4,6) data.

Lower reach: E=0 chain (3,9,3), pi_1 of the (18,27) class (Claude CAS); R5(ii) hM=2 by a cabling
cobordism in P_1 (after 3); R6(c) s=7 family pi_1 (Astra Low).

## 6. Records owed, and non-claims

Coordinator nodes: Q27, Cor H1 (COND), Theorem S (+K3 COND), Theorem P, (4,10) instance, mu=10
edge curves. Reviews: bb1-r6-sp-producers (composition), census C1 and L4 (puiseux=False rerun),
w11r3 packets (in progress, untracked), `CN/local-cusp-ramification` (Luna), w8r3 s.2. QC receipts:
Seifert classification of S3, Seifert pull-back rule, Fatou. Non-claims: no graph status changes
here; "COND-closed" = IPWS implication with open premise (row 8c); AP/ECS items are evidence only;
smallest instances are record minima. Unrestricted JC2 remains OPEN.
