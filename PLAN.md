# JC2 live plan

24 September 2026. **Unrestricted JC2 remains OPEN.** The target is fixed in
[docs/target.md](docs/target.md): prove all four inverse identities for every
plane Keller pair over `C`, or give an exact characteristic-zero polynomial
counterexample with a rigorous noninvertibility certificate. This is the sole
live queue. Historical work is indexed by [repo atlas](docs/repo-atlas.md),
exact evidence by [proof graph](docs/proof-graph.yaml) and
[results registry](docs/results-registry.md); the current strategy is in
[docs/strategy-review-20260924-coordinator.md](docs/strategy-review-20260924-coordinator.md).
The former long plan is preserved at
[docs/history/PLAN-before-compact-rewrite-20260924.md](docs/history/PLAN-before-compact-rewrite-20260924.md).

## Source-admission gate

Before using a theorem about a union as Keller-source coverage, apply the
reviewed application of Chau 2004 Theorem 1 in one common ordered output
frame. For an actual Keller pair, choose a generic linear source coordinate so
both output degrees equal their degree in the second source variable. Every
normalized component then has degree pair `n_i(d,e)` for one common coprime
`(d,e)`, and all components share the weighted leading invariant. Finite
normalization covers divide both degrees by the same factor.

The reviewed application rules out these literal multicomponent carriers:
common first degree with distinct second degrees; common primitive type with
distinct weighted leading constants; the `(3,4)/(4,5)` T04/G13 pair; and both
literal R4 `r=5` branches (the `(2,3)` cusp would force the partner to have
second degree `15/2`). Their topology results remain valid, but these stated
carriers are not unions in one Keller source. A singleton `(4,5)` component
and unions with common ratio and common leading invariant survive. See the
frozen [application](research/coord-20260924/strategy-round2/chau-frame-gate.md)
and its [fresh review](research/coord-20260924/strategy-round2/review-luna-max/review.md).

The Chau paper's printed coefficient directions in Corollaries 1–2 and the
leading-form sentence conflict with its Theorem 1 equation (2). The literature
registry preserves the printed text and records the equation-(2) consequences
used here. S04's dependency audit found no reviewed proof using the reversed
forms; R19 remains OPEN with the corrected factor.

## Exact reviewed results and limits

- The exact original-plane R4 `(mu,f,r)=(11,2,4)` three-polar carrier is
  closed after all six incidence cases. Broader R4 is open. The literal
  `r=5` source carrier is excluded by the source-admission gate, so do not
  start an even-`r` census without a new source producer or uniform consumer.
- The G14 mixed-fold quartic consumer is independently reviewed PASS WITH
  SCOPE. It excludes its admitted equal-fold/A4 profile while preserving the
  original action. Actual-source admission of the surviving singleton
  `(4,5)` profile remains OPEN. G18 attempted to extend that same-action
  consumer to distinct fold values, but independent review did not establish
  its author proof: the tree of transpositions does not by itself identify
  based meridians in the full complement. The conditional S10 arithmetic
  survives; repairing the based fold relations and actual-source admission
  are separate open tasks. See the [author packet](research/coord-20260924/strategy-execution/G18-quartic-fold-value-erasure/result.md)
  and [review](research/coord-20260924/strategy-execution/G18-quartic-fold-value-erasure/review-luna/review.md).
- The reviewed G14 source-Jacobian adapter retains every actual prime and
  target-polar divisor and derives `a=4A+B_P`, `b=5A+B_Q`. Those degree/order
  identities and the pointwise first-normal-jet equation do not compare the
  critical values at two folds; a formal jet control keeps distinct values.
  This retires only the order/first-jet-only adapter. Sharpness stays at L2
  (exact missing critical-value bridge), with the equivalence wall approaching;
  actual singleton source admission remains open.
- G16's coincident nodal image packet is independently reviewed PASS WITH
  SCOPE: it gives four distinct local 3-sheet orbits in one node fibre and
  `mu>=12` under its full split-face gate. It gives no Q54 fibre identification
  or global covering obstruction; its small-degree filter adds no new
  degree coverage beyond existing literature.
