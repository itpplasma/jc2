# JC2 mathematical research workflow

Use this for substantial research, not routine Git-only operations. `AGENTS.md` governs roles and `PLAN.md` alone assigns current work. This file is an execution method, not another proof graph, theorem inventory or orchestration project. The reasoning behind the 20 September revision is in `docs/strategy-review-20260920.md`.

## 1. One live task, one reusable source dossier

Resolve actual main and inspect the selected PLAN obligation, current owner, existing packet and review. Do not restart a running lane from an old prompt. Read its exact mathematical dependencies, relevant controls and source definitions. Use the context helper as an index, then check that it returned the intended IDs and did not omit dependencies. A helper's empty result is not evidence that no dependency exists.

Keep one compact dossier per mathematical obligation in the existing queue/worktree record: source revision, dependency file/blob IDs, source data, live conclusion, first gap, controls and owner. Share that dossier between discovery and review where appropriate. A clean-room proposer may omit the author's proof but must retain the exact problem and hypotheses. After main advances, compare changed paths/blobs and reread only affected dependencies. Expand deliberately into history or primary literature when the mechanism changes; do not perform a whole-repository audit every cycle.

Canonical references are `docs/target.md`, `docs/proof-graph.yaml`, `docs/route-ledger.md`, `docs/unorthodox-ideas.md`, the literature/novelty registries and `scripts/README.md`. Historical notes remain evidence at their stated scope, not live assignments. A missing graph entry, duplicate ID or omitted ancestor must be resolved or kept explicitly unknown before claiming closure.

## 2. Compact mathematical contract

Before significant work, freeze this information in the task record rather than repeating it in every response:

    CLAIM: exact implication, hypotheses and quantifiers
    SOURCE: literal rings, maps, coordinates and current revision
    INPUTS: established, author-proof, conditional and open separately
    DELTA: what this task adds beyond the existing theorem or control
    FIRST GAP: the one implication being attacked or replaced
    CONTROLS: closest valid positive/negative examples and their hypotheses
    OUTPUT: proof/certificate/candidate, file and consumer
    CHECK: decisive falsification/review test and bounded resources

A task may discover a stronger route or an exact counterexample to its preferred mechanism. Change the contract explicitly rather than hiding new premises. Distinguish DISCOVER, TEST, REPAIR, REVIEW and INTEGRATE. A failed proof can return a valid lemma or reusable control; an unsupported proof suffix must remain visible.

Before investing in a long derivation ask: is the next claim new, and does it distinguish something not already assumed? An equivalence with JC2 can define a useful endpoint, but proving another equivalence does not force that endpoint. Do not mistake a conditional consumer for a source construction method, a dimension count for surjectivity, a finite certificate test for an all-source existence theorem, or an ansatz theorem for universal coverage.

## 3. Source passport and transfer contract

Every cross-lane application must identify the SAME source object or exhibit the map relating the objects. Record only fields material to the task, but do not silently drop them:

- Original polynomial ring, target inclusion, common fraction fields and field degree; actual finite normalization and open immersion.
- Any source/target change with its inverse and transported Jacobian. Make initial generic choices before constructing objects that depend on them; state the excluded directions/values. Do not retain old RNS degrees after an unrelated target reduction.
- All retained/missing divisors, residue degrees and ramification, ordinary versus reflexive powers, boundary points and infinity. Separate the boundary component from its normalization and its coordinate ring.
- The exact module, filtration, derivation, trace and cohomology complex. State whether one is using the source-field trace, value-algebra trace, normal residue, tangential connection or another operation.
- Generic versus exceptional fibres; original source versus localized/formal model; actual source-cover monodromy versus boundary-value or mapping-class monodromy.

For a proposed link between lanes write `source object -> map -> target object -> conclusion`, including its kernel and the conditions lost or added. Similar names or formulas are not an adapter. Freeze a transfer before separately proving its source production and conditional consumption; neither agent may silently assume the other's open conclusion.

Check quantifiers explicitly. One stable vector need not make the full source image stable. A nonzero class in a subcomplex can vanish after enlarging the complex. A regular generic function can acquire finite special-value poles. More powers can give scalar multiples of one class rather than independent conditions. Keep all these distinctions in the mathematical statement, not only in a final disclaimer.

## 4. Discovery that generates information

Keep a small active portfolio of genuinely different mechanisms, including unrestricted invention and actual counterexample construction. Do not rigidly force all work into current lanes. Astra may directly invent a new architecture; no execution-failure ritual is required. Luna handles normal follow-through and bounded research, escalating routine work only after materially different serious attempts plus repair fail. Unexpected mathematics from any proposer is eligible for development, not automatically trusted.

Use the smallest decisive test before a large proof or solver run. A control with weaker hypotheses can disprove a claimed intermediate implication but cannot refute a theorem requiring hypotheses it lacks. Write which premise separates the control from an actual Keller source. Do not call a rational or localized J=1 example a polynomial counterexample.

