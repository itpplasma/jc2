# Coverage refresh (22 September 2026): leaf table, changed leaves, exhaustiveness re-check, exact RED set

Author: Fable/Claude coverage/assembly worker (PLAN section 3, "Fable parallel
depth wave", item `final-assembly/06-coverage-refresh-20260922.md`; queue item
P0-CV is coordinator/coverage-owner property, this file is an input to it).
Date: 2026-09-22. Observed HEAD when read: `4defacbe4c22d21801b8b3bc743d58736ee9a6fe`
(merge, 2026-09-22 03:58 +0200). The working tree carried untracked C-lane
files (`research/frontier-global-20260920/C/{306,307}-luna-review-*.md`,
`infinity-separation-conductor-20260921.md`, `deepest-rotational-multicore-20260921.md`,
`same-tube-stable-letter-boundary-obstruction-20260921.md`) with no graph node;
they are listed in section 8 as working-tree evidence and change no leaf status.

Status of this file: **AUTHOR case analysis and bookkeeping.** Nothing is
promoted. Every CLOSED entry points to a record whose `status` is
`INDEPENDENT-PASS-WITH-SCOPE` (label [IPS]) or
`INDEPENDENT-PASS-WITH-SCOPED-REPAIR` ([IPS-R]) in `docs/proof-graph.yaml`
as read on 22 September, with its `boundary`/review scope line quoted. Labels
[AUTH] = AUTHOR-PROOF or worker packet without a graph node, [OPEN] = open,
[SAME-MODEL] = a review written by the author's own model family (recorded
as evidence, not as independent review), [QC] = QUOTED-CHECKED literature.
No node with status `INDEPENDENT-PASS` (unscoped) carries a 20260921/20260922
id; every reviewed record used below is scoped. JC2 remains OPEN.

Reading method: `scripts/proof_context.py --status INDEPENDENT-PASS-WITH-SCOPE`
(index only; the id `C_20260922_SI_NINE_SHEET_END_ACTION_CONTROL` was absent
from that listing's tail and was found by direct search of the graph, so the
index is not treated as complete), then the `status/statement/result/boundary/
review/depends_on` fields of every node named below, then the review files
whose verdict lines are quoted, then the worker READMEs' STATUS lines.

## 1. Inputs that changed the picture since `01-coverage-tree.md` / `03` addenda 1-7

Exact records (id: status; quoted scope) consumed by this refresh.

### 1.1 Irreducible-divisor mechanisms (new since 01)

* `C_20260921_R1_NODE_FREE_EXCLUSION` [IPS]. Statement: "Exclude a complete
  irreducible A1-normalized actual Keller divisor whose finite points are
  everywhere unibranch." Boundary: "Requires complete irreducible reduced
  support, actual finite normalization and source interfaces, A1
  normalization and every finite point unibranch. Nodal/multibranch,
  reducible, partial-support and cap-contract claims are outside scope."
  Review `source-equality-04b870fa-astra/review-node-free-694ae756/review.md`:
  "VERDICT: PASS-WITH-SCOPE" and, decisively for coverage, "The candidate's
  references to ... coprime coordinate-degree frames, and node inequalities
  are not used." Hence NO coprimality and NO primitivity hypothesis: the
  theorem covers `m'>=2` and `r=1` curves as well.
* `C_20260921_HB_RESIDUE_BRANCH_GATE` [IPS]. Result: "mu-1=(I+1)J+k-B with
  B>=0 ... Values with b>=3 and I_out<=b-1, and b=2 with I_out=0, are
  impossible. The boundary b=2,I_out=1 forces one residue-one missing prime
  and an outside cusp (2,q) with 2e-1 dividing q and mu<=2e+I_y(e-1)."
  Boundary: "Complete irreducible actual-source scope with all C/126/C/287
  hypotheses ... Universal H_B remains OPEN." Here `I=sum_beta(mult(beta)-1)`
  over all finite analytic branches, `I_y` the part at `y`, `I_out=I-I_y`,
  `b_y` the branch count at `y`. The packet states the scope as "arbitrary
  finite analytic germs and arbitrary infinity, including protected-rigid
  special infinity"; the node boundary does not restrict the infinity type.
* `C_20260921_R1_CONTACT_UNRESTRICTED_SOURCE_EXTENSION` [IPS]. Result: "At
  I=1, any surviving multibranch point consists of two smooth branches and
  forces mu=2e, d=e, J=e-1, one residue-one missing prime and zero loss ...
  splitting retained pullbacks creates no new missing prime or singular Y."
  Boundary: "Requires the reviewed complete irreducible actual-source
  interfaces and one common connector frame. It does not establish the cap's
  full marked compactification/end contract, handle I>=2 or reducible
  support, or close universal R1." The packet (`01-source-extension.md`)
  states "no coprime coordinate degree hypothesis, and no canonical R1
  assumption" and derives smooth `Y`, `M=A1`, cusp type `(2,2e-1)` and SP4
  inside the same text; the coverage below uses the no-coprime reading only
  as a conditional reduction for nonprimitive `I=1` (section 6, check K3).
* `C_20260921_R1_CAP_CONTRACT_ADAPTER` [IPS]. Boundary: "Scoped to the
  one-prime irreducible smooth-normalizer residue-one I=1 multibranch
  package, coprime degree frame and reviewed source/cap interfaces. It says
  nothing about higher I, reducible support, singular Y, multiple missing
  primes or special/nonprimitive infinity."
