# Research execution rules

## Scheduling

Execution is always 7 Luna leads x 7 workers. The only manual scheduling datum
is `leverage_prior[CONSUMER]` in `docs/lane-queue.yaml`, an integer 0-5.
Review it when strategy is reassessed or the queue is replenished. It represents
current expected leverage on JC2, not a probability or theorem status.

Everything else is automatic:

1. remove blocked/done/retired/gated capsules;
2. group runnable capsules by proof consumer;
3. form a seven-worker bundle, taking one anchor package first;
4. value jobs by the consumer prior, a small bonus for a pending decisive
   review/narrowed continuation, and a penalty for retired sibling mechanisms;
5. choose the best bundle for the next lead;
6. reduce the value of assigning another lead to that same consumer and repeat
   until seven coherent leads are filled.

One observed lead may contain only one consumer. Runtime records mixing consumers
under one lead are invalid. If seven full coherent bundles cannot be formed,
report underfill and replenish rather than mixing unrelated jobs.

No other manual priority/rank/score/success-probability field is allowed.

## Lead synthesis

Optimize for uniform mechanisms, not deeper finite prefixes. These hints guide
work inside the dispatched capsule and consumer; they do not override dispatch,
change priors, or authorize duplicate workers. Use current graph/evidence scopes.

For EVERY lane, use `research/coord-20260926/proof-paths/controller-paths.md`
to find the one architecture relevant to the dispatched consumer; pass only
that section to the worker. It records the precise source-to-JC2 path, missing
producer, recipient AND siblings and fallbacks. A supporting sector is not an
independent inverse route. Row8c distinct-image, full literal, and historical
central-gate scopes remain separate. Derive universal statements on an arbitrary
hypothetical source; do not demand a numerical Keller counterexample as an input.

The six `CROSS_LANE_BRIDGES` jobs review the supplied L1-L5 claims in
`research/coord-20260926/cross-lane-bridges/lemmas.md`. Existing m7, m9,
topology, UFC, B0 and G14 owners retain application and synthesis; no duplicate
full-family solvers are authorized. The local normalization sign is not a
complete m7 incidence bound, and a conditional orbit or rank-one consumer does
not supply its source budget or support. Preserve running frozen packets and
apply only independently accepted claims at their exact hypotheses.

Current W16 handoff: `research/coord-20260926/connector-global-bridges/`.
Before extending [3,1], [4,1,1], or cubic-root prefixes, read the exact
pending-review adapters and cubic proof in `delta-one-and-chart-adapters.md`.
The `W16_BRIDGES` capsules own these new reviews/transfers, not duplicate
full-family solvers; existing owners retain synthesis. A queue DONE task is
not a universal theorem: the older two-cubic review covers (h,k)=(2,5).
The new `two-cubic-all-weights-exclusion.md` supplies an all-weight candidate
with exact eliminants; review it before returning to `two-cubic-weight-system.md`.
Use `architecture-fallbacks.md` for the exhaustive selected-delta-one table,
source-quantified terminal contract, and exact curve-exactness fallbacks.
A failed proof reopens only its affected scope. Completion of a review job
is not acceptance; assembly must inspect its verdict and every hypothesis.

For global field transfers, `proofs.md` supplies a pending-review rational-slice
criterion and an unbounded Hamiltonian family. Prove the actual source-field
adapter before applying it. The existing covering `disjoint-defect-countercontrol`
owner should review its section 4 exact nodal countercontrol instead of launching
another blind search: it defeats disjointness alone, not the stronger plane or
smooth-A1-boundary hypotheses. Retire only the reviewed defeated scope. Preserve
running frozen packets and do not promote these author results without fresh review.

- **Compress the equations.** When several R/J/H rows survive, seek a recurrence,
  generating-function or differential identity, valuation/module obstruction,
  determinant, or endpoint argument controlling the whole finite array. Extend
  a prefix only to test a named discriminator or extract such a mechanism, not
  to report another passing row. Prove any uniform termination/support bound.
- **Synthesize across profiles.** For the surviving q=1 source profiles, compare
  root multiplicities, the common leading factor, G>=3, and both endpoints.
  Seek a shared obstruction with explicit exceptional cases. A common formula
  is not a common exclusion; do not import q=1 lower-row arguments into q>1.
- **Keep one actual source.** Couple the same P,Q coefficient arrays and all
  actual missing primes; identify and prove the source hypothesis absent from
  a control. Preserve polynomial termination, exact nonzero J, all membership
  rows and source/cover fields. Do not assume extra global constraints exist.
- **Use the q=2 structure.** In the reviewed B2/Danielewski chart, test whether
  the actual pair enters an already-excluded Poisson subclass. Prove that
  entrance with the explicit source/ring maps; the ring identification alone
  supplies neither subclass admission nor a new source obstruction.
- **Seek new infinity input.** For the global normalization consumer, seek an
  additional source-derived restriction on target-infinity poles/degrees or
  joint missing-prime image curves. Test it against the compatible norm/divisor
  ledgers; another scalar balance, trace or Fitting rewrite is not new input.
- **Reuse geometric consumers.** When an actual source line or distinguished
  curve appears, test a precise injectivity, degree-one or other automorphism
  criterion at its exact hypotheses. Do not transfer a one-line theorem to an
  arbitrary curve or retry the recorded resonant same-line injectivity no-go.
- **Stop exhausted mechanisms.** After two distinct tested versions, including
  a substantive repair, still yield only the known compatibility or a failed
  implication, record the scoped no-go or unresolved block and propose that
  mechanism's retirement to the controller. Do not declare the lane exhausted,
  self-reassign, or revive the same idea under new notation. Fresh independent
  review and controller promotion remain required.

At integration, use the existing result packet to state the uniform mechanism
obtained or the exact missing implication and next falsifier. Share relevant
cross-profile findings through the controller; add no separate status registry.

## Replenishment

Replenishment occurs on explicit request or when observed capacity cannot form
seven full bundles. Consume current results, retire exhausted mechanisms, add
new source-specific tests, and reassess the consumer leverage priors once.
Do not create per-lane quotas or 49 jobs per lane.

## Evidence

A runnable capsule names a concrete claim, consumer and falsifier. `narrowed`
means execute the new discriminator. A checker, finite search, model agreement,
or clean CI never promotes a theorem. A fresh reviewer reconstructs decisive
mathematics or returns the first bad bridge. Only the controller changes
authoritative status. Formulation sharpness L0-L5 is descriptive only and never
feeds scheduling.
