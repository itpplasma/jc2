# JC2 mathematical research workflow

Load this for substantial mathematical work, not routine Git-only operations.
AGENTS.md governs model routing; PLAN.md alone owns live tasks and priority.
This document supplies procedure, not another theorem inventory or dashboard.

## Progressive context

Inspect current main and the relevant PLAN item. Query
`python3 scripts/proof_context.py --frontier --deps 1` or exact graph nodes.
Read only the named notes, checkers, reviews and controls. Expand into the
route ledger and primary literature when the current implication requires it.
For a current PLAN red parent or yellow task, load the exact graph dependencies,
route-ledger controls and source notes named by that task. Historical package
labels are not live assignments. Where
`research/r30-general-polar-rules/uniform-bridge-guidance-20260919.md`
contains the same mathematical objects, it may be used as author guidance
pending review; do not interpret its proposed deductions or calibration checks
as promoted proofs. Preserve exact source hypotheses when borrowing an argument.

Canonical records: `docs/target.md`, `docs/proof-graph.yaml`,
`docs/route-ledger.md`, `docs/unorthodox-ideas.md`, `docs/literature.md`,
`docs/literature-statements.yaml`, and the current gate documentation in
`scripts/README.md`. Archived notes remain evidence, not current instructions.

## Assignments and mathematical output

Give each research agent one obligation, separate write scope and bounded
resources. Before reasoning, state:

    CLAIM: exact conclusion, hypotheses and quantifiers
    SOURCE: literal source family and relevant current revision
    INPUTS: proved, author-proof, conditional and open dependencies separately
    FIRST OPEN IMPLICATION: the step this assignment should establish
    CONTROLS: positive examples and known failures at their real hypotheses
    PREDICTION: what each computation outcome would imply
    CONSUMER: where a successful result is used beyond its own calculation
    EVIDENCE: written proof and/or exact certificate, with scope boundaries

Use DISCOVER, TEST, REPAIR, REVIEW and INTEGRATE as distinct activities.
At the first unsupported inference, expose it instead of adding a hidden
hypothesis. Return useful proved parts even if the proposed larger claim fails.
A standard theorem can supply an interface; a genuinely new native restriction
requires an independent consequence not already assumed in its input.

## Prior art, novelty and provenance

Proof status and novelty status are separate. A theorem can be fully proved here
and still be classical; conversely a candidate-original statement can remain
unproved. Use `docs/state-of-art-and-novelty.md` for the current comparison
boundary and never infer novelty from an independent derivation.

Before a result is described as candidate-original, new, or stronger than the
literature:

1. search `docs/literature.md` and `docs/literature-statements.yaml`;
2. search primary literature and current public arXiv/Zenodo/research records
   using the mathematical objects and hypotheses, not only repository names;
3. pin DOI/URL, exact version/date, theorem/page when available, and read depth;
4. compare hypotheses and conclusions explicitly and record whether the result
   is `CLASSICAL-IMPORTED`, `INDEPENDENT-REDERIVATION`,
   `CANDIDATE-ORIGINAL`, `COLLIDES-WITH-PRIOR-ART`, or
   `NOVELTY-UNRESOLVED`;
5. add a new bibliographic record to `docs/literature.md` in the same
   checkpoint that first relies on it, and add a reusable exact theorem to
   `docs/literature-statements.yaml` only at its actual read depth;
6. treat concurrent unreviewed public manuscripts as priority/prior-art
   evidence, not as imported proof, until independently audited.

For substantive machine-assisted work record enough provenance to reconstruct
authorship and verification: authoring model/route or external handoff when
material, source commit, output file, exact checker/receipt hashes, independent
reviewer and integration commit. Model output is not mathematical evidence by
itself. Copyright/provenance review under
`docs/external-source-and-copyright-policy.md` is separate from mathematical
review.

At publication time rerun the current-literature search, live dependency
review, exact certificate replay and copyright/provenance audit. Do not claim
that the repository's research-engineering workflow itself is novel without a
separate methodology comparison; other current programmes also use exact
certificates, persisted experiment histories and adversarial validation.

## Coordination and review

Luna Max handles coordination, research, exact computation, repairs and fresh
independent review. The author is never the sole reviewer. A reviewer may
repair a scoped error; substantive new mathematics needs another fresh pass.
Freeze exact source files/digests and give the reviewer the original equations,
not only the author's transformed system or script output.

