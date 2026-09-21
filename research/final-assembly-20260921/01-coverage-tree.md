# Coverage tree for the complete nonproper divisor of a hypothetical Keller map with mu>1

Author: Fable/Claude lane-5 agent (PLAN "Fable handoff: lanes 5-7", lane 5).
Date: 2026-09-21. Research HEAD at start: `a785a0c69bd8d3961820d587183dfcd6e1d677bc`
(working tree had uncommitted Codex edits to `PLAN.md` and `docs/proof-graph.yaml`;
the blob ids below are of the working-tree files actually read:
`docs/proof-graph.yaml` `ed2a465ed0a8db26e27be0194225981aa43b38b3`,
`PLAN.md` `8fe4cf33ce53696dfa1f19f7531a39c299487a75`).

Status: AUTHOR-PROOF case analysis. Nothing here is promoted. Every "CLOSED"
entry is a pointer to an existing INDEPENDENT-PASS-WITH-SCOPE record whose
scope line is quoted; the pointer is only as good as that record. Every "RED"
entry names the first open implication and the PLAN producer (A, B, C) that
owns it. JC2 remains OPEN.

## 0. Root object, standing interfaces and conventions

Let `F=(P,Q):A2->A2` be a polynomial Keller map with `mu=[C(x,y):C(P,Q)]>1`.

* **I0 (nonempty nonproper set).** `CHAU07-EQ` (`docs/literature-statements.yaml`,
  QUOTED-CHECKED): "f has a polynomial inverse if and only if f has no
  singularity and A_f is empty." A Keller map has no singularity, so `mu>1`
  (no polynomial inverse) gives `A_f != emptyset`. Repository node
  `R19_NONPROPER_PRIMARY` (which packages I0 and I1) is recorded with status
  **OPEN** as a node; the literature statements themselves are QUOTED-CHECKED.
