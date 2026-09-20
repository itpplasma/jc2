# JC2 live plan

**Mission.** For every `P,Q in C[x,y]` with `J(P,Q) in C*`, prove polynomial
invertibility with all four identities, or give an explicit characteristic-zero
polynomial Keller nonautomorphism with a rigorous certificate. JC2 remains
open; a conditional reduction or control is not completion.

`PLAN.md` is the live strategy queue. `docs/proof-graph.yaml` is the evidence
graph; `docs/route-ledger.md` records controls and retired implications.
Refresh `origin/main` before assignments and integration. Preserve concurrent
work and never promote an author result without fresh Luna review.

## Evidence already usable

- **Source record.** Minimal-source reductions, finite normalization, the open
  embedding `A^2 -> Y`, retained/missing primes, actual endpoint coverage and
  trace/codifferent localization are independently reviewed.
- **Trace dichotomy.** For `N>=2`, lower coordinate traces are regular at a
  target height-one divisor iff no normalization branch is missing there
  (M1/review 153). This is an equivalence, not an independent proof of JC2.
- **Differential-hull residue.** The A0-04 differential saturation
  `H=D_A Cbar` has a reviewed local completion: a missing branch contributes
  an ordinary `F/O` normal sector, and an M1 pole yields a nonzero residue
  class after multiplying by the pole denominator. A0/05 now supplies the
  reviewed open-immersion, local `T=S[1/a]`, codifferent and height-one
  saturation adapter. The global annihilation step remains open; tangential
  derivatives can annihilate the normal class in total de Rham cohomology.
- **A0 missing-curve realization.** A0/07--08 independently pass with scope:
  the actual missing normalizations, socle residue degrees, generic normal
  connections and finite-pushforward costalk calculations give the stated
  `A^1` normalization and normal de Rham basis, conditional on the A0-05
  saturation/no-point-submodule input. Extension across exceptional points
  and restricted-primitive vanishing remain open.
- **A0 trace frame.** A0/09--10 independently pass with scope: the polynomial
  trace-dual frame, ramification residue class, and discriminant pairing are
  valid under the reviewed codifferent/saturation adapter. The restricted
  primitive/annihilation bridge remains open; this is not trace regularity.
- **A0 all-missing classes.** A0/10--11 independently pass with scope: signed
  divisorial trace-dual frames give the exact logarithmic scalar formula and
  injective branchwise residue classes, including unramified components. A0/11--12
  additionally pass with scope: finite source-kernel matrix factorizations and
  determinant transfer recover the same classes from the original polynomial
  source. No polynomial-primitive/annihilation contradiction follows yet.
- **Euler-potential consumer.** B0/07 is independently reviewed
  `PASS-WITH-SCOPE`: membership of its exact Euler potential `S` in
  `C[P,Q]` is equivalent to polynomial invertibility and gives all four
  inverse identities. The positive-spectrum adapter turns a polynomial
  annihilator into target membership under centering. Native support has not
  supplied the required finite orbit.
- **Euler primitive adapter.** B0/08 is independently reviewed
  `PASS-WITH-SCOPE`: adjoining the canonical potential `S` recovers the full
  source field, and `C[x,y] intersect C(P,Q)=C[P,Q]` follows from pullback
  gcd preservation. This is a field adapter only; it does not put `S` in the
  target field or lower the extension degree.
- **Euler continuation.** B0/10--11 independently pass with scope: after
  centering, the Euler derivation's finite spectral annihilator is equivalent
  to target membership of the canonical potential, with a finite degree
  cutoff and a valid source-field/right-inverse consumer. The proper-power
  RNS residual has not been shown to force that annihilator.
- **Angular-module classification.** B0/15--16 independently pass with
  scope: for `S=-sxy+a(xy)N+Phi(N)`, the finite `X`-orbit cases are classified
  in all degrees, and an exact infinite-orbit non-Keller control defeats
  support/divergence shortcuts. The first universal gap is unchanged: no
  adapter puts an arbitrary coupled RNS potential in this restricted module.
- **Native/RNS filters.** Mixed-sign pruning, recurrence/resonance,
  approximate-root and deep-jet screens, the Hamiltonian image sieve and
  saturated-seed Poisson-content lemma pass at their stated scopes. R17's
  at-most-three-lower-term component exclusion now has an independent Luna
  pass with 8961 exact replay assertions. Legal source descent from arbitrary
  full rectangular support remains open.
- **Global restrictions.** Retained-sheet coverage, finite-cycle/filling
  inputs, discriminant bounds, source `H^2`, source-labelled monodromy,
  Euler/missing-sheet budgets and SC-3 trace/residue data are reviewed at
  their recorded hypotheses. R25's global branch-monodromy consumer is only a
  repaired conditional interface: the complete same-map infinity/boundary
  relation is still missing. None is a universal same-source contradiction.
