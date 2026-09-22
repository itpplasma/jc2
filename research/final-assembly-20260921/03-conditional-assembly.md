# Conditional final assembly: (Keller, mu>1) + reviewed nodes + H_A + H_B + H_C => contradiction

Author: Fable/Claude lane-5 agent, 2026-09-21, research HEAD
`a785a0c69bd8d3961820d587183dfcd6e1d677bc`. Status: **AUTHOR-PROOF**
assembly of reviewed and conditional pieces. JC2 is OPEN. This file proves
nothing unconditional; it makes explicit which three producer statements, if
proved, would complete the primary route, and where the assembly itself has
gaps. Labels: [IPS] = INDEPENDENT-PASS-WITH-SCOPE record, [COND] =
CONDITIONAL-REVIEWED-CANDIDATE, [AUTH] = AUTHOR-PROOF, [QC] = QUOTED-CHECKED
literature statement, [OPEN] = open.

## 1. Standing hypotheses and interface steps

Let `F=(P,Q):A2->A2` be a polynomial Keller map, `mu=[C(x,y):C(P,Q)]`, and
suppose `mu>1`.

* **S1 [QC; node OPEN].** `A_f != emptyset` (`CHAU07-EQ`: polynomial inverse
  iff no singularity and `A_f` empty; a Keller map with a polynomial inverse
  has `mu=1`). Let `D` be the reduced curve `A_f`.
* **S2 [QC; node OPEN] (gap G0).** Every component `C_i` of `D` is the image
  of a polynomial map `A1->A2` (`JEL93-T15`, `CHAU04-T1` with its recorded
  frame caveat), hence has normalization `A1` and a finite birational
  polynomial parametrization of degrees `(m_i r_i, m_i s_i)`, `gcd(r_i,s_i)=1`.
  The repository node `R19_NONPROPER_PRIMARY` is OPEN; no reviewed node
  records S1--S2 as a theorem at the level used by the consumers.
* **S3 [IPS].** `C_20260921_ACTUAL_KELLER_SOURCE_INTERFACE` (C/201--202):
  finite normalization `pi:Y->A2`, `X=A2=Y\M`, no isolated omissions,
  connected finite etale cover of degree `mu` over `A2\D`, full SNC boundary.
  Scope: "constructs prerequisites, not a universal obstruction".
* **S4 [IPS].** Local counting: `C_20260920_LOCAL_RETENTION_EULER` (C31),
  `C_20260921_MISSING_BRANCH_SEPARATION` (C/126 (L), sections 1--3 of the
  T123 note only), `UNBLOCK_20260920_RETAINED_PERIPHERAL_ORBIT_C3`; ledger (B)
  of C/287 s.2 [IPS via C/288]; `e_i>0` for every component of the complete
  divisor (C/267 s.1, C/287 s.2).
* **S5 [AUTH].** The coverage tree `01-coverage-tree.md`: `D` lies in exactly
  one leaf, subject to G0--G2 there.

## 2. The three producer hypotheses

All three are universal statements over the RED leaves of the tree. Each is
phrased so that an existing reviewed (or, for multibranch, author) consumer
turns it into a contradiction. Notation as in `02-multibranch-consumer.md`.

**H_A (coprime irreducible, rigid; PLAN section A).** For every complete
irreducible A1-normalized curve `C` with coprime birational degrees
`2<=r<s` that is canonical rigid R1 in the sense of C/290 and not in a
reviewed closed subfamily (tree leaves I.1.c-rigid and I.1.d-rigid), there
exist a finite selected set `T subset Sing(C)`, an alignment `E` with one
branch per selected point (so `cost(E)=e*sum_(y in T)(b_y-1)`) and the
corresponding same-tube connectors (C/284 s.2 when all `b_y=1`; C/300 s.3
forest basing with one edge per selected point otherwise), such that

    e*sum_(y in T)(b_y-1) <= sum_(z in S\T) Delta_z          (A-budget)
    <rho(K_y): y in T> acts transitively on Omega.             (A-gen)