The owner's live-set cross-model policy is separate: non-Luna reviews are
recorded as `cross_model_review:` and cover only the set computed by
`scripts/live_dependency_set.py`. They do not replace `review:`. Complete
coverage of the final dependency closure gates publication, not exploratory
author work or ongoing Lean formalization. Astra is not this reviewer.

Author proofs may be used conditionally while reviews proceed. If a base is
retracted, identify affected descendants and repair their application; do not
relabel valid conditional algebra as false. Keep the evidence classes
PROVED HERE, INDEPENDENT-PASS, AUTHOR-PROOF, EXACT-COMPUTATION-SCOPED,
QUOTED-CHECKED, CONDITIONAL, REFUTED and OPEN distinct.

## Uniformity and source fidelity

Always retain the original polynomial pair, support, chart maps, prefixes,
all zero/collision/rank strata, normalized branch indices and fiber values.
A local formal coordinate operation is not automatically a global polynomial
automorphism; an invertible jet matrix is not an obstruction; a finite limit
of Q does not fix its ramification order.

A proposed generalization should either give a parameter-uniform implication,
a useful source-level applicability bridge, or a control identifying why it
fails. A fixed-degree cell is a calibration unless a separate coverage theorem
says otherwise. Compare against the documented arbitrary-depth controls without
applying Keller-only hypotheses to non-Keller shadows.

Do not demand a particular number of independent constraints. One uniform
contradiction is enough. Do not substitute Noetherian stabilization or a generic
dimension count for the missing nonvanishing/capacity theorem.

## Computer algebra and verification

Mathematics is established by valid proof and checked applicability. Computer
algebra supplies exact calculations, not automatic certification of geometry.
The old delegated model assignments and the claim that CAS alone decides every
mathematical statement are superseded by AGENTS.md and this workflow.

Simplify first: linear variables, legitimate symmetries, low-degree pivots,
legal exact slices and dimension. Split vanishing leading coefficients before
inversion or specialization. Use resultants/subresultants or finite local
algebra norms where they reduce unnecessary branch expansions. Preserve
multiplicity when intersection length is the quantity being measured.

Distinguish packet reconstruction, solver completion and the mathematical
exclusion. A timeout is OPEN. No-real-root output is not complex emptiness.
A modular result needs characteristic-zero reconstruction and exact replay.
Test parser conventions, saturation/unit-ideal semantics and degree drops with
known controls. Serialize expanded, collected exact polynomials.

Prefer explicit identities `D^k=sum A_i E_i` or
`1=sum A_i E_i+B(zD-1)`. Record coefficient ring, denominators, variable order,
versions, commands and transitive code/data hashes. A certificate still needs a
proved source-to-equation bridge. Finite truncation requires a bound explaining
which coefficients or valuations it really determines.

Treat model-written code as an untrusted draft. A load-bearing checker is not
verified merely because it runs or reproduces its own expected output. Freeze
the original mathematical specification separately from the implementation;
have Luna inspect the specification-to-code map, replay positive and negative
controls plus deliberate mutations, and inspect exceptional branches, parser
semantics, saturation/localization conventions and degree drops. Prefer an
independently written second reference checker for the decisive quantity. If that is not
practical, a fresh Luna must deeply audit or rewrite the checker before its
output can become evidence. The model that proposed a script or certificate is
never its certifier.

## Invention, escalation and reallocation

### Full-pool discovery loop

Machine 1 owns the OpenCode launcher, local-LLM service health and persistent
queue. Local/free/compact routes are deliberately **low-trust breadth**. They
are mathematical mutation/fuzzing engines: their value is the rate at which
they produce useful countercontrols, checker blind spots, concrete survivor
families and genuinely different mechanisms, not the rate at which their
claimed proofs survive.

Do not ask every route the same broad question. Assign distinct A0/B0/C0/E
mechanism slots and explicit failure-test slots. Prefer these outputs, roughly
in this order:

1. an exact failure criterion for one proposed implication;
2. a new invariant with an explicit formula and a control where it changes;
3. a concrete source/family surviving named existing controls;
4. a reduction to a finite exact computation or certificate;
5. stress-test examples for an existing checker or proof lemma;
6. a mechanism imported from a different field with the exact missing theorem
   and source adapter stated.