- **Endpoint machinery.** Kummer polynomialization, horizontal degree and
  missing-sheet budgets, central-curve collision filters, and the
  nonpositive-jet contraction pass conditionally. Positive essential jets
  remain the endpoint survivor class.
- **Path E scope.** The logarithmic-lift cokernel and exact controls have an
  independent pass at their stated scope. Generic jet-class vanishing,
  exceptional-value extension, and original-source provenance remain open
  bridges; localized controls are not Keller examples.
- **E finite-symmetry consumer.** E-SPECIAL/06 is independently reviewed
  `PASS-WITH-SCOPE`: an actual finite-order automorphism of the complete
  generic affine fibre descends through the finite normalization and forces a
  polynomial inverse via a fixed affine line. Existence of such a symmetry is
  not proved for the remaining E survivors.
- **E trace lattice.** C0/E continuation 01--02 now has an independent
  `PASS-WITH-SCOPE`: conditional on the unreviewed trace-image
  identification `Tr(B)/R=L(D,Y)`, all-order target numerator ideals and
  their `k^2` branch-intersection lengths are exact, with capacity and
  unramified-slice consequences under the reviewed boundary package. The
  trace-image adapter and the E pole-bounded lift remain open.
- **C0 same-source records.** The universal trace-section module has an
  independent pass at its stated conditional scope. The C27 Path-C/Path-E
  calculation now has an independent `PASS-WITH-SCOPE` for its finite-
  normalization/generic-fibre identities and exact replay. It repackages the
  existing Picard, boundary-budget, and generic-fibre length identities rather
  than supplying a new degree theorem; its source-uniform upper bound remains
  open.
- **E polarization consumer.** E-GENERIC/05--06 independently pass with
  scope: on a geometrically integral genus-at-least-two generic fibre with
  constant affine units and nowhere-zero `dq`, the pole-line-bundle class has
  infinite order, while a regular horizontal lift with the stated polarized
  behaviour would make it torsion. The source-global construction method for that lift
  or vanishing condition is not proved; low-genus and non-Keller controls are
  outside scope.
- **E isotrivial control.** E-GENERIC/06--07 independently pass with scope:
  the finite isotrivialization and polar-motion calculation are valid, while
  the source-global regular lift/vanishing construction is absent. This is a
  conditional consumer, not a Keller restriction.
- **E projective branch motion.** E-GENERIC/07--08 independently pass with
  scope: the three-branch interpolation, Wronski map and constant-projective
  motion exclusion are valid under the reviewed source/flow inputs. The
  nonconstant-cross-ratio high-genus sector remains open.
- **E zero-weight rigidity.** E-GENERIC/08--09 independently pass with
  scope: when one affine source direction is regular and the complementary
  direction is polar, valuation faces force the regular direction into the
  constant primitive sector, and the constant-Jacobian support argument
  excludes the resulting nontrivial pair. The both-polar/no-common-direction
  sector and the possible numerical-semigroup restriction algebra remain open.
- **C0/E quartic tradeoff.** C0/E continuation 04--05 independently pass with
  scope: the quartic normalization, trace pole bounds, and Laurent-cylinder
  control are exact. The transfer to a whole polynomial Keller plane remains
  open; the control is not a JC2 counterexample.

## Red parents

### A0 — Keller trace/valuation incompatibility

Prove that an actual polynomial Keller source cannot realize the M1 missing
branch/trace pole. The reviewed A0-04 differential hull now converts a pole
into a nonzero normal residue class, conditional on the source/completion
adapter. The remaining red implication is a source-global annihilation (or
incompatibility) theorem for that class. Do not reprove M1 or use local
smooth-divisor exactness alone.

### B0 — Native/RNS closure

For the reduced proper-power sector

\[
H=x^u y^v,quad P=H^r+U,quad Q=\beta H^s+V,quad
1-J(U,V)=H^{r-1}J(H,W),
\]

derive a literal support contradiction or a legal polynomial degree descent.
The image sieve and angular ideal are necessary filters only. The
center-preserving Hamiltonian-flow/division route and the angular-critical
ideal obstruction are refuted; generator-graph compression remains unresolved
because accumulated cross-brackets are not controlled. The one-seed
Poisson-content consumer is conditional on a missing source adapter. The
reviewed Euler-potential consumer supplies a valid endpoint once finite
`X`-orbit/membership is established, but does not provide that orbit.
B0/08 adds a reviewed source-field adapter: the same potential is primitive
for `C(x,y)/C(P,Q)`. Even so, field primitivity does not give polynomial
membership or finite `X`-orbit.