When every selected point is unibranch, (A-budget) is `0<=0` and (A-gen) is
exactly the statement of `C_20260921_HEAVY_R1_TUBE_FRAME_GENERATION` [OPEN]:
"the bad-point local groups whiskered through the SAME actual normal-tube
connectors used by C/284--285 jointly generate the actual complement
permutation image" (a transitive image suffices, C/284 s.4).

**H_B (nonprimitive protected-rigid, and the r=1 wall; PLAN section B).**
For every complete irreducible A1-normalized curve `C` with `m'>=2` (or
`r=1`, `m>=2`) outside the reviewed generic-infinity ordinary birational locus
of C/145--146, with protected direction space `W subset C[p]` (C/298), and not
in a reviewed closed family, there exist a point `y in C` and a connector
`tau_y` such that the based local group image `rho(K_y)` acts transitively on
`Omega`. (PLAN B item 1: "a uniform actual N-sheet corridor/local-core theorem
producing a local group that is globally generating/surjective and then
invoking C/267". The reviewed ordered-corridor lemma of C/293--294 is one
sufficient route: an ordered tree of genuinely based smooth-tangency
corridors makes the initial local group surject.)

**H_C (intersecting nongraph unions; PLAN section C).** For every complete
reduced nonproper divisor `D` with `h>=2` A1-normalized components, at least
one affine intersection, not all components of the C/185 graph-dual types
(tree leaf II.2.b), and not in a reviewed closed subfamily, there exist a
finite selected set `T subset D`, an alignment `E` (forest `Q_E`) and its
C/300 connectors such that

    cost(E) <= sum_(z in S\T) Delta_z                          (C-budget)
    <rho(K_y): y in T> acts transitively on Omega.             (C-gen)

With `E` empty this is C/287 (3) plus based joint generation; with all
selected points component-simple and all branches aligned it is the C/300
certificate (2); with intrinsic multibranch selected points it uses Theorem
3.1 of `02` [AUTH].

Quantifier remark. H_A, H_B, H_C are existential in the connectors and the
selected set for EACH curve; they are not finite-template statements and need
no termination theorem. Their difficulty is the actual based construction
(Zariski--van Kampen in the tube/forest frame), which the reviewed controls
C/285 (S3), C/295--296, C/302 and C/278--279 show cannot be replaced by
arbitrary connectors, normal generation, a transitive ramification tree, an
unbased incidence graph, or the same finite permutation image.

## 3. Assembly theorem

**Theorem (conditional).** Assume S1--S4, the coverage tree S5 with gaps
G0--G2 discharged, and H_A, H_B, H_C. Then no polynomial Keller map has
`mu>1`; hence `mu=1`, i.e. `C(x,y)=C(P,Q)`.

*Proof.* Suppose `mu>1` and let `D=A_f` (S1--S2). By S5, `D` lies in exactly
one leaf of `01-coverage-tree.md`. Go through the leaves.

1. **Closed leaves [IPS].** I.0.a: `C_20260921_COORDINATE_DISJOINT_UNION_EXCLUSION`
   (complete set in one fibre of the coordinate `y-q(x)` => automorphism =>
   `mu=1`). I.1.a: `C_20260921_ORDINARY_COPRIME_EXCLUSION`. I.1.b:
   `C_20260921_ALL_DEGREE_FIRST_E6_EXCLUSION`. I.2.a:
   `C_20260921_GENERIC_INFINITY_NONPRIMITIVE_EXCLUSION`. II.1:
   `C_20260921_PAIRWISE_DISJOINT_REDUCIBLE_EXCLUSION`. II.2.a:
   `C_20260921_ALL_CONTACT_CUBIC_FIRST_E6_UNIONS`. Closed exact subfamilies:
   the nodes listed in the tree's table. Each statement is "cannot be the
   complete nonproper divisor of a Keller map of degree `mu>1`" at the quoted
   scope, contradicting `mu>1` directly.
2. **Nonrigid coprime leaves I.1.c/I.1.d-nonrigid [IPS + G1 + G2].**
   `C_20260921_ALL_COPRIME_CANONICAL_RIGIDITY` gives cyclic complement after
   the C/265--266 transfer; the abelian-complement consumer (cited through
   C/128 s.7; G2) excludes a complete irreducible divisor with `pi_1=Z` for
   `mu>1`.
