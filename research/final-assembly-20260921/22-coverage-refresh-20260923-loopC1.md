# Coverage refresh 22 (23 September 2026, loop C1): RED cells after the bn1 blitz and the post-B3 reviews

Base: `main@0f1161d3` (= origin/main at writing). Predecessor: `21-coverage-refresh-20260923-loopB3.md` (base
746eb72e). This file supersedes FA/08-21 as the current map. It is a coverage record: it changes no graph status and
promotes only what a scoped review states. Key: IPWS = INDEPENDENT-PASS-WITH-SCOPE, AP = AUTHOR-PROOF, ECS =
EXACT-COMPUTATION-SCOPED, `R/` = `research/coord-20260922/`, `A/` = `research/autonomous-20260923/`, `C/` =
`research/connector-20260923/`. Inputs: FA/21; the nine bn1 packets `R/bn1-*` (one review:
`R/bn1-chart-2k3k-uniform-lemma/review-opus/`); `R/dig/crosswalk.md`; `R/cr1-synthesis.md`; the w11r* packets and
`C/` (both unchanged since FA/21); the parallel commits 18ce45e3..0f1161d3 (edefa694 stray bb8/bl4 packets and
G44 shape-search state, f715fb09, ef5437ca, a6901027, 074c1916). JC2 remains OPEN.

## 1. What moved since FA/21 (reviewed items first)

| item | status | scope actually reviewed | file |
|---|---|---|---|
| (4,14) small-gcd actual source | Luna IPWS (C_20260923_R6_414_SMALL_GCD_ACTUAL_SOURCE_EXCLUSION) | complete irreducible (4,14), I=1, every allowed odd j, every e with G=gcd(e,17-j)<=2, incl. B=0 endpoint j=17,e=2 (fibre-cap star + companion degree/parity). **C414 s.4 is no longer needed for G<=2.** G>=3, I>=2, other types OPEN | `A/r6-414-glemma-source-low/` |
| Second leading integral | Luna IPWS (C_20260923_ROW8C_SECOND_LEADING_INTEGRAL_OBSTRUCTION) | every inverse t(Z,B) coefficient obeys a primitive test under the full original identity; first-free r=6, a=B^6(B-1)^4: 3h'(0)=h(0), excludes h=-2B at all later layers and mate degrees. An E/M-preserving corrected h passes | `A/row8c-second-leading-integral-low/` |
| Original lower-edge filter | Luna IPWS (C_20260923_ROW8C_ORIGINAL_LOWER_EDGE_DENOMINATOR_FILTER) | conditional: a genuine edge eta=(-a,b), b>3a, with aligned starts (6g,2g)/(9g,3g) forces t=(b-a)/(b-3a) in Z and g\|t; eta=(-1,4) impossible for g>=4. TD/T does not force the edge or the starts | `A/common-chart-lower-power-pole-low/` |
| Thm C1 (2k,3k) leading layer | Opus IPWS as a pure polynomial lemma; excludes no cell | tops S^2,S^3, J=cx, S not a proper power: layer 1 leaves (T2),(T3),(X1),(X2). G44 is (T2) and passes. **The unrestricted lemma "S~x^k or k=1" is FALSE** (quadratic-field pair, S=x^3y^8); only e=0 can stay open | `R/bn1-chart-2k3k-uniform-lemma/` |
| d=24 cell list (bn1) | AP composition of reviewed pieces + ECS (two table transcriptions, superset oracle, d<=22 regression); unreviewed | exact common chart d=24, g=12: only G=42 A0=(12,30), G=45 A0=(12,33), G=48 A0=(12,36) (five chains). Per-cell E1 return OPEN for all three | `R/bn1-chart-d24-cell-list-pole-return/` |
| Admission, mechanism (a) (bn1) | AP (Lemma L1, Cor 2) + ECS on c3 (two routes) | A1 components of F^-1(T) map isomorphically onto a smooth-branched A1 normalization; fibres of Q^2/P^3, of P^3-lam Q^2, and preimages of smooth A1-normalized T hold no embedded A1. Route (ii) on c3 yields an A1 with the wrong E-pole: **mechanism (a) inadmissible as posed**, c3 is the no-go model | `R/bn1-adm-a1-fibre-coordinate/` |
| Admission, boundary MMP (bn1) | AP (Lemmas C, T) + ECS (contact formula, 4 maps, 2 routes) | a(E)=2, a(M)=3; pole-one coordinate iff third free-chain divisor (Lemma C); Lemma T = (V) at one node (cr1 NG(a)). MMP collapses to v_E, no finite exceptional list; box no-go search empty (evidence) | `R/bn1-adm-boundary-mmp-classification/` |
| Admission, multi-root layer (bn1) | ECS | r_P=6, r_Q=9 first-free carrier: layers 1-3 consistent; generic ansatz nullity 3,5,7 grows with the cap. No bound on positive-k layers | `R/bn1-adm-multiroot-second-layer/` |
| Boundary oracle control (1) (bn1) | ECS, two routes | row8c s.5 control: v_E(P,Q,J)=(-2,-3,-3), v_M=(0,0,-2), local {E,M} matrix unimodular, negative definite, e_M=1. Controls (2)-(4) not reached | `R/bn1-adm-controls-boundary-oracle/` |
| Nodal identity system (bn1) | AP + ECS (sympy, PARI) | (E) identities (I1),(I2) iff g(F)=fH: a no-go for the identity/recursion route. (FU) formal uniqueness F=F0 o sigma (h19 pair F0). Global lift theorem. No class excluded | `R/bn1-nodal-identity-system-keyroot/` |
| Nodal V(H) geometry (bn1) | AP (Props D, E) + ECS | degree and infinity of V(H) exact; per-component cover identity. Budget (B) + self-node rule do not bound ramified crossings; numerical model M_d meets every stated constraint | `R/bn1-nodal-vh-global-geometry/` |
| 2k3k full-space CAS (bn1) | ECS positive control only | S=x^k solvable k=2..5 (explicit pair, J=6x). Other six shapes: NO verdict; layer-cascade oracle fails affine invariance (y^k vs (y-x)^k at k=2) | `R/bn1-chart-2k3k-fullspace-cas/` |
| G44 shape search (074c1916) | ECS partial (mod 1000003), evidence; moot for the admitted cell | Lemma S mate engine consistent to layer 7 of 218; controls pass; no verdict | `R/cex-shape-search/` |
| Stray packets (edefa694) | pre-FA/21 evidence, now committed | bb8 E-strata primary decomposition (13 components, 9 genuine, AP/ECS); [ALG] Algorithm 8 replication **only for the G=16 row**; bb8 (L) second oracle; bl4 residue curves | `R/bb8-*`, `R/bl4-*` |