After a mechanism passes initial tests, protect uninterrupted work on it. Do not replace depth with an endless fresh list of methods. At a genuine mathematical checkpoint either strengthen its source scope, extract a reusable result, change mechanism at the first exact failure, or park it with a precise reopening condition. Arbitrary timeouts and repeated known failure criteria are not advances.

Before enlarging a search, compare the exact proposed family with existing all-degree exclusions and prove that the parameter slice is legitimate. The q=3 calibration is not the admissible minimal-counterexample sector. An empty slice does not prove an empty full system; arbitrary-depth compatible jets do not provide one terminating polynomial pair.

## 5. Low-trust breadth with review-capacity limits

Machine 1 owns `/usr/bin/opencode`, local service health and the existing `/home/ert/code/prompts/scripts/opencode-math-queue.sh`. Use the configured provider buckets and isolated bare envelopes for non-hosted routes; keep credentials owner-only and out of prompts/Git. `opencode-math-fanout.sh` remains available for bounded experiments. Preserve the configured local and cloud pool; route availability, balances and context limits are verified from actual configuration/completions, not inferred from a dated provider list.

Current synchronized support phase: the Machine 2 checkout does not invoke
the local/free/cloud pool or Astra. It handles only support and independent
review on the active B0 and C lanes with Luna Max; Sol Max is reserved for a
difficult-proof escalation. Machine 1 may use its explicitly assigned frontier
routes and must pull the resulting checkpoints before integration.

Assign distinct mechanism or failure-test slots. Suitable outputs are a concrete invariant with a formula, a source/family surviving named controls, an exact failure criterion, a finite reduction/candidate certificate, stress-test inputs, or a different-field theorem with its missing source adapter identified. A proposed proof is allowed, but it is an untrusted candidate to mine for mathematics—not a review PASS. Do not turn the entire pool into generic critics or prohibit positive invention.

Every packet states one main new object, derivation, control result, first gap and cheapest decisive stronger-model check. Preserve the raw proposal and subsequent correction separately. A model's own claim to have run a script is not an execution receipt unless the actual command/artifact is independently available.

Luna gives each raw packet a triage disposition: `KILL`, `LOCAL`, `TESTABLE`, `PROMISING` or `FRONTIER`. Deduplicate known mechanisms and failures before costly reconstruction. Only `PROMISING`/`FRONTIER` survivors enter an Astra dossier or a frozen Machine 2 proof task. Every packet must be checked before reliance, but a duplicate need not receive a full new proof audit. A rejected proposal earns value only when it adds a new reusable control, resolves a real uncertainty, or exposes a verification defect.

Consume `.state/review-queue.tsv` as packets arrive; do not wait for all routes or `summary.tsv`. Do not launch more indistinguishable work merely because an endpoint is idle. When arrivals exceed review capacity, pause redundant slots or redirect them to data-only input generation for already-specified checked tests. Maintain diversity of mechanisms and model families, not a target count of busy providers.

Use the existing queue, not a new telemetry system, to record:

    source pin | exact claim/mechanism | origin route | developer | reviewer
    verdict | retained artifact/control | changed scope | measured cost, if known

Do not fabricate timings. Judge batches by new useful mathematics per review/execution effort, with systematic/random baselines for finite searches. Multiple endpoints serving one model are sampling capacity, not independent families. An external handoff is not automatically local/free; distinguish originating suggestion, corrected theorem author and reviewer. Aggregate agreement counts do not establish a model-specific contribution.

## 6. Independent proof review, including applicability

Machine 1 Luna reconstructs and tests promising work. Machine 2 uses a fresh Luna to independently rebuild, strengthen and finalize frozen candidates with their dependencies; it is not another broad discovery manager. The author never supplies its own independent review. Astra invents/replans; its mathematical outputs return to independent review rather than being labelled audits of itself.

Freeze exact source, proof and checker/data blobs. Give the reviewer the original problem and equations, not only transformed equations or output. The review must separately answer:

1. Is the theorem correct with exactly its stated hypotheses, including exceptional cases?
2. Does the actual intended source satisfy those hypotheses, and is the imported result read at that scope?
3. Does any computation implement the specified mathematics, and is the certificate independently checkable?
4. What is the first unresolved ancestor or application, and which downstream claims depend on it?

Use a short verdict identifying valid statements, repairs, failed applications and remaining dependencies. A `PASS-WITH-SCOPE` plus `FAIL` for an application is legitimate; do not collapse them into a blanket PASS or blanket retraction. A reviewer may repair a scoped error, but substantive new mathematics introduced by repair needs another fresh pass.

Reuse a review when proof, hypotheses and required dependencies are unchanged. A new source application, changed mathematical premise or repaired core step needs review even if the filename is unchanged. Prioritize shared load-bearing ancestors and new source adapters, not every historical leaf. A leaf review cannot close an unreviewed ancestor.

Keep evidence classes `AUTHOR-PROOF`, `INDEPENDENT-PASS`, `EXACT-COMPUTATION-SCOPED`, `QUOTED-CHECKED`, `CONDITIONAL`, `REFUTED` and `OPEN` distinct; preserve existing more specific labels. Record effective route status from both proof and applicability dependencies. Author proofs can support explicitly conditional exploration while reviews run. If a premise fails, repair affected applications without declaring valid conditional algebra false.