3. **Protected non-shear leaf I.2.b [IPS + G2].**
   `C_20260921_INFINITY_PROTECTED_CYCLICITY`: `W` not in `C[p]` => cyclic
   complement of the actual member => excluded as in step 2.
4. **Leaf I.1.c-rigid (all bad points unibranch) [IPS consumer + H_A].**
   H_A supplies same-tube connectors with (A-gen). C/284 Theorem s.4 (record
   `C_20260921_HEAVY_R1_TUBE_FRAME_OBSTRUCTION`, scope "only ordinary nodes and
   k>=1 arbitrary unibranch bad points") gives a retained sheet fixed by every
   `rho(K_y)`, hence by the transitive group of (A-gen): contradiction with
   `mu>1`.
5. **Leaf I.1.d-rigid (some multibranch bad point) [AUTH consumer + H_A].**
   H_A supplies `T`, `E`, connectors with (A-budget) and (A-gen); Theorem 3.1
   of `02` (Corollary 3.2(4)) gives a common fixed sheet, contradiction. This
   step is author-level until `02` is independently reviewed.
6. **Leaf I.0.b and I.2.b-protected-rigid [IPS consumer + H_B].** H_B gives a
   based local group with transitive image. C/267 s.1 (record
   `C_20260921_ONE_FIBRE_R2_SOURCE_EXCLUSION`, reviewed "Sections 1--4 are
   valid at their stated actual-source scope"; the divisor must be the
   complete irreducible support) proves every local action of a complete
   irreducible divisor is nontransitive for `mu>1`, including multibranch
   values. Contradiction. (For `r=1`, `m>=2` the same consumer applies; the
   tree places it under H_B because the producer is the same N-sheet problem.)
7. **Leaf II.2.b [IPS/AUTH consumer + H_C].** H_C gives `T`, `E`, connectors
   with (C-budget) and (C-gen). If `E` is empty, C/287 s.4 (record
   `C_20260921_ARBITRARY_SINGULARITY_CORE_BUDGET`, [IPS]) gives a common fixed
   sheet; if all selected points are component-simple and fully aligned,
   `C_20260921_FOREST_LOCAL_CORE_SOURCE_EULER` [IPS]; otherwise Theorem 3.1 of
   `02` [AUTH]. Contradiction with (C-gen).

Every leaf yields a contradiction, so `mu=1`. QED (conditional).

## 4. The suffix: mu=1 => four polynomial inverse identities

`ORIGINAL_DEGREE_ONE` [OPEN]: "For every original plane Keller pair prove
[C(x,y):C(P,Q)]=1". The conditional theorem of section 3 is exactly this
statement under H_A, H_B, H_C.

`DEGREE_ONE_FOUR_IDENTITIES` [COND]: graph status
CONDITIONAL-REVIEWED-CANDIDATE, `depends_on: [ORIGINAL_DEGREE_ONE]`, boundary
"This is a consumer; it does not produce degree one." Review file
`research/general-pq-carry-20260911/r15/c0-terminal-duel/06-original-degree-one-four-inverses.md`
(blob `3b67bb290dd18fa89ceb018ae8b2e1aaf57ce802`) states: "Status:
INDEPENDENT PASS as a conditional consumer, not a producer of degree one",
with the single hypothesis (H) `C(x,y)=C(P,Q)` in the original field and the
proof: algebraic independence of `P,Q`; no contracted curve; polynomial
descent of `x=A0(P,Q)/A1(P,Q)` because a nonconstant denominator would give a
curve contracted to the finite set `V(A0,A1)`; the same for `y`; then (I3),
(I4) by injective substitution. What it needs: only (H), i.e. `mu=1` in the
original function field (the target's `mu`, not a normalization or auxiliary
field). The R14 contract row A7 lists it as "REVIEWED-CANDIDATE ... Degree
one itself remains OPEN". Its `cross_model_review:` gate for publication has
not been recorded by this agent; the graph status remains CONDITIONAL.

Hence: S1--S5 + H_A + H_B + H_C => `mu=1` => (H) => all four identities of
`docs/target.md`, with the suffix reviewed at conditional-consumer level.

## 5. Status of each step

| step | content | class |
|---|---|---|
| S1 | mu>1 => A_f nonempty | QC literature; node R19_NONPROPER_PRIMARY OPEN |
| S2 | components A1-normalized, degrees (m r, m s) | QC literature; gap G0 |
| S3 | actual-source interface | IPS (C/201--202) |
| S4 | C31, C126 (L), C3P, ledger (B), e_i>0 | IPS |
| S5 | coverage tree | AUTH (01), gaps G1, G2 |
| 3.1 | closed leaves | IPS (each at quoted scope) |
| 3.2 | nonrigid coprime => cyclic => excluded | IPS (C/290) + G1 + G2 |
| 3.3 | protected non-shear => cyclic => excluded | IPS (C/298, C/301) + G2 |
| 3.4 | rigid unibranch coprime | IPS consumer (C/284--285) + H_A OPEN |
| 3.5 | rigid coprime with multibranch bad points | AUTH consumer (02) + H_A OPEN |
| 3.6 | protected-rigid nonprimitive, r=1 wall | IPS consumer (C/267 s.1) + H_B OPEN |
| 3.7 | intersecting nongraph unions | IPS consumers (C/287, C/300) / AUTH (02) + H_C OPEN |
| 4 | mu=1 => four identities | COND (DEGREE_ONE_FOUR_IDENTITIES) |

## 6. RED list: items whose closure completes the primary route

1. **H_A / `C_20260921_HEAVY_R1_TUBE_FRAME_GENERATION` [OPEN].** Same-tube
   joint generation (transitive image) for every canonical rigid R1 coprime
   irreducible curve with node-plus-unibranch profile; plus the multibranch
   extension with (A-budget) for leaf I.1.d (consumer `02`, author). Owner A.
2. **H_B / protected-rigid part of `C_20260921_SPECIAL_INFINITY_NONPRIMITIVE_FRONTIER`
   [OPEN]**, including the `r=1` wall: a transitive based local group at
   some point of every protected-rigid nonprimitive complete irreducible
   divisor (or another all-member source obstruction). Owner B.
3. **H_C / `C_20260921_REDUCIBLE_NONGRAPH_CONTACT_TREE_FRONTIER` [OPEN].**
   Forest-aligned based joint generation with (C-budget) for every
   intersecting union outside II.2.a. Owner C.
4. **G0.** A reviewed interface node for "Keller, mu>1 => complete reduced
   nonproper divisor with A1-normalized components, birational polynomial
   parametrizations of degrees (m r, m s)", carrying the `CHAU04-T1` frame
   caveat. Owner: coordinator (dependency closure).
5. **G1.** Confirmation that the C/265--266 member transfer inside C/290
   admits multibranch analytic profiles; otherwise I.1.d is wholly RED under
   H_A (no change to the RED list, only to which consumer applies).
6. **G2.** The standalone reviewed id of the `pi_1(A2\C)=Z` irreducible
   complete-divisor consumer (used by C/128 s.7, C/290, C/301); this agent
   located only `C_20260920_NORI_COPRIME_NODAL_EXCLUSION`, whose statement
   names the nodal curve.
7. **Review of `02`** (Lemma 2.1, identity (3.2), Theorem 3.1) before step
   3.5 or the multibranch part of 3.7 is used at reviewed level.
8. **`cross_model_review:`** of the final live dependency closure, including
   `DEGREE_ONE_FOUR_IDENTITIES`, at publication (workflow section 9).

## 7. Gaps discovered in the assembly itself

* **Interface mismatch A vs C at multibranch points.** H_A and H_C use
  different framings (single tube of one curve versus C/300 forest basing).
  Theorem 3.1 of `02` shows they are the same theorem (Corollary 3.2(4),(5)),
  so no coverage is lost, but the unified statement is author-level.
* **No class is uncovered by H_A..H_C** given the tree, except through G0--G2:
  G0 affects every leaf; G1 affects only which consumer (nonrigid/cyclic or
  H_A) discharges I.1.d; G2 affects the three cyclic-complement leaves.
* **No termination theorem is needed** because H_A..H_C quantify over all
  curves; the price is that they are genuinely universal geometric producers
  with no finite reduction, which is the PLAN's stated finish criterion.
* **Reducible unions containing a component of a closed irreducible type**
  (for instance an ordinary coprime curve meeting a line) are in II.2.b and
  are NOT closed componentwise (C/252, C/267 boundaries). H_C must cover them.
* **The `r=1` wall** sits inside H_B although its infinity is not "deep
  special" in the C/277 sense; a consumer exists (C/267 s.1) but the PLAN B
  producer text addresses `N=m'r` sheets with `r>=2`. This is a scoping note
  for owner B, not a coverage hole.

## 8. Addendum (later on 21 September): refinements from lanes 2 and 5

* **H_A producer statement.** The cross-model review
  `cross-model-review-same-tube-chain-fable-20260921.md` (PASS-WITH-SCOPE for
  C/284--285) restates the open producer exactly: existence of ONE tube
  connector system (paths homotopic rel endpoints, inside the exterior, into
  the normal tube over the smooth locus) for which the whiskered unibranch
  bad local groups are not contained in any proper finite-index subgroup of
  `pi_1(A2 \ C)`. Generation is sufficient, not necessary; node local groups
  may not be added (C/295--296). This is the form H_A should take.
* **H_B split by `torsion/48`.** For a birational deepest member with `m'>=2`,
  Astra's separation space is the level direction space cut by tail
  conditions at negative exponents; with `nu_1 != 0` the non-shear dimension
  of `V` is `s-2-floor((s-1)/r)-delta_bad` in every tested case. Hence:
  - H_B(light): deepest members with `delta_bad < s-2-floor((s-1)/r)` (and
    `nu_1 != 0`) are excluded CONDITIONALLY on Astra's Theorems A/B
    (`C/infinity-separation-conductor-20260921.md`, under review) through
    C/290, C/122 and `UNBLOCK_20260920_ABELIAN_COMPLEMENT_AUTOMORPHISM`;
  - H_B(rigid): `delta_bad >= s-2-floor((s-1)/r)`, or the `nu_1=0` stratum
    with dependent tail conditions, remains RED and is exactly the class the
    N-sheet corridor/multi-core producer must handle (Codex's `(4,14)`
    member is in it).
  Non-deepest special-infinity levels and the `r=1` wall are unchanged.
* **G0** is now covered at author level by `05-keller-to-divisor-interface.md`;
  **G2** was a citation gap (section 6 there). G1 is unchanged.

## 9. Addendum 2 (later on 21 September): coverage-lane and R1-TUBE updates

* **G1** is marked closed by already-reviewed scope in Astra's coverage
  packet (`research/frontier-prompts-20260921/COVERAGE-ASSEMBLY/.../integration.md`,
  "G1 is closed by already-reviewed scope"; coordinator delta proposed there).
* **r=1 wall (leaf I.0.b)** is reduced at AUTHOR level by
  `r1-wall-closure.md` (commit 8910abf8): when the smaller normalization
  degree divides the larger, a triangular TARGET automorphism of the whole
  Keller map lowers the degree sum; iteration ends in the line/graph case
  (closed) or in reduced coprime degrees `r>=2`. The transformed complete
  divisor re-enters the coverage tree; componentwise shears of reducible
  divisors are not permitted. Pending fresh review; the leaf becomes RED only
  through H_A/H_B/H_C after descent.
* **H_A framing control.** R1-TUBE `session-astra-two-critical/proof.md`
  exhibits `p=t^4+t^3+t^2, q=t^5+t^4/2` (one A6, three nodes) whose canonical
  conductor space is shear-only yet whose p-projection has two smooth folds.
  So canonical rigidity does NOT imply the no-fold condition; the no-fold
  subclass attacked by worker `torsion/workers-20260921/R1-nofold/` is a
  proper subclass of H_A, and folds must be absorbed separately (C/303
  weighted absorption, corridor forests) or handled by a different framing.
* Universal residuals unchanged by this cycle: H_A, H_B(rigid), H_C all RED.

## 10. Addendum 3 (later on 21 September): exact residuals after workers W1-W4

All under `research/unblock-round-20260920/torsion/workers-20260921/`
(author scope, handoff template in each README):

* **H_A (R1-nofold, W1).** For no-fold curves (every root of `p'` a unibranch
  singular point) the ALL-connector reading is refuted (C/295's curve is
  no-fold); the hypertree re-rooting and tube-realization theorems reduce
  same-tube generation to CLEAN-CHAIN: existence of one geometric basis whose
  chain-based standard bad disks generate the fibre group. Seven exact
  no-fold curves are closed by coset enumeration through C/284--285.
  Residual: CLEAN-CHAIN (worker R1-clean-chain), fold members (C/303),
  multibranch bad points.
* **H_B (SI-deepest-residual, W2).** The no-fold alternative fails inside the
  rigid deepest residual (exact `p=t^4+4t` members with one `A_{s-3}` point
  and two smooth folds). A certified same-tube corridor theorem closes the
  `p=t^4+4t`, real `q`, single-unibranch-bad-point members whose five Sturm
  certificates hold (`s=5,7,9` instances certified). Residual: crossed
  chords (exact instance `lam=3`, worker SI-crossed-corridor), several bad
  points (multi-core), `p` not affinely `t^4+4t`, non-real `q`.
* **H_C (RED-two-point-cycle W3, RED-cycle-bridge-X W4).** The two-point
  cycle common-sheet bound is false universally; exact identity
  `|A_{y1} ∩ A'_{y2}| = 1 + r - eps_i`. Bridge X (`eps_i <= r`) is open;
  for immersed `D` it equals (CYC) and is equivalent (Lemma D) to the
  linking identity `lk_infinity(Gamma, Gamma') = 2` for the two retained
  components through a source point over `y_1` (worker RED-cycle-linking).
* Universal residuals: H_A, H_B(rigid), H_C remain RED.

## 11. Addendum 4 (21 September, after c00b3ee8): reviewed gains and exact residuals per head

Reviewed since section 10: BP21-01 (`e>=2` for complete irreducible
divisors; 31/1728 excluded) passed twice independently; the same-tube,
union-budget and abelian/canonical-rigidity chains have Claude-side
cross-model PASS-WITH-SCOPE; Codex's A4 real ray (`delta>=45/64`), the two
complex exceptional parameters, the meridional index identity and the
ordered tied-infinity multicore family passed at scope. The ACQ and
overlap-credit packets returned FAIL-WITH-SCOPE (identities pass; universal
hypotheses not produced); repairs are in progress (`ACQ-repair/`).

Exact residual statements now on file, one per head, in the workers' language:

* H_A: (i) no-fold generic coprime curves: CLEAN-CHAIN holds on ten types;
  the universal candidate is STRAIGHT-ARM (`R1-straight-arm/`); (ii) fold
  members: fold-inclusive tube generation (`R1-fold-inclusive/`), where the
  two-critical A6 control already has `pi_1=Z` (`R1-no-fixed-sheet/`);
  (iii) non-generic no-fold strata and multibranch bad points.
* H_B: rigid deepest members (`delta_bad >= s-2-floor((s-1)/r)`, torsion/48);
  the computed rigid members (`lam=3`, W2's `s=7,9`) all have `pi_1=Z`, so the
  live question is a uniform cyclicity or fold-inclusive generation theorem
  for one-bad-point deepest members, and multi-core members otherwise;
  non-deepest levels and `r=1` are covered by the C/145--146, C/298--301 and
  descent results at their scopes.
* H_C: two-node immersed unions reduce to the closing-edge leak; the
  smallest undecided profile is `mu=6`, `(a^(1),a^(2))=((2,1),(1,1))`
  (`RED-overlap-credit/`); Codex's signed-incidence theorem gives the
  bounded signed-sum criterion; the far-place splitting under the Keller
  end data is the open input. Three or more components, tangential contacts
  and intrinsic multibranch selected points are untouched.

No universal residual has closed; every head still needs its producer.

## 12. Addendum 5 (21 September, after 280c3ed2): the one-missing-prime chart equivalence

* `R1-embedding-E-in-Y/` (W14, author): for a Keller map with a missing
  prime `M_j`, the partial normalization `Y_j = X ∪ M_j` (affine, BGV Cor 11.8)
  has, on its `mu_q`-cover, a chart `x=u^(-q)`, `y=u^(q+e_j)(c-beta(1/u))` in
  which `F` becomes a polynomial map `Pi` with `Jac(Pi)=const*u^(e_j-1)`;
  `F` is polynomial iff the Puiseux condition (A.4.1).
* `ONE-PRIME-monomial-jacobian/` (W16, reviewed repair): any polynomial `F=Pi∘theta^(-1)`
  is automatically a Keller non-automorphism (Lemma 1), so the chart theorem is
  JC2 restricted to Keller pairs `(P,Q)` with `v_M(P),v_M(Q)>=0` for the chart
  valuation. Emptiness implies every actual `X ∪ M_j` is singular; the reverse
  is established only for non-contracted charts. Moh's degree bound predicts
  every bounded search empty; msolve searches confirm.
* Consequence for the heads (author level): combined with the reviewed
  facts that the one-bad sector has smooth `Y` (`v=1`) and that all-immersed
  divisors have smooth `Y` (C/299), the chart theorem would close the one-bad
  R1 residual, the BP22 equality sector, the Route-A endpoint sector AND every
  all-immersed reducible union (the main H_C class). It is, however, an exact
  equivalence with JC2 on those classes: no handle beyond the geometric
  producers has been found. The statement is recorded as the cleanest common
  core, not as progress toward closing it.
* Honest status: every route (same-tube generation, corridors/cores,
  cycle leak, trace regularity, cap filling, chart valuation) now terminates
  in a statement equivalent to JC2 on an explicit class; the reviewed
  exclusions cover finite lists of strata and explicit families only.

## 13. Addendum 6 (21 September, after 82cb2b02): CI-03 falsified, CI-04 Theorem E

* CI-03 (pencil with the tangent Keller field `V`, `V(Q)=0`, `V(P)=kappa`):
  refuted as a mechanism. Its fibrewise identities reduce exactly to the
  reviewed C/31 Euler identity; the flow of `V` is complete on a fibre iff
  the line misses `D`, never for `mu>1`. Exact dictionary retained: pole
  order of `V` at a puncture = escaping cycle length minus one.
* CI-04 (author, review running): Theorem E, every `P`-dicritical along which
  `Q` has a pole is a section of the `P`-pencil; hence all fibres of `P`
  share the same `b_p` pole ends with orders summing to `mu`, and every
  atypical topology of `P` at infinity lies in the `Q`-bounded region. The
  `lambda_E = ord_E(dx∧dy)+1` dictionary reads pole orders and missing
  indices off the resolution tree of `P`. Decisive control
  `P_(b,m)=x+x^(1+bm)y^b`: passes every `P`-only ledger, has no mate.
* Consequence for the architecture: the mate question is a cokernel
  condition for the fibre derivation `H_P` on `C[x,y]` (a polynomial
  `g` with `H_P(g) = -div V_0`), i.e. exactly the Route-A obstruction class
  (Q3); Theorem E confines its support to the `Q`-bounded region. No
  `P`-only invariant can finish (Proposition D).

## 14. Addendum 7 (21 September, after 9f99e9d2): Stein-trace closure and its extension targets

* Reviewed at scope (Codex, `R1-TUBE/rank-zero-source-ee44446a-astra/`,
  node `C_20260921_R1_SMOOTH_ONE_PRIME_STEIN_TRACE_EXCLUSION`): under
  H1--H2 (complete irreducible coprime `C`, `Y` smooth, one reduced missing
  `M ≅ A^1` of residue degree one, the actual marked cap) the compact core of
  the Stein surface `Y` with the disk `M` capped is the `(1-AB)`-trace of
  `T(A,-B)` with Chern evaluation `2AB-A-B-2`, violating the Stein-trace
  `tau` inequality. This closes the smooth one-prime coprime R1 sector
  (leaves I.1.d rigid/no-fixed-sheet for one prime with `Y` smooth) and is
  the first mechanism that consumes the affineness of `Y` globally.
* Coverage effect: H_A now reduces to (i) several missing primes, (ii)
  residue degree `>1`, (iii) singular `Y` (cyclic quotient point), (iv) the
  fold/no-fold generation questions only where (i)--(iii) apply. The
  torsion-workers' family closures inside the smooth one-prime coprime
  sector are superseded as dependencies (retained as controls).
* Extension in progress (Fable lane, `SI-stein-trace/`): the same argument
  at special infinity (`(m'r, m's)`, iterated-torus-knot end, cable `tau`),
  which would close the one-prime smooth part of H_B uniformly. Natural next
  extensions: several primes (a link trace; each `M_j` a 2-handle) and the
  cyclic-quotient case (orbifold/rational blow-down end).

## 15. Pointer (22 September): coverage refresh supersedes the leaf bookkeeping above

`06-coverage-refresh-20260922.md` re-derives the leaf table against the
22 September graph (irreducible branch now split by the intrinsic excess
`I=sum(mult(beta)-1)` and the presence of a multibranch point; all-unibranch
and all-immersed irreducible divisors closed at any infinity by
`C_20260921_R1_NODE_FREE_EXCLUSION` and `C_20260921_HB_RESIDUE_BRANCH_GATE`;
coprime `I<=1` closed by `C_20260921_R1_I_LE_ONE_COMPOSITION`; the one-prime
smooth residue-one coprime `I>=2` cell closed by the Stein trace only
CONDITIONALLY on the marked-cap entrance, which `C_20260921_R1_CAP_CONTRACT_ADAPTER`
derives at `I=1` only), lists the changed leaves, the hypothesis-versus-
dichotomy subtraction of the Stein contract, checks K1--K5, the per-prime
chart entrance, and the exact RED set R1--R7 + G0. Addendum 7's sentence
"closes the smooth one-prime coprime R1 sector" is to be read with that
cap-entrance condition. Proposed graph records: `07-integration-proposal-20260922.yaml`.
H_A of section 2 now applies only to the coprime rigid `I>=2` cells, H_B to
the nonprimitive/`r=1` cells with `I>=1`, H_C unchanged. Nothing promoted.

## 16. Addendum 8 (22 September, after cdcea283): the parallel depth wave

Author-level results (same-model reviews where noted), all in
`torsion/workers-20260921/`:

* `CHART-nonconstant-leading/` (reviewed PASS): every coprime chart bidegree
  is closed for ANY leading coefficient (reduction to the constant-leading
  case in the same ring); with the reviewed descent, all `(p,N),(N,p)`,
  `p` prime. Keller conclusion conditional on the chart entrance E0--E4.
* `CHART-gcd2/` (review running): constant-leading `(4,6)/(6,4)` closed;
  Lemma E reduces `J ∈ C[u]` to a truncated fractional-power series of `A`
  with constant tail coefficients; the class is nonempty, so the uniform
  Newton-polygon lemma (`CHART-gcd2-uniform/`, running) is the exact bridge
  to the whole constant-leading `gcd>=2` branch.
* `ADM-singular-residue/`: admission theorems: residue degree `>=2` forces a
  singular branch under every branch point; singular `Y_j` iff the chart gcd
  `g>=2` with `2<=g<=e-1`, so index-2 primes have smooth `Y_j`; several
  primes via the ledger and Chau's multibranch fact; sectors S1--S3 with
  smallest instances.
* `SI-bridge-B/`: exhaustive end-cover enumeration for `(4,6),(4,10)`
  (`mu<=8`) excludes every candidate (transverse bound or non-`S^3` filling);
  exact residual formula for the all-nonzero-edge branch.
* `RED-mu6-profile/`: the smallest H_C profile survives all finite
  conditions but is structurally beyond the two-node consumer (transposition
  local groups); tangent-line deficit lemma; one exact marked realization
  excluded by bitangent lines; residual: hyperelliptic-nodal components with
  `m_1 min(d,e) >= 6`, smallest `(6,12)+(2,4)`.
* `final-assembly/06-coverage-refresh-20260922.md`: exact RED set R1--R7.

Net effect on the RED set: R6's chart sub-branch shrank to `gcd>=2`
nondividing (constant leading) plus the entrance; R4/R5 now carry exact
admission conditions; R7's smallest instance moved to `(6,12)+(2,4)`.
JC2 remains OPEN.