## 2. Refreshed status of every open cell

* **R5(ii).** CLOSED at the non-special coprime marked-end contract for every H [Luna, Opus IPWS]. Unchanged.
* **R6(a').** I=1 CLOSED. I=2 special (4,6) two-cusp mu=9 survivor: excluded off E, on the calibration curve, on id-12
  off the 9 curves and on the residue curves c=-2, 4/3, -32, -3/4, 8/81, -12 [IPWS]. id7 closed only on the c=1
  orbit. Open: id7 elsewhere, id8, ids 2, 3, 4, 9, 10, 11; multiplicity-3 I=2; I>=3; gcd(m',j)>1. No change.
* **R6(b).** (4,6), (4,10) I=1 CLOSED. **(4,14) I=1: G<=2 CLOSED at every j** [Luna IPWS, small-gcd], j=15, 19 closed at
  every index [Luna IPWS], ceilings C414 s.1-3 [Opus IPWS]. The residue is exactly the 20 G>=3 cells below the
  ceilings, now unconditionally. C414 s.4 stays CONDITIONAL but is superseded for G<=2. Open: those 20 cells, (6,9)
  and other types, (4,2s) prime s>=7 at other j, I=2.
* **R6 depth>=2, R6(c).** Depth>=2 gated by row 8c. (c): Q2 closed; Q3 (6), Q4 (11), a=28/3 open; Q1, Q5, Q6, Q7
  single-oracle; F6 soundness has one reading. No change.
* **R7.** No change since FA/21: MT n N1, MT n N2 CLOSED [Lemma LG, Opus IPWS]; exact cubic pair + any vertical lines
  CLOSED [Luna IPWS]; sole-active r=3 mu=7, 8 CLOSED. Open as listed in s.3.
* **Row 8c** (o=1, e_j | k_j). OPEN. (b2) chart: even d>=24 [Luna IPWS, printed-table trust]; the d=24 cells are now
  listed (AP+ECS): C42, C45, C48a-e. (b1) NQ exact carrier h_N>=80 [Luna IPWS]. Admission: monomial E weights, visible
  single-root fractional faces, and h=-2B at the second first-free layer excluded [IPWS]; the lower-edge filter is a
  reviewed conditional consumer with no producer yet. Multi-root and corrected-h faces open. Four admission
  mechanisms tried in bn1 give no exclusion (s.4). (a), (c), (d) unchanged.
* **R4 f=2.** mu=11: r<=3 closed [Luna IPWS]; r>=4 open; mu>=12 open. No change.

## 3. New exact RED set (smallest instances are record minima, not certified minima)

* **Row 8c.** (a) (N)/(1,9) j=2 leaf, mu>54: pattern (1,2,3) with (U0), (Kc), (Kp); (1,1,4) with (U0), (Kc) at d=1,
  4. Shared-end two (2,3) cubics in III*: only residual E points, artefact components, the two Z^2 points. k>=3: (B_k).
  (b1) NQ exact same-morphism carrier: smallest **d=24 with h_N>=80** (d=24 twig split not derived); plus NQ
  production from arbitrary row 8c. Nodal normal form F|L0=(u^2,u^3+eta u): OPEN beyond the carrier (bn1 nodal).
  (b2) exact chart, d=24, deg(P,Q)=(2G,3G): smallest **C42, G=42, (84,126), A0=(12,30), chain (16/3,10),(11/6,3),
  (m,n)=(3,2)**; then **C45, (90,135), A0=(12,33), length-1 chain to (11/3,8)**; then C48a-e, (96,144), A0=(12,36).
  d>=26 not listed. Admission: multi-root nonmonomial faces (smallest: first-free r_P=6, r_Q=9, m=2, c=1), corrected
  h at the second layer, later stages, arbitrary chart admission. (c) marked nodal (N)/(1,9) o=3, shared end. (d) j>=3.
* **R6(a').** Special (4,6) mu=9 survivor on E: smallest **id7 off the c=1 orbit** (generic id7 point off id3), then
  **id8** (nonabelian at c=3; index-9 census over budget), then ids 2, 3, 4, 9, 10, 11; multiplicity-3 I=2; I>=3;
  gcd(m',j)>1.
* **R6 depth>=2.** g=2 primitive end; per-piece inequality for level-1 subtrees.
* **R6(b).** (i) (4,14) I=1, unconditionally the 20 G>=3 cells (j,e): (1,4),(1,8),(1,12),(3,7),(5,3),(5,4),(5,6),(5,8),
  (5,9),(7,5),(9,4),(11,3),(11,6),(13,4),(17,3..7),(21,4); smallest **(5,3), (11,3), (17,3)**. The C414 reviewer's
  own enumeration (D1, CONDITIONAL, unreviewed) finds abstract records only at (1,8),(5,4),(5,8),(11,6),(13,4),(21,4).
  (ii) (6,9) and other types at I=1; (4,2s) prime s>=7 at j other than 2s+1, 2s+5. (iii) I=2 of any type; reducible.
* **R6(c).** Q3 (6 values) and Q4 (11) of the (4,14) s=7 family; a=28/3; Q1, Q5, Q6, Q7 single-oracle;
  p=t^4+ct^2+bt; other types; I>=3.
* **R7.** (i) Nodal III* shared ends: remaining E points, **artefact meetings b=0,-1,-2** (not yet run), artefact
  components, Z^2 points (-5,5), (-16/3,4) (abelian consumer once Z^2 is certified), N1 n N2 (Lemma N note unreviewed);
  singular partners (nodal (2,4), (3,4) with 3A_1, A_3+A_1, A_5, D_4, (2,5)/(2,5), (2,k) k=6 or k>=8, m>=3); (B_k)
  k>=3; smooth partner at equal ratio; active supports beyond cubic pair + vertical lines. (ii) Equal kappa, smallest
  (2,3) vs (4,6). (iii) E=0 AM chains, smallest (k,m,e)=(3,9,3), degrees (18,27). (iv) mu=6, H=S_3, r_0>=3,
  smallest Gamma_0 (3,4) with an A_2 cusp against (2,s). (v) Sole-active: smallest **r=3, mu=9, u=0, 4-cycle
  meridian, (6a,6a) or (6a,6b)**, then r=3 mu>=10, r>=4.
* **R4 f=2.** mu=11 with D' of vertical degree r>=4, first r=4; mu>=12.

## 4. Hard blockers: mechanisms tried and how each failed

**Row 8c.** FA/09-21 items 1-69 stand. New:
70. Per-cell E1 pole return at d=24 (bn1, AP): the G44 chain does not transfer. C45: the E1 w-top vertex is not 2A0
(2G=90<4d=96), so the original-frame s.3-4 do not give the upper face; the lower face A0'=(1,0) and the auxiliary
F=UVh(t), deg h=7, do transfer (unchecked against Thm 2.20). C42 and all C48: chain length>=2, so the
last-lower-corner clause (13) does not apply; C42 also has w-top ties at weight 42.
71. Lower-edge denominator filter (Luna IPWS): at g=12 it forces t in 12Z (first case eta=(-11,35)), but only for a
genuine edge with aligned starts; no producer of that edge exists, so it is a consumer without input.
72. Second leading integral (Luna IPWS): kills h=-2B; the E/M-preserving corrected h passes, so the primitive tests
need a global bound on how many layers they constrain.
73. Mechanism (a), A1 fibre coordinate (AP + ECS): routes (i), (iii) retired by Lemma L1 + AMS + Gwozdziewicz;
route (ii) on c3 gives an A1 with the wrong E-pole. Step E needs global etaleness off Gamma; (K), phi|E=lam and J
constant along Gamma are not enough (c3 satisfies them).
74. Boundary MMP (AP): collapses to the single valuation v_E; Lemma T is (V) at one node, which cr1 NG(a) already
showed dimension-free; turning contact 7 into a source coordinate needs J=kappa beyond E and M.
75. Multi-root layer scan (ECS): consistent through layer 3 with nullity growing with the cap; same missing global
support theorem as item 69.
76. (2k,3k) leading-form lemma (Opus IPWS): layer 1 alone cannot exclude (T2); the unrestricted S~x^k lemma is false.
77. Full-space 2k3k CAS (bn1): oracle affine-invariance bug; no verdict. 78. G44 shape search: layer 7 of 218, no verdict.
**Row 8c (b1) nodal.** Items from FA/19-21 (U/N/S, Suzuki Euler NG-E) stand. New: 79. identity system (I1),(I2): a
restatement of g(F)=fH, no information (AP no-go); formal uniqueness moves the question to "no symplectic sigma fixing
L0 makes F0 o sigma polynomial". 80. V(H) global geometry: (B) and the self-node rule do not bound ramified
crossings of C=F(L0) with pi(Z); model M_d satisfies them.
**R7 shared ends, nodal III*.** Items 1-30 stand; nothing new. Lemma LG's H1 still computed only at MT n N1/N2.
**R7 sole-active (H3).** Items 1-13 stand. Type 6a H_1=Z/(n/3) observed only for n<=45.
**R6(a') I=2 residue.** Items 1-10 stand. bb8 primary decomposition of E (13 components) is committed but unreviewed.
**R6(b) other types.** New: 11. Small-gcd actual-source theorem (Luna IPWS): succeeds for G<=2 by SP1/SP3 -> CAP-SI ->
Bridge B plus the fibre-cap star at B=0. It fails at G>=3, where abstract caps survive the G-lemma. No ceiling for
(6,9); the (4,10) e<=4 census does not transfer.
**R6(c).** Unchanged: F6 Galois transport (one reading); Lemma-LC second-projection shortcut fails; no second oracle.
**R4 f=2.** Unchanged: for r>=4, R_y=8+r>mu and the two-polar theorem is silent.

## 5. Six most promising next attacks (ranked by reach toward unrestricted JC2)

1. **Row 8c (b2): close the d=24 cells by actual E1 return, then make it d-uniform (duplicated).** G44 fell to the
   original E1 divisor (item 61), and every other G44 route was silent (items 63-67, 76-78). Mechanism: (a) C45 first,
   since it has a length-1 chain: derive its upper face without the 2A0 w-top vertex (use the transferring lower face
   A0'=(1,0) and the auxiliary F=UVh, deg h=7, checked clause by clause against Thm 2.20), then force the upper root to
   the E1 residue or run power-pole divisibility; (b) for C42, C48a-e, prove a length>=2 version of the last-lower-corner
   clause; (c) apply the reviewed lower-edge filter (g=12: t in 12Z) to every genuine lower edge of each chain. Controls:
   the multichart unbounded family and the quadratic-field bracket -x pair must fail at the pole-return line. Team:
   **Claude** (C45 return, filter application); **connector / Sol / Astra Max** (uniform length>=2 lemma: "maximal
   upper root forced to the E1 residue => E1-regular outputs"); **Astra Low** (independent [ALG] Algorithm 8
   enumeration of the G=42, 45, 48 rows; only G16 is replicated, so d>=24 still imports the printed table).
2. **Row 8c admission adapter: a global layer bound (duplicated).** Items 69, 72, 75 share one gap: no global bound on
   positive-k layers or support. Mechanism: iterate the reviewed primitive test of every inverse t(Z,B) coefficient
   (second leading integral) as a recursion on the multi-root first-free carrier (r_P=6, r_Q=9), aiming for either a
   finite list of admissible (a, h, ...) or a support bound that turns the bn1 layer scan into a finite decision. Any
   proposal must name its use of global etaleness off Gamma (c3, item 73) and of J=kappa beyond E, M (item 74).
   Controls: c3, the s.5 multi-root control, formal nonstub, C* x A1, J=0 stub. Team: **connector / Sol / Astra Max**
   (recursion theorem); **Claude** (boundary-oracle controls (2)-(4), unreached and cheap; the corrected-h control at
   the third layer).
3. **R6(b) (4,14) I=1 G>=3: 20 cells.** Mechanism: rederive the G-lemma equations (1)-(2) at G>=3 on the now-reviewed
   actual-source chain (SP1/SP3 -> CAP-SI -> Bridge B, small-gcd packet) and rerun the C414 reviewer's D1 enumeration
   with two independent engines, calibrated on the six T(2,5) counts; if D1 holds, 14 cells close, leaving (1,8),
   (5,4), (5,8), (11,6), (13,4), (21,4) for the T(2,7) companion Euler equation 9r=5q+E and the N=1 slope lemma.
   Team: **Astra Low** (two-engine enumeration); **Claude** (the (1)-(2) derivation at G>=3 and review chain);
   **Sol / Astra Max** (a C414-type ceiling for (6,9), so the next type starts with a finite list).
4. **Row 8c (b1) nodal normal form beyond the carrier.** The bn1 nodal packets reduced it to one formal statement: no
   symplectic sigma fixing L0 makes F0 o sigma polynomial, i.e. no smooth affine triple cover X of A^2, branched along
   F^-1(Delta), etale of degree deg F over A^2. Mechanism: compute the Galois group of the lift cubic Phi_F (S3 vs A3) on
   the NQ supports, then an Euler / branch-degree count on X against the h19 formal pair (X-germ splits 1+2 on L0);
   in parallel, on the E1-transport carrier compute ord_E1(R) and count crossings of C with pi(E_h) against (E4).
   Control: the numerical model M_d must fail at the new line. Team: **Claude** (Galois group, Euler count);
   **Astra Low** (crossing count, exact); **Astra Max** (review of Prop D/E and FU before any consumer uses them).
5. **R7(i) residual E points by Lemma LG (carried from FA/21).** sirocco + GAP generation test at every remaining E
   point and at the artefact meetings b=0,-1,-2; O4 support unions + Euler where H1 fails; two-engine Z^2 certificate
   at (-5,5), (-16/3,4); a one-line review of the N1 n N2 Lemma N note. Team: **Astra Low** (per-point ZvK, second
   oracle); **Claude** (review, and a two-point LG for points without local generation). Reach: R7(i), row 8c (a)(c).
6. **Cheap finite closures (bundled).** R6(a'): stratify id7 and id8 by the other ids (bb8's 13-component
   decomposition gives the generic anchors), then LC + grading orbits + index-9 census + F1 with the c=-12 Sims
   enumerator. R7(v) mu=9: prove H_1=Z/(n/3) for the 6a link at all n=3 mod 6, then LAT/MLAT on (6a,6a), (6a,6b).
   R4 mu=11 r=4: a source inequality beyond the two-polar equality. R6(c): second oracle on Q1, Q5, Q6, Q7. Also fix
   the bn1 2k3k cascade oracle (affine-invariance bug) before any e=0 (T2) layer-2 verdict is used. Team: **Astra Low**
   (censuses, SNF, CAS); **Claude** (link and source lemmas, consumer reviews).

## 6. Records owed, scope notes, and non-claims

Graph/registry: the three post-B3 Luna IPWS results already have registry rows and frontier lines. Owed: Thm C1 as an
Opus IPWS polynomial lemma with the refuted unrestricted "S~x^k" recorded; the FA/21 owed nodes (Lemma LG, SA8,
C414 s.1-3, c=-12, id7 c=1 orbit) if not yet written. Route ledger: record mechanism (a) (A1 fibre coordinate, c3
no-go), the boundary-MMP collapse to v_E, and the nodal identity system as failed at their scopes; the per-cell E1
return stays open, not retired. Evidence only (AP/ECS, unreviewed): all bn1 packets except Thm C1, the d=24 cell list,
the G44 shape search, bb8/bl4 stray packets, and the C414 reviewer's D1 enumeration. Scope: d>=24 and h_N>=80 import
the printed standard-pair tables; E-point and residue exclusions rest on sirocco anchors (ECS). Minima are record
minima; chart/NQ statements inherit the open admission adapter. JC2 OPEN.
