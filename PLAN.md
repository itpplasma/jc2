# JC2 live plan
Updated 20 September 2026; integrated through `main@f0a8951f`, preserving concurrent RNS and smooth-companion work. **Unrestricted JC2 is OPEN.**
This is the sole live strategy/task dashboard. `docs/proof-graph.yaml` records
evidence and dependencies; `docs/route-ledger.md` records dead ends, controls
and route history; `AGENTS.md` governs model routing. Fetch current `main` before acting. A newer mathematical discovery overrides this plan only after its scope and first unsupported implication are recorded.
## Full-scope objective
Either prove every `P,Q in C[x,y]` with `J(P,Q) in C*` is a polynomial
automorphism, including the inverse identities in `docs/target.md`, or exhibit
an explicit characteristic-zero polynomial Keller nonautomorphism with a
rigorous noninvertibility certificate.
## Coordinator verdict
The programme has three established proof architectures, the user-requested
**D-HG high-genus/infinity experiment**, and the explicit counterexample lane.
None is complete. D-HG does not rename the historical D counterexample lane.
Color convention:
- **GREEN** = independently reviewed and usable at its stated scope.
- **YELLOW** = viable route with substantial machinery, but a source-uniform
  or legal-descent bridge is missing. New author results remain unreviewed.
- **RED** = the first genuinely universal theorem still needed for that route.
Current programme-level estimate: **about 25%** (rough range **15--35%**),
planning metadata only. Move it sharply only when a red parent is removed.
Prior-art/novelty is tracked in `docs/state-of-art-and-novelty.md`; green nodes
may be classical rederivations and candidate-original statements may remain open.
## Secure foundations
1. **GREEN — actual nonproper-source setup.** Reviewed reductions supply the
   finite normalizer/source record, retained and missing divisors, and an actual
   missing endpoint over a finite target value. Every final argument must attach
   to one literal polynomial source.
2. **GREEN — M1 trace dichotomy.** For `N>=2`, a missing branch forces a pole in
   a lower coordinate power trace; conversely, regular lower traces mean no
   missing height-one branch. Do not reprove existence of a trace pole. The live
   problem is the Keller-specific incompatibility of that pole with `J=1`.
3. **GREEN — native mixed-sign pruning.** Reviewed TR-Keller packets exclude
   nonresonant support minima, nonconstant residues, contracted
   constant-residue lines, and the `W>=0` slice with nonzero weighted initial
   Jacobian. The surviving native classes are common-power/resonant cancellation,
   `W<0` cancellation, positive-degree constant residue, and genuinely
   both-polar valuations. Highest weighted forms alone do **not** exclude the
   both-polar class; an exact control refutes that shortcut.
4. **GREEN — R24 final-stage machinery at scoped hypotheses.** The transverse
   recurrence, ramification/residual-class dichotomy, simple-root resonance,
   one-step resonance increment, multiple-root filters and deep-jet exclusion
   have independent passes.
   `ell>=2` is excluded in the reduced local residual-class model. The primitive
   `(1,2)`, even-`u`, maximal-span squarefree sector also has an independently
   reviewed polynomial approximate-root assembly through the required rows
   (`660/660` exact replay). What is not proved is the source-uniform native
   support contradiction or a legal descent. The all-face saturation control
   now has an independent pass as an explicit non-Keller family with a finite
   critical algebra; it does not transfer to arbitrary RNS sources.
5. **GREEN — substantial global source restrictions.** Retained-sheet coverage,
   class/norm identities, Euler budgets, source-labelled local monodromy,
   retained ideals, trace/codifferent modules and boundary profiles are real
   inputs. Abelian monodromy is completely excluded; nilpotent monodromy or a
   subnormal source stabilizer forces degree one. Several ramified nodal and
   odd-characteristic affine sectors are also excluded at their reviewed scope.
   The R28 native polar-torsion decomposition and supplied-time annihilator
   criterion also have an independent scoped pass; they still require a
   source-specific rational time and nonzero distinguished class.
   The R28 generic-time dichotomy and the face-root residue filter likewise
   pass at their stated hypotheses; the latter is a documented silent
   observable, not a closure of the remaining infinity places or de-Rham class.
   The R28 all-order native variational gauge now has an independent scoped
   pass; it rectifies finite jets after a mate is assumed but does not imply
   complete flow, polynomial inversion or a new source obstruction.
   The same-source generic-fiber identity adds `rank Pic^0(C(r))=N+n_inf-nu_P-1>=0` with Hurwitz data.
   The reviewed companion packets keep `mu-m_i`, own/cross corrections and Hurwitz terms source-labelled.
   **Prior-art boundary:** the irreducible-fiber genus reduction and monodromy restrictions are classical
   (Kaliman/Friedland), and Chau 2012 handles irreducible constant-genus fibers. Apply genus-at-least-two
   only on the hypothetical NONINVERTIBLE reduced branch: a coordinate polynomial has genus zero.
   The repository genus-0/1 filter is an independent rederivation/consumer, not a novelty claim.
   The all-branches smooth-companion filter forces retained components to degree one and excludes endpoints there.
   The candidate-original frontier is same-source Picard/companion/Hurwitz coupling and a source-uniform
   contradiction in genus>=2; genus 1 is excluded under imported irreducible-fiber reduction and genus 0 forces `N=0`.