### C0 — One-source global gluing

Using one actual normalization record, prove that retained/missing divisors,
infinity relations, Hurwitz transport, trace/codifferent data and source
polynomiality cannot coexist. Anonymous covers, target-only periods, and
principality/graph-blowup claims without a source adapter are insufficient.
The projective-extension/codifferent proposal was rejected at its first
extension step; keep only the safe Zariski–Main/open-embedding facts.

### E — high-genus/infinity source bridges

Complete the generic jet-class vanishing and extension over every exceptional
value on a proper model of the same source, or replace the route by a stronger
source-global invariant. Do not infer compactified lifts from affine commuting
flows or from vanishing cycles alone. The reviewed finite-symmetry consumer
closes only the symmetry sector; producing a nonidentity finite generic-fibre
symmetry remains open. The reviewed all-order trace lattice is a conditional
section interface only: first establish its actual-source trace-image theorem,
then connect its numerator factors to E's pole-bounded source space and the
velocity functional. The reviewed polarization consumer adds another
conditional obstruction for genus at least two, but does not produce the
required regular lift or vanishing class from an arbitrary Keller source.

## Frontier-idea triage — 20 September 2026

A 40-item red-parent idea pool was checked against the current source objects,
the uniformity filter and the retired-inference ledger. Promotion below means
"worth a falsifiable frontier packet", not evidence promotion.

- **A0 primary experiments:** (A3) derive an exact codifferent/conductor bound
  on the pole order of the M1 coordinate traces and test whether `J in C*`
  forces a strict incompatibility; (A1) in parallel, formulate a genuine
  Grothendieck-duality pairing of the M1 pole class with the source volume form
  and replay it on the existing missing/retained controls. The proposed
  source-unit multiplier argument is parked until its Brieskorn-module
  multiplier theorem is stated and verified at the needed scope.
- **B0 primary experiments:** (B18) build the missing one-seed adapter from the
  actual finite-normalization/conductor record, not from a formal RNS chart;
  (B19) search for a legal polynomial source/target operation that removes one
  lower term while preserving the proper-power Keller class. A mixed-volume
  or syzygy-regularity quantity (B10/B14) is admissible only if it is
  coefficient-sensitive and is proved to decrease under that legal operation;
  a support-only Newton invariant is rejected.
- **C0 primary experiments:** (C27) put the Path-E Riemann--Roch jet sequence
  and the Path-C retained/missing divisor on one proper source model and compute
  the same Euler characteristic/degree defect two ways; (C21) use the reviewed
  generic-fibre Picard/Mordell--Weil record to construct a degree-zero boundary
  class and a canonical height/intersection pairing. Source coordinates are
  rational functions, not automatically Mordell--Weil sections. Log-Chern
  numbers (C22) are a secondary route only after the compactification and
  boundary divisor are fixed source-faithfully.
- **E experiments:** an Ext/log-cotangent realization of the distinguished jet
  class (E28) is useful only if the Keller two-form supplies an actual map
  killing that exact class. For E2 seek a canonical relative log/stable model
  or extension theorem; do not assume uniqueness of a minimal pencil model.
  Newton atypical-value lists may organize the finite special values but are
  not a closer by themselves.
- **External Source-to-SV candidates:** preserve the scoped whole-plane branch
  in `research/frontier-parallel-20260920/external-candidates/01-source-to-sv-and-local-controls.md`.
  Candidate lemma: if one affine-linear source form is regular on every missing
  divisor, it lies in the finite normalization and is constant on each missing
  line. Under that hypothesis, the primitive zero-weight residue `tau_0`
  may be forced constant by `J=1`, but this is UNREVIEWED. Exact local formal
  controls show that regular volume, one regular coordinate, and constant
  `tau_0` still do not force SV without whole-plane polynomiality. The live
  object is the full restriction algebra `R_E`, not a guessed one-generator
  graded algebra. Normal M1 residue data must be coupled to the tangential
  connection explicitly; do not infer boundary velocity from a normal residue.
- **Counterexample/search:** retain the existing bounded `A_f` reconstruction
  and F2 construction lanes. Link-at-infinity and escape-time calculations are
  generators/diagnostics only. Do not use the proposed "JC3 is false"
  restriction idea: complex JC3 is not known false, and no such final input
  exists in this programme.

