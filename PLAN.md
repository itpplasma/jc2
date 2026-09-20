# JC2 live plan

Updated 20 September 2026 at `main@756903dd`. **Unrestricted JC2 is OPEN.**
This is the sole live strategy/task dashboard. `docs/proof-graph.yaml` records
evidence and dependencies; `docs/route-ledger.md` records dead ends, controls
and route history; `AGENTS.md` governs model routing. Fetch current `main` before acting. A newer mathematical discovery overrides this plan only after its scope and first unsupported implication are recorded.
## Full-scope objective
Either prove every `P,Q in C[x,y]` with `J(P,Q) in C*` is a polynomial
automorphism, including the inverse identities in `docs/target.md`, or exhibit
an explicit characteristic-zero polynomial Keller nonautomorphism with a
rigorous noninvertibility certificate.
## Coordinator verdict
The programme now has **three serious proof architectures**, plus the explicit
counterexample lane. None is complete.
Color convention:
- **GREEN** = independently reviewed and usable at its stated scope.
- **YELLOW** = viable route with substantial reviewed machinery, but at least
  one source-uniform or legal-descent bridge is still missing.
- **RED** = the first genuinely universal theorem still needed for that route.
Current programme-level estimate: **about 25%** (rough range **15--35%**),
planning metadata only. Move it sharply only when a red parent is removed.
Prior-art/novelty status is tracked separately in
`docs/state-of-art-and-novelty.md`: a green proof node may be classical or an
independent rederivation, and a candidate-original statement may still be open.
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
   The same-source generic-fiber identity adds `rank Pic^0(C(r))=N+n_inf-nu_P-1>=0` with Hurwitz data;
   The reviewed companion packets keep `mu-m_i`, own/cross corrections and Hurwitz terms source-labelled.
   **Prior-art boundary:** Friedland 1999, Cor. 5.2 already gives no nontrivial fixed class in `H^1`
   for the all-fibres-irreducible component and genus at least two; Chau 2012 rules out the irreducible
   constant-genus case. The repository genus-0/1 filter is an independent rederivation/consumer, not a novelty claim.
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
  a genuine source adapter and an infinity balance. The fixed-source native mate-pencil/cutoff interface and time-degree/missing-sheet budget now have independent scoped passes, but their source-uniform target nonvanishing bridge remains open.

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
- **High-genus/infinity consumer (cross-route, not yet a separate architecture):**
  any use of varying high-genus fibres, invariant cycles or vanishing cycles at
  infinity must begin beyond Friedland 1999, Chau 2012 and the general
  Siersma--Tibăr monodromy-at-infinity machinery. Promote it to a separate lane
  only after a genuinely new Keller/source bridge is identified.

Do not assemble a synthetic source by mixing compatible pieces from unrelated
control examples.
### D. Explicit counterexample lane — RED
Remain open to a characteristic-zero polynomial Keller nonautomorphism. A
candidate must satisfy `J in C*` globally in the original polynomial ring and
have a rigorous noninvertibility certificate. Localized/formal systems,
finite-jet solutions, row-system survivors and nonconstant-J maps are controls,
not counterexamples.
## Priority order
For frontier invention, prefer the first item that can remove a red parent:

1. **A0:** a universal Keller-specific trace/valuation contradiction.
2. **B0:** literal native RNS support closure or a legal first-generator /
   approximate-root descent.
3. **C0:** a one-source global gluing contradiction, especially source-labelled
   nonabelian monodromy or retained-ideal transition data.
4. A genuinely new invariant that bypasses A/B/C.
5. Counterexample construction if a real constant-J candidate emerges.

For execution/refinement work, highest-value yellow tasks are:

- literal `q=3`/`q=5` native residual-class/Hermite compatibility;
- the algebraic membership/descent status of the reviewed `H_+`;
- source-to-normalized-cell adapters for the submersion/polar-time route;
- retained symbolic-ideal base change and global section transitions;
- complete source-labelled filling/transport for nonabelian monodromy;
- characteristic-two residual profiles.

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
- reproving the M1 trace pole instead of consuming it.

A retired route may return only if the new argument changes the failed
hypothesis, supplies a new source adapter, or names a genuinely different
global consumer.
## Model routing
1. **Astra frontier machine:** invent on A0/B0/C0 or replace the architecture.
   Astra is not mainly a critic and does not need Luna failure before pursuing
   new proof architecture. It may rewrite this plan after a real discovery.
2. **Frontier Luna:** continuously build exact repository/literature/history
   context for Astra and clean-room models, explore viable derivations, run CAS,
   implement Astra ideas, and turn surviving ideas into frozen candidates.
3. **Pure Luna machine:** independently review load-bearing candidates, then
   execute yellow implementation tasks and sharpen exact handoffs.
4. **Local clean-room models:** supply heterogeneous mathematical ideas and
   literature leads on bounded self-contained subproblems. Luna reviews every
   output before it becomes repository evidence.

If a well-defined execution task repeatedly defeats serious Luna attempts on
both machines, freeze the exact dependency and escalate that execution task to
Astra. This restriction does **not** apply to new proof architecture: invention
is Astra's normal role.
## Success criterion for each cycle
Prefer, in order:
1. full-scope proof or explicit Keller counterexample;
2. a universal theorem that removes A0, B0 or C0;
3. a decisive mechanism with a finite verification path;
4. an exact failure criterion that kills a major route and identifies the next
   viable mechanism;
5. rigorous implementation/review that makes an existing yellow candidate
   usable.

More notes, larger degree searches, bounded eliminations or additional
compatible identities are not progress unless they change the final frontier.