## 7. A deterministic verifier is itself a mathematical artifact

Cheap models may propose inputs, certificates or code; they cannot certify them. Luna owns the specification and implementation/reconstruction. A fresh reviewer must inspect load-bearing code in depth. Prefer an independently written second verifier using a different characterization; if impractical, deeply audit or rewrite the checker from the frozen mathematical specification. Two implementations sharing the same missing premise are not independent mathematical coverage.

Separate the work into four checkable artifacts: the source-to-equations derivation, the exact finite specification, the executable/certificate, and the interpretation of its output. A solver can settle its input system without proving that the input represents the source theorem.

Check all degree drops and denominators before inversion/saturation, preserve multiplicities, and handle collisions, axes, zero coefficients and non-generic strata. A finite truncation needs a theorem bounding what it determines. Prefer elimination of linear variables, lawful symmetries, resultants/subresultants or finite local algebra when they simplify the actual question.

Use exact arithmetic for decisive identities. Serialize canonical polynomials, coefficient fields, variable order, localization/saturation conventions, versions and transitive code/data hashes. Prefer certificates such as `D^k=sum A_i E_i` or `1=sum A_i E_i+B(zD-1)` with direct independent replay. Modular computations need characteristic-zero reconstruction and verification; numerical evidence is exploratory.

Replay positive, negative and deliberate mutation controls. Include implementation failure regimes, not just the curated cases the code already handles: shape-position assumptions, parser differences, missing branches, trace conventions and wrong multiplicities. Invalid input, timeout, solver error and no-real-root output are not complex emptiness. Nontermination is not a failure criterion. A script that runs or reproduces its own expected values has not thereby been certified.

A claimed universal result from finite experiments requires a coverage/termination theorem. Conversely, one exact valid counterexample can refute a universal intermediate claim at its stated scope. Record actual command, output, environment and artifact digest; do not turn an ephemeral or copied upstream receipt into a new execution claim.

## 8. Literature, novelty and attribution

Search the existing literature registries before importing a theorem or claiming originality. Use primary sources and current public records for the exact objects and hypotheses, not only JC2 keywords. Read the actual theorem and load-bearing conditions; an abstract is a lead, not an imported proof. Record author, DOI/URL, version/date, theorem/page, read depth and the source-to-instance adapter. Record failed access honestly.

Update `docs/literature.md` and `docs/literature-statements.yaml` when authorized, or supply an integration entry in a scoped packet. Compare with prior results and use `CLASSICAL-IMPORTED`, `INDEPENDENT-REDERIVATION`, `CANDIDATE-ORIGINAL`, `COLLIDES-WITH-PRIOR-ART` or `NOVELTY-UNRESOLVED` appropriately. A valid theorem can be classical; a novel idea can be unproved. Concurrent unreviewed manuscripts are priority evidence, not certified premises.

Preserve authoring route/external handoff, source pin, subsequent developer, checker author, reviewer and integration commit when known. Unknown attribution stays unknown. Copyright/provenance under `docs/external-source-and-copyright-policy.md` is separate from mathematical validity. At publication repeat the current literature, copyright and final dependency audits; do not burden every unchanged bounded replay with an exhaustive novelty search.

## 9. Main synchronization and completion

Coordinator integrates; parallel workers use isolated worktrees/branches or explicitly assigned non-overlapping API write scopes. Before assignments, substantive checkpoints, writes and final reporting, resolve actual main and compare the selected dependencies. Reread modified shared files before replacing them. Use fresh content SHAs/latest parents, reconcile conflicts, and preserve concurrent changes. Never reset another session or force-push.

Commit meaningful intermediate packets regularly. Verify returned commits and remotely read the written content. A contents-API commit updates remote main but is not a claimed local `git push`. Do not invent commits or successful tests. Run targeted checks and `python3 scripts/gate.py` when available; inspect live coverage and unresolved warnings, not only the exit code. In a tool-limited session, state exactly which checks did not run and do not promote evidence on that basis.

At mathematical checkpoints replace completed or invalid PLAN assignments, preserve controls and record the new first implication. Avoid several competing dashboards and endless append-only summaries. General guidance/strategy edits do not promote mathematical statuses. No forecast percentage is an evidence metric.

`../jc2-formal` may formalize scoped author mathematics eagerly. Supply original maps, exact rings, certificates and explicit hypotheses; no open source adapter may enter as an axiom or hidden target premise. The owner's separate `cross_model_review:` covers the actual final live dependency closure and gates publication; it never replaces standard `review:` and is not assigned to the cheap proposal pool.

The final check is universal source coverage plus all four polynomial inverse identities, or an independently verified exact characteristic-zero polynomial Keller counterexample and noninvertibility certificate. A rational/formal inverse, finite computation, reviewed conditional suffix or completed task queue is not the final result. Report useful partial results and their exact boundary without promising an unsupported future completion.