- G08's full-fibre UFC divisor dictionary is independently reviewed PASS WITH
  SCOPE. It gives signed polar and source-coordinate degree identities, but no
  universal sign or JC2 contradiction. The identity automorphism with `t=x`
  has a target-polar term `u=-1`.
- G09's generic-projection result is independently reviewed PASS WITH SCOPE.
  On a fixed resolution it reduces a generic linear-direction sign to the
  exact inequalities `max(-v_E(x),-v_E(y)) >= q_E` or `p_E`; genericity cannot
  repair a failed inequality. The inequalities hold for polynomial
  automorphisms, while an exact rational full-J control shows that local
  Jacobian and product-pole data alone do not force them. The actual-Keller
  source-global inequality remains OPEN.
- G10 is independently reviewed PASS WITH SCOPE. On each target-polar
  divisor, the G09 sign gap equals the order of the corresponding output-
  gradient ideal. The reviewed `t=xy` floor confines a possible failure to
  a divisor where both source coordinates have poles, with gap at most the
  smaller pole order. Affine gradient ideals are units, but this does not
  exclude positive order at infinity; the remaining boundary case and G09
  inequalities remain OPEN.
- G10b is independently reviewed PASS WITH SCOPE. A G09 failure has a
  positive common gradient order over a derivative-curve basepoint at
  infinity. Le–Weber forces the polar dicritical onto a one-vertex,
  noncritical bamboo and requires a separate strongly non-equisingular
  dicritical common to both outputs, with both degrees at least two. This
  necessary profile remains open; it does not exclude G09.
- The K=0 boundary of the explicit non-even special `(4,6)` family is now
  independently reviewed PASS WITH SCOPE. Its exact anchor and marked
  discriminant transport give cyclic full-complement group on the stated
  admissible parameter locus; the same original-source abelian-image
  consumer excludes those curves as complete irreducible nonproper support.
  This closes only that boundary inside the special family, not all `(4,6)`
  or R6.
- Row 8c remains OPEN. Root-to-prime and local cusp results are useful, but
  multiple actual primes and active components remain possible. No local tube,
  link vector, normal-closure argument, finite jet, or scalar Euler count
  supplies the full based complement action.
- The reviewed G18 row-8c budget result rules out one specific consumer:
  taking every active generic `P`-fibre meridian as `T0` strictly exceeds the
  affordable multi-active-core bound, even after inactive full-complement
  generators are retained and then shown to act trivially. A smaller matched
  family with source-derived correction words or a different consumer remains
  open; this does not exclude the split carrier or row 8c.
- A fresh review of the row-8c connector-frame packet derives the necessary
  orbit condition `b(S)-1 >= u+K_S` for an affordable selected meridian set.
  If extra connector loops make its fixed-core subgroup transitive, they must
  move at least `1+u` points of the common fixed set, with connector index cost
  at least `b(S)-1`. A separate reviewed exact `mu=7` action saturates the
  abstract orbit/cost equalities but has odd-cusp parity defect 2, so that
  action cannot be an actual one-cusp Keller orbit. This moves the packet from
  L3 to L4 by identifying one rigid failure profile; it does not construct the
  source-marked connector action. A subsequently reviewed classification proves
  positive odd-cusp defect for every odd exponent in the transitive seven-sheet
  `(3)(3)(1)` class, eliminating that whole abstract degree/type family under
  OP's complete one-cusp source contract. Other degrees, cycle types,
  multiple-cusp fibres, and source-derived connector admission remain open.
  See the [classification](research/coord-20260924/row8c-connector-orbit-join/degree7-classification/result.md)
  and [review](research/coord-20260924/row8c-connector-orbit-join/degree7-classification/review-luna-max/review.md).
