# State of the art, novelty and provenance

Snapshot: 22 September 2026. This file records prior-art boundaries and
publication/provenance policy. It is **not** a proof-status dashboard:
`PLAN.md` remains authoritative for live mathematical status.

## Bottom line

Unrestricted JC2 over (mathbf C) remains open. This repository currently
contains several independently reviewed scoped theorems and exact
source-specific identities for which this audit found no identical statement in
the checked literature, but it contains **no result that should presently be
advertised as a proof of a new unrestricted case of JC2** beyond its stated
hypotheses.

"Not found in this audit" is not a novelty proof. Until a paper-level prior-art
search is complete, repository results are described as **candidate-original at
their exact scope**, not "new" without qualification.

## Classical/current boundary that must not be claimed as ours

- **Irreducible-fibre reduction.** Kaliman, *On the Jacobian conjecture*,
  Proc. AMS 117 (1993), 45--51,
  https://doi.org/10.1090/S0002-9939-1993-1106179-7.
  After a polynomial target change the plane problem may be reduced to a
  component whose fibres are irreducible.
- **High-genus lower bound and invariant cycles.** Friedland, *Monodromy,
  differential equations and the Jacobian conjecture*, Ann. Polon. Math. 72
  (1999), 219--249, https://doi.org/10.4064/ap-72-3-219-249.
  Corollary 5.2 says that for a NONINVERTIBLE plane Keller map whose fibres
  of the selected component are irreducible, monodromy on (H^1) has no nontrivial fixed
  element and the compactified regular fibre has genus at least two. Friedland
  explicitly credits earlier genus bounds to Razar, Heitmann and Le--Weber.
  His definition of "Jacobian pair" includes noninvertibility (pp.220,242).
  The reviewed elliptic-one-polar adapter proves all fibres irreducible and
  therefore supplies this classical consumer; no new elliptic exclusion is
  claimed. Reducible-fibre rational two-/three-polar classes need a separate
  applicability comparison.
- **Simple-polynomial criterion.** Nguyen Van Chau, *Plane Jacobian conjecture
  for simple polynomials*, Ann. Polon. Math. 93 (2008), 247--251,
  https://doi.org/10.4064/ap93-3-5.
- **Constant-genus irreducible fibres.** Nguyen Van Chau, *A note on the plane
  Jacobian conjecture*, Ann. Polon. Math. 105 (2012), 13--19,
  https://doi.org/10.4064/ap105-1-2. Every polynomial
  (P:mathbf C^2	omathbf C) with irreducible fibres of the same genus is a
  coordinate. Thus a counterexample in Kaliman coordinates must exhibit
  nonconstant fibre topology; this is prior art, not a new Lane-D theorem.
- **Monodromy/singularities at infinity.** Siersma--Tibăr, *Singularities at
  Infinity and their Vanishing Cycles, II. Monodromy*, PRIMS 36 (2000),
  659--679, https://doi.org/10.2977/PRIMS/1195139641, develops global polar and
  monodromy machinery for atypical values including infinity. A high-genus
  route is new only if it proves a Keller-specific implication beyond these
  general interfaces and Friedland's invariant-cycle results.

## Exact-bridge comparison, 22 September 2026

