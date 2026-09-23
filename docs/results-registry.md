# Results registry (claim-level dedupe index)

Purpose: one deduplicated line per result across every JC2 programme, so no task re-proves a closed claim. Before ANY task: `rg -i '<object or mechanism>' docs/results-registry.md`, then read the cited file's status block. `docs/proof-graph.yaml` status overrides this file.
Format: `STATUS | claim (hypotheses) | path(s)`. STATUS: IPWS = INDEPENDENT-PASS-WITH-SCOPE, AP = AUTHOR-PROOF, COND, ECS = EXACT-COMPUTATION-SCOPED, QC = QUOTED-CHECKED, REF = REFUTED, OPEN. `DUPLICATE-OF X` marks a later path that restates X (often weaker); cite X.
Paths: C/n = research/frontier-global-20260920/C/ file with leading number n; T/ = research/unblock-round-20260920/torsion/; W/ = T/workers-20260921/; R/ = research/coord-20260922/; FP/ = research/frontier-parallel-20260921/; FA/ = research/final-assembly-20260921/; BT/ = research/unblock-round-20260920/boundary-torsion/; R30/ = research/r30-general-polar-rules/. Upper-case IDs are docs/proof-graph.yaml nodes (prefix C_20260921_ omitted where obvious).
Shards (full per-file rows): research/coord-20260922/registry/{torsion-notes,torsion-workers,C-001-110,C-111-220,C-221-end,parallel-assembly,coord,older-lanes}.md. Assessment: research/coord-20260922/registry/assessment.md.
Coverage tree of record: FA/06-coverage-refresh-20260922.md section 3 (leaf table) and section 9 (RED set R1-R7, G0); audited by FA/review-coverage-refresh-luna-20260922/review.md.
Invariants: I := sum over finite analytic branches of (mult-1); MB := some finite point with >=2 branches; hM = number of missing primes over C; f_j residue degree (FA/06 section 2).
Base commit 55087cf6 (23 Sep 2026). Merged by the registry merger from eight miner shards plus a cross-check of T/47 section E and docs/frontier-index.md.

## By object

### Ordinary coprime irreducible curves (only nodes and ordinary cusps)
IPWS | Irreducible (r,s) coprime 2<=r<s, only ordinary finite nodes and cusps: not a complete nonproper divisor, any mu>1 (non-graph cells cyclic; graph duals via C/84; cubic via Chau 1999) | C/127, C/128, ORDINARY_COPRIME_EXCLUSION
IPWS | Coprime (r,s), only ordinary nodes: pi_1=Z (Nori 3.27); finite-cost extension E_fin<r+s-1 | C/1, C/2; general ledger C/6, C/11; C/9 rank identity (C/13 consumer repair)
IPWS | Directional line lemma for coprime ordinary cusp cells | C/122, C/123
IPWS | Universal affine cusp-incidence space: pi_1=Z unless s=r+1, c=r-1 | C/124, C/125; T/27, T/28 (review-foundation-b-opus, earlier forms)
IPWS | Ordinary members of a coprime cusp cell have the universal group | T/28 section 2 (repair supplied); overlaps C/127-128
IPWS | Nonrigid (canonical parallel slice) coprime members are cyclic, decomposable p allowed | C/290, ALL_COPRIME_CANONICAL_RIGIDITY
IPWS | Conductor floor: a nonabelian coprime member needs 2*delta_bad>=s-1; 2*delta_bad<=s-2 gives pi_1=Z | CONDUCTOR_DELTA_SOURCE_FLOOR; FP/TEMPLATE-REPAIR/03 (AP); C/264 two-spare-degree certificate
ECS | Curve B (4,5), 3 A_2 cusps + 3 nodes, G=B_5, and its 6-member sibling family: ordinary, hence already excluded by C/127-128 and C/84-85 | R/w5r3-curve-b-tube-gen-p, R/w5r3-class1-nonabelian-local-screen (both DUPLICATE-OF C/84-85 in conclusion)
ECS | P2=(t^3+at^2,t^4+bt^3) (A_2 cusp + 2 nodes) and P3=(t^4+at^3,t^5+bt^4) (E6 + 3 nodes): pi_1=Z | R/w3r1-l1-cusp-node-profile-scan (P2 DUPLICATE-OF C/127-128)

### Graph duals / B_k (dual of a degree-n polynomial graph, type (n-1,n))
IPWS | Generic slice complement = B_k, meridian = half-twist | C/68, C/73, C/76, C/81; T/13, T/14 (AP, DUPLICATE-OF)
IPWS | Marked B_n isomorphism on the whole ordinary squarefree locus W | C/79, C/82
IPWS | Peripheral subgroup maps onto the half-twist centralizer C_Bn(sigma_1) (surjectivity, not injectivity) | C/70, C/77; T/20 (AP, DUPLICATE-OF); FRZ centralizer for B_4 QC C/71
IPWS | All-ordinary graph-dual family (n-2 cusps, C(n-2,2) nodes), every n>=4, excluded at every mu>1 | C/84, C/85 (contains C/72, C/80 as n=4)
COND | Generic graph duals (r,r+1) excluded at every mu by clean-star tube generation (real-arm input verified r<=13) | R/w6r1-graph-dual-clean-star (DUPLICATE-OF C/84-85, weaker status)
IPWS | Node-support braid exclusion: marked B_n epimorphism, n>=4, one actual node to disjoint half-twists is impossible for mu>1 | C/136, C/138; kernel transitivity C/137, tuple C/140, C/141
IPWS | Support weight: transitive P_n image forces W>=2, n>=4 | C/60, C/61
AP | Lin: degree <=2k representations of B_k excluded as Keller covers, k>=7 | T/08 section 1
REF | "Every proper finite-index H<B_k fails C4" (half-twist conjecture) is false: Burau B_4 over GF(7), degree 342, passes C2-C4 and C3P | T/08 section 7, T/09; answers C/19 (literature NOT LOCATED)
AP | Euler bound mu*nu<=1+d(beta-1) kills the degree-342 Burau cover | T/09; T/10 (Kaliman connectivity, COND per C/36)
ECS | B_5, B_6 retained-set scans: no survivor | commit 99538cf7 (cited in R/relation-r1-programme/README.md)
AP | E6-degenerate graph dual (4,5) seed unique; universal space U_5 has group B_5 | T/31
REF | Graph-dual membership alone does not give a B_n complement (monomial duals give torus-knot groups) | C/88, C/91
AP | Admissible reducible sector of the braid family: same coprime type only (mixed-type unions are controls) | T/15 (scope: dual-of-graph family; FA/06 branch II allows mixed types)

### (3,4) two-cusp B_4 quartic (p=t^3-3t, q=t^4-2t^2; node + 2 cusps)
IPWS | Complement group = B_4 = <a,b,c | aba=bab, bcb=cbc, ac=ca> | C/14, C/20; T/07 section 1 (DUPLICATE-OF C/14)
IPWS | Canonical quartic excluded as complete nonproper divisor, every mu>1 (first fully reviewed closed family) | C/72, C/80; subsumed by C/84-85 (n=4) and C/127-128
IPWS-scope | Tube-whiskered cusp groups generate G (coset index 1): B_4 excluded at every mu | R/r3-tube-generation (DUPLICATE-OF C/80 in conclusion; independent C/284 route)
ECS | 118 covers of index <=13 + Burau-342: none passes chi + Cor 6.1; edge covers 1-3 fail Sigma | T/19; R/pi1-lattice; R/gluing-two-branch; R/edge-scan-graph-duals (all DUPLICATE-OF C/80 in conclusion)
AP+ECS | Every polynomial (3,4) edge excluded, mu<=12 | R/r1-edge-polynomial (DUPLICATE-OF C/127-128 for ordinary members; unibranch (3,4) = E6 curve, R/unions-realize Lemma C, closed by NODE_FREE_EXCLUSION)
IPWS | Affine / Burau / primitive B_4 action exclusions for the canonical quartic | C/24-25, C/29+C/32 (C/43), C/35, C/39-40 (repair C/48, C/50), C/41 (repair C/44), C/42 (C/46), C/45 (C/49), C/47 (C/55), C/51 (C/56), C/53 (C/57)
REF | Literal identification of the C/21 root-frame words with C/14 generators | C/26; root-frame transport repaired C/63
REF | Vertical-translate marked product assertion (P) for quartic translates | C/96, C/99

### L5 and (3,5)
Note: the (3,5) stratum A_2 cusp + A_4 (+ 1 node forced by delta=4) is ONE affine/shear orbit (C/203-204). "L5", "(3,5) cusp+A_4+node", "H_3 quintic" and "edge curve 35" are the same curve.
IPWS | (3,5) A_2+A_4 normal form unique at finite affine scope (A_4 branch also at infinity) | C/203, C/204
IPWS | H_3 quintic marked source: member excluded at every mu>1 | C/205, C/206, CUSP_A4_QUINTIC_EXCLUSION
IPWS | L5 at mu=6: unique edge rho (image A_6) fails Sigma by one; excludes every degree-6 datum | R/r2-l5-edge-sigma (DUPLICATE-OF C/205-206, weaker)
IPWS-scope | L5 tube-whiskered cusp groups generate: excluded at every mu | R/r3-tube-generation (DUPLICATE-OF C/205-206)
AP | L5 mu=6 with meridian 3.1^3 excluded | R/marked-torus-branch (DUPLICATE-OF C/205-206)
ECS | 13 transitive index<=8 actions fail; labelling blocked | R/w3r2-t123-35-edge-curve, R/edge-scan-graph-duals (DUPLICATE-OF C/205-206)
ECS | Group has quotients A_5, A_6, PSL(2,11); presentation = Artin group H_3 | T/37 (ECS), T/41 (paper)
ECS | (3,5) edge classes: 4 of 9 pi_1=Z; L8,L9 excluded mu=6,10; L4,L7 mu=6 | R/r1-edge-polynomial (check C/127-128 and I before reopening any of these)
IPWS | Root-of-unity (3,5) pair union: 2 based positive meridians generate; excluded | C/rootunity-zvk-20260921/02-certified-marked-generation-and-source.md, C/297, ROOTUNITY_*; C/278 (OPEN, stale)
ECS | (3,5) affine-ordinary cyclic infinity control (v2 discriminants) | C/186, C/187
REF | T/37 section 8 slogan "zero of order k of q'/p' at a critical point gives A_(2k+2)" | C/204

### Rigid (3,8) and trigonal series (p of degree 3)
IPWS | (3,8) A_2+A_8 literal member excluded: A_8, A_2 tube groups generate F_3, index 1 | W/R1-k38-full-factorisation, R1_K38_LITERAL_MEMBER_EXCLUSION; T/41 (handed over unresolved, stale); R/w6r1-rigid-38-cusp-a8-genp (OPEN, DUPLICATE-OF R1-k38, redundant rerun)
AP | (3,8) instance (II): counting gives no finite mu; test = joint generation of two chain groups | W/R1-no-fixed-sheet
AP | Rigid trigonal (3,s): floor((s-1)/3) nodes; group = quotient of Artin A(2k1+1,2k2+1) | T/41
IPWS | Balanced trigonal (3,3k+1), two finite unibranch A_2k, all k>=1: excluded | C/214-223 (C/221 final), BALANCED_TRIGONAL_EXCLUSION
IPWS | Adjacent trigonal (3,3m+2), A_2m + A_2m+2, all m>=1: excluded | C/228-233, ADJACENT_TRIGONAL_EXCLUSION
IPWS | (3,7) two finite A_4 (septic): unique normal form, member excluded | C/207-210, C/213, TWO_A4_SEPTIC_EXCLUSION
IPWS | Complex two-cusp trigonal exclusion | COMPLEX_TWO_CUSP_TRIGONAL_EXCLUSION
IPWS | Real trigonal corridor: one based frame with K_0, K_1 jointly generating | C/218, C/219
IPWS-scope | Gen_3 for (t^3-3t,q), ordinary-node multibranch, 13 cusp types, on open stratum (fails as stated when k+ or k- is 0) | R/r1-r4-tube-chain-n3; W/R1-clean-chain E3 Farey/SL(2,Z) reduction (AP, earlier)
ECS | Gen_3 countercurve q=3t^4-17/3t^3+3t^2-t has G=Z (excluded) | R/r2-r5-pencil-generation
IPWS | Two-critical A_6 curve has G=Z (excluded) | W/R1-no-fixed-sheet instance (I), R1_A6_AND_K38_CONTROLS