Rejected as posed are the tame-symbol shortcut, AMS treatment of a missing
normalization divisor as an embedded polynomial line, apolar/cluster/Ehrhart
support-only closers, the unit-conductor claim `conductor=(J)`, the
character-from-units shortcut, constancy of every algebraic period map,
one-dimensionality of `H^0(A^2,Omega^2)`, and the derived/mirror/Hodge/tame
reformulations without a new computed invariant. The prismatic idea is parked
behind an explicit mixed-characteristic transfer theorem and a constructed
lift of the actual dilation class.

## Priority queue

1. **C0 joint invariant:** execute C27 first on the same proper source used by
   the retained/missing and Path-E records; in parallel construct the corrected
   C21 degree-zero boundary class/height pairing. Promote only an exact
   incompatible equality or inequality.
2. **A0 pole incompatibility:** investigate A3 (codifferent/conductor pole-order
   inequality) and A1 (duality/residue pairing) against the reviewed M1
   controls. The target is a Keller-specific contradiction, not another trace
   reformulation.
3. **B0 legal source adapter/descent:** execute B18 and B19. Use B10/B14 only
   after a legal operation is supplied and prove strict well-founded decrease;
   keep all full-support, resonant, axis and cross-bracket strata.
4. **E source bridges:** identify the distinguished jet class as an actual
   source-global cohomology class and prove its Keller annihilation; separately
   prove extension across every exceptional value on one canonical/source
   model. Keep E1 and E2 independent.
5. **Counterexample lane:** continue only exact polynomial reconstruction
   lanes. Accept only explicit `P,Q in C[x,y]`, exact constant Jacobian and a
   rigorous noninvertibility certificate.

## Retired or insufficient routes

Do not reopen unchanged: highest-layer/both-polar arguments; fixed-`(P,B)`
repair; monic-key hypotheses inferred from normalization alone; beta/residue
closure; finite-depth jet compatibility; independent branchwise budgets;
anonymous monodromy; trace regularity presented as a new theorem; the
center-flow/division descent; the angular-critical ideal as an obstruction;
and projective graph/line-bundle principality without a Keller source adapter.
Each may return only with a changed hypothesis, a new source adapter, or a
named global consumer.

## Work protocol

- Coordinator integrates on `main`; workers use isolated worktrees and return
  evidence. Fetch before assignments, reviews, commits and pushes.
- Every task states quantified hypotheses, exact conclusion, mandatory
  controls, output artifact and first unsupported implication.
- Astra invents/replans; it is never the referee. Every Astra result receives
  fresh Luna review. Luna owns CAS, exact replay, gates and promotion.
- Preserve full source coordinates, zeros/collisions/rank drops, all boundary
  components and target-infinity strata. A finite computation is exploratory
  unless an all-degree theorem or exact certificate is supplied.
- Before substantive pushes run the relevant targeted checks and
  `python3 scripts/gate.py`; report any unrelated gate limitation explicitly.

## Model routing

Use `/usr/bin/opencode` v2 through the persistent
`/home/ert/code/prompts/scripts/opencode-math-queue.sh` for heterogeneous
discovery; use `opencode-math-fanout.sh` only for bounded smoke rounds.
Non-OpenCode routes use the bare isolated envelope; hosted `opencode/*` routes
use normal OpenCode context.

Local/free/compact routes are low-trust breadth, primarily for falsifiers,
stress-test inputs, explicit survivor families, new invariants and finite exact
reductions. Do not use them as independent referees or let them certify their
own proofs/scripts. Every raw packet is triaged by Luna; only
`PROMISING`/`FRONTIER` survivors are developed by Astra or passed into the
closure lane. A refuted proposal counts as useful only when it yields a
reusable exact control, scope correction or dead-route certificate.

For deterministic claims, Luna owns the mathematical specification and
certification: inspect or rewrite model-drafted scripts, check the
specification-to-code map, run controls/mutations and exact replay, and use an
independent second reference checker when practical. Machine 2 uses a fresh Luna to rebuild
frozen candidates independently before promotion.

Always-on local routes: host `llamacpp/qwen`, `faepmac1` GLM-5.3-Flash,
`faepmac2` Qwen3.8 Flash Next, `shiro/qwen`, and `macbook/qwen`. The active
cloud pool includes authenticated DeepSeek, Mistral, Groq, Gemini, OpenRouter,
NVIDIA, Hugging Face, OpenCode and seven verified Cloudflare Workers AI routes,
each in a separate provider bucket. SiliconFlow models are configured but
inactive while the current account returns insufficient balance; activate only
after a successful completion smoke test. Credentials stay in owner-only files
and never enter Git.

## Completion test

The mission is complete only after a universally quantified proof reaches
`N=1` and constructs the four polynomial inverse identities, or after an exact
characteristic-zero polynomial Keller counterexample and noninvertibility
certificate is independently verified. Otherwise record the strongest scoped
lemma and its first open bridge.