6. **GREEN — important negative controls.** Finite-depth Keller jets,
   source-faithful non-Keller normalizers, anonymous cover data, local
   power-sum cancellation, and fixed-`(P,B)` repair can imitate the desired
   structure without proving JC2; the final step needs a Keller-specific
   source-global invariant. Recent both-polar/contact/RNS/embedded-row audits
   remain scoped controls and remove no red parent.
## Viable proof tracks
### A. Native Keller / trace endgame — YELLOW, red parent A0
**Red parent A0:** prove that an actual Keller source cannot support the M1
lower-trace pole, equivalently exclude every surviving missing valuation by a
Keller-specific global argument.
Live subroutes:
- **A1 native valuation closure:** consume the full Keller identity through the
  common-power/resonant cancellation chain, `W<0`, and both-polar classes.
  Do not use a highest-layer-only argument. The resonant compiler control now
  has an independent scoped pass, but its canonical-source/no-pole adapter is
  not source-uniform.
- **A2 monic-key route:** the all-tail Kummer/monic-key theorem excludes
  coprime low-index positive-pole cases. What remains is a genuinely
  Keller-specific construction of those hypotheses, or a replacement
  obstruction. Source/normalizer data alone do not force them.
- **A3 trace/retained-ideal route:** combine source multiplication,
  trace/codifferent data, symbolic retained ideals and compactification/global
  information. Smooth-divisor local exactness by itself cannot exclude a pure
  trace pole. The filtered-codifferent/exponential-charge candidate was audited
  in `research/r30-general-polar-rules/frontier-trace-lattice-20260920/01-filtered-codifferent-author.md`:
  finite-DVR codifferent identities survive, but the proposed source-to-normalization contraction fails: Keller derivations preserve `B`, not the
  finite normalization automatically. Do not reopen that inference without
  a genuine source adapter and an infinity balance. The fixed-source native mate-pencil/cutoff interface and time-degree/missing-sheet budget now have independent scoped passes, but their source-uniform target nonvanishing bridge remains open. The reviewed A0 dilation-torsion candidate supplies an unbounded connection tower under smooth-pencil hypotheses, but no closure; see `frontier-a0-dilation-torsion-20260920/`.
A universal theorem ruling out all missing valuations is much more valuable
than further casework.
### B. Proper-power / RNS endgame — YELLOW, red parent B0
**Red parent B0:** turn the reviewed final-stage/RNS structure into either a
literal native support contradiction or a legal polynomial descent.
Three viable mechanisms are currently distinct:
- **B1 native residual-class/Hermite chain.** Close surviving `q=3`, `ell=0,1`
  passports, then `q=5` as needed. Degree-dependent last-row/Hermite is
  allowed; fixed-depth is insufficient because arbitrary-depth shadows survive.
  New contact/Hermite controls and the simple-branch Bezout bound leave native support/degree and infinity-component adapters open.
- **B2 approximate-root/descent.** In the strongest squarefree sector an actual
  polynomial approximate root `H_+` exists. The missing theorem is
  `H_+ in C[P,Q]`, an alternative legal first-generator change, or another
  algebraic invariant that makes the degree drop Keller-preserving.
- **B2a saturated-seed obstruction (scoped).** If the full native recurrence
  can be adapted to one transverse seed after inverting powers of the monomial
  center, the independently reviewed Poisson-content lemma rules out a
  constant Jacobian. The exact two-seed control shows that this adapter is not
  automatic: later tied rows can introduce a new transverse generator. See
  `frontier-rns-saturated-seed-20260920/` and
  `frontier-rns-generator-graph-20260920/`.
  The independently reviewed Hamiltonian image sieve adds the necessary
  condition `1-J(U,V)\in J(H,B)` and explicit low/resonant coefficient
  annihilators, but does not supply the missing legal peel; see
  `frontier-rns-e-cokernel-sieve-20260920/`.
  The center-preserving Hamiltonian-flow/division descent is now refuted with
  an exact polynomial-orbit and saturation control; see
  `frontier-rns-center-flow-20260920/`.