The [canonical route audit](literature.md#route-specific-citation-audit-22-september-2026)
now records rational-fibre, resultant, differential-operator, collision,
pseudo-plane and topology-at-infinity precedents. These broad programmes are
classical. Némethi–Sigray's full hypothesis is every fibre connected; the
current elliptic-one-polar source adapter meets it. Dubouloz–Palka's cover
with k=r=2 is isomorphic to the exact F surface, but its etale self-maps do
not supply the required map to the plane. Jelonek's usable v3 is pinned
separately from the withdrawn later claims.

Five exact formulations remain NOVELTY-UNRESOLVED: the W16 same-source
literal-integrality/retained-reciprocal chain; the three-mate-polar unit-ideal
residue triad; the degree-six marked reflection/non-lift chain; the
whole-plane collision coboundary obstruction; and the target-ring-linear
de Rham projection consumer. This is not a priority claim, and several of
these chains still lack their universal producer. In particular, absence of
an identical statement in this bounded search is not evidence of novelty.

Primary full-text access remains incomplete for Formanek, Yu, Stein and
three historical rational-fibre originals. Their canonical entries state
that limit. No remembered or abstract-only theorem closes a proof obligation.

## Current public plane frontier checked in this audit

These records are tracked for priority/state-of-art comparison; an external
preprint is not a repository proof input until its exact statement and
applicability are independently audited.

- Guccione--Guccione--Horruitiner--Valqui,
  *Increasing the degree of a possible counterexample ... from 100 to 108*,
  arXiv:2204.14178, https://arxiv.org/abs/2204.14178. It leaves only
  ((72,108)) and its transpose below 125 and raises the stated bound to 108.
- Thuy Nguyen, *Some classes satisfying the 2-dimensional Jacobian conjecture
  and a proof of the complex conjecture until degree 104*, Quaestiones
  Mathematicae 48 (2025), 1291--1305,
  https://doi.org/10.2989/16073606.2025.2482655. This is a peer-reviewed
  published degree-104 result; it does not supersede the stronger 108 preprint
  bound.
- Felipe Santibañez-Leal, *A planar program ... at the (72,108) frontier*,
  Zenodo v0.32 (1 Aug 2026), https://zenodo.org/records/21740213. The record
  explicitly leaves residual sections, the complete ((72,108)) case and JC2
  open. Track exact versions: this is an evolving preprint/research record.
- SuperMindAI, *Four Manuscripts on the Plane Jacobian Conjecture* (3 Aug
  2026), https://github.com/SuperMindAI/Jacobian-Conjecture and
  https://supermindai.github.io/Jacobian-Conjecture/. The collection states
  that JC2 remains open and claims bounded/conditional results, including a
  degree-at-least-125 theorem. This is concurrent unreviewed work for our
  purposes. Before importing any theorem, freeze the exact revision, inspect
  the manuscript/certificates, and perform an independent applicability review.

## Repository results that may be beyond the checked literature

The following are **candidate-original scoped formulations/syntheses**. No
historical novelty is asserted merely because the proof is repository-derived.

1. **M1 finite-normalizer coordinate-trace detector:** the exact
   retained/missing height-one formulation linking a missing branch to a pole
   in a lower coordinate power trace, together with its converse consumer.
2. **Same-source Picard/boundary identity:** the exact
   [
     operatorname{rank}operatorname{Pic}^0(overline X_eta)(mathbf C(r))
       = N+n_infty-
u_P-1
   ]
   packaging for the literal polynomial source and its retained boundary.
   The ingredients are classical divisor/unit/Picard theory and are compatible
   with Shioda--Tate-type accounting; this audit found no identical published
   formula in the checked JC2 sources.
3. **Retained-companion Hurwitz bookkeeping:** the source-labelled
   (mu-m_i) retained degree, own- versus cross-branch corrections and
   finite/infinity separation used by packets 188/189. The ingredients are
   classical base change, tame Hurwitz and quoted Suzuki bounds; the particular
   same-source JC2 packaging is candidate-original.
4. **Embedded zero-row obstruction** for
   (mathbf C[t,xA(t),yB(t)]): a scoped Poisson/Jacobian obstruction. Treat
   it as candidate-original only at the exact algebra stated in the reviewed
   packet.
5. **RNS terminal/contact/Hermite/Poisson packets:** several exact scoped
   recurrence and finite-determinacy lemmas appear more specialized than the
   classical approximate-root/Newton-polygon literature. Their novelty status
   remains unresolved until comparison with Moh, Heitmann, GGV/GGHV and related
   Newton-Puiseux literature is complete.
6. **Actual-source Stein-trace exclusion:** the reviewed H1--H2 smooth
   one-prime coprime R1 sector is converted, using its marked source cap, into
   a specific negative torus-knot trace with its inherited Chern evaluation.
   The Heegaard--Floer trace inequality and torus-knot tau calculation are
   established literature; only the source-to-trace adapter is project-specific.
   Its novelty remains unresolved pending a focused comparison with complex
   surface fillings and knot-trace applications in the Jacobian literature.
7. **Two-prime link-trace exclusion:** the reviewed extension constructs the
   full two-handle matrix, primitive Chern vector and embedded adjunction
   spheres from one simultaneous actual-source cap. The adjunction theorem is
   classical; the simultaneous source adapter is project-specific. Its
   novelty remains unresolved, and no claim extends beyond the exact smooth
   two-prime residue-one coprime contract.

The smooth-companion rigidity filter is currently an author corollary of
reviewed Hurwitz/Suzuki inputs; even after review it should be described as a
derived scoped result unless a separate novelty audit establishes otherwise.

## Methodology: strong, but do not claim uniqueness

Our research engineering deliberately separates:

- live strategy (`PLAN.md`);
- dependency/evidence graph (`docs/proof-graph.yaml`);
- failed routes and falsifiers (`docs/route-ledger.md`);
- human-readable bibliography (`docs/literature.md`);
- machine-readable imported theorem registry with read depth
  (`docs/literature-statements.yaml`);
- exact checkers/receipts and frozen hashes;
- authoring, independent Luna review and cross-model review;
- clean-room handling of external unlicensed material
  (`docs/external-source-and-copyright-policy.md`);
- formalization handoff without importing open premises as axioms.

This is a strong reproducibility/provenance stack, but similar 2026 programmes
also use exact arithmetic, append-only experiment histories, truth/scope
boundaries and adversarial validation. In particular CAOS_RESEARCH documents
an experiment-history/adversarial-validation workflow
(https://github.com/fsantibanezleal/CAOS_RESEARCH), and the SuperMind archive
separates general proofs from bounded exact certificates. Do not claim
methodological novelty without a separate comparison.

## Novelty/provenance labels

Proof status and novelty status are orthogonal. Use one of:

- `CLASSICAL-IMPORTED`: theorem belongs to prior literature.
- `INDEPENDENT-REDERIVATION`: repository proves a known result independently.
- `CANDIDATE-ORIGINAL`: no exact collision found in the recorded search.
- `COLLIDES-WITH-PRIOR-ART`: same or stronger result found in prior work.
- `NOVELTY-UNRESOLVED`: literature comparison incomplete.

Every paper-facing theorem should record both a proof/evidence class and one of
these novelty labels.

## Publication / priority gate

Before calling a result new or submitting it:

1. search `docs/literature.md` and `docs/literature-statements.yaml`;
2. search primary literature plus current arXiv/Zenodo/concurrent public
   research using the theorem's mathematical objects, not only our terminology;
3. freeze URLs/DOIs, version/date and exact theorem locations;
4. compare hypotheses and conclusions line by line and record collisions or
   strict differences;
5. record model/session/commit/checker/reviewer provenance for substantive
   machine-assisted contributions;
6. run the repository mathematical review/gate and the copyright/provenance
   audit separately;
7. never infer novelty from an independent proof, a new notation, or a failed
   keyword search.

This file should be updated whenever a live theorem acquires a materially
different prior-art status.

<!-- JC2-CRITICAL-REVIEW-20260920:docs/state-of-art-and-novelty.md -->
## Critical-review source checks — 20 September 2026

Chau, *A remark on Vitushkin’s covering* (1999), Theorem 1.1 already excludes
an entire nonproper locus homeomorphic to C, including a cusp. No uniform
cusp exclusion should be advertised as new. Orevkov (1987), Lemma 4.2 and
Corollary 4.3 already give an arbitrary-degree local-degree Euler budget in
the specified compactification; degree-three specialization comes later.
A comparison with E2 requires the e versus ef/tangential-ramification dictionary.

Kallstrom's liftable-derivation theorem is classical. The source-specific
complete-missing-locus, e=1 and ordinary-fractional-product adapter is a
separate claim, not a newly invented general lifting theorem. All new author
derivations in the response packet remain NOVELTY-UNRESOLVED and pending
independent review. Correctness, applicability, novelty and execution must not
share one status. No new unrestricted JC2 sector closure is claimed.

Primary read depths and exact limitations are recorded in the accompanying
literature-statements entries. The uploaded critique's 25-item bibliography
was not exhaustively reverified by this session, and an identifier match is
not a theorem import.
<!-- END JC2-CRITICAL-REVIEW-20260920 -->

## OpenAI math source screen, 2026-10-07

The pinned collection screen found no manuscript claiming classical JC2. Two independently reconstructed project packets decisively reject specified polar-unit and Hamiltonian-quotient bridges. They exclude no full Keller counterexample class. External mechanisms are attributed, formalization scopes are separated and no global novelty claim is made.

See [the source and method audit](openai-math-methods-20261007.md), the statement
ledger and `literature-provenance-crosswalk-20260915.yaml`.

## Full OpenAI content mining and mathematical interfaces

The [corpus report](openai-math-corpus-mining-20261007.md) records all-content
matching against the declared JC2 snapshots. Five exact interfaces in the
[ingredient note](openai-math-ingredients-20261007.md) passed independent
reconstruction. The determinant valuation abstraction and confluent Hermite
interpolation are project derivations from attributed mechanisms; no global
novelty is asserted. Rational-system multiplicity, weighted multiplicity and
formal section counts retain their external provenance. Further source matches
and automatic candidates have separate reading/acceptance status. No new
Keller exclusion or completed proof follows from this intake.

## Scoped checkpoint, 7 October 2026

The independently reviewed [nonproper degree budget](../research/experiments/source-first/nonproper-degree-field-budget-20261007/result.md)
excludes hypothetical counterexample profiles with `mu>d-1-r*tau*ceil(3/tau)`.
Its inputs are norm divisor accounting, the full literal polynomial Keller source,
and Chau's 2004 parametrization theorem with covering degree retained. This is
a scoped combination of classical ingredients; priority has not been researched.
It neither proves unrestricted JC2 nor accepts the sibling pending Euler formula.

The separately reviewed [target-infinity source gap](../research/experiments/source-first/target-infinity-source-gap-20261007/result.md)
strengthens the common-frame conclusion to `d>=2mu+5`, and retains the number
and degree ratios of the nonproper components in its sharper bound. Its new
source adapter and equality-case argument have frozen independent reconstruction.
This is a scoped restriction on hypothetical profiles, with priority unresolved;
strict mixed-cancellation profiles and unrestricted JC2 remain open.

The independently reviewed [mixed cofactor cost](../research/experiments/source-first/mixed-cofactor-polynomial-cost-20261007/result.md)
removes weighted-top profile classes by a new positive-sum mixed adapter to
the project Euler/cofactor mechanism. Its fixed ordinary coefficient degree
is an actual necessary source condition. It is not a uniform degree cutoff,
a complete mixed-sign classification or a JC2 proof; priority is unresolved.

The reviewed [balanced affine-prime exclusion](../research/experiments/source-first/balanced-missing-prime-exclusion-20261007/result.md)
removes equal opposite coordinate valuations without a residue-variation or
ramification assumption. Its weight-zero rational row has an impossible
simple residue after the new pole-order comparison. The separate negative-sum
rational control refutes a broader pole-removal inference, with no Keller
source constructed. Unequal mixed cases and full JC2 remain open; priority
has not been researched.