### One-cusp + nodes profiles (irreducible)
IPWS | Coprime irreducible A1-normalized with I<=1 (e.g. one A_2h cusp + any nodes; one-bad mu=2h+2) excluded | R1_I_LE_ONE_COMPOSITION, FA/06 leaf I.MB1.cop (K2 confirmation pending)
AP | One A_2h point + N nodes forces d=e, mu=2e, e=h+1 | W/R1-no-fixed-sheet T1.1 (reconstructs Astra source-equality-04b870fa)
QC | Domrina 2000: no 4-sheeted Keller map; so A_2 + N nodes at mu=4 is dead | R/w6r1-single-cusp-node-term Cor A2, R/w3r1-l1-lit-oka-domrina (DUPLICATE-OF I_LE_ONE and AUDIT-DOM00-T1)
ECS | N1 model (A_2, one node, mu=4) passes every local count; NA_rho open at model level | R/w5r3-node-term-rho-absorption (moot: DUPLICATE-OF I_LE_ONE, Domrina)
AP | Lemma 1': one cusp, total delta over Z-points above it <=1; 2-bridge cusp T(2,q): mu<=q+1 | R/w6r1-single-cusp-node-term
ECS | E6=T(3,4) single cusp: admissible NG-models for every mu=4s+1 (s<=6); NA_rho REF at NG level, OPEN for actual G | R/w6r1-single-cusp-node-term
AP | One T(d,d+1) cusp + d nodes on (d+1,d+2): pi_1=Z for all d (route A, uses note-40 corollary, unreviewed) | R/w3r3-w3r3-cusp-pencil-profile-abelian; R/w3r3-pd-zvk-oracle (ECS d=4,5, DUPLICATE-OF)
ECS/COND | Same profile: PB excludes d=2,3 (mu=d+2); d=5,u=1 has Delta_PB=0 | R/w3r1-l1-stable-letter-adapter, R/w3r2-pb-defect-formula (moot if pi_1=Z above holds)
AP | Boundary presentation of that profile matches the C/same-tube stable-letter presentation exactly | R/w3r1-l1-stable-letter-adapter (A) (candidate for the adapter C/306 lacks)
COND | Stable-letter boundary obstruction b1=nN+1+[N=d]; actual-curve presentation adapter unproved | C/306
IPWS | Common tube: N nodes + k unibranch points, all connectors in one tube, share a retained fixed sheet | C/284, C/285
IPWS | Unibranch local saturation n_y <= b_y d-(b_y-1)mu | C/251, C/252; reducible C/262, C/263; R/w5r2-multibranch-retained-count (DUPLICATE-OF C/251, C/287-288)

### E6-degenerate
IPWS | Degree-5 E6 (f'' one double + one simple root): presentation = B_5; seed geometry; centralizer words; certified paths | C/100-105, C/108-112
IPWS | Degree-5 E6 graph dual excluded at every mu>1 | C/113-116, DEGREE_FIVE_E6_EXCLUSION
IPWS | All-degree first-E6 graph duals, n>=5, excluded | C/129-139 (C/134 composition; C/131-132 quartic-core repair), ALL_DEGREE_FIRST_E6
IPWS | Local E6 cluster root image is full B_4 (conditional consumer) | C/106, C/107
ECS+AP | E6 local refinement kernel: T(3,4)->B_4 kernel nontrivial; all-degree needs non-local core | T/33 (bypassed for first-E6 by C/131-132)
OPEN | E6 + cusp dimension-2 degenerate stratum q'=xi p' on the (4,5) seed (B_5 fingerprint only) | T/29 section 3, T/review-foundation-b-opus
IPWS | Canonical E6 quartic pair K^-1(-c) u K^-1(+c) excluded | C/235-241
IPWS | Disjoint pairs with E6 / E8 / A_2N vanishing template excluded | C/250, C/253-257, C/261, C/270-272; UNIFORM_E6/E8/AEVEN_DISJOINT_PAIR_EXCLUSION
AP | Unibranch-only (3,4) polynomial curve is exactly the E6 curve | R/unions-realize Lemma C
IPWS | Quasi-homogeneous (conical) branch curves admit no rationally acyclic filling (Theorem 0) | R/pi1-covering