* `C_20260921_R1_I_LE_ONE_COMPOSITION` [IPS]. Statement: "Exclude every
  complete coprime irreducible A1-normalized R1 divisor with I<=1".
  Boundary: "Requires the complete irreducible actual-source interfaces, A1
  normalization, coprime finite birational degree frame and all recorded
  local-normalizer/marked-cap hypotheses. It does not cover I>=2, reducible
  support, singular Y, several missing primes, special/nonprimitive infinity
  or universal R1/JC2." Its review (`review-cap-contract-second-20260921-db811329`)
  says the composition "can be recorded at this same conditional source
  scope" with "the parent source/local-normalizer interfaces remain
  dependencies" and lists as hypotheses/derived inputs: smooth `Y`, one
  reduced residue-one prime, `M=A1`, coprime `2<=r<s`, SP4. The
  `01-source-extension.md` text derives smooth `Y`, `M=A1`, `v=1` and SP4
  for the `I=1` multibranch package without an ordinary-node hypothesis
  ("Its former ordinary-node scope is not silently widened: (7) is the new
  source-to-normalizer extension here"). Coverage below treats the coprime
  `I<=1` leaf as CLOSED at that quoted conditional scope; check K2 in
  section 6 asks the coordinator to confirm no residual undischarged
  "recorded local-normalizer" hypothesis remains.
* `C_20260921_R1_SMOOTH_ONE_PRIME_STEIN_TRACE_EXCLUSION` [IPS]. Statement:
  "Exclude the rank-zero residual, and hence the complete H1--H2 smooth
  one-prime residue-one coprime R1 sector, using the actual affine
  normalization and marked cap". Boundary: "The exact H1--H2 actual-source
  C/201--202/C126 and marked-cap interfaces remain hypotheses. This closes
  that complete sector but not unrestricted R1, multiple missing primes,
  higher residue degree, singular normalization, reducible support,
  noncoprime/special infinity or universal coverage." Review verdict: "the
  H1--H2 smooth one-prime, residue-one, coprime R1 sector is closed
  **provided H1--H2 includes the explicitly named actual-source
  C/201--202/C/126 and marked-cap interfaces**". H1--H2 as written in the
  proof: complete irreducible `C` with finite birational polynomial
  normalization of monic coprime degrees `2<=r<s`; `Y` smooth and `Y\X` one
  reduced `M=A1`, no isolated omissions; `M->C` residue degree one, normal
  index `e`; "the actual common compactification and marked normal disk cap
  are those in `slack-one-445e31a3-astra/03-marked-collar-repair.md`, with
  the retained-deck replacement of SP4". No rank hypothesis and no bound on
  `I`. The marked cap itself (`C_20260921_R1_SMOOTH_PRIME_CAP` [IPS])
  "Requires SP1--SP4, smooth Y, one reduced M=A1, one residue-one prime, a
  coprime frame and the stated actual compactification/marked-end
  hypotheses"; those compactification/marked-end hypotheses are derived from
  the source ONLY by `C_20260921_R1_CAP_CONTRACT_ADAPTER`, which is scoped to
  `I=1`. Consequence (section 6): for `I>=2` the marked-cap entrance is a
  hypothesis, not a dichotomy.
* `C_20260921_R1_SMOOTH_TWO_PRIME_STEIN_TRACE_EXCLUSION` [IPS]. Boundary:
  "The reviewed C/201--202/C126 and marked-cap/source-boundary interfaces,
  smooth Y, two smooth residue-one primes, complete irreducible support and
  coprime ordinary infinity remain hypotheses. This does not cover three or
  more primes, higher residue degree, singular normalization, reducible or
  special infinity, or universal source coverage." No source-to-cap adapter
  for the simultaneous two-prime cap is recorded (PLAN P1-MP: "unproved
  source-to-cap adapters remain open").
* `C_20260921_IRREDUCIBLE_MISSING_DEGREE_ONE_GATE` [IPS]: `e=mu-d>=2` for a
  complete irreducible divisor ("does not apply to one component of a
  reducible divisor").
* One-bad reductions [IPS]: `C_20260921_R1_ONE_BAD_COUNTING_GATE` ("at least
  one node and exactly one further A_(2h) point ... d=e, mu=2e, one missing
  prime of normal index e and residue degree one, and 2e-1 divides 2h+1";
  boundary "Multiple bad points, higher multiplicity and N=0 remain outside
  scope") and `C_20260921_R1_GLOBAL_MISSING_LINE_REDUCTION` ("The unique
  missing curve is A1, while its actual germ is z^2=u^v; regularity forces
  v=1. Thus the surviving cusp is (2,2e-1), h=e-1 and mu=2h+2"; boundary
  "at least one ordinary node, exactly one further multiplicity-two
  unibranch point"). Both lie inside the coprime `I=1` leaf and are now
  dependencies of its closure, not separate leaves.
* `C_20260921_CONDUCTOR_DELTA_SOURCE_FLOOR` [IPS]: "if twice the total delta
  of the prescribed nonnodal finite singularities is at most s-2, then the
  actual fixed-profile curve complement has pi1=Z. Thus a complete
  irreducible nonabelian Keller divisor in this scope must satisfy
  2*delta_bad>=s-1"; boundary "Fixed coprime degrees, monic birational
  polynomial member, canonical conductor space, exact fixed infinity/profile
  and otherwise nodes."
* `C_20260921_R1_FOLD_INCLUSIVE_CHAIN` [IPS] (consumer: folds add no
  retained-set deficit given a geometric basis and index-one chain; "No
  theorem produces a fold-inclusive clean chain for every rigid R1 member"),
  `C_20260921_R1_K38_LITERAL_MEMBER_EXCLUSION` [IPS] (one literal `(3,8)`
  A2+A8 member), `C_20260921_R1_A6_AND_K38_CONTROLS` [IPS] (three frozen A6
  presentations are `Z`), `C_20260921_R1_STRAIGHT_ARM_CHAMBER` [OPEN]
  ("universal STRAIGHT-ARM and FAR-ARM are false").

### 1.2 Special-infinity (Bridge B) chain, all [IPS], all under one contract

Common contract, quoted from `C_20260922_SI_CHART_TRACE_IDENTITY`: "The
direct adapter consumes the literal smooth one-prime residue-one marked
source/cap contract; it does not construct that entrance for an arbitrary
special-infinity source." Chain:

* `C_20260922_SI_CHART_TRACE_IDENTITY`: identities `n=w(beta_M)-q-e` and
  `n+|<c1,Sigma>|=sl(beta_M)-1`; "At this exact scope, chart-side MPV failure
  is not an available producer; the coprime calculation is an end/chart
  mismatch." (Fable author `SI-stein-trace/02-result.md`, same-model review
  `review-fable-theorem-T-20260921.md` [SAME-MODEL], then fresh Luna
  `review-luna-20260922/followup.md`.)
* `C_20260922_SI_BRIDGE_B_PERIPHERAL_REDUCTION`: "Under the literal smooth
  one-prime residue-one marked-cap contract and a supplied actual
  two-Puiseux-pair cable end"; "This is a conditional reduction, not a
  special-infinity exclusion."
* `C_20260922_SI_B0_COMPANION_EXCLUSION`: "B=0 is impossible at every degree
  within the stated contract."
* `C_20260922_SI_NONZERO_B_ZERO_EDGE_EXCLUSION`: "B!=0 implies X_j!=0 for
  every actual companion in scope"; surviving branch "n=e*S_edge/(B*S_edge-me),
  with S_edge=sum_j D_j*delta_j/X_j. This theorem does not constrain that sum
  enough to exclude the source. Marked-cap entrance, general cable
  recognition, deeper cables, higher residue, multiple primes and singular
  normalizations remain open."
* `C_20260922_SI_NINE_SHEET_END_ACTION_CONTROL`: exact countercontrol
  (`p=t^12+t^7`, `q=t^16+(4/3)t^11+(2/9)t^6-(4/81)t`, end `C_(4,23)(T(3,4))`,
  nine-sheet action, `n+e=-1=2*tau(unknot)-1`): "the complete end/action/cap
  package permits equality and does not force the desired strict
  contradiction ... further end-only inequalities cannot refute this
  control." So the remaining branch needs an original-source input (finite
  target singularities, finite normalization containing the plane, the
  finite-branch Euler/defect ledger, or a globally regular Keller coframe).

### 1.3 Chart mechanism (Route A), per missing prime

* `A_20260921_CHART_RETAINED_RECIPROCAL_EXCLUSION` [IPS] (Theorem RL): "If u
  is integral over the chart target ring, then u^q=1/x is integral over the
  normal source ring C[x,y], a contradiction. The argument works for q>1 and
  contracted charts and uses no globally etale cyclic cover." Boundary: "The
  literal retained chart and one of the reviewed algebraic hypotheses must
  first be produced."
* `A_20260921_CONSTANT_LEADING_MONIC_CHART_INTEGRALITY` [IPS] (CUBIC-cascade
  Theorems 1/1'/2; Fable author; `review-fable-cubic-cascade-20260921.md`
  [SAME-MODEL]; graph review = fresh Luna
  `review-luna-repair-20260921/final-review.md`): "Polynomial target descent
  covers every (3,N), while the same proof covers every coprime (d,N)."
  Boundary: "This is not source-to-chart coverage. Nonconstant leading
  factors, nondividing gcd(d,N)>1 (beginning with (4,6)), several missing
  primes and singular normalizers remain open."
* `A_20260921_CONSTANT_LEADING_34_CHART_EXCLUSION` [IPS-R] (Theorem 34,
  external Grok intake, Luna follow-up): "(3,4) when both leading
  c-coefficients are nonzero constants".
* `A_20260921_CHART_LEGAL_C_DEGREE_DESCENT` [IPS-R]: "may stop with
  nondividing positive degrees at least three"; `A_20260921_CHART_AFFINE_DEFORMATION_INTEGRAL`
  [IPS-R] and `A_20260921_CHART_WEIGHTED_HOMOGENEOUS_INTEGRAL` [IPS] (the
  (AD) and exact-homogeneous chart classes).
* `A_20260921_ONE_PRIME_CHART_EQUIVALENCE` (ONE-PRIME-monomial-jacobian,
  W16): `REVIEWED-REPAIR-REQUIRED`; "BGV adapters remain author-level."
  W14 `R1-embedding-E-in-Y/02-result.md` (sphere-like normal form, chart
  `x=u^(-q)`, `y=u^(q+e)(c-beta(1/u))`, `Jac(Pi)=-q u^(e-1)`): README
  "STATUS: NOT proved; not refuted. Bridge isolated"; only a same-model
  review file exists (`review-fable-chart-normal-form-20260921.md`
  [SAME-MODEL]); no graph node. The chart entrance is therefore AUTHOR.
* `A_20260921_SINGLE_MISSING_TRACE_REGULARITY` [OPEN]: the trace-regularity
  producer for `C_20260921_CA_TWO_TRACE_ENDPOINT` and for the BP22 handoff.

### 1.4 Union/reducible mechanisms [IPS], all conditional or family-scoped

`C_20260921_UNION_SOURCE_CAPACITY_CERTIFICATE` ("If nonnegative weights
satisfy ... then (1-L)mu<=1-I. Thus I>=2 is impossible, and I=1 is
impossible when L<1. For the displayed family with nonzero distinct complex
centres this excludes k>=2,hk<=r and k=1,r>=h+1"; boundary "It does not
produce weights for arbitrary divisors"), `BP22_20260921_EXACT_SOURCE_BUDGET_SLACK`
and `BP22_20260921_EQUALITY_ONE_PRIME_HANDOFF` ("Componentwise one-prime is
not global one-prime on reducible support ... Trace regularity remains OPEN,
so the handoff is not an exclusion"), `C_20260921_CYCLE_SIGNED_INCIDENCE_OBSTRUCTION`,
`C_20260921_NODAL_CYCLE_INTEGRAL_BASIS`, `C_20260921_ORDERED_TIED_INFINITY_MULTICORE`
("Scoped to the displayed family, distinct nonnegative real centres"),
`C_20260921_HC_INVARIANT_MISSING_NEIGHBOURHOOD` ("Requires an actual immersed
distinguished component ... separated smooth transverse infinity and every
infinity blowup cost in c"), `C_20260921_IMMERSED_SOURCE_EXTENSION` ("if all
components are immersed the finite normalization is smooth and every local
source-Euler defect is zero"; not an exclusion). `C_20260921_CYCLE_OVERLAP_CREDIT`
[OPEN] ("FAIL-WITH-SCOPE as a leakage closer"). Reviewed leaves II.1 and
II.2.a are unchanged.

### 1.5 CI-04 / coframe lane (structural theorems and controls, no leaf closure)

`CI_20260921_POLE_DICRITICAL_SECTION_THEOREM` [IPS] ("This is a structural
theorem, not a source exclusion"); its novelty is resolved by
`CI-04-infinity-structure/NOVELTY-chau1999.md`: Theorem E = Chau 1999
Theorem 3.6(iii) + Corollary 3.7 (proposed registry ids `CHAU99-T36III`,
`CHAU99-C37` with status QUOTED-CHECKED are in that note; the registry
`docs/literature-statements.yaml` read today contains `CHAU99-THMA`,
`CHAU99-THMC`, `CHAU99-T46` only, so the import entries are still proposals).
`CI_20260921_TWO_WRITINGS_LINE_MONODROMY` [IPS] ("hence no source
exclusion"). `CI_20260921_JOINT_POLE_SECTION_SKELETON` [IPS] (bounded
search; "min(b_p,b_q)=1 branch is not in the reported search").
`CI_20260922_JOINT_DISCRIMINANT_COUNTERCONFIGURATION` [IPS]: the `mu=16`
140-vertex numerical skeleton "satisfies every reviewed CI-04b numerical
condition ... Therefore the proposed universal numerical discriminant
obstruction is false" -- a numerical joint skeleton is NOT an exclusion.
`CI_20260922_MARKED_CLUSTER_PENCIL_REDUCTION`, `CI_20260922_SIMULTANEOUS_POLYNOMIAL_PENCIL_CONTROL`
(simultaneous degree-99 pencils exist; "These polynomial maps are not Keller
pairs") and `CI_20260922_DEGREE_99_FIXTURE_EXCLUSION` [IPS] ("confined to
this degree-99 marked-cluster fixture"; imports GGHV arXiv:2204.14178v1).
PLAN P1-CJ (Codex CC owner): "Retire further coefficient solving for this
fixture. The live task is an intrinsic all-degree source/coframe invariant";
P1-CT (UNION-CORE/CT author): the full boundary isotopy, common collar
restrictions and commuting covering cocycle in one frozen
simultaneous-contact family are still to be constructed (AUTHOR/OPEN).

### 1.6 Interface items G0, G1, G2

* G2 (`pi_1=Z` consumer): CLOSED by citation of
  `UNBLOCK_20260920_ABELIAN_COMPLEMENT_AUTOMORPHISM` [IPS] ("If the
  fundamental group of the complement of the complete nonproper set of a
  plane Keller map is abelian, the map is a polynomial automorphism").
* G1 (multibranch profiles in the C/265--266 transfer): Astra's
  `COVERAGE-ASSEMBLY/branch-normal-41532917-astra/g1-multibranch-scope-closure.md`
  reads the reviewed C/265 construction (`T_P=direct sum_j C[[tau_j]]` over
  all normalization branches) and concludes the interface needs no unibranch
  hypothesis. This is a scope READING of reviewed texts, author-level; no
  graph delta has been applied. Treated here as "closed by reading, pending
  coordinator confirmation".
* G0 (Keller, `mu>1` => complete reduced nonproper divisor with
  A1-normalized components): `R19_NONPROPER_PRIMARY` is still OPEN; two
  independent AUTHOR routes exist (`05-keller-to-divisor-interface.md`,
  Fable; Astra's proposed `C_20260921_ACTUAL_COMPONENT_NORMALIZATION_A1`,
  not in the graph). Still a review-level RED item.

## 2. Refreshed case tree

Root object and interfaces as in `01-coverage-tree.md` section 0 (I0--I4),
with G2 closed (section 1.6) and G0 still review-level open. `D` is the
COMPLETE reduced nonproper divisor of a Keller map with `mu>1`; components
`C_i` are A1-normalized with finite birational degrees `(m_i r_i, m_i s_i)`,
`gcd(r_i,s_i)=1`, `r_i<=s_i`. New invariants used at the first split of the
irreducible branch (both intrinsic to `D` and computable from the finite
analytic branches, hence genuine dichotomies):

    I  := sum over finite analytic branches beta of D of (mult(beta)-1)
    MB := "D has at least one finite point with b_y>=2 analytic branches"

and, for the source (NOT intrinsic to `D`; exhaustive partitions of the
actual normalization data `pi:Y->A2`, `X=Y\M`, `M=union M_j`):

    hM := number of missing primes M_j lying over C (irreducible case);
    f_j := residue degree of M_j -> C;  a_j := normal index;
    Ysm := "Y is smooth";  Mj_A1 := "M_j is a reduced curve isomorphic to A1".

### Branch I: D=C irreducible

* **I.U (every finite point unibranch, i.e. not MB; any m', any r).**
  CLOSED, `C_20260921_R1_NODE_FREE_EXCLUSION` [IPS]. Absorbs the old I.1.c
  zero-node members, the pure-power families (C/251--252) as far as they
  are unibranch, and the unibranch parts of the old I.0.b and I.2.b leaves.
* **I.MB0 (MB and I=0: immersed curve with a multibranch point; any m', any r).**
  CLOSED, `C_20260921_HB_RESIDUE_BRANCH_GATE` [IPS]: at a multibranch point
  `b_y>=2` and `I_out=0<=b_y-1`; the only exception is `b_y=2, I_out=1`,
  impossible when `I=0`. (For coprime members this is also
  `C_20260921_R1_I_LE_ONE_COMPOSITION`.)
* **I.MB1 (MB and I=1).** The HB gate leaves only profiles in which every
  multibranch point has `b_y=2` and `I_out=1` (the multiplicity-two branch
  sits at a unibranch point), with "exactly one missing prime, with residue
  degree one, normal index e>=2" and cusp type `(2,q)`, `2e-1 | q`.
  - **I.MB1.cop (coprime, m'=1, 2<=r<s):** CLOSED,
    `C_20260921_R1_I_LE_ONE_COMPOSITION` [IPS] at the quoted conditional
    source scope (section 1.1; includes the one-bad sector `mu=2h+2`).
  - **I.MB1.np (m'>=2, or r=1 with m>=2):** RED. Conditional reduction
    (K3): by `C_20260921_R1_CONTACT_UNRESTRICTED_SOURCE_EXTENSION` read
    without coprimality, `Y` smooth, `M=A1`, `mu=2e`, `d=e`, cusp
    `(2,2e-1)`, SP4. Consumer: the Bridge-B chain (section 1.2) at the
    smooth one-prime residue-one marked-cap contract. First open
    implication: (i) the marked-cap compactification/end contract at
    special infinity (not constructed: "it does not construct that entrance
    for an arbitrary special-infinity source"); (ii) the all-`X_j!=0`
    branch with `n=e*S_edge/(B*S_edge-me)` needs an original-source input
    (nine-sheet control). Owner: P1-SI (Fable `SI-stein-trace/`,
    `SI-bridge-B/`). Smallest instance under study: `(m'r,m's)=(4,6)`.
* **I.MB2 (MB and I>=2).** HB gate filter applies (any point with `b_y>=3`
  and `I_out<=b_y-1`, or `b_y=2` and `I_out=0`, is impossible).
  - **I.MB2.cop.nonrigid:** CLOSED, `C_20260921_ALL_COPRIME_CANONICAL_RIGIDITY`
    [IPS] + `UNBLOCK_20260920_ABELIAN_COMPLEMENT_AUTOMORPHISM` [IPS] (G1 by
    reading, G2 closed). Also closed: `2*delta_bad<=s-2`
    (`C_20260921_CONDUCTOR_DELTA_SOURCE_FLOOR`, node-plus-prescribed-profile
    scope).
  - **I.MB2.cop.rigid, closed exact families:** ordinary nodes+cusps
    (`C_20260921_ORDINARY_COPRIME_EXCLUSION`; `I=#cusps>=2` here), exact
    first-E6 graph duals (`C_20260921_ALL_DEGREE_FIRST_E6_EXCLUSION`),
    trigonal families (CUSP_A4_QUINTIC, TWO_A4_SEPTIC, BALANCED/ADJACENT/
    COMPLEX_TWO_CUSP_TRIGONAL), collapsed fibres (`C_20260921_ONE_FIBRE_R2_SOURCE_EXCLUSION`),
    `(t^r,q(t))` (`C_20260921_UNIBRANCH_LOCAL_SATURATION`), the literal K38n
    member (`C_20260921_R1_K38_LITERAL_MEMBER_EXCLUSION`), the frozen A6
    presentations (`C_20260921_R1_A6_AND_K38_CONTROLS`), all [IPS].
  - **I.MB2.cop.rigid, general, split by source data (section 6 for why
    this is a partition):**
    * (1p) `hM=1`, `Ysm`, `f=1`, `M=A1`: CLOSED CONDITIONALLY on the
      marked-cap entrance `H_cap(I>=2)` (Stein trace; the entrance is
      derived only at `I=1`). RED item R1 in section 9.
    * (2p) `hM=2`, `Ysm`, both `f_j=1`, both `M_j` smooth: CLOSED
      CONDITIONALLY on the simultaneous marked-cap/source-boundary interfaces
      (two-prime Stein trace). RED item R2.
    * (3p) `hM>=3`: RED (P1-MP). Item R3.
    * (f2) some `f_j>=2`: RED (P2-SQ). Item R4.
    * (sg) `Y` singular, or some `M_j` not isomorphic to `A1`: RED (P2-SQ).
      Item R5.
    Previously reviewed consumers remain available for all of these
    (C/284--285 for node-plus-unibranch profiles; `02` Theorem A [AUTH] for
    multibranch selected points; fold-inclusive chain [IPS]); their
    producer (`C_20260921_HEAVY_R1_TUBE_FRAME_GENERATION` [OPEN]) is the
    alternative route.
  - **I.MB2.np (m'>=2, or r=1):** generic-infinity ordinary birational
    CLOSED (C/145--146); protected non-shear CLOSED (C/298, C/301 + abelian
    consumer); protected-rigid RED = H_B (item R6). Reviewed exact members:
    `C_20260921_DEEP_SPECIAL_INFINITY_TANGENCY_CORRIDOR`,
    `C_20260921_DEEPEST_ORDERED_CORRIDOR` [IPS]; the `(4,14)` rotational
    member has an uncommitted Luna "PASS, scoped" (C/307) with no node.
    The `r=1` wall is reduced at AUTHOR level by Astra's
    `r1-wall-closure.md` (triangular target automorphism; iteration ends in
    a graph, a coprime pair, or a nonprimitive pair with `r>=2`).

### Branch II: D reducible, h>=2

Unchanged structure: II.1 pairwise disjoint CLOSED
(`C_20260921_PAIRWISE_DISJOINT_REDUCIBLE_EXCLUSION`); II.2.a graph-dual /
first-E6 unions with nonzero leading coefficients CLOSED
(`C_20260921_ALL_CONTACT_CUBIC_FIRST_E6_UNIONS`); II.2.b RED = H_C (item
R7), with the additional closed exact subfamilies of section 1.4 and the
reduction `C_20260921_IMMERSED_SOURCE_EXTENSION` (all components immersed
=> `Y` smooth, all local defects zero). Every reducible divisor has
`hM>=h>=2`, so the one-prime Stein-trace/Bridge-B/chart mechanisms do not
apply componentwise ("Componentwise one-prime is not global one-prime on
reducible support"; C/252, C/267 boundaries: not componentwise theorems).
Smallest undecided profile: `mu=6`, `((2,1),(1,1))` (`RED-overlap-credit/`,
`C_20260921_CYCLE_OVERLAP_CREDIT` [OPEN]; PLAN worker `RED-mu6-profile/`).

### Cross-cutting conditional mechanism: the chart, per missing prime

Applies to any `D`, one prime at a time; see section 7 for the exact
entrance predicates and the excluded chart bidegrees. It closes no leaf
because its entrance is AUTHOR.

## 3. Leaf table (22 September)

Columns: leaf | status | closing node(s) with exact scope quote | owner |
first open implication. Status classes: CLOSED [IPS] / CLOSED [IPS-R] /
COND (closed conditionally on a named hypothesis that is not a dichotomy) /
AUTH (closed only at author level) / RED.

| leaf | status | closing node(s), scope quote | owner | first open implication |
|---|---|---|---|---|
| Root S1--S2 (mu>1 => complete divisor, A1-normalized components) | AUTH (G0) | [QC] `CHAU07-EQ`, `JEL93-T15`, `CHAU04-T1`; `05-keller-to-divisor-interface.md` (Fable), Astra `assembly.md` s.1--2; node `R19_NONPROPER_PRIMARY` OPEN | coordinator | fresh review of one of the two author routes |
| Root S3 actual source, S4 counting/ledger, e>=2 | CLOSED [IPS] | `C_20260921_ACTUAL_KELLER_SOURCE_INTERFACE`, `C_20260920_LOCAL_RETENTION_EULER`, `C_20260921_MISSING_BRANCH_SEPARATION` ("sections 1--3 only"), C/287 s.2 via C/288, `C_20260921_IRREDUCIBLE_MISSING_DEGREE_ONE_GATE` ("does not apply to one component of a reducible divisor") | -- | -- |
| G2 pi_1=Z consumer | CLOSED [IPS] | `UNBLOCK_20260920_ABELIAN_COMPLEMENT_AUTOMORPHISM` ("Complement-group hypothesis only") | -- | -- |
| G1 multibranch profiles in C/265--266 | AUTH reading | Astra `g1-multibranch-scope-closure.md` | coordinator | confirm reading; no new theorem |
| I.U irreducible, all finite points unibranch (any m', r) | CLOSED [IPS] | `C_20260921_R1_NODE_FREE_EXCLUSION` ("A1 normalization and every finite point unibranch"; coprime frames "not used") | -- | -- |
| I.MB0 irreducible, immersed, some multibranch point (any m', r) | CLOSED [IPS] | `C_20260921_HB_RESIDUE_BRANCH_GATE` ("b=2 with I_out=0 ... impossible"; "b>=3 and I_out<=b-1 ... impossible") | -- | -- |
| I.MB1.cop coprime, I=1, some multibranch point (incl. one-bad mu=2h+2) | CLOSED [IPS] | `C_20260921_R1_I_LE_ONE_COMPOSITION` ("Requires ... coprime finite birational degree frame and all recorded local-normalizer/marked-cap hypotheses") + `C_20260921_R1_CAP_CONTRACT_ADAPTER` ("I=1 multibranch package") | -- | K2: coordinator to confirm no undischarged "recorded" hypothesis |
| I.MB1.np nonprimitive or r=1, I=1, some multibranch point | RED | consumer: SI chain (`C_20260922_SI_*`, "consumes the literal smooth one-prime residue-one marked source/cap contract"); reduction K3 via `C_20260921_R1_CONTACT_UNRESTRICTED_SOURCE_EXTENSION` | P1-SI (Fable) | marked-cap entrance at special infinity; then the all-nonzero-edge branch with an original-source input |
| I.MB2.cop.nonrigid | CLOSED [IPS] | `C_20260921_ALL_COPRIME_CANONICAL_RIGIDITY` ("valid only for the literal canonical full conductor space, coprime fixed degrees 2<=r<s, and the reviewed C/265--266 actual-member interface") + abelian consumer; `C_20260921_CONDUCTOR_DELTA_SOURCE_FLOOR` ("2*delta_bad>=s-1" is forced) | -- | G1 reading |
| I.MB2.cop.rigid, closed exact families | CLOSED [IPS] | ORDINARY_COPRIME ("No claim ... for nonordinary/coincidence strata"), ALL_DEGREE_FIRST_E6, DEGREE_FIVE_E6, CUSP_A4_QUINTIC, TWO_A4_SEPTIC, BALANCED/ADJACENT/COMPLEX_TWO_CUSP_TRIGONAL, ONE_FIBRE_R2, UNIBRANCH_LOCAL_SATURATION, R1_K38_LITERAL_MEMBER, R1_A6_AND_K38_CONTROLS | -- | -- |
| I.MB2.cop.rigid.1p: hM=1, Y smooth, f=1, M=A1 | COND on H_cap(I>=2) | `C_20260921_R1_SMOOTH_ONE_PRIME_STEIN_TRACE_EXCLUSION` ("closed provided H1--H2 includes the explicitly named ... marked-cap interfaces"); cap contract derived only by `C_20260921_R1_CAP_CONTRACT_ADAPTER` ("Scoped to ... I=1") | P0-CV / Fable | derive the compactification/marked-end contract (0) for I>=2 sources (R1) |
| I.MB2.cop.rigid.2p: hM=2, Y smooth, both f_j=1, both M_j smooth | COND on the simultaneous cap | `C_20260921_R1_SMOOTH_TWO_PRIME_STEIN_TRACE_EXCLUSION` ("marked-cap/source-boundary interfaces ... remain hypotheses"; "No componentwise cap inference or split-link assumption is licensed") | P1-MP | simultaneous two-prime source-to-cap adapter (R2) |
| I.MB2.cop.rigid.3p: hM>=3 | RED | none (consumers C/284--285, `02` Theorem A [AUTH], fold chain) | P1-MP | actual simultaneous adapter for >=3 primes (R3) |
| I.MB2.cop.rigid.f2: some residue degree >=2 | RED | none; HB gate identity only ("does not universally bound J,k or B") | P2-SQ (`ADM-singular-residue/` Fable half) | admission theorem for f_j>=2 (R4) |
| I.MB2.cop.rigid.sg: Y singular or some M_j not A1 | RED | none | P2-SQ | resolution/filling with canonical class before any Floer step (R5) |
| I.MB2.np.generic: nonprimitive, ordinary, birational, generic infinity | CLOSED [IPS] | `C_20260921_GENERIC_INFINITY_NONPRIMITIVE_EXCLUSION` ("No fixed-p or special-infinity extension") | -- | -- |
| I.MB2.np.protected-nonshear (W not in C[p]) | CLOSED [IPS] | `C_20260921_INFINITY_PROTECTED_CYCLICITY` ("Conditional on W not being contained in C[p]") + abelian consumer | -- | -- |
| I.MB2.np.protected-rigid, and the r=1 wall | RED | consumers C/267 s.1 (every local action nontransitive), HB gate filter; exact members DEEP_SPECIAL_INFINITY_TANGENCY_CORRIDOR, DEEPEST_ORDERED_CORRIDOR [IPS]; r1-wall-closure [AUTH] | P1-SI | N-sheet corridor/local-core producer or an all-member source obstruction (R6) |
| II.1 pairwise disjoint | CLOSED [IPS] | `C_20260921_PAIRWISE_DISJOINT_REDUCIBLE_EXCLUSION` ("A single irreducible curve, affine-intersecting unions, non-A1 normalizations, or a selected disjoint subunion ... are not covered") | -- | -- |
| II.2.a graph-dual / first-E6 unions, arbitrary finite contact | CLOSED [IPS] | `C_20260921_ALL_CONTACT_CUBIC_FIRST_E6_UNIONS` ("nonzero leading coefficients") | -- | -- |
| II.2.b other intersecting unions (forest / cycle / intrinsic multibranch cores) | RED | consumers `C_20260921_FOREST_LOCAL_CORE_SOURCE_EULER`, `C_20260921_ARBITRARY_SINGULARITY_CORE_BUDGET`, `02` Theorem B [AUTH]; producer `C_20260921_REDUCIBLE_NONGRAPH_CONTACT_TREE_FRONTIER` [OPEN] | P1-CT (Codex) / `RED-mu6-profile/` | based forest-aligned generation with budget; smallest undecided mu=6 ((2,1),(1,1)) (R7) |
| II.2.b closed exact subfamilies | CLOSED [IPS] | TRANSLATED_COPRIME_NODAL, TRANSLATED_NODAL_CUBICS, C/287 s.4.1, ROOTUNITY_CERTIFIED_MARKED_GENERATION, `C_20260921_UNION_SOURCE_CAPACITY_CERTIFICATE` ("displayed family ... k>=2,hk<=r and k=1,r>=h+1"), `C_20260921_ORDERED_TIED_INFINITY_MULTICORE` ("distinct nonnegative real centres"), `C_20260921_HC_INVARIANT_MISSING_NEIGHBOURHOOD` ("actual immersed distinguished component ... separated smooth transverse infinity") | -- | -- |
| Suffix mu=1 => four identities | COND | `DEGREE_ONE_FOUR_IDENTITIES` (CONDITIONAL-REVIEWED-CANDIDATE; "This is a consumer; it does not produce degree one") | coordinator | `cross_model_review:` at publication |

## 4. Leaves whose status changed since `01-coverage-tree.md`

1. Old I.1.c "node-plus-unibranch, rigid R1" [RED] is now split: zero
   nodes -> I.U CLOSED [IPS] (`R1_NODE_FREE_EXCLUSION`); `I=1` -> I.MB1.cop
   CLOSED [IPS] (`R1_I_LE_ONE_COMPOSITION`); `I>=2` with a multibranch point
   -> I.MB2.cop.rigid, COND/RED by source data. The `I` split is finer than
   the old profile split: "one A_(2h) plus nodes" (the one-bad sector) is
   `I=1` and closed; "nodes plus >=2 cusps" is `I>=2` but was already closed
   (ORDINARY_COPRIME); "one A_4 plus one tacnode" is `I=1` and closed;
   "two cusps plus one tacnode" is `I=2` and lands in the 1p/2p/... split.
2. Old I.1.d "some multibranch bad point, rigid" [RED, consumer author]:
   immersed multibranch points (tacnodes, ordinary multiple points with
   smooth branches) contribute `0` to `I`; hence all-immersed coprime
   curves are CLOSED [IPS] (I.MB0) and curves whose only singular branch is
   one multiplicity-two branch are CLOSED [IPS] (I.MB1.cop). Multibranch
   points with singular branches (`I_y>=1`, `b_y>=2`) are filtered by the
   HB gate and otherwise fall into I.MB2.cop.rigid.
3. Old I.0.b "r=1 wall" and old I.2.b "protected-rigid" [RED]: their
   unibranch-everywhere members are CLOSED [IPS] (I.U); their immersed
   multibranch members are CLOSED [IPS] (I.MB0); their `I=1` members are
   reduced (K3) to the smooth one-prime residue-one Bridge-B contract
   (still RED); `I>=2` members remain RED with the HB gate filter.
4. Old I.1.c-rigid one-prime smooth residue-one sources with `I>=2`: from
   RED to COND (Stein trace) with the single hypothesis H_cap(I>=2).
5. Old "closed exact subfamilies": added K38n literal member, A6
   presentations, `2*delta_bad<=s-2` members, the two-prime smooth
   residue-one class (COND), union capacity family ranges, tied-infinity
   real-centre family, immersed distinguished-component unions with margin.
6. G2: from "citation gap" to CLOSED [IPS]. G1: from open to "closed by
   reading" (Astra), pending coordinator confirmation. G0: unchanged (two
   AUTHOR routes, node OPEN).
7. No leaf moved from CLOSED to RED. The `03` addendum-7 sentence "This
   closes the smooth one-prime coprime R1 sector (leaves I.1.d
   rigid/no-fixed-sheet for one prime with Y smooth)" is refined here: the
   closure is conditional on the marked-cap entrance for `I>=2` (row
   I.MB2.cop.rigid.1p), unconditional (at the quoted scope) only for
   `I<=1`.

## 5. Subtracting the Stein contract: predicates that are hypotheses, not dichotomies

PLAN P0-CV: "First subtract the Stein contract, including cap assumptions.
For every unproved predicate name its producer." The one-prime Stein-trace
contract, literally (section 1.1), is

    (SP1) Y smooth; Y\X = one reduced M = A1; no isolated omissions.
    (SP2) C irreducible, finite birational normalization, coprime 2<=r<s.
    (SP3) M -> C residue degree one, normal index e>=2.
    (SP4') retained-deck replacement of SP4 (trivial regular-fibre action;
           reviewed in the rank-one follow-up at the H1--H3 scope).
    (CAP) the compactification S with SNC B=S\Y, Mbar meeting B once
           transversally, retained ends separated by boundary-only blowups,
           source S3 plumbing retained, and the literal corner
           Q=u^(-s), P=u^(-r)(A0+u^k w^e), k=e*b+r+s-1
           (`03-marked-collar-repair.md` section 0, eq. (0)).

Which of these are dichotomies on the actual source and which are proof
obligations:

| predicate | kind | complement (its own leaf) | producer named |
|---|---|---|---|
| `hM=1` vs `hM=2` vs `hM>=3` | partition of sources | 2p (COND), 3p (RED) | P1-MP |
| all `f_j=1` vs some `f_j>=2` | partition | f2 (RED) | P2-SQ, `ADM-singular-residue/` |
| `Y` smooth vs singular | partition | sg (RED) | P2-SQ |
| `M_j = A1` (reduced, smooth, one end) vs not | partition | sg (RED; "one reduced M=A1" is an SP1 clause) | P2-SQ; C/126 one-end adapter gives `M^nu=A1`, not `M=A1` |
| coprime vs nonprimitive (`m'>=2`) vs `r=1` | partition of `D` | I.MB1.np, I.MB2.np (RED) | P1-SI |
| (SP4') trivial regular-fibre action | derived at `I=1` (source extension) and in the rank-one follow-up under (H1)--(H3) | for `I>=2`: part of R1 | -- |
| (CAP) compactification/marked-end contract | PROOF OBLIGATION; derived from the source only at `I=1` (`R1_CAP_CONTRACT_ADAPTER`) | "1p sources with I>=2 whose cap contract is not derived" = leaf I.MB2.cop.rigid.1p (COND) | R1 below; owner Fable/coverage |
| (CAP2) simultaneous two-prime marked cap | PROOF OBLIGATION; no adapter recorded | leaf I.MB2.cop.rigid.2p (COND) | R2; P1-MP |
| (CAP-SI) marked cap at special infinity | PROOF OBLIGATION; "does not construct that entrance for an arbitrary special-infinity source" | leaf I.MB1.np, and the one-prime smooth part of I.MB2.np (RED) | R6a; P1-SI |
| supplied two-Puiseux-pair cable end | hypothesis of the Bridge-B chain (cable recognition "remains open") | deeper iterated cables (inside R6) | P1-SI |

Consequence: the sentence in PLAN section 2, "A successful one-prime cap
does not prove that every one-prime source has that cap", is exactly the
COND status of leaf I.MB2.cop.rigid.1p. The complement "one prime, smooth
Y, residue one, coprime, I>=2, cap contract not derived" is not empty by
any recorded theorem and is therefore carried as RED item R1.

## 6. Exhaustiveness re-check

Claim: every complete reduced nonproper divisor `D` (with A1-normalized
components, i.e. after S1--S2) lands in exactly one leaf of section 3.

1. `D` irreducible or `h>=2`: exclusive and exhaustive.
2. Irreducible: MB is a dichotomy (some finite point has `b_y>=2` or none).
   Not MB -> I.U. MB and `I=0` -> I.MB0; MB and `I=1` -> I.MB1; MB and
   `I>=2` -> I.MB2. `I` is a nonnegative integer, so this is exhaustive and
   exclusive. (Not MB and `I>=1` is inside I.U: the node-free theorem needs
   only "every finite point unibranch".)
3. I.MB1 and I.MB2 split by coprime (`m'=1`, `2<=r<s`) / nonprimitive
   (`m'>=2`) / `r=1` (which forces `m>=2` once MB holds, since `(1,s)` is a
   smooth graph). Exhaustive by definition of `(m r, m s)`.
4. I.MB2.cop: nonrigid/rigid is the C/290 dichotomy on the canonical
   conductor space (G1 reading for multibranch profiles). Rigid splits by
   the source partition of section 5 (hM, f_j, Ysm, Mj_A1): exhaustive
   because each is a partition of the actual normalization data; the COND
   rows are the cells where a reviewed theorem applies under an additional
   proof obligation, and that obligation's failure set is NOT a separate
   cell -- it is carried as RED inside the same cell (R1, R2).
5. I.MB2.np: C/146 generic condition / C/298 `W subset C[p]` dichotomy,
   unchanged from `01` section 3 item 4.
6. Reducible: II.1 / II.2.a / II.2.b unchanged from `01` section 3 item 5.

Checks for the coordinator (each is a reading of reviewed scope, not a
mathematical doubt):

* **K1 (HB gate at arbitrary infinity).** I.MB0 for nonprimitive members
  uses `C_20260921_HB_RESIDUE_BRANCH_GATE` at "arbitrary infinity". The node
  boundary names only "Complete irreducible actual-source scope with all
  C/126/C/287 hypotheses"; the packet text names "arbitrary infinity,
  including protected-rigid special infinity". If the review scoped the gate
  to ordinary infinity, I.MB0.np reverts to RED (H_B) and I.MB1.np loses
  the "one residue-one prime" input.
* **K2 (I<=1 composition dependencies).** Node boundary says "all recorded
  local-normalizer/marked-cap hypotheses"; the second cap-contract review
  says the composition "can be recorded at this same conditional source
  scope". Confirm that every such hypothesis is derived inside the reviewed
  `I=1` chain (source extension -> `Y` smooth, `M=A1`, `v=1`, SP4 -> cap
  contract adapter -> filling arithmetic). If one is not, I.MB1.cop is COND
  with that hypothesis, not CLOSED.
* **K3 (source extension without coprimality).** I.MB1.np's reduction to
  the smooth one-prime residue-one contract uses the packet's "no coprime
  coordinate degree hypothesis". The node statement calls it "the one-prime
  equality reduction"; if the review (`review-luna-full-8037da93`) scoped it
  to coprime frames, I.MB1.np keeps only the HB-gate boundary data (one
  residue-one prime, cusp `(2,q)`) and loses smooth `Y` / `M=A1`.
* **K4 (G1).** Astra's reading of C/265--266; if rejected, I.MB2.cop has no
  reviewed nonrigid branch for profiles with multibranch singular points
  and those profiles are wholly inside the rigid rows.
* **K5 (G0).** Every row assumes S1--S2; `R19_NONPROPER_PRIMARY` is OPEN.

Gaps found by this re-check (new relative to `01`/`03`): none in the
partition itself; the two substantive findings are (a) the COND status of
the one-prime `I>=2` cell (the Stein closure is not a closure of the
"one prime, smooth Y, residue one" class as a class: `03` addendum 7 and
PLAN section 2 must be read with H_cap), and (b) the `Mj_A1` clause of SP1
is a separate predicate from `Y` smooth (a smooth surface can contain a
singular rational curve); it is listed with row sg rather than silently
absorbed.

## 7. The chart mechanism applied per missing prime: entrance, excluded bidegrees, "constant-leading"

Sources: W14 `R1-embedding-E-in-Y/02-result.md` Part A [AUTH; same-model
review only], W16 `ONE-PRIME-monomial-jacobian/` (`A_20260921_ONE_PRIME_CHART_EQUIVALENCE`,
REVIEWED-REPAIR-REQUIRED: "theta is a Laurent/rational chart map, not a
polynomial map ... BGV adapters remain author-level"), Route-A
`CI-37e70a97-astra/01-...md` sections 0 and 3 (Theorem RL [IPS]),
`CUBIC-cascade/02-result.md` (Theorems 1/1'/2 [IPS]).

**Entrance, for ONE missing prime `M_j` of ANY complete divisor `D`
(irreducible or reducible).** Let `Y_j := X cup M_j subset Y` (the partial
normalization keeping only `M_j`). Predicates, all currently AUTHOR-level
imports/adapters unless noted:

    (E0) Y_j is affine                          [BGV Cor. 11.8, import]
    (E1) Y_j is smooth along M_j                [hypothesis; "Smooth M is not smooth Y"]
    (E2) M_j is a reduced curve isomorphic to A1 [derived in W14 A.2 from (E1)+(E4)]
    (E3) M_j -> C_j has residue degree one       [W14 Part A hypothesis; load-bearing status not recorded]
    (E4) BGV Lemma 11.1 / Thm 11.2(1): there are source coordinates (x,y) on
         X=A2 with x|_{M_j}=infinity, x:Y_j->P1 an A1-fibration,
         M_j=x^{-1}(infinity)_red of multiplicity q_j:=-v_{M_j}(x)>=1,
         y|_{M_j} constant                       [author adapter]

Under (E0)--(E4) W14 A.2--A.4 give, on the `mu_{q_j}`-cover, the chart

    theta_j(c,u) = (x,y) = (u^{-q_j}, u^{n_j}(c - beta_j(1/u))),
    beta_j in w C[w], separatedness iff gcd(q_j,{k-n_j : b_k!=0})=1,
    n_j = q_j + a_j   (a_j = normal index of M_j; from K_{Y_j}=(n_j-q_j-1)[M_j]
                       and ord_{M_j}(dP^dQ)=a_j-1, tame different),
    A := P o theta_j, B := Q o theta_j in C[c,u]   (P,Q regular on Y_j),
    J_{(c,u)}(A,B) = q_j kappa u^{n_j-q_j-1} = q_j kappa u^{a_j-1} in C[u]\{0}.

Theorem RL then says: if `u` is integral over `C[A,B]` for this literal
substitution, `u^{q_j}=1/x` is integral over the normal ring `C[x,y]`, a
contradiction -- so a chart exclusion for ANY ONE prime excludes the Keller
map itself. This is why the mechanism is cross-cutting rather than a leaf.

**Chart bidegree and "constant-leading", intrinsically.** Write, in the
`M_j`-adapted source coordinates of (E4),

    P = sum_{i=0}^{a} P_i(x) y^i,  Q = sum_{i=0}^{b} Q_i(x) y^i,  a=deg_y P, b=deg_y Q.

Then `A = sum_i P_i(u^{-q}) u^{n i} (c-beta)^i`, so the chart c-degrees are
`(a,b)=(deg_y P, deg_y Q)` in that frame and the leading c-coefficients are

    h_P(u) = u^{n a} P_a(u^{-q}),   h_Q(u) = u^{n b} Q_b(u^{-q})     (q=q_j, n=n_j),

which must lie in `C[u]` (polynomiality of `A,B`), i.e. `deg P_a <= n a/q`.
"Constant-leading" means `h_P in C^*`, i.e. `P_a(x) = p x^{na/q}` is a
single monomial of exact degree `na/q` (so `q | na`). Comparing the
`c^{a+b-1}` coefficient of `J` (which must vanish since `J in C[u]`) gives
`a h_P h_Q' = b h_P' h_Q`; hence if one leading coefficient is a nonzero
constant, the other is constant too (CUBIC-cascade Fact 0; packet 03's
`d a b' - N a' b = 0`). The degenerate cases `a=0` or `b=0` make one
coordinate a polynomial in `x` alone and the Keller equation then forces an
automorphism (`P=alpha x+beta`, `Q=gamma y+g(x)`), so `a,b>=1` throughout.

**Excluded chart classes (conditional on (E0)--(E4) for that prime):**

| chart class `(a,b)`, leading coefficients | node | status |
|---|---|---|
| `a=3` or `b=3`, constant-leading, any other degree `N>=1` (Theorem 1', `3|N` via in-class descent) | `A_20260921_CONSTANT_LEADING_MONIC_CHART_INTEGRALITY` | [IPS] (Luna); Fable review [SAME-MODEL] |
| `gcd(a,b)=1`, one component constant-leading (Theorem 2) | same node ("the same proof covers every coprime (d,N)") | [IPS]; packet calls Theorem 2 "author level ... (4,5) computational controls" |
| `a | b` or `b | a`, constant-leading: legal target shear lowers the larger degree | `A_20260921_CHART_LEGAL_C_DEGREE_DESCENT` | [IPS-R] ("may stop with nondividing positive degrees at least three") |
| `(3,4)`, both leading coefficients nonzero constants | `A_20260921_CONSTANT_LEADING_34_CHART_EXCLUSION` | [IPS-R] (external Grok intake, Luna follow-up) |
| affine-deformation form (AD) `A=F(h c+f)+g`, any degrees | `A_20260921_CHART_AFFINE_DEFORMATION_INTEGRAL` | [IPS-R] |
| exact weighted-homogeneous charts | `A_20260921_CHART_WEIGHTED_HOMOGENEOUS_INTEGRAL` | [IPS] |

**Residual chart classes (RED inside the mechanism, not leaves of D):**
(i) constant-leading with `gcd(a,b)>=2` and neither degree dividing the
other: `(4,6),(6,4),(4,10),(6,8),(6,9),(6,10),(8,12),...` (top faces are
powers of one weighted-homogeneous `H`, `J(A_0,B_0)=0`; needs the next
Abhyankar--Moh approximation; PLAN worker `CHART-gcd2/`); (ii) nonconstant
leading coefficient `h_P` (`P_a` not a monomial of degree `na/q`), including
the coprime case where `Z'=hZ` is only a rational chart change (PLAN worker
`CHART-nonconstant-leading/`); (iii) the entrance (E0)--(E4) itself, in
particular (E1) for the chosen prime. Novelty relative to the classical
resultant/approximate-root literature is unresolved (PLAN P1-AT).

## 8. Worker packets (`torsion/workers-20260921/`) and working-tree evidence

Statuses are those of the packet READMEs unless a graph node or a review
file in the directory says otherwise.

| packet | status | graph node | note |
|---|---|---|---|
| ACQ-no-stalling, ACQ-repair | AUTH (frozen, Luna FAIL-WITH-SCOPE on the first) | `C_20260921_ACQUISITION_NO_STALLING_CONSUMER` OPEN | consumer without universal producer |
| CI-03-pencil-keller-field | REFUTED as mechanism (author control) | none | retained control (PLAN s.4) |
| CI-04-infinity-structure | Theorem E [IPS]; Fable review [SAME-MODEL] + fresh + Luna | `CI_20260921_POLE_DICRITICAL_SECTION_THEOREM` | = Chau 1999 3.6(iii)+3.7; registry entries proposed |
| CI-04b-joint-pole-sections | skeleton [IPS]; bridge isolated | `CI_20260921_JOINT_POLE_SECTION_SKELETON` | `min(b_p,b_q)=1` outside the search |
| CI-04c-discriminant-induction | counterconfiguration + pencil reduction + degree-99 exclusion [IPS] | four `CI_20260922_*` nodes | not exclusions of any source class |
| CUBIC-cascade | Theorems 1/1'/2 [IPS] (Luna); [SAME-MODEL] Fable review | `A_20260921_CONSTANT_LEADING_MONIC_CHART_INTEGRALITY` | section 7 |
| CW-two-writings | [IPS] as data constraint | `CI_20260921_TWO_WRITINGS_LINE_MONODROMY` | "no source exclusion" |
| ONE-PRIME-monomial-jacobian (W16) | REVIEWED-REPAIR-REQUIRED | `A_20260921_ONE_PRIME_CHART_EQUIVALENCE` | chart entrance AUTHOR |
| R1-embedding-E-in-Y (W14) | AUTH ("NOT proved; not refuted") ; [SAME-MODEL] review only | none | section 7 normal form |
| R1-nofold (W1), R1-clean-chain | AUTH; [SAME-MODEL] review of the tube model | none (proposed in `04`) | superseded as dependencies inside I.MB1.cop/I.U; retained as controls for I>=2 |
| R1-fold-inclusive | [IPS] consumer | `C_20260921_R1_FOLD_INCLUSIVE_CHAIN` | producer open |
| R1-straight-arm (W12) | universal STRAIGHT-ARM/FAR-ARM REFUTED | `C_20260921_R1_STRAIGHT_ARM_CHAMBER` OPEN | |
| R1-no-fixed-sheet | [IPS] counting gate + controls | `C_20260921_R1_ONE_BAD_COUNTING_GATE`, `C_20260921_R1_A6_AND_K38_CONTROLS` | inside I.MB1.cop |
| R1-k38-full-factorisation | [IPS] literal member | `C_20260921_R1_K38_LITERAL_MEMBER_EXCLUSION` | one member |
| RED-two-point-cycle, RED-cycle-bridge-X, RED-cycle-linking | AUTH (universal bound refuted; identity; Bridge X open) | none (proposed in `04`) | H_C |
| RED-overlap-credit | identity AUTH; leak bound not proved | `C_20260921_CYCLE_OVERLAP_CREDIT` OPEN | smallest undecided mu=6 |
| SI-deepest-residual (W2), SI-crossed-corridor | AUTH ((i) refuted, (ii) proved for exact family; lam=3 has pi_1=Z) | none (proposed in `04`) | H_B |
| SI-stein-trace | five [IPS] nodes (section 1.2); Theorem T review [SAME-MODEL] then Luna | `C_20260922_SI_*` | remaining all-nonzero-edge branch |
| SI-bridge-B, CHART-gcd2 (started 22 Sept) | in progress; not read | none | not consumed here |

Working-tree (uncommitted, no node) evidence in `frontier-global-20260920/C/`:
`307-luna-review-deepest-rotational-multicore.md` ("VERDICT: PASS, scoped"
for the exact `(4,14)` rotational member and the rotational-hypothesis
theorem); `306-luna-review-stable-letter-boundary-obstruction.md`
("VERDICT: CONDITIONAL-ONLY"); `infinity-separation-conductor-20260921.md`
(Astra Theorems A/B behind `03` addendum 1's H_B(light) split; no review
file found). None changes a leaf status here.

## 9. Exact RED set after this refresh

The shortest list of statements whose proofs (with fresh review) would
complete the primary-route assembly of `03-conditional-assembly.md`, each
with its consumer and the smallest currently undecided instance. Items are
numbered R1--R7; G0 and the two review items follow. Alternatives in
brackets are different producers for the same cell, either of which
suffices.

* **R1 (one-prime cap entrance at higher excess).** For every Keller map
  with `mu>1` whose complete nonproper divisor `C` is irreducible with
  coprime degrees `2<=r<s` and `I>=2`, and whose finite normalization has
  `Y` smooth, `Y\X` one reduced `M=A1` of residue degree one: the
  compactification/marked-end contract (CAP) of section 5 holds together
  with the trivial-regular-fibre-action replacement of SP4. Consumer:
  `C_20260921_R1_SMOOTH_ONE_PRIME_STEIN_TRACE_EXCLUSION` (then the cell
  I.MB2.cop.rigid.1p is CLOSED). [Alternative: H_A same-tube generation on
  that cell, consumer C/284--285 / `02` Theorem A.] Smallest undecided
  instance: a rigid coprime `(4,s)` member, `s in {5,7}`, with two
  multiplicity-two singular branches (`I=2`), at least one node and one
  smooth residue-one missing prime, if realizable (`(3,s)` analogues are
  closed by the trigonal nodes; `2*delta_bad<=s-2` members are cyclic).
* **R2 (two-prime simultaneous cap).** Same hypotheses with `Y\X` two
  smooth reduced primes of residue degree one: the simultaneous marked
  cap/source-boundary interface of `C_20260921_R1_SMOOTH_TWO_PRIME_STEIN_TRACE_EXCLUSION`
  is realized by the actual source. Consumer: that node. Smallest undecided
  instance: none on file; no explicit coprime irreducible two-prime Keller
  candidate or control is recorded, so the first instance is the existence
  question itself.
* **R3 (three or more missing primes over an irreducible C).** An actual
  simultaneous adapter and obstruction for `hM>=3` (link trace with one
  2-handle per prime, or a same-tube generation theorem). Consumer: a
  multi-prime Stein-trace theorem to be written, or C/284--285. Smallest
  undecided instance: none on file (existence of such a source is
  undecided).
* **R4 (residue degree >=2).** Admission theorem: either no complete
  irreducible coprime source has a missing prime with `f_j>=2`, or an
  obstruction on that class. Consumer: the HB identity `mu-1=(I+1)J+k-B`
  and the Stein-trace mechanism with a nonbirational `M_j->C`. Smallest
  undecided instance: the HB boundary profile with `b_y=2`, `I_out=1` is
  forced to `f=1`; the first undecided profile is `I>=2` with some point
  `b_y=2`, `I_out>=2` and a prime of residue degree two (owner
  `ADM-singular-residue/`).
* **R5 (singular normalization).** Admission theorem for `Y` with cyclic
  quotient points on `M`, or `M_j` a singular rational curve: construct the
  resolution/filling and track the canonical class (PLAN P2-SQ: "Rational
  blowdown or index-one cover is not automatically an affine Stein
  replacement"). Consumer: an orbifold/rational-blow-down variant of the
  Stein trace. Smallest undecided instance: not located in the records;
  PLAN P2-SQ names "a cyclic quotient" as the first case, and the `I=2`
  equality face (`C_20260921_R1_I2_BOUNDARY_CONDUCTOR_REDUCTION`: `mu=3e-1`,
  `d=2e-1`, one missing orbit of size `3e-2`) is the first reviewed sector
  in which smoothness of `Y` is not derived.
* **R6 (special infinity, H_B).** Three sub-statements, any complete set
  suffices: (a) CAP-SI: the marked-cap compactification/end contract for
  a special-infinity source with one smooth residue-one prime and smooth
  `Y` (consumer: the `C_20260922_SI_*` chain); (b) in the surviving
  all-`X_j!=0` branch, an original-source constraint (finite target
  singularities, the plane inside the normalization, the finite-branch
  Euler/defect ledger, or a globally regular coframe) contradicting
  `n=e*S_edge/(B*S_edge-me)` (consumer: `C_20260922_SI_NONZERO_B_ZERO_EDGE_EXCLUSION`;
  the nine-sheet control shows end data alone cannot); (c) for `I>=2`
  protected-rigid nonprimitive members, a based local core with transitive
  image (consumer C/267 s.1) or another all-member obstruction. Smallest
  undecided instances: (a),(b): the `I=1` member class with
  `(m'r,m's)=(4,6)` (worker `SI-bridge-B/`); (c): a rigid deepest
  `p=t^4+4t`-type member with two unibranch bad points outside the
  ordered-corridor and rotational families.
* **R7 (intersecting nongraph unions, H_C).** Based forest-aligned joint
  generation with the weighted budget for every complete reducible divisor
  outside II.1/II.2.a and the closed subfamilies (consumers
  `C_20260921_FOREST_LOCAL_CORE_SOURCE_EULER`, `C_20260921_ARBITRARY_SINGULARITY_CORE_BUDGET`,
  `02` Theorem B [AUTH]). Smallest undecided instance: `mu=6`, two-node
  immersed union with `(a^(1),a^(2))=((2,1),(1,1))` (`RED-overlap-credit/`;
  worker `RED-mu6-profile/`).
* **G0.** Fresh review of one of the two author interface packets (Fable
  `05`, Astra `assembly.md` s.1--2), or a coordinator record that
  `R19_NONPROPER_PRIMARY` is discharged by the [QC] imports with the
  `CHAU04-T1` frame caveat.
* **Review items (no new mathematics).** (i) Fresh review of `02` Theorem
  A/B if any multibranch selected-point consumer is used at reviewed level;
  (ii) `cross_model_review:` of the final live dependency closure including
  `DEGREE_ONE_FOUR_IDENTITIES`; (iii) coordinator checks K1--K5 of section 6.

What is NOT on the list any more (relative to `03` section 6): the old H_A
unibranch producer for the coprime one-prime `I<=1` sector, the one-bad
`mu=2h+2` sector, all immersed irreducible divisors, all unibranch-everywhere
irreducible divisors, G2. What is on the list that `03` did not carry
explicitly: R1's cap-entrance obligation (it was hidden inside "H_A now
reduces to (i)--(iv)" of addendum 7), the `Mj_A1` clause in R5, and R6(a)/(b)
as the exact Bridge-B residual.

## 10. Non-claims

No leaf is promoted by this file; no node status is changed; no worker
packet is reviewed here; the same-model reviews named above are recorded as
evidence only. The K1--K5 checks are readings of reviewed scope for the
coordinator, not asserted gaps. The per-prime chart mechanism excludes no
leaf because its entrance (E0)--(E4) is author-level. The "smallest
undecided instance" entries are the smallest this worker could locate in
the records, not certified minima. Literature entries proposed in
`NOVELTY-chau1999.md` are not yet in `docs/literature-statements.yaml`.
JC2 remains OPEN.