- The reviewed third-component calculation gives a joint affine-intersection
  identity when the two split cubics have unequal subleading coefficients.
  It forces at least `5n` affine intersections with one marked cubic. Equal
  coefficients leave a contact order `5<=m<=9`, with a weak bound at `m=9`.
  A newer reviewed multichart calculation, under the exact split-face and
  same-output projection hypotheses, forces the two actual split cubics to
  have contact `m=7` or `m=9`. It does not exclude `m=9`, give the source-to-
  `Γ3` divisor bridge, or supply G17's full source-link inputs.

## Active Luna theorem packages

| Package | Exact checkpoint | Status |
|---|---|---|
| Row-8c based frame | For a nontransitive selected family, find a source-derived connector action whose orbit join and pointwise transported-cluster data meet the same consumer; otherwise change the consumer while retaining the full complement. | Every odd-exponent transitive seven-sheet action with meridian type `(3)(3)(1)` is excluded under OP's complete one-cusp source contract. Source-derived connectors, other degrees/types, and multiple-cusp fibres remain open; row-8c admission is unchanged. |
| Row-8c third-component geometry | Supply a source theorem relating the finite intersection divisor on the nonproper component `Γ3` to pullback or complete-normalizer divisors; alternatively exclude the equal-coefficient `m=9` endpoint. Do not retry affine pullback counts, the all-prime capacity ledger, or G17 without that correspondence. | Reviewed multichart gluing forces distinct split-cubic contact `m=7` or `9` under its exact source hypotheses. The `m=9` endpoint and source-to-`Γ3` divisor bridge remain open. |
| G14 singleton admission | Derive the equal-fold/A4 profile from an actual singleton `(4,5)` source, or extend the reviewed consumer to other same-ray profiles while preserving the full source action. | Reviewed degree/order identities and pointwise first-normal-jet equations do not encode the distinct-fold values. Sharpness L2→L2: the exact missing bridge is the source-global marked critical-value relation; equivalence wall approaching. |
| UFC generic-projection sign | Exclude or realize the reviewed joint boundary profile: a one-vertex P-dicritical carrying the Q-pole over a common derivative basepoint at infinity, plus a distinct strong dicritical common to both outputs with restriction degrees at least two. | G10b's surface noncriticality on the polar divisor does not force degree one of its restriction. G10c's `d_E=d_E'=1` table is only a formal scalar specialization; the actual global profile remains open. |

Each lead owns a theorem or a hard lemma with multiple substantive approaches.
Leads may recursively delegate independent Luna subclaims within the shared
capacity limit. Descendants may not escalate to Astra. Fresh reviewers are
separate agents; G14, G16 and G08 reviews are complete at their stated scopes.
Only the controller changes authoritative status, plan, strategy, and
integration. Never promote from an author proof, model agreement, finite
search, or a passing checker alone.

## Other live mechanisms and tool gates

Keep full-source polynomial compatibility and marked covering topology as
parallel routes; neither is a required predecessor of the other. Fable's
full-fibre/UFC calculus and Opus's source-compatible FF/open-surface route
remain useful independent ideas. Any surface argument must pass the
pseudo-plane control; any FF claim must retain the actual marked complement
and source action. Astra's marked-shear calculation is a control against raw
support width, not a refutation of every normalized invariant. Do not use a
width bound until the legal source normalization preserves all relevant
marks and recomputes the full support.

Use CAS only for a named exact identity, finite carrier, or falsifier; keep
runs below 120 seconds and replay promising claims through an independent
oracle. Do not launch cluster/scluster jobs until a source-complete finite
family, useful parameter partition, costed run and independent checker exist.
Do not touch protected `faepop*` or `faepcr*` hosts unless the user names the
specific host.

## Allocation checkpoints

On **27 September**, compare each package's exact source class, first result,
removed hypothesis and remaining implication. On **1 October**, continue this
architecture as the dominant programme only if a fresh review validates a
source-coverage theorem, source-preserving bridge, or global obstruction on a
surviving source class. More isolated family exclusions alone do not meet the
gate. These dates allocate effort; they are not completion forecasts.