### Immersed / nodal
IPWS | Irreducible immersed divisor with some multibranch point (any m', r) excluded (b=2 with I_out=0; b>=3 with I_out<=b-1) | HB_RESIDUE_BRANCH_GATE, FA/06 leaf I.MB0
IPWS | pi_1=Z consumer: cyclic complement excludes a complete nonproper divisor | UNBLOCK_20260920_ABELIAN_COMPLEMENT_AUTOMORPHISM (FA/06 G2)
IPWS | Translated coprime nodal curves, any k translates: pi_1=Z^k, excluded | C/7, C/12, C/15, C/16, C/18
IPWS | Nodal coprime union, ordinary nodes only, no triple points: simultaneous infinity resolution, abelian | C/188-190, NODAL_UNION_CONTACT_TREE
IPWS | Disjoint quadratic-nodal pair = Chebyshev pencil pair; excluded | C/191-199, DISJOINT_QUADRATIC_NODAL_EXCLUSION
QC | Neumann-Norbury splice test: one-place nodal components + splice inequality => abelian | C/8
ECS+IPWS | NN condition (M) fails for a 2-Puiseux-pair (2,3),(2,3) curve; realizing curve supplied | R/r3-nn-scope
ECS | Immersed 2-Puiseux-pair instance: no nonabelian quotient of degree <=8 | R/r2-r5-two-pair-immersed (class closed by HB gate / NODE_FREE; moot)
ECS | Conjecture N certified on 14 nodal curves | T/04, T/05
AP | Nodal cubic all-degree calculation (already excluded) | BT/03
ECS | Generic all-nodal (2,3) h=3: pi_1=Z^3, no rho | R/r2-union23-t1 (i) (DUPLICATE-OF C/188-190 for this stratum)

### Purely cuspidal / unibranch everywhere
IPWS | Complete irreducible A1-normalized divisor, every finite point unibranch (any m', r): excluded (Lin-Zaidenberg/Palka + weighted scaling) | R1_NODE_FREE_EXCLUSION, FA/06 leaf I.U
IPWS | Cusp cells (r,s,c) non-graph-dual: universal group Z; 368 + 1034 cells | T/28 section 1 (review-foundation-b-opus); C/124-125 (corrected statement)
ECS | 26 cusp cells to (6,7), 3 m'=2 curves, 3 two-component curves certified; first nonabelian at (r,r+1) with r-1 cusps | T/06, T/07 (review)
IPWS | Theorem S: (t^n,q(t)) with only ordinary-node multibranch points excluded at every mu | R/r3-tube-generation
IPWS | Maximal-cusp universal group pi_1(X^(r,d))=Z, r>=2, d>=2 | T/27
QC | Lin-Zaidenberg 1983 Thm A statement (Doklady sketch: proof rigor COND) | R/literature-t3/audit-2.md

### Tacnode / triple point / class II (multibranch, non-node)
IPWS | All branches smooth (tacnodes, ordinary multiple points) on an irreducible divisor: I=0, excluded | HB_RESIDUE_BRANCH_GATE (I.MB0); R1_I_LE_ONE_COMPOSITION (multibranch I=0)
AP | COUNT n_x = b_x d-(b_x-1)mu-rho_x, rho_x=0 when the missing germ's branch is smooth | R/w5r2-multibranch-retained-count (DUPLICATE-OF C/287-288, C/126)
ECS | deg(4,5) A_3 tacnode + 4 nodes certified, pi_1=Z (third abelian sample) | R/w5r1-class2-nonabelian-rt1-scan (immersed: class closed by I.MB0)
ECS | Two tacnode/cusp-branch (3,4)-base curves, pi_1=Z | R/w4r3-nonnode-multibranch-scan
OPEN | Two-tacnode all-smooth-branch (4,9) ansatz forces an uncontrolled 8-point locus | R/w5r2-smooth-branch-nonabelian-scan (target class already closed by I.MB0)
OPEN | Conjecture Delta (non-node multibranch edge): no scan run | R/w4r2-edge-multibranch-scan
COND | Fixed-p tacnode / triple point / A_4 / E6 universal groups Z; rows tacnode35, E6_57 certify a different stratum; joint certificates E6_joint_57, tacnode_joint_35_lam2 valid | T/29, T/review-foundation-b-opus
IPWS | Local core budget: a point with a branch of every component has a source preimage at arbitrary tangency | C/287-292
IPWS | HB identity mu-1=(I+1)J+k-B; b=2, I_out=1 forces residue one and an outside (2,q) cusp | HB_RESIDUE_BRANCH_GATE

### Unions (reducible D)
IPWS | Pairwise-disjoint union, any h>=2, excluded (h>=3 coordinate fibre; h=2 pencil + ADE template) | C/242, C/250, C/275, C/276, PAIRWISE_DISJOINT_REDUCIBLE_EXCLUSION (FA/06 II.1)
IPWS | Unions of ordinary/cubic/first-E6 graph duals, arbitrary finite contact, nonzero leading coefficients | C/147-185, ALL_CONTACT_CUBIC_FIRST_E6_UNIONS (FA/06 II.2.a); T/32 (AP, DUPLICATE-OF C/147-148)
IPWS | Separated vertical translates: generating cores give chi(X)<=0 | C/149-155
IPWS | Same coprime type, k>=2 curves, distinct kappa, transverse nodes: pi_1 = G_1 x ... x G_k (R_k); Keller corollary: exactly one component ramified (reduction only) | R/r3-r6-union-reduction-k
QC | Oka-Sakamoto 1978: C1, C2 meeting in d1*d2 distinct points => product; "different asymptotic directions => distinct points" REF (Bezout counts multiplicity) | R/w3r1-l1-lit-oka-domrina, R/r3-r6-lit-domrina-oka/review-opus/review.md
IPWS | Cone pair M = L x L for every coprime (r,s); k cones L^k | R/r2-r5-cone-pair-product; Claim R R/r1-r4-weighted-product (M(2,3), M(2,5) ECS; M(3,4) fingerprint)
AP | Graph peeling: graph Gamma_1 + transverse curve C avoiding [1:0:0]: pi_1 = Z x pi_1(C^2\C); mixed type with a (1,n) component is a product | R/w4r1-mixed-type-union-product
ECS | Mixed-type pairs (1,2)u(2,3), (1,3)u(2,3) and two more are products | R/w3r2-mixed-type-union-oracle, R/w3r3-mixed-infinity-product-lit
ECS | Centrality (CM): 5 mixed configurations, abelian-own-group components have central meridians | R/r4-union-centrality-scan
IPWS | Root-of-unity (3,5) pair; reducible generating core (single total-unibranch group never generates); asynchronous collapse cores | C/rootunity-zvk-20260921/02, C/297; C/273-274; C/305
IPWS | Product-Euler for graph-dual product unions (conditional on P and H*) | C/87, C/90, C/95; P refuted literally for translates C/96
AP+ECS | Union escape levels: universal Z^2 for k<=s-r; residual last r-1 levels | T/45
AP | Unions end theorem E (E1-E4; E4 clause 1 fails, harmless); Lemma 1 ledger IPWS for every S_F | R/unions, R/unions/review-opus
ECS+IPWS | End survivors exist: (3,4) h=2 mu=10 and (2,3) h=3 mu=12 pass every test at infinity (not counterexamples) | R/unions Theorem S
AP | (3,4) h=2 mu=10 survivor never realized at finite distance (E6 point, H_1 noncyclic) | R/unions-realize Theorem K; also R/zero-excess-orevkov applications (IPWS)
AP+ECS | (2,3) h=3 mu=12 survivor dead at every position (Z^3, or Z^2 x B_3 with central meridians) | R/mu12-nodal-cubics; R/r2-union23-t1 (IPWS generic; cusp stratum COND); R/zero-excess-orevkov applications (IPWS)
IPWS | Lemma U: commuting meridian normal closures + one transverse mutual node => one component inactive | R/pi1-lattice
COND | mu=6 immersed union profile ((2,1),(1,1)): reflection, section bound, non-lift reviewed; whole profile OPEN (FA/06 R7 smallest instance) | W/RED-mu6-profile; MU6_* nodes; PLAN.md section C; docs/route-ledger.md (TRIAD:3-4 in shard older-lanes)
AP/COND | Cycle lane: two-point cycle Lemma 1, cycle-bridge Lemma A, signed-subset criterion, overlap-credit identity (FAIL-WITH-SCOPE) | W/RED-two-point-cycle, W/RED-cycle-bridge-X, W/RED-cycle-linking, W/RED-overlap-credit
AP | Decomposable p=g^m: cyclic cover pulls C back to a rotated union | T/46
REF | T/32 section 6 codimension n (correct: k+1) and section 8 (punctures can escape) | C/117-118, C/144

### Special infinity and m'>1 (nonprimitive, r=1 wall)
IPWS | Generic-infinity nonprimitive (m>=2, gcd(r,s)=1, ordinary, birational) excluded | C/142-146, GENERIC_INFINITY_NONPRIMITIVE_EXCLUSION (FA/06 I.MB2.np.generic)
IPWS | Infinity-protected cyclicity (W not in C[p]) excluded | C/298, C/301, INFINITY_PROTECTED_CYCLICITY; direction dictionary C/304
AP+ECS | Special-infinity levels are joint-linear strata with universal Z except the deepest one or two | T/35 (supersedes T/30 section 3(ii); C/121 refutes the fixed-p transfer)
AP | Generic-infinity ordinary members of every m'>=2 type abelian | T/30
IPWS | Deepest-level normal form repaired (dimension s) | C/deepest-level-normal-form-repair-20260921.md, C/277; T/42 (Z deduction withdrawn)
AP+ECS | Deepest level: certificates for 6 indecomposable p ((4,6),(6,8),(6,9),(6,10),(4,10),(6,15)) | T/42 section 5
REF | T/42 section 6 uniform deepest claim (not an actual source exclusion) | C/286
IPWS | Explicit deepest members excluded: (4,6) p=t^4+at; p=t^4+4t ordered corridor; (6,9) weighted forest; (4,14) rotational multicore | C/280-282, C/293-294, C/303, C/307
AP | Straight-chord corridor for p=t^4+4t (Sturm certificates); fails at lam=3 | W/SI-deepest-residual
COND | Smooth residue-one one-prime chart trace n+|c_1.Sigma|=sl(beta_M)-1 | W/SI-stein-trace
COND | Cap lattice + 7 transitive end covers of (4,6)/(4,10), mu<=8, excluded; B!=0 branch OPEN | W/SI-bridge-B
COND | s=5 equisingular family G=Z outside <=23 lam (unregistered import) | W/SI-crossed-corridor; W/R1-fold-inclusive (IPWS, outside 25 lam)
AP | Deepest-level separation directions V_inf in L_0 | T/48 (COND on Astra Theorem B)
IPWS | Complete irreducible r=1 wall is not a separate residual: successive legal triangular target shears strictly lower normalization coordinate degree sum, ending at a line (excluded for mu>1) or an r'>=2 member reclassified in an existing cell. Infinity/Puiseux labels must be recomputed; an r=1 component of reducible support remains in R7 | C_20260923_IRREDUCIBLE_R1_WALL_DESCENT; research/frontier-prompts-20260921/COVERAGE-ASSEMBLY/branch-normal-41532917-astra/r1-wall-closure.md and review-luna/r1-wall-review.md

### Fold class and no-fold tube types
IPWS | FOLD-CLEAN-CHAIN constant on generic fold strata; eleven coprime strata closed | W/R1-fold-inclusive, R1_FOLD_INCLUSIVE_CHAIN
AP | CLEAN-CHAIN transports on the generic no-fold stratum U_{n,s}; closes (3,4),(3,5),(3,7),(4,5),(4,7),(4,9),(5,6),(5,7),(5,8),(6,7) + via straight-arm (3,8),(3,10),(4,11),(4,13),(5,9),(5,11),(6,11),(7,8),(7,10) | W/R1-clean-chain, W/R1-straight-arm, R/relation-r1-programme/README.md
REF | STRAIGHT-ARM uniform canonical basis and its far-chamber weakening (N37, N49, N411s2, N413s8) | W/R1-straight-arm; chamber theorem C IPWS-scope, graph R1_STRAIGHT_ARM_CHAMBER OPEN
REF | Star-of-disks generation lemma false in general; (ALL) tube hypothesis false | W/R1-nofold; C/295-296
ECS/AP | Fold-cusp control W=(z^3+wz,w): excess 1, nonabelian S_3 local image, fails only budget (B) (chi(C x C*)=0) | R/excess-cost, R/marked-torus-branch (FC)

### Excess E=0 / E=1
IPWS | Zero-excess theorem: E=0 and O(S_F) abelian => no Keller rho; with NN Thm 2, E=0 excluded for one-place reduced components with splice inequality | R/zero-excess-orevkov
AP | E=0 iff every branch of S_F smooth; nonabelian local cost d_x-m_i>=1 (sharp) | R/excess-cost (irreducible E=0 is I=0: closed by I.U / I.MB0)
REF | "eps-currency" (nonabelian => sum(d_x-m_i r_x)>=1): trefoil->A_4 on 6 points | R/excess-cost
AP | E=1: structure S; X1 (W=Gamma_j0, m>mu/2 impossible); irreducible E=1 forces m=2, mu=4, closed by Domrina | R/excess-one; R/r3-r6-lit-domrina-oka
ECS | mu=4 E=1 candidates: no admissible rho | R/excess-one (DUPLICATE-OF Domrina 2000)
AP+ECS | E=1, mu=8 cusp u nodal cubic: central meridian kills rho, all positions | R/excess-one-mu8
COND | Heavy component (M_j>mu/2) costs excess >=k_j (Chau no-A^1 step unaudited) | R/zero-excess-orevkov Thm 2
AP | Marked torus branch: prime-power T(p,q) totally ramified + marked H_1 => cyclic, gcd(m,pq)=1 | R/marked-torus-branch

### mu=2, 3, 4 (low degree, classical)
QC | mu=3: Orevkov three-sheeted theorem (Izv. 1990, repo "1986") | R/orevkov-chau-calibration/audit.md
IPWS | mu=2, 3 closed in normalizer language via Chau 2003 Cor 3 or Lin-Zaidenberg (Abhyankar-Moh route has a gap) | R/pi1-covering Thm 3, review-opus
QC | mu=4: Domrina 2000 no 4-sheeted Keller map (AUDIT-DOM00-T1; novelty claim of the coord note REF) | docs/literature-statements.yaml; R/r3-r6-lit-domrina-oka
IPWS | mu<=min(deg P, deg Q) (MU) and Zhang-type mu<m+n | R/w16-boundary-coupling; R/degree-realizability

### Keller source, Kaliman direction and global data (object = the map F)
AUTH | G0: mu>1 => complete reduced nonproper divisor with A1-normalized coprime-type components (QC imports CHAU07-EQ, JEL93-T15, CHAU04-T1) | FA/05, FA/06 root row; R19_NONPROPER_PRIMARY OPEN
IPWS | Actual Keller source supplies the C/31, C/126 interfaces | C/201, C/202, ACTUAL_KELLER_SOURCE_INTERFACE
IPWS | Local retention / source Euler #f^-1(q)=|Fix cap R_b| (repaired) | C/31, C/62, C/67, LOCAL_RETENTION_EULER; R30/frontier-essential-jets-20260920/06 missing-sheet identity
IPWS | Theorem A: Z = X\C^2 disjoint unibranch A^1 curves, X a rational homology manifold (strengthens MISSING_BRANCH_SEPARATION) | R/genus-drop-attack, review-theoremA-sonnet
IPWS | Budget (B): mu-1 = sum m_i + sum_x (d_x-m_i) (= Orevkov 1990 Lemma 4.2, QC) | R/genus-drop-attack, R/global-inequality; Theorem Sigma R/gluing-two-branch (AP, restatement)
IPWS | JC2 <=> no finite fibre has a compact genus drop (Kaliman direction); connection finiteness <=> V=0 | R/no-slack-genus-drop; C_20260922_KALIMAN_CONNECTION_RESTART
IPWS | Drop-site criterion; local exclusion of tangency drop sites is equivalent to JC2 | R/drop-sites-target
IPWS | No counting squeeze in any target coordinate | R/coordinate-squeeze
IPWS | Every Hurwitz/adjunction/Hodge/Euler/Noether relation collapses to local data or (B); >=2 genus-drop fibres | R/global-inequality
AP | Covering formulation (rho, Keller meridians, simply connected filling) is equivalent to JC2 | R/pi1-covering; T/11 (Ramanujam/Fujita QC), T/19
IPWS | End Sigma is a QHS, resolved core simply connected negative definite; configuration duality Thm 6 | R/pi1-covering Thm 4; R/pi1-lattice
IPWS | PB: H_1(boundary N)=Z^(2c-chi(Sigma)); LF meridional link groups excluded; C3P retained peripheral orbits | BT/01, BT/02, BT/06
QC | Genus 0 (Razar 1979 Thm 3, Friedland) and genus 1 generic fibres excluded | R/literature-genus-drop/audit.md, docs/irreducible-fiber-genus.md
AP | Iteration dictionary for F^n: reduces to mu<=lambda | R/iterates
AP | RT1: b_1(U~)=c(D); Theorem 0' step (ii) fails (bound points the wrong way); RT1 also holds in A^3 | R/w5r1-rational-t1-theorem0-general
AP | Orbifold BMY mixture (**) ; lc wall: BMY never applies to the fold cusp | R/w4r1-keller-orbifold-bmy; R/w4r2-bmy-interpolated-local-cost (vacuity lemma REF)
QC | Cogolludo-Florens twisted divisibility; holds for the fold cusp (cannot exclude alone) | R/w5r1-lit-libgober-twisted-divisibility
AP | Far-out fibre surjects onto G; tube connectors = strand-lift connectors; immersed: G-Gen <=> G=Z | R/w5r2-g-level-gen-p
ECS | Briancon u (deg 10), punctured-plane pairs, C3 counterexample, x^2y^2+2xy+x^3: controls | R/briancon-drop-site, R/genus-drop-controls, docs/control-normalization.md
AP/ECS | RK factory G1: rho=D_4, chi(X)=1; Theorem A and (B) fail; T1 fails for every RK map (Lemma R); no singular S_G among G1-G5 | R/r1-rk-controls-t123, R/r3-rk-singular-control
IPWS | Keller field on pencil fibres carries only source-Euler data; positive mechanism REF | W/CI-03-pencil-keller-field
IPWS | Infinity dictionary, global ledger = R30/Chau identities | W/CI-04-infinity-structure (review-fresh)
COND/REF | Joint-resolution skeleton: no abstract mu=2..6 configuration; mu=16 140-vertex counter-configuration refutes the discriminant implication; degree-99 pencil realizability OPEN | W/CI-04b, W/CI-04c, W/CI-04c-discriminant-induction/CI-04d-pencil-realizability

### Charts, W16, A1, degree (object = source chart)
IPWS | Constant-leading (4,6)/(6,4) chart: u integral over C[A,B] (Theorem 46) | W/CHART-gcd2; W16:5 (shard older-lanes)
IPWS | Nonconstant leading, coprime (d,N): reduces to constant-leading; u integral | W/CHART-nonconstant-leading (followup review)
IPWS | Depressed-cubic charts: u integral for every N; coprime (4,5) | W/CUBIC-cascade (repair review)
AP | Uniform Lemma N at constant rho is equivalent to JC2 (Theorem J) | W/CHART-gcd2-uniform
COND | One-prime monomial Jacobian target = JC2 restricted to smooth one-prime maps (mu>1 clause vacuous) | W/ONE-PRIME-monomial-jacobian; W/R1-embedding-E-in-Y (Part A normal form, repair)
IPWS | W16 same-carrier admission; selected-prime coverage; singular retained chart; DT/DW, LOC, MU | docs/route-ledger.md (W16 rows); R/w16-boundary-coupling; class-wide application FAIL-WITH-SCOPE FA/review-gap-luna-20260922/
AUTH | Admission theorems for residue degree >=2, singular Y_j chart, several primes (exclude nothing) | W/ADM-singular-residue (review: COND)
IPWS | A1 fixed degree: no all-order degree bound (retained-pole control) | R/a1-fixed-degree; research/route-A-20260922/A1-* (FD vacuous for actual Keller)
IPWS | Heitmann gcd>=16 is a lower bound; GGV lineage retired; 5 blocked inferences REF | docs/literature.md; docs/proof-graph.yaml blocked_inferences (shard older-lanes GGV:7-11)

## By mechanism
Format: `mechanism | can | cannot | best reviewed statement | refutations and controls that limit it`.

Abelian consumer (G2) | excludes any complete divisor with cyclic complement | nothing with nonabelian pi_1 | UNBLOCK_20260920_ABELIAN_COMPLEMENT_AUTOMORPHISM | none needed; it is the terminal step of every pi_1=Z scan
Universal space / Lemma S / Lemma L / line certificates | universal group Z per stratum, transferred to members off Sigma | members on Sigma or the nonbirational locus without an adapter | T/25-28 (IPWS-scope), C/122-125, C/194, C/243 (note-40 adapter), C/264 | C/119 (T/25 section 3 false for noncoprime), C/120, C/121, C/193, C/200; T/25 nonbirational clause REF
Conductor / rigidity dichotomy | nonrigid coprime => cyclic; floor 2*delta_bad>=s-1; indecomposable projection dichotomy | rigid (R1) members | C/290, C/269, C/283, C/298, C/301, CONDUCTOR_DELTA_SOURCE_FLOOR | C/225 (T/39 Thm T module claim), C/227, C/286; T/44 Mueller list WRONG
Nori / Neumann-Norbury splice | abelian complement for nodal and one-place splice-positive curves and unions | cusps beyond the cost bound; curves failing (M) | C/1-2, C/11, C/16-18, C/188-190; NN QC C/8 | R/r3-nn-scope ((M) fails for a 2-Puiseux-pair curve); C/88 controls
Braid marking (B_n + C3P + C4 transitivity + support weight / Euler) | graph duals, first-E6 duals, their unions | complements that are not braid groups; nonsquarefree boundaries without a root adapter | C/84-85, C/134-139, C/136-138, C/147-185 | C/88 (membership != B_n), C/92 (root map noninjective at E6), C/96 (product P false), T/09 (C2-C4 alone insufficient)
Source interface + local retention (C/31, C/126, C/201) | turns any marked local data into source Euler equations | produce generation or marked data | C/31, C/67, C/126, C/201-202, MISSING_BRANCH_SEPARATION | C/59, C/62 repairs; G0 still AUTH
Same-tube fixed sheet (C/284-285) | excludes a divisor once tube-whiskered local groups jointly generate | supply generation | C/284-285; R1_K38_LITERAL_MEMBER_EXCLUSION, C/293, C/307 consume it | C/295 ((ALL) false), C/302 (normal closure + C1-C4 + Euler does not give local generation)
Gen_P / CLEAN-CHAIN / tube generation (producer) | per-type closure by one clean member + transport; Theorem S; Gen_3 | a uniform basis; nonabelian curves at G level | W/R1-fold-inclusive (IPWS), R/r3-tube-generation (IPWS-scope), R/r1-r4-tube-chain-n3 (IPWS-scope); W/R1-clean-chain Thm T (AP) | STRAIGHT-ARM REF (W/R1-straight-arm), star-of-disks REF (W/R1-nofold), w4r2 dirty basis (R/w4r3-gen-p-shelling); (EXISTS)/(BAD) OPEN C/295
Budget (B) / excess / Sigma / HB identity | pointwise bookkeeping; E=0 closure; the only place the plane enters | any integer contradiction alone (fold cusp passes all but (B)) | R/genus-drop-attack, HB_RESIDUE_BRANCH_GATE, R/zero-excess-orevkov | R/coordinate-squeeze, R/global-inequality, R/excess-one Claim I, R/excess-cost calibration
Zero excess (Orevkov 5.2) | E=0 with abelian O(S_F) | E>=1 | R/zero-excess-orevkov | fold-cusp control (E=1, nonabelian S_3)
PB boundary homology / rank deficit | boundary rank, meridional-link exclusion, one-cusp profile d=2,3 | d=5,u=1 (Delta_PB=0); actual-curve presentation adapter | BT/01-02, T/04 review, C/222 | C/306 (adapter unproved), R/w3r2-pb-defect-formula
T1-T3 / Ramanujam / Seifert filling | exact counterexample test (T/19); genus-0 Seifert base constraint | a universal incompatibility (equivalent to JC2) | T/11, T/19, C/65-C/75 (T3 repair), FP/T123/actual-gluing/01-02 | C/58 (original T3 bridge REF), FP/T123/global-balance/02 (degree-10 control passes both signs), FP/T123/retention-separation/04 (A_210 passes C4)
Stein trace / marked cap | closes I<=1 and, conditionally, one- and two-prime rigid cells | I>=2 cap entrance; hM>=3; f>=2; singular Y | R1_I_LE_ONE_COMPOSITION, R1_SMOOTH_ONE/TWO_PRIME_STEIN_TRACE_EXCLUSION (COND on cap) | FA/06 R1-R5, R6(a); W/SI-bridge-B (B!=0 branch open)
Product splitting (Oka-Sakamoto, cone pairs, R_k, graph peeling) | union complement = product; reduces to one ramified component | exclusion by itself; non-transverse or r,r'>=2 mixed position | R/r3-r6-union-reduction-k, R/r2-r5-cone-pair-product, Oka-Sakamoto QC | R/r3-r6-lit-domrina-oka review (distinctness bridge REF); R/w4r1-mixed-type-union-product section 5 (peeling cannot reach r,r'>=2)
Lin-Zaidenberg / Palka | simply connected or unibranch curves are x^k=y^l | anything multibranch | NODE_FREE_EXCLUSION; LZ statement QC | Doklady sketch only (R/literature-t3/audit-2.md)
Low-degree literature (Orevkov, Domrina) | mu<=4 | mu>=5 | QC rows above | none
Burau / finite classical images | excludes Burau specializations and classical images for the quartic | general braid covers | C/35, C/39-40 (C/48, C/50), C/41 (C/44) | T/09 Burau-342 passes C2-C4
Kaliman fibre connectivity | group-level condition at collisions | original coordinate pencils (Kaliman changes coordinates) | T/10 (COND) | C/36 correction; hazard r20-kaliman-transfer REF
Unibranch / reducible saturation | upper bound n_y<=b_y d-(b_y-1)mu | lower bounds or generation | C/251-252, C/262-263, C/287-292 | none (upper bound only)
Parity-spectral / disjoint ADE template | complete classification of disjoint unions | intersecting unions | C/222, C/250, C/253-261, C/270-276 | FP/UNIFORM/parity-spectral/04 (finite homology control)
Deepest-level corridors | explicit deepest members, one at a time | a uniform deepest-level producer | C/280-282, C/293-294, C/303, C/307 | C/280 (no collapsed fibre), C/303 (no simple forest in fixed projection), lam=3 (W/SI-deepest-residual)
BMY orbifold inequality | mixture identity (**) | fold cusp (lc wall), cost-1 points (adds slack) | none reviewed | R/w4r2-bmy-interpolated-local-cost (vacuity REF)
Twisted divisibility (Libgober, Cogolludo-Florens) | divisibility of Alexander-type invariants | exclude the fold cusp | QC R/w5r1-lit-libgober-twisted-divisibility | fold-cusp control satisfies it
Genus drop / connection / no slack | reformulates JC2 in a Kaliman direction | any intermediate producer (none has slack) | R/no-slack-genus-drop, R/drop-sites-target | Briancon control drops genus without a mate; lane RETIRED (PLAN)
W16 / chart integrality | per-bidegree integrality theorems | a uniform Lemma N (JC2-hard) or class-wide source application | W/CHART-*, W/CUBIC-cascade, R/w16-boundary-coupling | W/CHART-gcd2-uniform Thm J; FA/review-gap-luna-20260922 FAIL-WITH-SCOPE; composite-gcd controls REF
A1 fixed degree / GGV / approximate roots / Newton | degree controls | any all-order bound | R/a1-fixed-degree; docs/route-ledger.md R23-R28 rows | retired lineages (docs/frontier-index.md tail); blocked inferences REF in docs/proof-graph.yaml
Iteration F^n | exact missing-data dictionary | a linear lower bound in mu^n | R/iterates (AP) | pseudo-planes satisfy mu<=lambda
RK control factory | nonabelian rho controls on open Omega | a Keller map on C^2 | R/r1-rk-controls-t123 (Lemma R) | none (control only)
DC2 / HC4 lifts | Weyl algebra and Hessian reformulations | separate mu=1 from mu>=2 | docs/lifts-cannot-escape-jc2-20260922.md | parked (docs/route-ledger.md)
Characteristic p Frobenius | exact transition determinant | anything beyond Nousiainen 1981 | UNBLOCK_20260920_FROBENIUS_ROUTE_NOUSIAINEN | REF as a route
Monodromy classification (Mueller 1995) | finiteness of exceptional primitive groups | the exact list in T/44 | C/283 prime-degree case proved directly | T/review-mueller-sonnet (12 sporadics, no A_4 quartic)

## Stale or superseded statements
Format: `X (claims OPEN / residual / as stated) | Y (settles or supersedes it)`. Items marked [merger] come from this merge's cross-check of T/47 section E and docs/frontier-index.md; the rest come from the shards.

docs/frontier-index.md "evidence: ONE curve, (3,4) two-cusp B_4 ... none passes two tests" | C/72, C/80 (IPWS full exclusion), C/84-85, C/127-128 [merger]
docs/frontier-index.md residual "graph duals, non-ordinary members, m'>1, REDUCIBLE UNIONS, T123 gluing" | graph duals: C/84-85, C/134-139, ALL_CONTACT_CUBIC_FIRST_E6_UNIONS; the exact residual is FA/06 section 9 (R1-R7, G0) [merger]
docs/frontier-index.md "(2,3) h=3 mu=12 OPEN ... a pass would be a COUNTEREXAMPLE" and "DEAD (unreviewed)" | R/mu12-nodal-cubics (AP+ECS), R/r2-union23-t1 (IPWS generic), R/zero-excess-orevkov applications (IPWS) [merger]
docs/frontier-index.md "FOUNDATION GAP: note 47 ... review order never run" | T/review-foundation-a-opus and T/review-foundation-b-opus ran (T/25-28 IPWS-scope); C/119-125; C/243 reviews note 40 [merger]
docs/frontier-index.md "r1 edge-polynomial: (3,5) -> L5 open" and "edge-scan: (3,5) blocked, no meridian labels" | same curve excluded: C/205-206 CUSP_A4_QUINTIC_EXCLUSION (orbit uniqueness C/203-204), R/r2-l5-edge-sigma, R/r3-tube-generation [merger]
docs/frontier-index.md "w3r3 cusp-pencil-profile-abelian: pi_1=Z all d>=2 (route A, IPWS)" | the packet states route A is AUTHOR-PROOF, not reviewed (overclaim in the index) [merger]
docs/frontier-index.md w5r3 curve-B U_rho OPEN and class1 sibling screen | curve B and siblings are ordinary (4,5) curves: C/84-85, C/127-128 exclude them [merger]
docs/frontier-index.md w5r3 N1 model "rho(v)!=1 open" | A_2 + nodes has I=1: R1_I_LE_ONE_COMPOSITION; mu=4 also dead by Domrina 2000 [merger]
docs/frontier-index.md w5r1 class2 and w5r2 smooth-branch scans (search for a nonabelian all-smooth-branch curve) | an irreducible divisor with only smooth branches has I=0 and is excluded by HB_RESIDUE_BRANCH_GATE (FA/06 I.MB0) [merger]
docs/frontier-index.md "r3-r6-union-reduction-k: mixed-type union case OPEN" | Oka-Sakamoto QC (transverse, d1*d2 distinct points) and graph peeling (one (1,n) component) give products; OPEN only for r,r'>=2 non-transverse [merger]
PLAN.md queue row "Covering route, note-47 residual list ... reducible-S_F survivors" | the listed union survivors are dead (rows above); FA/06 section 9 is the current residual [merger]
T/47 E.1 "(3,8) A_2+A_8 residual" and T/41 "handed over UNRESOLVED" | R1_K38_LITERAL_MEMBER_EXCLUSION (W/R1-k38-full-factorisation, IPWS); R/w6r1-rigid-38-cusp-a8-genp reran it after R/relation-r1-programme flagged this [merger]
T/47 E.3 "Chebyshev, A_4 quartic, PSL(2,q)/sporadic" | no A_4-quartic exception exists and the sporadic list has 12 entries (T/review-mueller-sonnet); prime degree proved directly C/283 [merger]
T/47 E.6 "Reviews outstanding: Lemma S, presentations, Lemma L, M's member adapter" | T/25-26 (review-foundation-a-opus), T/27-28 (review-foundation-b-opus), C/243 (note 40) are IPWS-scope; Theorem P/T and union products remain author [merger]
T/47 E.2 "decomposable p" | nonrigid members with decomposable p are cyclic by C/290; only rigid decomposable members remain [merger]
T/47 E.5 "non-generic mutual position" | closed for ordinary/cubic/first-E6 graph-dual components at arbitrary contact (C/173-185); remains for other components (FA/06 II.2.b, R7) [merger]
R/relation-r1-programme "the live NA_rho content is h>=2" | one A_2h + nodes has I=1; R1_I_LE_ONE_COMPOSITION excludes the coprime case (FA/06 check K2 pending) [merger]
R/w3r1-l1-stable-letter-adapter, R/w3r2-pb-defect-formula "d=5,u=1 not excluded, needs T1" | R/w3r3-w3r3-cusp-pencil-profile-abelian: pi_1=Z for the whole profile (AP), so every marked action is vacuous [merger]
R/r2-union23-t1 "nongeneric strata OPEN" | R/mu12-nodal-cubics Theorem D covers every position (AP+ECS) [merger]
C/19 half-twist normal-generation theorem NOT LOCATED | false: T/09 Burau-342 has N_ret=N_half=H (T/08 section 7) [merger]
C/27 full-image B_4 positivity OPEN | bypassed for the quartic by C/72, C/80 (support-weight route) [merger]
C/64, C/66 generic centralizer transport (P) OPEN | C/70, C/77 (onto C_Bn), C/79, C/82 (all of W); family closed C/84-85
C/92, C/97 first-E6 source adapter open; C/108 obligation 2 | C/129-139 (all degree n>=5), C/102-103, C/111-116 (degree five)
C/78 radial-field extension gap | C/83 (repair PASS)
C/120 member adapter FAIL-WITH-SCOPE | C/122-125, C/243
C/153 transversality set T empty as written | transport v2 used by C/154-155
C/159 composition conditional on a stale adapter review | ALL_CONTACT_CUBIC_FIRST_E6_UNIONS and ORDINARY_FIRST_E6_UNIONS are IPWS in docs/proof-graph.yaml
C/196 all-r Chebyshev exclusion pending marking | C/197-199, DISJOINT_QUADRATIC_NODAL_EXCLUSION
C/278 root-of-unity (3,5) gap OPEN | C/rootunity-zvk-20260921/02, C/297
C/58 "one place at infinity => E_j smooth disc" (T/17 bridge) | REF; narrower T3 repair C/65, C/69, C/75
C/21 standalone marking | read only through C/63; C/26 refutes the literal identification
C/62 affine-family suffix without R=empty split | repaired C/31 text, C/67
C/41 Burau t=-1 formulas as written | usable only in the C/44 convention
C/7, C/15 single-shift controls | C/16, C/18 (all degrees, all k)
C/72 single quartic | C/84-85 (n>=4 family)
T/22 section 6, T/23 section 2, T/24 section 3 | withdrawn by T/25 section 0 and C/88, C/91
T/25 section 3 "every member slice contains a generic fibre" | false for noncoprime degrees (C/119); C/124-125 corrected
T/29 rows tacnode35, E6_57 | certify other strata; joint certificates E6_joint_57, tacnode_joint_35_lam2 (review-foundation-b-opus)
T/30 section 3(ii) fixed-p transfer | withdrawn; T/35; C/121
T/32 section 6 codimension n; T/32 section 8 constant leading coefficient | C/117-118 (codimension k+1); C/144 (counterexample); bypassed by C/168-176
T/34 first criterion (triple rank alone) | C/193-194 (pair separation + triple rank)
T/36 Theorem M universal member claim | C/200 (REPAIR); T/40 + C/243 supply the adapter
T/37 section 8 A_(2k+2) slogan | C/204 (false)
T/39 section 8 two "genuine R2" examples | C/r2-example-rigidity-repair-20260921.md (AP: they are rigid R1)
T/39 Theorem T generator in L_0 | C/225-226 (generator in the saturation)
T/42 deepest universal-group-Z deduction; T/42 section 6 | C/277 (withdrawn), T/42 section 5 (6 p only), C/286 (FAIL-WITH-SCOPE)
T/44 and PROPOSED-STATUS item 27 sporadic list | T/review-mueller-sonnet/correction-mueller-1995.md
T/10 exclusion via fixed quartic pencils | C/36 (Kaliman changes the first coordinate only); the 342 cover dies by T/09 anyway
T/17 section 9, T/18 sections 2, 5-7 | corrected / withdrawn in place
W/ACQ-no-stalling Theorem A | W/ACQ-repair (COND)
First REPAIR reviews of W/CI-04, W/CUBIC-cascade, W/CHART-nonconstant-leading, W/R1-fold-inclusive | later PASS-WITH-SCOPE reviews in the same packets
W/SI-bridge-B Lemma Lambda | Astra W/SI-stein-trace/bridge-b-astra (reviewed source)
R/unions-realize "(2,3) h=3 mu=12 OPEN, needs T1" | R/mu12-nodal-cubics, R/r2-union23-t1
R/r3-r6-lit-domrina-oka "Domrina Part II new" | already AUDIT-DOM00-T1
R/w3r1-l1-lit-oka-domrina "Oka-Sakamoto unconditional" | review: needs d1*d2 distinct transverse points
C_20260921_MISSING_BRANCH_SEPARATION H_1(boundary)=0 hypothesis | R/genus-drop-attack Theorem A removes it
FP/T123/actual-gluing/07 cited as IPWS | review-sonnet: COND
R30/primitive-primary-mechanism-author-proof-20260919.md general form | R30/64 (REF at all-positive-parameter scope)
R30 frontier-* marked RET (docs/repo-atlas.md) | exception: R30/frontier-essential-jets-20260920/06 missing-sheet Euler identity is live (IPWS)
Connection denominator / lattice / jet gates | R/no-slack-genus-drop (lane = terminal contradiction; RETIRED)
W16 "non-A1 missing prime" alternative for R5 | W16 selected-prime coverage (docs/route-ledger.md)

## Open gaps, deduplicated
Format: `gap (FA/06 cell) | best existing partial result | path`. The first eight are the covering-route residual of record; the rest either sit inside one of them or are mechanism gaps.

G0 (root interface): mu>1 => complete reduced nonproper divisor with A1-normalized components | two author routes plus QC imports CHAU07-EQ, JEL93-T15, CHAU04-T1 | FA/05-keller-to-divisor-interface.md, FA/06 root row, R19_NONPROPER_PRIMARY
R1 cap entrance at I>=2 (I.MB2.cop.rigid.1p, COND): marked-cap/end contract for coprime rigid sources, one smooth residue-one prime | Stein-trace exclusion given the cap; cap derived only at I=1; smallest instance rigid (4,s), s in {5,7}, two multiplicity-two branches, >=1 node | R1_SMOOTH_ONE_PRIME_STEIN_TRACE_EXCLUSION, R1_CAP_CONTRACT_ADAPTER, FA/06 section 9
R2 two-prime simultaneous cap (I.MB2.cop.rigid.2p, COND) | two-prime Stein-trace exclusion given the simultaneous cap; no instance on file | R1_SMOOTH_TWO_PRIME_STEIN_TRACE_EXCLUSION
R3 hM>=3 missing primes over an irreducible C (RED) | none beyond C/284-285 consumers; existence of such sources undecided | FA/06 section 9
R4 residue degree f_j>=2 (RED) | HB identity forces f=1 at b=2, I_out=1; admission theorems exclude nothing | HB_RESIDUE_BRANCH_GATE, W/ADM-singular-residue
IPWS | Every actual index-three missing component has global residue degree f in {1,2}; f=2 is smooth along the component, has one (m,2m-1) critical branch, and forces mu>=11 (ADM only bounds local f_z) | C_20260923_INDEX_THREE_RESIDUE_COVER_BOUND; docs/cubic-ramification-and-residue-cover-bound.md; docs/audits/cubic-ramification-luna-20260923.md
R5 positive-loss singular Y (RED) | BGV Cor 11.4(1) makes actual missing M_j themselves A1; reviewed cyclic-chart surplus gives B>=#Sing(Y) and closes the zero-loss singular entrance, while positive-loss singular Y remains | A_20260923_CYCLIC_CHART_LOCAL_SURPLUS, FA/08 section 3
IPWS | R5(ii) one-prime singular-Y, non-special coprime, residue-one, V0 solid-torus (t<=1) sector excluded at all degrees and every D>=2: actual source trace plus all-degree arithmetic leaves k=1 or 2; Stein adjunction kills the unknot case, and RP3 filling uniqueness kills the two-strand case. The t=2 case is separately closed below; multiprime cells are outside this result | C_20260923_R5_ONE_PRIME_SINGULAR_SOLID_TORUS_EXCLUSION; research/autonomous-20260923/r5-positive-loss-max/proof.md and review-luna/review.md
IPWS | R5(ii) one-prime singular-Y, non-special coprime, residue-one, two-cone V0 (t=2) sector excluded at every degree: Theorem R identifies the actual marked fibre and discharges the old row-8c premise; signed Euler data, actual cable trace, Stein/MPV inequality and positive-braid tau give a contradiction. Together with the prior t<=1 exclusion this closes the full one-prime singular sector at this exact source contract. Multiprime and special/reducible ends are outside this result | C_20260923_R5_ONE_PRIME_SINGULAR_TWO_CONE_EXCLUSION; research/autonomous-20260923/r5-hm1-t2-composition-low/proof.md and review-luna/review.md
IPWS | R5(ii) exactly two missing primes, one singular with its unique quotient chart and one smooth, excluded at all degrees and Seifert cone patterns for the actual non-special coprime marked end: Theorem R supplies both fibre-degree-one corners, the two actual normal handles lie in one source trace, and the smooth capped surface violates Stein adjunction, including the zero-square case by its nonzero cross-pairing. This result alone does not cover two singular primes, hM>=3, or special/reducible ends | C_20260923_R5_TWO_PRIME_ONE_SINGULAR_EXCLUSION; research/autonomous-20260923/r5-hm2-t0-stein-low/proof.md and review-luna/review.md
IPWS | R5(ii) H>=3 mixed singular/smooth missing primes excluded at every degree and quotient order for the actual irreducible non-special coprime marked end: all quotient caps and handles assemble on the original S3, the H−2 Euler term survives singular-index cancellation, and one smooth capped surface violates Stein adjunction. With the reviewed H=2 result, every mixed R5(ii) source at this contract is closed; all-singular cases are treated below | C_20260923_R5_MULTIPRIME_SMOOTH_CAP_EXCLUSION; research/autonomous-20260923/r5-hmge3-smooth-cap-low/proof.md and review-luna/review.md
IPWS | R5(ii) exactly two singular missing primes excluded for the actual irreducible non-special coprime marked end at all degrees, quotient orders and Seifert patterns: the actual simultaneous two-cable trace gives an explicit positive-square compact class in the whole resolved normalizer core; its outer boundary is a lens space, and a same-boundary Stein deformation contradicts the Ozsvath--Szabo L-space filling theorem. The H>=3 extension is treated below | C_20260923_R5_TWO_SINGULAR_LSPACE_EXCLUSION; research/autonomous-20260923/r5-two-singular-trace-low/proof.md and review-luna/review.md
IPWS | R5(ii) all-singular H>=3 excluded for the actual irreducible non-special coprime marked end, arbitrary H, degree and quotient orders: the all-H actual cable form has a positive-square integral class in the whole resolved normalizer core; every normal filling is regular, so its same-boundary Stein deformation fills a lens space, contrary to Ozsvath--Szabo. With the prior one-prime, mixed and H=2 results, the full non-special coprime marked R5(ii) sector is CLOSED. Special/reducible ends remain in R6/R7 | C_20260923_R5_ALL_SINGULAR_MULTIPRIME_LSPACE_EXCLUSION; research/autonomous-20260923/r5-all-singular-hge3-low/proof.md and review-luna/review.md
IPWS | Same e=3 missing-prime cycle at an isolated global degree-(2,3) cusp is fixed by the positive weighted infinity fibre, with no smooth-Y assumption; the reviewed w10r3 marking excludes the cuspidal attachment of the separated row-8c (N)/(1,9) o=3 leaf. Nodal attachments, arbitrary full-link fibre slopes and general row 8c remain OPEN | C_20260923_ROW8C_E3_CUSP_INFINITY_TRANSPORT; research/autonomous-20260923/row8c-missing-cycle-transport-low/proof.md and review-luna/review.md
IPWS | At an isolated ordinary node on an actual global degree-(2,3) component, the same residue-one e=3 missing-prime cycle has weighted peripheral fibre action m^4=m, a 3-cycle: both node-preimage factors are trivial on that selected cycle but the +4 framing remains. This permits the marked nodal o=3 action conditionally, without realizing a Keller source or settling general row 8c | C_20260923_ROW8C_NODAL_E3_PERIPHERAL_ACTION; research/autonomous-20260923/row8c-nodal-same-cycle-low/proof.md and review-luna/review.md
IPWS | Row-8c (N) E1-face control: the lawful beta=f^4 compactification gives v_E1(u)=1, refuting the proposed universal ray (-1,3) and raw lambda=f^3u. The corrected residue lambda=y'/f^2 keeps the square/cube Keller leading face, but horizontal-zero counts require nonnegative corner defects; E2 still gives -v_E2(R)=deg_u R. This retires only the unqualified face-only reduction; NQ and non-extremal row 8c remain OPEN | C_20260923_ROW8C_E1_FACE_CORNER_DEFECT_CONTROL; research/autonomous-20260923/row8c-e1-face-low/proof.md and review-luna/review.md
IPWS | Row-8c first non-extremal z=(0,3,1) control: the lawful beta=l f^2 marked source and P=f^8u^2+bu+c give all stated P-side valuations and no critical point, so the P-only quadratic critical-value route fails. Any polynomial mate regular at M is constant with P on u=0, excluding this example from Keller data. This control alone does not settle Keller-specific or general row-8c cases | C_20260923_ROW8C_QUADRATIC_SUBMERSION_CONTROL; research/autonomous-20260923/row8c-quadratic-critical-low/proof.md and review-luna/review.md
IPWS | First non-extremal row-8c z=(0,3,1) excluded for any actual Keller pair supplying the stated original marked bb2 plane chart, arbitrary lawful beta and all polynomial mate degrees: the leading-u Jacobian descent makes P's quadratic coefficient a square; the quadratic-fibre mate equation and joint same-M regularity force its odd part to vanish. Universal applicability of this chart to residual row 8c remains OPEN | C_20260923_ROW8C_JOINT_MATE_QUADRATIC_EXCLUSION; research/autonomous-20260923/row8c-joint-mate-low/proof.md and review-luna/review.md
IPWS | First proper-power AM-stuck row-8c N face (14,21) excluded in the exact marked original-plane chart, arbitrary lawful beta and polynomial mate degree: E1/N force P quadratic with A=a^2, deg A=8, ord_0 A=6, so a has a simple root; the quadratic-fibre differential makes a polynomial constant-Jacobian mate impossible. This is beyond AM1's primitive exclusion, but other AM-stuck faces and general row 8c remain OPEN | C_20260923_ROW8C_AM_STUCK_14_21_EXCLUSION; research/autonomous-20260923/row8c-am-stuck-quadratic-low/proof.md and review-luna/review.md
IPWS | In the exact global original-plane bb2 chart, E1 pole a gives deg S<=a+4deg_u S; fixed-output descent from the gcd>=16 Keller bound excludes pN<=47 and qN<=43 without bounding the mate degree. The pN=38 AM-stuck family is closed at this chart scope; chart universality and general row 8c remain OPEN | C_20260923_ROW8C_E1_POLE_DEGREE_TRANSFER; research/connector-20260923/row8c-pole-degree-transfer/proof.md and review-luna/review.md
IPWS | At the same marked chart/twig contract, the published 108 maximum-degree bound excludes simultaneous pN<=180 and qN<=176, including proportional (2h,3h) for h<=58. This is a two-output condition; outside the box and chart universality remain OPEN | C_20260923_ROW8C_TWO_OUTPUT_DEGREE_BOX; research/connector-20260923/row8c-pole-degree-transfer/two-output-extension.md and review-luna/two-output-review.md
IPWS control | Row-8c j=2 (1,2,3) Q-side transport mismatch fails: an explicit connected 54-sheet P2 cable cover with marked inner R9/R9/M36, corrected d=2 lattice and reviewed V meridian transports exactly to (23,15); both unknotted and knotted topological S3 completions exist. This is not a complementary P1/P2 cover or Keller source; Kc and general row 8c remain OPEN | C_20260923_ROW8C_TWO_LEVEL_Q_TRANSPORT_CONTROL; research/autonomous-20260923/row8c-two-level-transport-low/proof.md and review-luna/review.md
IPWS control | The unqualified cubic Keller-mate discriminant-square inference is false even for an automorphism: P=f+u^3+u, Q=u has J=1, polynomial inverse and nonsquare disc_u(P-t)=-4-27(f-t)^2. It does not satisfy marked row-8c E1/N hypotheses, so a source-specific cubic theorem and general row 8c remain OPEN | C_20260923_ROW8C_CUBIC_DISCRIMINANT_CONTROL; research/autonomous-20260923/row8c-cubic-discriminant-control/proof.md and review-luna/review.md
IPWS | Every plane Keller pair with one output of exact degree two in a specified global source coordinate has constant quadratic coefficient and normal form P=v^2+cf+d, Q=E(P)+sv; the displayed polynomial inverse verifies all four identities. This is class-wide and needs no marked geometry, but arbitrary Keller pairs are not shown to have this form | C_20260923_QUADRATIC_SOURCE_COORDINATE_INVERSE; research/autonomous-20260923/quadratic-keller-classification-low/proof.md and review-luna/review.md
IPWS | Every plane Keller pair with one output of exact degree three in a specified global source coordinate has constant cubic coefficient and normal form P=v^3+c1v+lambda f+c0, Q=E(P)+sv; the explicit polynomial inverse gives all four identities. No mate-degree bound or marked geometry is needed for this class. The row-8c u-degree-three exclusion additionally requires its actual global chart; composite u-degrees and JC2 remain OPEN | C_20260923_CUBIC_SOURCE_COORDINATE_INVERSE; research/coord-20260922/bb6-r8c-cubic-fibre-qk/proof.md and review-luna/review.md
IPWS | C_cop: a plane Keller pair in global C[f,u] is an automorphism whenever d=deg_u P>=2 is coprime to the least positive u-degree n of Q-E(P), with no bound on the mate degree. The Faber expansion and original-plane section force P=h(au+b(f))+lambda f, Q=E(P)+s(au+b(f)); the explicit inverse satisfies all four identities. In particular either output of prime u-degree implies inversion. No producer for coprime degrees of an arbitrary pair is known; JC2 remains OPEN | C_20260923_COPRIME_SOURCE_U_DEGREE_INVERSE; research/coord-20260922/bb7-c3-faber-prime-degree/proof.md and review-opus/review.md and review-luna/review.md
IPWS chart-scoped | Theorem T: in the exact global bb2 E1 p1=2 chart, a noninvertible pair has g=gcd(d,n)>=4, r=d/g>=2, and 16<=G=gcd(deg P,deg Q~)<=4g+1; the first residual d=8 has deg P in {32,34}. Uses the reviewed same-coordinate pole transfer and quoted Heitmann gcd bound. Chart universality and composite d remain OPEN | C_20260923_ROW8C_COPRIME_DEGREE_FLOOR; research/coord-20260922/bb7-c3-faber-prime-degree/proof.md and review-luna/review.md
IPWS chart-scoped | Refined first composite cell: in the exact bb2 E1 p1=2 chart, a noninvertible d=8 pair must have G=16 and s=n/4 odd >=9, hence deg P=32 and deg Q~=16s>=144. G=17 falls to primary-checked ABH94 or the reviewed prime-degree inverse theorem; G=16,s=1 to the reviewed fixed-output <32 bound; s=3,5,7 to primary-checked GGHV22. The first numerical pair (32,144) is OPEN, as are chart universality and JC2 | C_20260923_ROW8C_D8_REFINED_DEGREE_FLOOR; research/autonomous-20260923/d8-g17-prime-gcd-source-low/review-luna/review.md and research/autonomous-20260923/d8-g16-gghv-bound-low/review-luna/review.md
IPWS chart-scoped combination | On the common exact original bb2 chart of TD(iv) and Theorem T, reduced u-degrees have ratio (2,3) and ordinary degrees are (2G,3G), 16<=G<=2d+1. Reviewed GGHV22/ABH94 adapters leave G=36 or composite G>=42. Hence the first numerical noninvertible chart cell has u-degrees (18,27) and ordinary degrees (72,108), the GGHV exceptional pair; it is not a realization or exclusion. The previous d=8 (32,144) floor is superseded on this narrower shared chart, while arbitrary row-8c admission and JC2 remain OPEN | C_20260923_ROW8C_D18_FIRST_CHART_CELL; research/autonomous-20260923/row8c-d18-combination-review-luna/review.md
IPWS class-wide coefficient necessity | For an original-plane Keller pair P,Q in C[f,u] with deg_u(P,Q)=(8,4s), positive odd s, and nonconstant square leading coefficient alpha(f)^2 of P, alpha divides P's u^7 coefficient p7. Thus the u^3 coefficient of the quartic approximate root of P is polynomial. The proof uses the joint Jacobian, Faber expansion and original section; no chart or total-degree bound. The next coefficient, literal-output integrality, inversion and JC2 remain OPEN; a P-only family has a pole in the next coefficient but no Keller mate | C_20260923_ODD_S_FIRST_COEFFICIENT_DIVISIBILITY; research/autonomous-20260923/composite-degree-46-descent-low/odd-s-addendum.md and review-luna-odd-s/review.md
IPWS control | Approximate roots do not automatically transfer the Keller condition or produce coprime source u-degrees: the tame automorphism U=u²+f, H=U²+u, P=H²+U, Q=H has u-degrees (8,4), H the monic quadratic approximate root of P, J(H,Q-H)=0 and gcd(deg_u H,deg_u(P-H²))=2. A lawful two-output target transformation remains possible but requires proof; chart-specific/noninvertible descent remains OPEN | C_20260923_APPROX_ROOT_AUTO_TRANSFER_CONTROL; research/autonomous-20260923/approx-root-auto-transfer-control/proof.md and review-luna/review.md
IPWS route no-go | For positive source u-degrees d<N with neither dividing the other, any polynomial target automorphism leaves sorted u-degrees at least (d,N) and both divisible by gcd(d,N). In the first residual chart cell (8,4s), odd s>=9, target-only polynomial descent cannot reach the coprime-degree inverse theorem. Source-coordinate changes, literal-output integrality, joint Keller contradiction, and JC2 remain OPEN | C_20260923_NONDIVIDING_TARGET_DEGREE_INVARIANCE; research/autonomous-20260922/a1-approximate-root-descent-low/result.md and research/autonomous-20260923/target-degree-nondividing-review-luna/review.md
IPWS all-degree exclusion | Theorem L: no plane Keller map of any degree mu>=2 has complete ramified nonproper support equal to the III* (L) pair C:y²=x³, D_a:y²=(x-a)(x+a/2)², a!=0, up to affine equivalence; extra unramified components are allowed. The based fixed-line tangency relation plus source disjointness at D's self-node makes the cusp monodromy fixed-point free, contradicting the original-plane Euler budget. Opus and fresh Luna independently pass the all-degree proof; a separate degree<=12 GAP census with literal Python oracle is finite corroboration only. Nodal III*, other partners and JC2 remain OPEN | C_20260923_R7_L_ALL_DEGREE_EXCLUSION; research/coord-20260922/bl1-r7-L-deck-budget-lemma/proof.md and review-opus/review.md and review-luna/review.md; research/autonomous-20260923/r7-iii-star-l-full-budget-low/review-luna/review.md
IPWS conditional chart repair | In a full original-A2 SNC boundary with M(-1) leaf--E1(-1) valence two--E2, every extra irreducible leaf at E2 has self-intersection -1. If the Keller target map is resolved and kappa_M=2, it contracts the leaf, and its blowdown preserves X, S3, all other valuations, and the target map. The reviewer checked iteration over finitely many such leaves. This restores the bb2 twig only when the remaining corridor, weights, and markings already hold; arbitrary row-8c chart admission is OPEN | C_20260923_ROW8C_E2_EXTRA_LEAF_CONTRACTION; research/autonomous-20260923/row8c-actual-chart-admission-low/single-leaf-proof.md and review-luna/review.md
IPWS source-coordinate theorem | On the full original-A2 boundary, M(-1) leaf--E1(-1) full valence two--E2 yields a global polynomial coordinate f from the pencil |M+E1|, with E2 its section. If the original affine volume has order two at M, a complementary polynomial coordinate u gives deg S<=p_E1(S)+4deg_u S for every S in C[f,u], without E3/N or branch contraction. Stub admission from arbitrary row-8c cable data and N valuation identification remain OPEN | C_20260923_ROW8C_SHORT_STUB_COORDINATE_E1_BOUND; research/autonomous-20260923/row8c-actual-chart-admission-low/short-stub-coordinate.md and review-luna-short-stub/review.md
R4 index-three f=2 collapsed-fibre adapter | IPWS finite-map control refutes the residue-geometry-only implication; the control has nonconstant Jacobian, etale A1 x Gm, and cost mu rather than mu-1, so the original-plane producer remains OPEN | C_20260923_R4_RESIDUE_COLLAPSE_CONTROL
IPWS | LC-k smooth local torus-cusp germ with one ramification curve and arbitrary residue degree k: the marked source S3, regular-fibre orbit c=k*beta, local linking and orbifold Euler force alpha*e=beta*((p+q)k-1) and N=p*q*e*k^2/((p+q)k-1). Necessary signature only, not a Keller-source construction | C_20260923_R4_TORUS_CUSP_RESIDUE_SIGNATURE; research/connector-20260923/torus-cusp-residue/proof.md and review-luna/review.md
IPWS | Actual-source LC-k applications at the ADM/BGV contract: each missing prime has at most one bad torus-cusp normalization value; index-four components whose individual image branches are smooth or ordinary cusps have f=1 and smooth Y along the prime; odd-prime ordinary-cusp passports constrain f, pure-power residue map and component cost. General R4 f=2 remains OPEN | C_20260923_R4_TORUS_CUSP_SOURCE_PASSPORTS; research/connector-20260923/torus-cusp-residue/source-applications.md and review-luna/review.md
R6 special infinity H_B (I.MB1.np; I.MB2.np.protected-rigid; RED after r=1 descent) | explicit deepest members (C/280-307), 6 certified p (T/42 section 5), SI chain COND, 7 end covers of (4,6)/(4,10) excluded; the irreducible (4,6), I=1 R6(b) source profile is closed by separately reviewed special/generic theorems, while other types, I>=2, and rigid p=t^4+4t members with two bad points remain | C_20260922_SI_* nodes, W/SI-bridge-B, W/SI-deepest-residual, C/286, C_20260923_IRREDUCIBLE_R1_WALL_DESCENT
IPWS | Entire actual special-infinity (4,6), I=1 irreducible A1-normalized cell excluded: multibranch source has mu=2e<=8 by a new cusp bound and the reviewed bounded end-cover census; node-free complement already excluded | C_20260923_R6_SPECIAL_46_I1_EXCLUSION; research/autonomous-20260923/r6-special-infinity-max/review-luna/review.md
IPWS | Actual generic-infinity (4,6), I=1 irreducible multibranch e=5, mu=10 source excluded: its marked C_(2,11)(T(2,3)) end forces either a filled D2(2,8) piece or a degree-ten one-boundary trefoil cover inside the original S3, each contradicting H1=Z. The special-infinity cusp cutoff is not used; later e extension is below | C_20260923_R6_GENERIC_46_I1_E5_EXCLUSION; research/autonomous-20260923/r6-generic-46-i1-low/proof.md and review-luna/review.md
IPWS | Actual generic-infinity (4,6), I=1 irreducible multibranch e=6,7,8,9 sources excluded: the cap gcd(e,8) cable alternatives give torsion or an impossible even-degree one-boundary trefoil cover; e=6 uses the complete two-companion degree budget, e=8 the peripheral relation eliminates external retained leaves. The odd-index argument covers every odd e>=3 at the same source contract; lower-index full-cell composition is separate | C_20260923_R6_GENERIC_46_I1_E6_E9_EXCLUSION; research/autonomous-20260923/r6-generic-46-i1-low/extension/proof.md and review-luna/review.md
IPWS | Entire actual generic-infinity (4,6), I=1 irreducible A1-normalized cell excluded: node-free sources are already excluded; multibranch sources have mu=2e and 2<=e<=9, generic a2=11 lies in the reviewed e=2,3,4 bounded census, and separate Luna-reviewed arguments exclude e=5..9. Together with the separate special-infinity theorem, this closes the (4,6), I=1 R6(b) source profile; other R6 types, I>=2 and depth>=2 remain OPEN | C_20260923_R6_GENERIC_46_I1_FULL_EXCLUSION; research/autonomous-20260923/r6-generic-46-i1-low/composition/proof.md and review-luna/review.md
IPWS | Uniform algebraic cusp ceiling: every birational degree-(4,6) polynomial plane curve excludes finite (2,N) branches for odd N>=11, without an infinity hypothesis; a (2,9) curve attains the sharp ceiling. At the reviewed actual I=1 multibranch source entrance this independently excludes e>=6 via N=2e-1. It shortens the closed generic cell's proof but does not address other degree types or unrestricted JC2 | C_20260923_R6_46_UNIFORM_CUSP_CEILING; research/connector-20260923/r6-46-uniform-cusp-ceiling/proof.md and review-luna/review.md
IPWS | Actual special (4,10), I=1, a2=17, e=5, mu=10 marked-end source excluded: every connected cable/companion star inside the original S3 violates one-boundary homology, exact orbifold Euler and root constraints after all retained fillings are counted. The written proof is independently Luna-reviewed; its later-committed author checker runs but was not part of that review. This parent theorem alone addresses e=5; its full j=3 extension follows below | C_20260923_R6_SPECIAL_410_A17_E5_EXCLUSION; research/connector-20260923/r6-c25-a17-e5/proof.md and review-luna/review.md
IPWS | Entire actual special (4,10), I=1, j=3/a2=17 finite-multibranch source sector excluded at all indices: uniform companion bound and Hermite lattice rule exclude gcd(e,10)=1,2,5; e=10 is excluded separately; the actual infinity branch (6,10,13) has delta 24, so finite delta 12 forces e<=12. Node-free complement has a separate reviewed exclusion. Other (4,10) ends, generic infinity, I>=2 and unrestricted JC2 remain OPEN | C_20260923_R6_SPECIAL_410_A17_FULL_EXCLUSION; research/connector-20260923/r6-c25-a17-e5/extension.md and review-luna/extension-review.md
IPWS control | I=2 scalar source ledger, separate local finite germs and chart-tail congruences do not force the I=1 one-prime conclusion: e=4,c=2,J=2,L=0,mu=9 survives exact nonnegative counts, and a special degree-(4,6) curve has two cusps and four nodes. No protected-rigid or global Keller source is realized; SP1/SP3 remain OPEN | C_20260923_R6_I2_SCALAR_ONE_PRIME_CONTROL; research/autonomous-20260923/r6-i2-sp-producer-low/proof.md and review-luna/review.md
R7 intersecting nongraph unions H_C (II.2.b, RED) | graph-dual/first-E6/cubic unions closed at any contact; nodal unions, translates, root-of-unity pair, R_k products closed; smallest mu=6 profile ((2,1),(1,1)) | FA/06 section 9, W/RED-mu6-profile, MU6_* nodes, R/r3-r6-union-reduction-k
IPWS control | R7 local tube data and saturated scalar Euler ledger do not force setwise preservation of the componentwise common fixed core: a coherent five-sheet finite analytic cover of a genuine two-node polynomial-curve neighborhood has cross-branch longitude (35) moving {5}. It cannot extend over the full plane complement, so global Keller-source invariance and R7 remain OPEN | C_20260923_R7_FIXED_CORE_SETWISE_LOCAL_CONTROL; research/autonomous-20260923/r7-fixed-core-setwise-low/proof.md and review-luna/review.md
(inside R5-R7) source-faithful common-tube generation for one active curve | IPWS source-preserving descent: fill index-one omissions in the same Y, with chi(U)=1+u and Pic(U)=Z^u; generating branch factors then exclude the source. Reviewed C_* cusp generation excludes it with arbitrary inactive components and singular Y; arbitrary curves and multiple active components remain OPEN | research/connector-20260923/source-preserving-descent/ and review-luna/review.md; C_20260923_SOURCE_PRESERVING_ACTIVE_CORE
IPWS | A sole active A1-normalized branch curve with a collapsed fibre p(t)=a+c(t-t0)^r in one polynomial target coordinate cannot occur for a noninvertible Keller pair, even with arbitrary inactive components and singular Y; this does not produce a collapsed fibre for a general active curve | C_20260923_ONE_FIBRE_ACTIVE_CORE; research/connector-20260923/one-fibre-active-core/proof.md and review-luna/review.md
IPWS application | The three bb6 sole-active S1/S2/S3 supports with active W:y^2=x^3 or y^2=x^5 and inactive x=1/(x=2) lines are excluded for an actual noninvertible plane Keller map: W has normalization (t^2,t^3) or (t^2,t^5), so the reviewed one-fibre theorem applies. The displayed abstract permutation examples fix a sheet and are not transitive. Supports with active lines or active W lacking a collapsed normalization fibre and general H3 remain OPEN | C_20260923_R7_SOLE_ACTIVE_S123_EXCLUSION; research/autonomous-20260923/r7-sole-active-s123-application/review-luna/review.md
IPWS | Saturated weighted local-core budget for any nonempty, possibly reducible active support: sum e_i + sum Delta_y = mu-1-u; matched generating local groups whose repeated-component cost fits omitted defects force a common fixed sheet. Common pure-power projection on every active component gives one such core with arbitrary inactive decorations; no general producer of that geometry | C_20260923_SATURATED_MULTI_ACTIVE_WEIGHTED_CORE; research/connector-20260923/multi-active-saturation/proof.md and review-luna/review.md
IPWS | Componentwise branch factors of any nonempty active support, each based in its own normal tube, fix at least 1+u sheets on the same saturated source. Common pure-power fibres give the already reviewed multi-active exclusion; general generation or fixed-core invariance remains OPEN. Conditional transport deficit: transitivity needs at least 1+u orbit-merging index | C_20260923_MULTI_ACTIVE_FIXED_CORE; research/connector-20260923/multi-active-fixed-core/proof.md and review-luna/review.md
IPWS | No fibre of the full finite normalizer of a noninvertible plane Keller map is a singleton. Hence a finite projection fibre of the complete active branch support cannot collapse to one target point, even with several normalization preimages, several active components, singular Y, and arbitrary inactive decorations; supplied polynomial twists are excluded at this active-only scope | C_20260923_COLLAPSED_ACTIVE_TARGET_FIBRE; research/connector-20260923/multi-active-fixed-core/collapsed-active-fibre.md and review-luna/collapsed-active-fibre.md
IPWS | R7 attached-collapse corridor excluded for exactly two active components and arbitrary inactive decorations: moving whole-component disks give generation, while one actual B1 normal tube makes the smooth attached meridian redundant in finite monodromy, leaving at least 1+u fixed sheets. An infinite equal-(4,7)-type, equal-kappa curve family satisfies the corridor; arbitrary R7 remains OPEN | C_20260923_R7_ATTACHED_COLLAPSE_CORRIDOR_EXCLUSION; research/autonomous-20260923/r7-reducible-generation-max/proof.md and review-luna/review.md
IPWS | Theorem SE: constant infinity contact and commuting generic-translated component meridian normal closures exclude an actual plane Keller map with exactly two active components and an affine mutual point; CP closes shared-end (2,3)/(2,5) at all strata and contacts. Hypotheses (A)/(B) are required; general shared ends remain OPEN | C_20260923_R7_SHARED_END_SE_THEOREM; research/coord-20260922/bb5-shared-end-product/proof.md and review-luna/review.md
IPWS | Entire actual two-active shared-end (2,3)/(2,7) source profile excluded, arbitrary affine contacts and finite normalizer Y: infinity contact seven and all fourteen global presentation strata have commuting component meridian normal closures; Theorem SE supplies the Keller contradiction. A different-projection numerical braid oracle corroborates two hardest strata. Other shared-end types and general R7 remain OPEN | C_20260923_R7_SHARED_END_23_27_EXCLUSION; research/autonomous-20260923/r7-shared-end-23-27-low/proof.md and review-luna/review.md
IPWS | An actual plane Keller source whose complete ramified support is exactly two shared-end (2,3) cubics is excluded outside III*, for arbitrary affine contacts and finite normalizer Y. Twelve exact stratum presentations certify the generic-translated commuting meridian normal closures, and Theorem SE applies where infinity contact stays constant. This result alone does not cover III*; (V) is closed separately, while (L), nodal III* and general R7 remain OPEN | C_20260923_R7_SHARED_END_CUBIC_PAIR_EXCLUSION; research/coord-20260922/bb6-shared-end-cubic-pairs/proof.md and review-luna/review.md
IPWS | The vertical cuspidal shared-end pair C:y^2=x^3 and D:(y-d)^2=x^3, d!=0, cannot be the complete active branch support of a noninvertible plane Keller map at any degree, excess or finite normalizer. Three based mutual-node support conditions force disjoint invariant supports for the two active component images. Claude's hand-derived Z/3-cover presentation and an independent exact six-strand Sage presentation have Opus and Luna reviews. (L), nodal III*, additional active components and JC2 remain OPEN | C_20260923_R7_V_ALL_DEGREE_EXCLUSION; research/coord-20260922/bb7-iii-v-nodal-commutation/proof.md and review-opus/review.md; research/autonomous-20260923/r7-iii-star-v-monodromy-low/proof.md and review-luna/review.md
IPWS control | On the exact III* (L) complement, transitive both-active monodromy plus all correctly based mutual-node support disjointness does not imply support(C)+support(D)>=mu: a degree-nine action satisfies all 21 literal relators and the D self-node condition but has support sum 6+2=8. Its cusp excess >=3 violates the actual Keller budget, so this is no Keller counterexample. Any (L) exclusion still needs source excess or another source-specific input | C_20260923_R7_L_SUPPORT_ONLY_BUDGET_CONTROL; research/autonomous-20260923/r7-iii-star-l-support-budget-low/proof.md and review-luna/review.md
IPWS | R4 smooth selected missing-prime cap at arbitrary global residue f: pi_*(m_M)=e m, pi_*(lambda)=-f ell-[f(c-1)+1]m, and primitive fibre degree ef/gcd(e,fB+f-1), retaining every other source boundary piece. At e=3,f=2 the torus lattice is <3m,-2ell-(2c-1)m>. Full-piece gluing and S3 filling are open, so R4 f=2 remains OPEN | C_20260923_R4_F2_SMOOTH_CAP_PERIPHERAL_ADAPTER; research/autonomous-20260923/r4-f2-cap-adapter-low/proof.md and review-luna/review.md
IPWS | R4 e=3,f=2 actual cap adds cone order |2B+1|/gcd(3,2B+1); its capped source-S3 Seifert piece must be planar with at most two coprime exceptional orders. A six-sheet collar cover with cap order five and distance-one fillings still gives S3, retiring an exclusion from these local data alone. Full cover compatibility and actual markings remain OPEN | C_20260923_R4_F2_CAP_CONE_FILTER_CONTROL; research/autonomous-20260923/r4-f2-full-gluing-low/proof.md and review-luna/review.md
IPWS | R7 attached-collapse tree corridor excluded for any finite rooted tree of active components satisfying whole-cluster generation in one based frame and actual parent-normal-tube compatibility: each repeated parent meridian is already acquired, so charging each child support once leaves at least 1+u common fixed sheets. A three-component cusp-star verifies the target geometry only; arbitrary incidence trees and general R7 remain OPEN | C_20260923_R7_ATTACHED_COLLAPSE_TREE_EXCLUSION; research/autonomous-20260923/r7-tree-corridor-low/proof.md and review-luna/review.md
IPWS | R7 based tube-completion criterion: an acquired generic meridian and full local groups at every encircled puncture put the whole connector tube image in the acquired subgroup. The exact degree-five finite polynomial map with local node factors (12),(34) and a retained fifth sheet refutes acquisition from tube membership and retention alone; it is non-Keller. Actual-source production of the full local groups and general R7 remain OPEN | C_20260923_R7_TUBE_LONGITUDE_CONTROL; research/autonomous-20260923/r7-connector-producer-low/proof.md and review-luna/review.md
(inside R1) (4,7) vertical-tangent A_4/A_6 templates and their generic 4-node member | computed sample is a tacnode degeneration only | T/43, T/37
(inside R1) E6 + cusp dimension-2 degenerate stratum q'=xi p' on (4,5) | B_5 fingerprint; not covered by line certificates | T/29 section 3, T/31
(inside R1) rigid higher-r templates outside the 19 CLEAN-CHAIN types and 11 fold strata | per-type closure by one clean member + transport | W/R1-clean-chain, W/R1-fold-inclusive, W/R1-straight-arm Theorem C
(inside R1, R3-R5) uniform tube generation (EXISTS)/(BAD) | (ALL) REF; straight-arm REF; per-curve chamber computation; shelling reduces to condition (E) | C/295-296, W/R1-straight-arm, R/w4r3-gen-p-shelling, R/w5r2-g-level-gen-p
(inside R1) Theorem P/T review and exceptional monodromy triple-orbital analysis | dichotomy for indecomposable coprime projections IPWS; prime degree direct | C/269, C/283, T/39, T/review-mueller-sonnet
(inside R6) uniform deepest-level witness; decomposable p; closed exceptional set; special affine sub-strata | per-p certificates; T/46 rotated-union reduction | T/42 section 5, T/46, T/47 section F
(inside R7) union escape levels: last r-1 levels (vertical translates, nearest relaxations) | universal Z^2 for k<=s-3 | T/45
(inside R7) mixed-type unions with r,r'>=2 in non-transverse position | Oka-Sakamoto and peeling cover transverse / (1,n) cases | R/w4r1-mixed-type-union-product section 5
(inside R7) generic reducible-union generating-core producer | single-group route falsified; per-component cores | C/273-274, C/305
(inside R7) larger joint-resolution configurations mu>6; degree-99 pencil realizability | no abstract mu<=6 configuration; mu=16 counter-configuration | W/CI-04b, W/CI-04c, W/CI-04d
T1-T3 universal incompatibility (equivalent to JC2) | per-family tests; actual-gluing 01-02 IPWS | T/19, FP/T123/, C_20260921_T123_GLUING_RESIDUAL
Positive excess: nonabelian local monodromy must cost more than E=mu-1-sum m_i | E=0 closed; E=1 irreducible closed via Domrina; E=1 reducible W or m<=mu/2 open | R/zero-excess-orevkov, R/excess-one, R/excess-one-mu8
C/306 actual-curve presentation adapter (stable-letter obstruction) | abstract rank theorem IPWS; R/w3r1-l1-stable-letter-adapter (A) matches the presentation (AP) | C/306, R/w3r1-l1-stable-letter-adapter
Iteration lower bound linear in mu^n | exact dictionary | R/iterates
BMY at a cost>=2 point (B_4/L5 (3,4) point) | mixture identity (**) | R/w4r1-keller-orbifold-bmy, R/w4r2-bmy-interpolated-local-cost
W16 universal literal-target-ring integrality / class-wide source application | per-bidegree theorems; uniform Lemma N is JC2-hard | W/CHART-gcd2-uniform, FA/review-gap-luna-20260922/
A1 all-order degree bound | none (exact control shows no bound) | R/a1-fixed-degree
q=3 source-to-chart bridge (R27_Q3_SOURCE_TO_CHART_BRIDGE) and [4,2] allocation programme | per-stratum closures only | R30/31, R30/71-98
F hedge: polynomial realization of the field-degree-3*delta bracket-one pair | exclusion classes in PLAN | PLAN.md section F

## Parallel lanes (Sol/Astra)

Full per-packet shard: `research/coord-20260922/registry/parallel-lanes.md` (61 `autonomous-20260922/` packets, `a1-20260922/`, `route-A-20260922/`, `idea-synthesis-20260922/`, `numerics-20260922/`, `docs/unorthodox-ideas.md` dispositions). These lanes use a different mechanism family (adjoint/logarithmic differentials, connections, Danielewski surfaces, W16/A1 charts, Hamiltonian transport) from the covering route's braid/curve-topology mechanisms below; read the shard before starting new A1/W16/Danielewski/connection/Hamiltonian work.

IPWS | `connection-kaliman-restart` torsion-free connection restart (existential target-coordinate reselection) | shard row `connection-kaliman-restart`; = C_20260922_KALIMAN_CONNECTION_RESTART (already in this file's Kaliman-direction row)
CONDITIONAL | `finite-connection-consumer-low`: no finite fin.-gen. B-submodule N of H=S/delta(S) with nabla(N) subset N is nonzero (Jac(u,v)=1) | shard row `finite-connection-consumer-low`; = C_20260922_FINITE_CONNECTION_SUBMODULE_CONSUMER (already cited above)
IPWS | `danielewski-all-degree-time-obstruction`, `danielewski-general`, `rational-deformation`: all-degree rational-time obstruction, BGV Remark 25.5 punctured covers, Danielewski endpoint classification | shard rows of the same names
IPWS | Three-weight mixed polar family `F=w^n+alpha*x+beta*x^2+h(2v-1)` on `x^2w=v(v-1)`, `n>=2`, `alpha*beta!=0`, arbitrary `h`: every F has a critical point; arbitrary bracket-one pairs remain OPEN | research/autonomous-20260923/f-three-weight-polar/proof.md, review-astra/review.md
IPWS | Additive-potential class `F=phi(w)+f(x)+h(2v-1)` on `x^2w=v(v-1)`: no regular nonzero-constant-bracket mate for any polynomial profiles; high `h`-degree has a critical point, low degree uses reviewed VL-B; arbitrary mixed outputs remain OPEN | research/autonomous-20260923/f-additive-potential/proof.md, review-astra/review.md
IPWS | Mixed rectangle `F=A(x,w)+h(2v-1)`, constant nonzero extreme coefficients of `x^m,w^n`, `m,n>=2`: no regular bracket mate for all `h` if `m<=2n+2`; low `h` uses VL-B and high `h` forces a critical point; middle degree band for larger `m` remains OPEN | research/autonomous-20260923/f-mixed-rectangle/proof.md, review-astra/review.md
IPWS | Polar resonance in mixed rectangle: for each fixed bimonic `A` and middle degree `2n<d<m-1`, all degree-`d` h outside a finite explicit set of leading coefficients force an actual critical point; exceptional coefficients remain OPEN | research/autonomous-20260923/f-polar-resonance/proof.md, review-astra/review.md
IPWS | Fractional resonance family on F surface: for every k>=3 and every h, `F=x^(3k)+x^(3k-1)w+w²+x+h(2v-1)` has an actual critical point; this closes the resonant coefficient for an infinite mixed family but not the general middle band | research/autonomous-20260923/f-fractional-resonance-family/proof.md, review-astra/review.md
IPWS | Hostile-deformation family on F surface: `F=x p(z)+h(z)+w²q(z)` has an actual x-nonzero critical point for nonzero squarefree p of degree at most four with p(±1) nonzero, nonzero q of degree at most two, and deg h at least five; includes coupled quadratic retained-line corrections, not arbitrary outputs | research/autonomous-20260923/f-hostile-deformation-low/proof.md, review-astra/review.md
IPWS | Unbounded-degree quadratic deformation on F surface: same F has an actual x-nonzero critical point for squarefree p of any degree with p(±1) nonzero, q of any degree with roots of multiplicity at most four away from ±1 and at most two at ±1, deg h=d>=2, and 5d>deg q+4+4deg p; supersedes previous degree ceilings, not arbitrary outputs | research/autonomous-20260923/f-unbounded-quadratic-deformation-low/proof.md, review-astra/review.md
IPWS | Deck-even two-axis leading obstruction: for F∈C[x,w] with w-degree M>0 and any regular bracket-one mate on the exact F surface, the top w-coefficient is a 2^(1+nu_2(M))-th power with a zero at x=0; the top x-degree is even and its coefficient vanishes at w=0. The two displayed examples already meet full VL after minimal clearing, as the reviewed scope corrigendum shows; no normalization of arbitrary outputs or rational-mate exclusion follows from this theorem alone | research/autonomous-20260923/f-vfree-leading-power/proof.md, review-astra/review.md, scope-review-astra/review.md
IPWS control | Asymmetric submersion on F surface: `F=1+w²/2+z(w+w²/2)+2xw²` is critical-free with retained degrees `(2,1)`; refutes the claim that each retained degree is at most one, but does not supply a regular mate or refute the simultaneous `(≥2,≥2)` target | research/autonomous-20260923/f-universal-submersion-low/README.md, review-astra/review.md
IPWS corollary | A plane coordinate `F∈C[x,w]` that remains a submersion on F surface has the form `λx+μ` or `λw+μ` with `λ≠0`, by the already reviewed bounded-coordinate lemma and branch criterion; noncoordinate plane submersions remain open | research/autonomous-20260922/submersion-all-words-max/proof.md, review-astra/review.md; research/autonomous-20260922/surface-submersion-boundary-low/proof.md, review-astra/review.md
IPWS | A1 cyclic-chart local surplus: at each missing point of the actual finite normalizer, `mu(H)=g_z*b_z-g_z+1`; hence `B>=#Sing(Y)` and zero total source loss forces `Y` smooth. The quotient index is local, and positive-loss singular sources remain open | research/a1-20260923/cyclic-chart-local-surplus/proof.md, review-astra/review.md
IPWS | A1 same-source chart-to-tail dictionary: for an actual missing prime, the local cyclic-chart stabilizer `g` equals the determinant `alpha` of its rooted finite source arm, and `beta_tail*e≡-1 mod g`; target collar transport and signed cap equation remain OPEN | research/a1-20260923/chart-tail-dictionary-low/proof.md, review-astra/review.md
QC | `closed-image-literature-low`: Y. Stein 1990 closed-image theorem is analytic/entire-function, not the base-adic producer; do not confuse with this file's distinct "Stein trace/marked cap" (R1) mechanism | shard row `closed-image-literature-low`
QC | `literature-current-2026`: BGV arXiv:2609.05746 image-stabilization theorems (Thm 11.2/16.8) apply over C to a plane Keller map but do not prove invertibility | shard row `literature-current-2026`
REPAIR (not clean AUTHOR) | `frontier-max`, `mu6-joint-quadratic` (Luna side), `mu6-ambient-adapter`: outstanding REPAIR verdicts, treat as not-yet-passing until a post-repair review is seen | shard rows of the same names
Cross-link, no duplicate | `research/route-A-20260922/A1-face-time-source-dd6f65e5`, `A1-source-area-moments-c4ddf3fa` are the concrete 22-Sept instances behind this file's generic "research/route-A-20260922/A1-*" citation (A1 all-order degree bound row) | shard rows of the same names
Name collision, no object overlap | Sol/Astra `mu6-*` packets (unibranch coprime mu=6 curves) vs this file's `W/RED-mu6-profile` (mu=6 immersed union profile ((2,1),(1,1))): same mu, different curve class | shard cross-links section