- **B3 submersion-coupled / polar-time route.** The complete smallest `q=3`
  cell has strong projective-polar and repeated-root restrictions. Surviving
  critical-free sources should be consumed by the R28 rational-time,
  Newton-edge and vertical-polar/de-Rham obstructions. The source-to-normalized
  packet bridge must remain explicit.
The reviewed fixed-`(P,B)` correction only recovers the original mate up to
target shear and is **not** a descent.
### C. One-source global gluing / monodromy endgame — YELLOW, red parent C0
**Red parent C0:** show that all locally legal retained/missing records cannot
coexist on one polynomial source `A^2` with `J=1`.

The most viable consumers are:

- **C1 retained symbolic ideal / section obstruction:** upgrade the local
  two-section and branch-separated identities to a global selector/transition
  contradiction.
- **C2 source-labelled monodromy/filling:** abelian and nilpotent/subnormal
  cases are already dead. The cyclic-complement ramified-sheet obstruction is
  now isolated and reviewed at the nodal-cubic calibration; analyze the
  remaining nonnilpotent/nonaffine monodromy using the actual transported
  retained words and infinity relations, not anonymous cover data.
- **C3 affine characteristic-two residual:** the reviewed affine route is
  reduced to narrow boundary profiles; exclude or realize those profiles on a
  complete polynomial Keller source, including rank-zero/`e>=3` and infinity
  strata.
- **C4 compare two evaluations of one object:** retained ideal, trace,
  discriminant, period, norm or filling class should be computed once from
  source polynomiality and once from boundary transport until the values are
  incompatible.
- **High-genus/infinity connection:** the user-requested D-HG experiment below
  supplies an explicit jet class rather than assuming a global invariant cycle
  or a compactified lift. Classical genus/monodromy statements remain inputs,
  not new theorems and not automatic source bridges.

Do not assemble a synthetic source by mixing compatible pieces from unrelated
control examples.
### D-HG. High-genus / infinity experiment — YELLOW work, RED source bridges
The package is `research/r30-general-polar-rules/path-d-high-genus-20260920/`.
Read `01-logarithmic-lift-obstruction.md`, `02-value-motion-and-controls.md`,
and `03-terminal-consumer-and-handoff.md`; the executable is `dhg_exact.py`.
These are **AUTHOR-PROOF / author-executed controls**, not independent passes.

The new exact object is `o_log=[j]` in the cokernel of the complete evaluation
map `L(E) -> direct_sum O_b/(z_b^e_b)`, with `E` the actual pole divisor of Q
and `j=(d alpha_b/dr)` at every finite omitted point. Note 01 proves the
conditional equivalence with a boundary-preserving generic horizontal lift;
in genus>=2 the lift is unique if it exists. A certified matrix gives either
an exact solution or a dual obstruction witness. Basis/boundary completeness
and original-source provenance are geometric inputs, not inferred by code.

The full sufficient chain and its gaps are:

    actual reduced Keller plane
      -> RED DHG-GENERIC: force the distinguished FULL jet class to vanish
      -> AUTHOR D-HG1: unique generic logarithmic lift
      -> RED DHG-SPECIAL: extend over EVERY finite exceptional base value
           on a proper model of the SAME original source
      -> AUTHOR conditional local-flow consumer: constant genus
      -> CLASSICAL Chau: coordinate P
      -> polynomial inverse, with the original target change reversed.

The two all-odd-degree hyperelliptic controls are mandatory: `y^2=q^n+q+r`
has nonzero full obstruction, whereas `y^2=q^n+r` has a generic lift with an
unavoidable `1/r` pole. Both are localized etale sources, not polynomial Keller
counterexamples. Polynomial-in-Q interpolation is only a subtest unless
`L(E)=span{1,Q}` is proved. Vanishing cycles alone do not force a common fixed
class; the symplectic transvection control explicitly defeats that shortcut.

**Review and execution order, without serializing discovery:** fresh Luna
REV1 checks the semilinear jet theorem and source hypotheses; REV2 can in
parallel reconstruct the controls/bases and replay the code; REV3 checks the
special-value consumer and exact literature hypotheses. Then integrate graph,
checker registration and genuine gate receipts at their actual statuses.
Author tests do not replace any of these reviews. The full private-repository
gate was not run by this frontier session; no frozen or independent PASS is
claimed. Canonical graph registration remains a coordinator task.