* **I1 (structure of the nonproper set).** `JEL93-T15` (QUOTED-CHECKED): `A_f`
  is a curve, every component rational. `CHAU04-T1` (QUOTED-CHECKED, frame
  caveat `deg=deg_y` recorded in the registry): every component of `A_f` is the
  image of a polynomial map `xi -> (A xi^{m d}+..., B xi^{m e}+...)`,
  `gcd(d,e)=1`. Hence every component `C_i` of `D := A_f` (reduced) is the
  image of `A1` under a polynomial map, so its normalization is `A1`
  (a smooth curve dominated by `A1` is `A1`). Write `(p_i,q_i)` for the
  finite **birational** polynomial parametrization of `C_i` and
  `(deg p_i,deg q_i)=(m_i r_i, m_i s_i)` with `gcd(r_i,s_i)=1`, `r_i<=s_i`
  after swapping coordinates if needed; `m'_i:=m_i` is the nonprimitivity index
  (PLAN's `m'`). A component is *coprime* when `m'_i=1`.
  **Gap G0.** Every reviewed exclusion below assumes "A1-normalized components".
  This assumption is imported from I1; no repository node with status
  INDEPENDENT-PASS records the passage "Keller, mu>1 => complete reduced
  nonproper divisor with A1-normalized components". See section 4.
* **I2 (actual-source interface).** `C_20260921_ACTUAL_KELLER_SOURCE_INTERFACE`
  (INDEPENDENT-PASS-WITH-SCOPE, review C/202 verdict "PASS (scoped
  actual-source applicability; no converse or filling model)"): finite
  normalization `pi:Y->A2_target`, open immersion `X=A2_source=Y\M`, no isolated
  omitted points, connected finite etale complement cover of degree `mu` over
  `A2\D`, full SNC source-infinity boundary. Used by every node below.
* **I3 (local counting).** `C_20260920_LOCAL_RETENTION_EULER` (C31): "a target
  fiber over D consists exactly of local-group fixed sheets for which all
  incident divisor branches are retained"; source Euler stratification.
  `C_20260921_MISSING_BRANCH_SEPARATION` (C/126, "Review covers
  higher-singularities/01 sections 1--3 only"): orbitwise assertion (L),
  pairwise disjoint missing sets. `UNBLOCK_20260920_RETAINED_PERIPHERAL_ORBIT_C3`.
* **I4 (global ledger).** C/287 section 2 (reviewed by C/288 "PASS, at the
  stated actual-source scope", scope "§§2--4.1 only"): with `e_i=mu-d_i>0`
  and `Delta_y=mu-sum_i b_(i,y)e_i-n_y>=0`,
  `sum_i e_i + sum_(y in S) Delta_y = mu-1` (B).

Conventions. `D=C_1 cup ... cup C_h` is the COMPLETE reduced nonproper divisor.
"Ordinary" singularity: transverse node (A1) or ordinary cusp (A2). "Unibranch":
one analytic branch of the TOTAL divisor. "Bad point": a singular point of `D`
other than an ordinary node. "Multibranch bad point": a singular point with
`b_y>=2` analytic branches which is not an ordinary node (tacnodes, `D_k`,
ordinary triple points, ...), or an ordinary node when it is selected as a
core point. "Graph dual of degree n": `D_f=image[t->(-f'(t), t f'(t)-f(t))]`,
`f` of degree `n` (C/134 header). Rigidity: "canonical rigid R1" is the
C/290 notion (canonical full conductor space, coprime monic degrees
`2<=r<s`); torsion/38--39 use the fixed-`p` stratum notion (R1 maximally rigid,
R2 rank-two twist). The tree uses the C/290 notion because only it is
independently reviewed; see G1 in section 4.

## 1. Branch I: D irreducible, D=C, normalization A1, degrees (m r, m s)

### I.0 r=1 (a coordinate degree equal to one)

* **I.0.a** `m=1`, i.e. `(deg p,deg q)=(1,s)`: `C` is the graph `y=q(x)` up to
  swapping, the zero fibre of the polynomial target coordinate `y-q(x)`.
  **CLOSED** by `C_20260921_COORDINATE_DISJOINT_UNION_EXCLUSION` (review C/242):
  "A Keller map whose complete nonproper set lies in finitely many fibres of a
  polynomial target coordinate is an automorphism", scope "The complete-set and
  target-coordinate hypotheses are essential." Both hold here.
* **I.0.b** `m>=2`, `(deg p, deg q)=(m, m s)` (the "r=1 wall"): **RED**.
  `C_20260921_SPECIAL_INFINITY_NONPRIMITIVE_FRONTIER` (OPEN) lists "the r=1 wall"
  explicitly; C/146 boundary: "The stronger assertion allowing r=1 is refuted by
  p=t^2, q=t^4+t^3, an ordinary generic-infinity cusp with B3 complement; this is
  not a Keller counterexample." First open implication: a source obstruction
  for a nonprimitive divisor with a degree-`m` first coordinate and no cyclic
  complement. Owner: **B** (PLAN section B; H_B of `03-conditional-assembly.md`).

### I.1 m=1, coprime 2<=r<s (m'=1)

Sub-branch on the finite singularity profile of `C`.

* **I.1.a Only ordinary nodes and ordinary cusps.** **CLOSED** by
  `C_20260921_ORDINARY_COPRIME_EXCLUSION` (C/127--128). Statement: "An
  irreducible polynomially parametrized curve with coprime coordinate degrees
  2<=r<s and only ordinary finite nodes and cusps cannot be the complete
  nonproper divisor of a degree-greater-than-one plane Keller map." C/128
  scope line: "No claim is made for nonordinary/coincidence strata, non-coprime
  or non-birational data, reducible sets, directional bad loci, arbitrary fixed
  b-slices, or unrestricted JC2." Internally: non-graph members have cyclic
  complement and use the abelian-complement consumer; graph duals use C/84--85
  (`r>=3`) and Chau 1999 (`r=2`). Purely nodal: also
  `C_20260920_NORI_COPRIME_NODAL_EXCLUSION`.
* **I.1.b Exactly one E6 point, all other finite singularities ordinary nodes
  and cusps at distinct points, and `C` is a graph dual `D_f` of degree
  `n>=5` in the double-critical-root stratum of C/134.** **CLOSED** by
  `C_20260921_ALL_DEGREE_FIRST_E6_EXCLUSION` (C/134--139) and
  `C_20260921_DEGREE_FIVE_E6_EXCLUSION`. C/134 exact hypothesis: "f'' has
  exactly one double root and all its other roots are simple ... has only the
  corresponding E6 point, ordinary cusps and ordinary transverse nodes, all at
  distinct target points." Non-claim: "No containing reducible divisor or
  arbitrary nonordinary curve is covered." A one-E6 curve that is not such a
  graph dual falls into I.1.c.
* **I.1.c Node-plus-unibranch profile outside I.1.a--b:** every singular
  point is an ordinary node or a unibranch point, and at least one unibranch
  point is not an ordinary cusp (or the E6 configuration is outside I.1.b).
  Closed exact subfamilies (each INDEPENDENT-PASS-WITH-SCOPE, each requiring
  the complete irreducible support): `(3,5)` A2+A4
  (`C_20260921_CUSP_A4_QUINTIC_EXCLUSION`); `(3,7)` two A4
  (`C_20260921_TWO_A4_SEPTIC_EXCLUSION`); `(3,3k+1)` two `A_(2k)`, all `k>=1`
  (`C_20260921_BALANCED_TRIGONAL_EXCLUSION`); `(3,3m+2)` `A_(2m)+A_(2m+2)`, all
  `m>=1` (`C_20260921_ADJACENT_TRIGONAL_EXCLUSION`); `(3,s)` with exactly two
  finite unibranch `A_even` points and otherwise nodes
  (`C_20260921_COMPLEX_TWO_CUSP_TRIGONAL_EXCLUSION`); any curve with a finite
  projection fibre collapsed to one affine point, in particular every
  nonconstant polynomial R2 twist `q=A(p)+B(p)h`
  (`C_20260921_ONE_FIBRE_R2_SOURCE_EXCLUSION`, C/267, scope "The divisor must
  be the complete irreducible support and the parametrization finite
  birational"); every curve `(t^r,q(t))`, `r>=2`
  (`C_20260921_UNIBRANCH_LOCAL_SATURATION`, C/251--252).
  Remaining members: rigidity dichotomy of `C_20260921_ALL_COPRIME_CANONICAL_RIGIDITY`
  (C/290 verdict: "valid only for the literal canonical full conductor space,
  coprime fixed degrees 2<=r<s, and the reviewed C/265--266 actual-member
  interface. It does not cover noncoprime/special infinity, reducible complete
  supports, or the rigid R1 case").
  - **I.1.c-nonrigid:** nonrigid => cyclic complement => **CLOSED** through the
    abelian-complement consumer as composed in C/128 section 7 (the standalone
    reviewed statement located by this agent is
    `C_20260920_NORI_COPRIME_NODAL_EXCLUSION`: "complement group Z ... cannot be
    the complete nonproper set of a noninvertible plane Keller map, at any
    covering degree"; its recorded scope names the nodal curve, so the general
    `pi_1=Z` consumer is cited through the C/128 composition; see G2).
  - **I.1.c-rigid R1:** **RED.** Reviewed consumer
    `C_20260921_HEAVY_R1_TUBE_FRAME_OBSTRUCTION` (C/284--285, scope "only
    ordinary nodes and k>=1 arbitrary unibranch bad points", "does not cover
    multibranch bad points"). Open producer
    `C_20260921_HEAVY_R1_TUBE_FRAME_GENERATION` (OPEN): joint generation of a
    transitive image by the bad-point local groups whiskered by the SAME tube
    connectors. Controls that block shortcuts: C/285 S3 control,
    `C_20260921_UNIVERSAL_LOCAL_CORE_CONTROL` (C/295--296),
    `C_20260921_SAME_TUBE_NORMAL_CLOSURE_CONTROL` (C/302). Owner: **A**.
* **I.1.d At least one multibranch bad point** (a non-node singular point with
  `b_y>=2`, e.g. tacnode, `D_k`, ordinary triple point), arbitrary other
  singularities. No reviewed node closes this leaf as a class. The rigidity
  dichotomy of C/290 is stated for the canonical conductor space without a
  restriction on singularity types (C/268 record: "Ramified and multibranch
  fibres are included"), but its member transfer C/265--266 is recorded at
  "exact fixed infinity/profile and otherwise nodes"; whether an arbitrary
  multibranch analytic profile is an admissible "profile" there was not
  verified by this agent (G1). Hence:
  - **I.1.d-nonrigid (if C/290 applies):** CLOSED as in I.1.c-nonrigid,
    conditional on G1.
  - **I.1.d-rigid or G1-unresolved:** **RED.** Consumer: author Theorem A of
    `02-multibranch-consumer.md` (tube frame, one aligned branch per selected
    point, cost `(b_y-1)e` per selected multibranch point paid by unselected
    defect slack). Producer: same-tube joint generation with the budget.
    Owner: **A** (PLAN A: "Extend to multibranch bad points only when an actual
    surviving template requires it"). Closed exact subfamilies of I.1.c whose
    statements allow nodes only do not apply here.

### I.2 m>=2 (nonprimitive, m'=m>=2), coprime 2<=r<s

* **I.2.a Ordinary nodes/cusps, birational parametrization, generic
  infinity.** **CLOSED** by `C_20260921_GENERIC_INFINITY_NONPRIMITIVE_EXCLUSION`
  (C/145--146). Statement: "Birational ordinary node/cusp curves of degrees
  (mr,ms), m>=2 and coprime 2<=r<s, with the stated open full-cell
  generic-infinity hypothesis have cyclic complement and cannot be complete
  nonproper Keller divisors of degree greater than one." C/146 item 4 fixes
  the hypothesis: "an open neighborhood in the full birational incidence space
  Z^bir on which the embedded infinity type and infinity delta are constant and
  generic; it is not constancy only on a separately chosen ordinary/equisingular
  stratum." Boundary: "No fixed-p or special-infinity extension."
* **I.2.b Everything else with m>=2:** special infinity (the C/146 open
  condition fails), or any nonordinary finite singularity, or both.
  Reviewed dichotomy: let `W` be the literal finite-local and infinity-germ
  protected direction space of `C_20260921_INFINITY_PROTECTED_CONDUCTOR_ADAPTER`
  (C/298).
  - **I.2.b-protected-nonshear (`W` not contained in `C[p]`):** **CLOSED** by
    `C_20260921_INFINITY_PROTECTED_CYCLICITY` (C/301: "every protected non-shear
    direction does exclude the complete irreducible member"; record boundary
    "Conditional on W not being contained in C[p]") through the cyclic-complement
    consumer (G2 applies).
  - **I.2.b-protected-rigid (`W subset C[p]`):** **RED.** Closed exact
    subfamilies only: `p=t^4+a t, q=t^6+(3/2)a t^3`, `a!=0`
    (`C_20260921_DEEP_SPECIAL_INFINITY_TANGENCY_CORRIDOR`, C/280--282);
    `p=t^4+4t, q=t^6+6t^3+6t^2` and its scaling family
    (`C_20260921_DEEPEST_ORDERED_CORRIDOR`, C/293--294, boundary "This packet
    proves them for one affine-equivalence family, not for every deepest
    special-infinity member or arbitrary m'"); the pure-power and collapsed-fibre
    families of I.1.c (C/251--252, C/267) which do not need coprimality.
    Reviewed consumer for the rest: C/267 section 1 (every local action is
    nontransitive, including multibranch values) plus a based local group
    that surjects onto the complement image. Open producer: the actual
    `N=m'r`-sheet corridor/local-core theorem (PLAN B, items 1--3;
    `C_20260921_SPECIAL_INFINITY_NONPRIMITIVE_FRONTIER` OPEN, boundary
    "Universal coverage now needs a producer of actual ordered tangency
    forests/local-generating cores or a different source obstruction"). Owner:
    **B**.
  Note. Multibranch bad points inside I.2.b need no separate leaf: the C/267
  section 1 consumer is proved for every point of an irreducible complete
  divisor ("Thus every local action is nontransitive"), and a surjective based
  local group at any point suffices.

## 2. Branch II: D reducible, h>=2 components C_1,...,C_h, each A1-normalized

### II.1 Pairwise disjoint components

**CLOSED** by `C_20260921_PAIRWISE_DISJOINT_REDUCIBLE_EXCLUSION` (C/275--276,
verdict "PASS (scoped to the stated complete pairwise-disjoint sector)").
Statement: "No degree-mu>1 plane Keller map has a complete reduced nonproper
divisor consisting of at least two pairwise-disjoint irreducible A1-normalized
components." No restriction on singularity type or on `m'_i`: `h>=3` uses
`C_20260921_COORDINATE_DISJOINT_UNION_EXCLUSION`; `h=2` uses the common-pencil
alternative `C_20260921_DISJOINT_PAIR_FULL_MONODROMY` (statement holds for
"Two disjoint irreducible A1-normalized plane curves"), then the connected
`A_(2N)`/E6/E8 template `C_20260921_CONNECTED_DISJOINT_ADE_TEMPLATE` and its
three reviewed consumers. Boundary: "A single irreducible curve,
affine-intersecting unions, non-A1 normalizations, or a selected disjoint
subunion inside a larger divisor are not covered."

### II.2 Some pair of components meets in A2

* **II.2.a All components are ordinary graph duals of degree `n_i>=3` or
  exact first-E6 graph duals of degree `n_i>=5`, with nonzero leading
  coefficients; arbitrary finite mutual contacts.** **CLOSED** by
  `C_20260921_ALL_CONTACT_CUBIC_FIRST_E6_UNIONS` (C/181--185; its inputs
  `C_20260921_ALL_FINITE_CONTACT_ORDINARY_UNIONS` C/168--174 for `n_i>=4`,
  `C_20260921_CUBIC_INCLUSIVE_ORDINARY_UNIONS` C/179--180 for `n_i=3`,
  `C_20260921_ORDINARY_FIRST_E6_UNIONS`). Statement: "A finite reduced union of
  ordinary graph duals n_i>=3 and exact first-E6 graph duals n_i>=5 is excluded
  as the complete nonproper divisor of a nontrivial plane Keller map, under the
  recorded actual source and marked geometry interfaces, with arbitrary finite
  mutual contacts and nonzero leading coefficients." C/174 scope: "allowing
  arbitrary finite mutual tangencies, multiple points and intrinsic node/cusp
  collisions". Non-claims (C/185): "No generic source, T(3,4)=B4 assertion,
  higher/multiple intrinsic E6 profile, nongraph component classification, or
  unrestricted JC2 proof is supplied."
* **II.2.b Some component is not of the II.2.a type** (a nongraph coprime
  component, a component with a nonordinary singularity other than an exact
  first E6, a component with `m'_i>=2`, an `r_i=1` line component meeting
  another component, ...), or the components are graph duals but with a
  zero leading coefficient. **RED** as a class. Closed exact subfamilies:
  nodal unions of vertical translates of one coprime nodal curve
  (`C_20260920_TRANSLATED_COPRIME_NODAL_EXCLUSION`, "Nonnodal singularities,
  noncoprime degrees, and nongeneric nonnodal unions are outside scope");
  translated nodal cubics (`C_20260920_TRANSLATED_NODAL_CUBICS`); simultaneous
  pure-power-coordinate unions `p_i=a+alpha_i(t-b_i)^(r_i)` with arbitrary
  finite contacts and noncoprime degrees (C/287 section 4.1, reviewed C/288);
  the primitive-cube-root intersecting `(3,5)` pair
  (`C_20260921_ROOTUNITY_CERTIFIED_MARKED_GENERATION`, C/297, "not universal
  intersecting nongraph coverage"). Reviewed consumers for the rest, all
  conditional on based joint generation: `C_20260921_REDUCIBLE_JOINT_GENERATING_CORE`
  (C/273--274, nodal unions, "Joint generation of the actual permutation image
  is an explicit geometric premise"); `C_20260921_ARBITRARY_SINGULARITY_CORE_BUDGET`
  (C/287--288, C/291--292: arbitrary finite singularities, weighted cost
  `sum_i (c_i-1)e_i <= sum_(S\T) Delta_z`); `C_20260921_FOREST_LOCAL_CORE_SOURCE_EULER`
  (C/300: component-simple selected points with forest incidence, repeated
  components free; "Incidence cycles have uncontrolled holonomy, and intrinsic
  multibranch points cannot be collapsed to a single component vertex");
  author Theorem B of `02-multibranch-consumer.md` (intrinsic multibranch
  selected points at the cost of their unaligned branches). Sub-cases by the
  selected-core geometry, all with the same RED producer:
  - II.2.b-forest: a jointly generating component-simple core with forest
    incidence exists (cost zero; C/300 consumer);
  - II.2.b-cycle: every generating core has an incidence cycle (C/287 (3)
    consumer at repeated cost, or a new holonomy control);
  - II.2.b-multibranch: a generating core must select an intrinsic multibranch
    point (Theorem B consumer at unaligned-branch cost).
  Open producer: `C_20260921_REDUCIBLE_NONGRAPH_CONTACT_TREE_FRONTIER` (OPEN):
  "source-faithful BASED local-core generation meeting the reviewed weighted
  defect budget for arbitrary intersecting nongraph unions." Owner: **C**.
  Reminder from the records: a component that alone would be closed (cyclic
  complement, closed exact family) is NOT closed inside a union (C/267 and
  C/252 boundaries: "not a componentwise theorem inside a union").

## 3. Exhaustiveness check

Every complete reduced nonproper divisor `D` lands in exactly one leaf:

1. `D` is irreducible (Branch I) or has `h>=2` components (Branch II).
2. Branch I: by I1, `C` has a finite birational polynomial parametrization
   with degrees `(m r, m s)`, `gcd(r,s)=1`, `r<=s` (swap coordinates if needed;
   both compositions of the swap are transported). Then exactly one of
   `r=1, m=1` (I.0.a); `r=1, m>=2` (I.0.b); `r>=2, m=1` (I.1); `r>=2, m>=2`
   (I.2). The case `r=s` is `r=s=1` (`gcd=1`), inside I.0. Note `r<=s` is a
   labelling, so I.0.a includes `(deg p,deg q)=(s,1)`.
3. I.1 splits by the finite singularity profile: (a) all singular points are
   ordinary nodes/cusps; (b) not (a), exactly one E6 and otherwise ordinary,
   graph dual in the C/134 stratum; (c) not (a)-(b), all non-node singular
   points unibranch; (d) some non-node singular point multibranch. These are
   pairwise exclusive and exhaust I.1 (a point is either a node, unibranch, or
   multibranch non-node; (b) is carved out of the one-E6 unibranch case by an
   explicit extra hypothesis, and its complement stays in (c) or (d)). Within
   (c) and (d) the C/290 dichotomy nonrigid/rigid is exhaustive by definition
   of the canonical conductor space, subject to G1 for (d).
4. I.2 splits by the C/146 open generic-infinity condition together with
   "ordinary and birational" (I.2.a) versus its complement (I.2.b); I.2.b
   splits by `W subset C[p]` or not, exhaustive by definition of `W` (C/298).
5. Branch II splits by pairwise disjointness (II.1) versus at least one affine
   intersection (II.2); II.2 by "all components of the C/185 graph-dual types
   with nonzero leading coefficients" (II.2.a) versus its complement (II.2.b).

Where exhaustiveness itself is not fully established:

* **G0** (interface): the passage from `mu>1` to a complete reduced nonproper
  divisor with A1-normalized components rests on the QUOTED-CHECKED literature
  entries `CHAU07-EQ`, `JEL93-T15`, `CHAU04-T1` and on the frame caveat recorded
  for `CHAU04-T1`; the repository node `R19_NONPROPER_PRIMARY` is OPEN. Every
  reviewed exclusion takes "A1-normalized" as a hypothesis. This is a
  dependency-closure item, not a mathematical doubt about the classical
  theorems, but it must be discharged at the review level before assembly.
* **G1** (definition scope): the rigidity dichotomy C/290 is reviewed for "the
  literal canonical full conductor space, coprime fixed degrees 2<=r<s, and the
  reviewed C/265--266 actual-member interface". Whether every multibranch
  analytic profile of leaf I.1.d is an admissible profile of that interface
  ("exact fixed infinity/profile and otherwise nodes", C/266 record) was not
  verified here. If not, I.1.d has no reviewed nonrigid branch and is wholly
  RED under owner A.
* **G2** (consumer id): the general "irreducible complete divisor with
  `pi_1(A2\C)=Z` is excluded for `mu>1`" consumer is used by C/128 section 7,
  C/290 and C/301, but the only standalone reviewed record this agent located
  is `C_20260920_NORI_COPRIME_NODAL_EXCLUSION`, whose statement names the nodal
  curve. The integration proposal asks Codex to name the reviewed general
  consumer id or to record it as an explicit dependency to review.
* Two rigidity notions coexist (C/290 canonical conductor; torsion/38--39
  fixed-`p` stratum, author-level, `C_20260921_RIGIDITY_WEIGHT_SCOPE`
  REVIEWED-REPAIR-REQUIRED). The tree uses only the reviewed one.

## 4. Leaf table

| leaf | status | closing node / consumer | owner |
|---|---|---|---|
| I.0.a irreducible, (1,s), m=1 (graph of a polynomial) | CLOSED | C_20260921_COORDINATE_DISJOINT_UNION_EXCLUSION | -- |
| I.0.b irreducible, r=1, m>=2 (r=1 wall) | RED | frontier C_20260921_SPECIAL_INFINITY_NONPRIMITIVE_FRONTIER | B |
| I.1.a coprime, only ordinary nodes/cusps | CLOSED | C_20260921_ORDINARY_COPRIME_EXCLUSION | -- |
| I.1.b coprime, exact first-E6 graph dual n>=5 | CLOSED | C_20260921_ALL_DEGREE_FIRST_E6_EXCLUSION | -- |
| I.1.c coprime, node-plus-unibranch, nonrigid | CLOSED (via G2) | C_20260921_ALL_COPRIME_CANONICAL_RIGIDITY + abelian consumer | -- |
| I.1.c coprime, node-plus-unibranch, rigid R1 | RED | consumer C_20260921_HEAVY_R1_TUBE_FRAME_OBSTRUCTION; producer C_20260921_HEAVY_R1_TUBE_FRAME_GENERATION | A |
| I.1.c closed exact subfamilies | CLOSED | CUSP_A4_QUINTIC, TWO_A4_SEPTIC, BALANCED/ADJACENT/COMPLEX_TWO_CUSP_TRIGONAL, ONE_FIBRE_R2, UNIBRANCH_LOCAL_SATURATION | -- |
| I.1.d coprime, some multibranch bad point, nonrigid | CLOSED if G1 holds | C/290 + abelian consumer | A (G1) |
| I.1.d coprime, some multibranch bad point, rigid | RED | consumer 02 Theorem A (author); producer same-tube generation with budget | A |
| I.2.a nonprimitive, ordinary, birational, generic infinity | CLOSED | C_20260921_GENERIC_INFINITY_NONPRIMITIVE_EXCLUSION | -- |
| I.2.b nonprimitive, W not in C[p] | CLOSED (via G2) | C_20260921_INFINITY_PROTECTED_CYCLICITY | -- |
| I.2.b nonprimitive, W in C[p] (protected-rigid) | RED | consumer C/267 s.1 + surjective based local group; producer N-sheet corridor/core | B |
| I.2.b closed exact families | CLOSED | DEEP_SPECIAL_INFINITY_TANGENCY_CORRIDOR, DEEPEST_ORDERED_CORRIDOR | -- |
| II.1 pairwise disjoint | CLOSED | C_20260921_PAIRWISE_DISJOINT_REDUCIBLE_EXCLUSION | -- |
| II.2.a graph-dual/first-E6 unions, arbitrary contact | CLOSED | C_20260921_ALL_CONTACT_CUBIC_FIRST_E6_UNIONS | -- |
| II.2.b intersecting, other components (forest core) | RED | consumer C_20260921_FOREST_LOCAL_CORE_SOURCE_EULER; producer REDUCIBLE_NONGRAPH_CONTACT_TREE_FRONTIER | C |
| II.2.b intersecting (cycle core) | RED | consumer C_20260921_ARBITRARY_SINGULARITY_CORE_BUDGET (3) | C |
| II.2.b intersecting (intrinsic multibranch core) | RED | consumer 02 Theorem B (author) | C |
| II.2.b closed exact subfamilies | CLOSED | TRANSLATED_COPRIME_NODAL, TRANSLATED_NODAL_CUBICS, C/287 s.4.1, ROOTUNITY_CERTIFIED_MARKED_GENERATION | -- |

Root interface rows: I0/I1 (G0) QUOTED-CHECKED literature, node OPEN; I2
C_20260921_ACTUAL_KELLER_SOURCE_INTERFACE INDEPENDENT-PASS-WITH-SCOPE; I3
C31/C126 INDEPENDENT-PASS-WITH-SCOPE; I4 ledger (B) reviewed in C/288.