A cheap route may also attempt a proof, but such prose is only a proposal to
mine for objects and lemmas; it is never a review PASS or proof evidence.
Require every compact packet to contain: exact new object, derivation, known
control verdict, first unsupported implication, easiest decisive Luna
falsification/check, and the retired mechanism it is not merely restating.

Luna triages each raw packet as `KILL`, `LOCAL`, `TESTABLE`, `PROMISING`
or `FRONTIER`. A `KILL` can still be valuable when it supplies an exact
reusable failure criterion or exposes a checker/proof scope hole. Only `PROMISING` and
`FRONTIER` packets enter an Astra dossier. Agreement among cheap models is
discovery information only; it never substitutes for reconstruction.

Machine 1 is the discovery engine: Astra depth plus local/free breadth plus
Luna selection, reconstruction and first review. Machine 2 is the closure
engine: a fresh Luna independently rebuilds only frozen candidates, checks
dependencies and controls, repairs or strengthens them, and returns either an
exact defect or a promotion-ready result. Raw fan-out responses never bypass
Machine 1 Luna triage.

Use proposer/certifier loops asymmetrically. Cheap models may generate
polynomials, valuations, candidate certificates, mutations, stress-test inputs or
draft code. Luna owns the independent mathematical verifier and certification.
For deterministic work, either Luna writes the checker from the frozen
specification or a fresh Luna deeply audits/rewrites model-drafted code and,
when practical, supplies a second independent verifier. Review the scripts in
depth as well as their outputs.

Queue review is asynchronous: each packet in `.state/review-queue.tsv` is a
review unit as soon as it appears; do not wait for `summary.tsv`. The
coordinator records route, commit and packet digest, classifies it, and hands
only `PROMISING`/`FRONTIER` packets (plus controls) to fresh Luna review.
Late or failed routes remain independent queue items and never block earlier
review.

Astra Max may be assigned directly to a PLAN red parent when the task is
mathematical invention, a new universal invariant, proof architecture or a
genuine pivot. No prior Luna failure is required for that role. For a bounded
execution/refinement task that should normally be within Luna's scope, escalate
only after materially different serious Luna approaches plus a repair cycle
fail on the same implication.

Give Astra a compact intervention packet: exact target, valid inputs, exact
controls, failed approaches when relevant, and the kind of new invariant or
architecture sought. A counterexample to the central strategy permits immediate
replanning. One timeout or parser error does not. Astra produces mathematics or
a pivot, never a review PASS and never an independent audit of its own result.
Every resulting claim returns to fresh Luna review and the normal evidence
policy. If no escalation tool is available, record that fact and work on other
useful tasks; do not invent a consultation or stall the whole programme.

## Main and checkpoint discipline

Coordinator-owned integration uses current main. Parallel agents work in
isolated scopes/worktrees; auxiliary branch convention is
`task/<slug>-<model>-<YYYYMMDD>`. Existing names are provenance.
Fetch before assignment and integration; preserve dirty work and concurrent
commits. Never reset another session or force-push.

Run targeted checks and `python3 scripts/gate.py` before substantive pushes,
using the documented freeze workflow only for genuine completed runs. Inspect
relevant live dependency coverage and unresolved warnings separately from the
exit code. Do not pretend a gate, reviewer or external tool ran when it did not.
For a tool-limited handoff, record the checks actually performed and the missing
replay explicitly; never turn missing execution into PASS.

Update PLAN, canonical graph and ledgers at mathematical checkpoints, not for
every small operation. For guidance-only changes, do not promote graph claims
or replace a review record. Keep exact outcomes and failure criteria in the
route ledger; PLAN remains the single live schedule. Reuse already merged work.

## Formal handoff

`../jc2-formal` may formalize author mathematics eagerly at its explicit scope;
neither research review queue blocks that work. No open theorem may enter Lean
as an axiom or hidden target premise. Provide original source maps, exact
coefficient rings, compact certificates and stated geometric assumptions.
A kernel-checked arithmetic consumer with a capacity hypothesis is not proof
that the actual curve has that capacity. Report source gaps back to research.
Reusable general mathematics belongs in the appropriate pinned library.

## Language

Use literal mathematical/software terms and preserve exact stable identifiers.
Prefer coordinator, research agent, independent review, reference checker,
residual class, open dependency and full-scope goal. Do not replace genuine
mathematics with euphemisms or rename historical files for stylistic reasons.
The convention is for clarity, not bypassing safeguards.
