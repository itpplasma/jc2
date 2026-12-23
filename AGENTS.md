# JC2: discover the proof, preserve the evidence

Two-dimensional Jacobian conjecture over $\mathbb{C}$ (affine algebraic geometry).

## Purpose

Academic research in pure mathematics at Graz University of Technology
(Christopher Albert, Maximilian Philipp). The question is the Jacobian
conjecture in two variables (MSC 14R15): is a polynomial map
$F:\mathbb C^2\to\mathbb C^2$ with constant nonzero Jacobian determinant
invertible? The work produces written proofs, exact computer-algebra
certificates (Sage, Singular, GAP) and, after an audited proof, a Lean
formalization and a journal paper. The repository is public under CC BY 4.0
(text) and Apache-2.0 (code).

Several working words have a purely mathematical meaning here:

| Word | Meaning |
| --- | --- |
| attack | an attempted proof of one step |
| oracle | an independent computation that checks a certificate |
| falsifier | a search for a counterexample to a claim |
| adversarial review | a referee-style check that looks for the first wrong step |
| key-form | a normal form of a polynomial |
| injection, bypass | an injective map; a proof step that avoids a lemma |
| payload | the data of a proof certificate |

The goal is `docs/target.md`, not completion of a preselected route. Keep the
original source, quantified hypotheses and correctness requirements fixed.
Choose mathematical representations as soon as needed and as late as possible.
An existing route, favorite, lane or software model does not own the theorem.

## Start with the current question

Read `PLAN.md`, then the selected question from
`python3 scripts/proof_context.py job ID`. Read only its relevant evidence and
`docs/agent/mathematical-contract.md` sections. Before claiming any
restriction, search `docs/restriction-library.md` and both proof graphs (live
and `git show c63b7036:docs/proof-graph.yaml`). Search the existing idea
reservoir with `python3 scripts/proof_context.py ideas 'terms'`; ideas are not
accepted facts.
A missing route or consumer ID does not prohibit an exploratory calculation.

Before a long proof or fan-out, state the FIRST unproved implication, audit
redundant hypotheses and information lost, retrieve the nearest failure, and run
the cheapest relevant falsifier. Stop an exactly refuted arrow immediately.
Bank an automatic identity/detector; park a repeated unsupported bridge unless
there is concrete new input. Reopening needs a changed premise or inference,
not more machinery. See `docs/agent/rules.md` and `docs/early-rejection-20261005.md`.
Parking is not a theorem that a difficult idea or JC2 is hopeless.

**Win gate.** Forward progress must do at least one of: complete the target;
construct an exact counterexample; prove a new unconditional restriction that
strictly removes a nonempty class of hypothetical noninvertible Keller sources;
or decisively refute a serious proposed bridge. A new criterion of the form
`X => inverse`, a detector, a conditional suffix, or a new representation does
not count as progress unless the same packet also proves new Keller input forcing
`X` on a smaller surviving counterexample class. Prefer statements about an
actual missing prime or another unavoidable feature of every hypothetical
counterexample. Test claimed necessary conditions on unrestricted-degree genuine
automorphisms before investing in them.


**Publication gate.** Do not turn a correct consumer/detector into a new packet
or successor task unless it shrinks the surviving Keller counterexample class or
decisively falsifies a serious bridge. Keep at most one unsupported producer in
an active proof attempt. State BEFORE/AFTER surviving profiles, and use explicit
polynomial source automorphisms to minimize avoidable missing-prime pole data
before treating a profile as real. See docs/agent/rules.md.

**Full-conjunction gate.** Keep the whole source S=C[x,y], both polynomial
outputs, the SAME constant Jacobian, and the actual full normalization together.
At a missing prime do not silently assume e>1. A non-Keller sharp host must be
met by a new step using precisely its absent Keller hypothesis. A unit matrix
determinant and its differentiated cancellations may just be the volume
identity; all four entries being polynomials in the same x,y cannot be dropped.
Stop at the first missing producer, not after polishing its conditional suffix.
See the full-conjunction and local-coupling tests in `docs/agent/rules.md`.

Do not turn Gaussian energy, raw polynomial frames, Rees algebras, or any other
fresh representation into the next mandatory architecture. Scalar invariants
and equivalent formulations are allowed when an actual argument gives leverage;
coefficient-level notation alone is not extra source information. One good
lemma does not automatically authorize its natural successor or a larger team.

`docs/discovery-queue.json` owns current work, not mathematical truth.
`docs/proof-graph.yaml` owns recorded claims, scopes, reviews and candidate logic;
its `metadata.archive` locates older evidence. A candidate edge is neither a
proof nor a prerequisite for admitting a new question. Historical lane queues
are retrieval libraries, not active schedulers. Use `legacy-job ID` to read them.

Make one useful increment: a construction, exact test, proof, disproof, narrower
question, or clearly located obstruction. State what was learned and what did
not follow. Search for earlier attempts before repeating them. No automatic
case expansion, quota filling, mandatory paradigm change or new framework.

Methods: `docs/agent/rules.md`. Research rationale and historical mechanisms:
`docs/research-programme.md` and `docs/breakthrough-methods-20261004.md`.
Historical strategy notes remain evidence of past choices, not current mandates.

## Workflow, memory and repository split

Workflow and roles follow the `math-frontier` skill (pinned in `PLAN.md`): a
whole-proof candidate here first, audited at the end, then Lean in `jc2-formal`
(published on Palomar when it passes), then the paper, then aligning paper and
Lean. `PLAN.md` holds only the current state (at most 150 lines) and history
stays in git. Query the proof graph, restriction library, parked bridges and
idea inbox with `~/code/prompts/skills/math-frontier/scripts/frontier.py ideas
QUERY` or `dup FILE` instead of reading them whole. No Lean and no manuscript
in this repository.

## Truth, review and execution

An experiment can be shared before its theorem is accepted. A decisive claim
needs independent reconstruction at frozen hypotheses and the actual source
adapter. Tests, model agreement, a completed job and CI do not accept a theorem.
Hypothetical premises must remain visible in conditional work.

The current controller owns strategy, shared state and promotion. Sol remains
the default mathematical worker/reviewer profile; preserve historical model
provenance. Independent review means a fresh reviewer, not author self-review.
Team size follows the question and observed capacity, not fixed seven-worker
bundles. Dispatch only proposes work; it launches nothing and reserves nothing.
Without fresh runtime/ownership observation it returns no assignments.

Children and reviewers never push. Leads write only their explicitly owned
experiment/package. Refresh and reconcile main before publication. Never reset,
clean, force-push or overwrite another worker. Preserve `CLAUDE.md` as the
symlink to this file. Follow `docs/agent/repo-safety.md`.

## Resource restrictions remain in force

The acluster/scluster A/B/C campaigns remain stopped. Collect existing results
only; do not restart, resume, requeue, submit dependents or run merge/resume
solvers without a separate explicit user instruction.

Any separately authorized cluster job needs positive memory and CPU reservations,
at least one CPU per 8 GiB, per-process limits and an aggregate process-tree
watchdog with working budget at most 90% of reservation. Fail closed if these
cannot be enforced. An OOM, timeout or infrastructure failure is not emptiness.
Use the existing hpc-algebra resource guard; see
`research/coord-20260922/hpc-algebra/RESOURCE_INCIDENT_20261001.md`. Never put
large checkpoints in Git or deserialize them on login nodes.