**Parallel discovery:** keep DHG-GENERIC and DHG-SPECIAL as separate frontier
invention tasks; let Luna develop complete source/basis/jet records and local
models propose independent mechanisms from self-contained problem statements.
Retain optional actual-fibration monodromy research, but never confuse it with
finite-sheet monodromy of F. Preserve the two existing Goal Mode prompts,
A/B/C work, the counterexample lane and current owners. The handoff specifies
obligations; it does not claim workers were launched or consulted.
### D. Explicit counterexample lane — RED (historical label retained)
Remain open to a characteristic-zero polynomial Keller nonautomorphism. A
candidate must satisfy `J in C*` globally in the original polynomial ring and
have a rigorous noninvertibility certificate. Localized/formal systems,
finite-jet solutions, row-system survivors and nonconstant-J maps are controls,
not counterexamples.
## Priority order
For frontier invention, prefer an item that can remove a red parent:

1. **A0:** a universal Keller-specific trace/valuation contradiction.
2. **B0:** literal native RNS support closure or a legal first-generator /
   approximate-root descent.
3. **C0:** a one-source global gluing contradiction, especially source-labelled
   nonabelian monodromy or retained-ideal transition data.
4. **D-HG:** develop the requested generic jet-class and special-value extension
   bridges in parallel with A/B/C, or replace them with a stronger invariant.
5. Counterexample construction if a real constant-J candidate emerges.

For execution/refinement work, highest-value yellow tasks are:

- literal `q=3`/`q=5` native residual-class/Hermite compatibility;
- the algebraic membership/descent status of the reviewed `H_+`;
- source-to-normalized-cell adapters for the submersion/polar-time route;
- retained symbolic-ideal base change and global section transitions;
- complete source-labelled filling/transport for nonabelian monodromy;
- characteristic-two residual profiles;
- D-HG independent reviews, complete source-to-jet records, and tracked
  parameter denominators, following its three-step review order.

## Dead routes that must not be reopened unchanged
- both-polar exclusion from highest weighted forms alone;
- fixed-`(P,B)` RNS repair/descent inside `C[P,B]`;
- forcing coprime/low-index monic-key hypotheses from source-normalizer data
  without a Keller-specific input;
- beta/residue-only closure that cannot see the missing factor;
- any fixed finite-depth Jacobian-one jet argument as a global proof;
- independently maximizing branchwise/local budgets across one source;
- anonymous monodromy/cover models detached from the actual polynomial source;
- row-system/local-algebra survivors presented as Keller counterexamples;
- reproving the M1 trace pole instead of consuming it;
- D-HG: commuting affine lifts imply compactified logarithmic lifts;
- D-HG: generic logarithmic lifting implies regularity at every finite value;
- D-HG: local vanishing-cycle transvections force a common invariant vector.

A retired route may return only if the new argument changes the failed
hypothesis, supplies a new source adapter, or names a genuinely different
global consumer.
## Model routing
1. **Astra frontier machine:** invent on A0/B0/C0/D-HG or replace the architecture.
   Astra is not mainly a critic and does not need Luna failure before pursuing
   new proof architecture. It may rewrite this plan after a real discovery.
2. **Frontier Luna:** continuously build exact repository/literature/history
   context for Astra and clean-room models, explore viable derivations, run CAS,
   implement Astra ideas, and turn surviving ideas into frozen candidates.
3. **Pure Luna machine:** independently review load-bearing candidates, then
   execute yellow implementation tasks and sharpen exact handoffs. Independent
   reviews may run concurrently with explicitly conditional discovery.
4. **Local clean-room models:** supply heterogeneous mathematical ideas and
   literature leads on bounded self-contained subproblems. Give them the
   underlying problem, not Astra/Luna results as an independent-audit assignment.
   Luna reviews every output before it becomes repository evidence.

Escalate an execution task only after repeated Luna failure; new proof
architecture is Astra's normal role. Keep the existing publication cross-model
policy separate from discovery, and never use Astra as its own referee.
## Cycle success
Prefer, in order:
1. full-scope proof or explicit Keller counterexample;
2. a universal theorem that removes A0, B0, C0 or completes D-HG's source chain;
3. a decisive mechanism with a finite verification path;
4. an exact failure criterion that kills a major route and identifies the next
   viable mechanism;
5. rigorous implementation/review that makes an existing yellow candidate
   usable.

More notes, degree searches, bounded eliminations, or compatible identities count only when they change the final frontier.
