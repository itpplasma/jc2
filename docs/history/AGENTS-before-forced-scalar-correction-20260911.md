# JC2 project map and research rules

This repository studies the immutable target in
[docs/target.md](docs/target.md): original unrestricted JC2 over \(\mathbb C\),
with all four polynomial inverse identities, or an exact genuine plane Keller
counterexample. The live dashboard is [PLAN.md](PLAN.md). It is the
authoritative source for claim status and the current path forward.

The target remains **OPEN**. Every new paper argument is an author proof until
an explicitly independent review record says otherwise. A finite calculation,
formal inverse, localized inverse, conditional criterion, or normalized-tail
certificate is not the terminal result.

## How to work in this repository

1. Read [PLAN.md](PLAN.md), [docs/target.md](docs/target.md), and the relevant
   node in [docs/proof-graph.yaml](docs/proof-graph.yaml) before extending a
   route. Preserve the first unsupported implication when a route fails.
2. Refresh origin/main before every remote write. Use ordinary fast-forward
   pulls and pushes, stage explicit paths, preserve concurrent work, and verify
   the resulting remote commit. Never force-push.
3. Keep PROVED HERE, QUOTED AND CHECKED, CONDITIONAL, REFUTED, and OPEN
   separate. Self-replay and symbolic checkers are not independent review. Do
   not claim historical novelty without the comparison recorded in
   research/general-pq-carry-20260911/LITERATURE.md.
4. For the actual JC2 extension use one finite normalization of the actual
   Keller field extension, retain every boundary component and residue degree,
   and distinguish geometric field degree from polynomial degree. Formal or
   localized inverses require exact polynomial descent. Cyclicity, finite
   length, and same-divisor certificates do not imply degree one.
5. Every dimension-independent positive proposal must survive the smooth/free
   three-variable control in docs/control-normalization.md. No formalization
   project is started before the paper producer is complete.
6. External papers and repositories may be read and cited, but unlicensed code,
   proof prose, comments, tests, figures, or documentation must not be copied.
   Follow docs/external-source-and-copyright-policy.md and record exact source,
   revision, license, and scope when reuse is licensed.

## Core proof map

The paper-level consumer and its exact boundary are in docs/proof.md. It proves
algebraic independence, etaleness, polynomial descent S intersect K equals R,
the finite normalization, and the conditional fact that pole-free lifted
coordinate derivations would force degree one and therefore all four inverse
identities. It does not prove that the lifted derivations preserve the
normalization.

docs/proof-graph.yaml is the dependency graph. The main nodes are:

- finite normalization and suffix consumer: docs/proof.md;
- entire-boundary carrier and point budget:
  docs/finite-boundary-carrier.md and docs/normalization-boundary-budget.md;
- endpoint and ramification controls:
  docs/zero-correction-cyclic-germs.md,
  docs/simple-ramification-and-replicated-budget.md, and
  docs/ramification-controls-normalization-singularities.md;
- unramified and monodromy refinements:
  docs/unramified-boundary-refinement.md,
  docs/uniform-small-support-monodromy.md, and
  docs/projective-and-holomorph-exclusion.md;
- generic-fiber producer and its exact remaining gap:
  docs/generic-fiber-mordell-weil.md;
- conductor, same-normalization infinity, and operator routes:
  docs/conductor-companion-intersection.md,
  docs/same-normalization-infinity-balance.md, and
  docs/keller-lift-and-operator-boundary.md.

The unresolved producer is a simultaneous restriction on the actual retained
normalization boundary. Canonical degree, a positive canonical boundary,
conductor length, scalar winding, or an auxiliary surface do not supply it by
themselves. The exact failed inferences are collected in
docs/paper-producer-obstructions.md.

## Current mathematical route: universal p,q blocks

The reader map is research/general-pq-carry-20260911/README.md; the provenance
and prior-art boundary are PROVENANCE.md and LITERATURE.md in that directory.

The normalized approximate-root setting is

    A = D^p + L D + E,       deg(D)=beta, deg(L)=s<beta,
    S = sum_r a_r A^(r/p).

The repository has exact author proofs and replay checks for:

- the universal block rule k=(p-1)i+pj-r and F_p=-(L/p)F_1:
  research/general-pq-carry-20260911/proof.md;
- one generating function for all blocks and weighted Euler relation:
  research/general-pq-carry-20260911/generating-function.md;
- differential and mixed ladder identities:
  research/general-pq-carry-20260911/differential-chain.md and
  research/general-pq-carry-20260911/ladder-operator.md;
- Euclidean quotient/Hankel defect recursion:
  research/general-pq-carry-20260911/quotient-hankel.md;
- the safe actual-Laurent order lower bound:
  research/general-pq-carry-20260911/order-lower-bound.md.

The retired leading-degree proxy is preserved as a refutation control in
research/general-pq-carry-20260911/actual-first-orders.md and
check_actual_orders.py. Negative powers of nonmonomial D can contribute earlier
Laurent terms than their leading t-degree predicts.

The current paper frontier is the p=6,q=9 next-remainder problem in
research/next-69-remainder-20260911/. At (beta,s)=(9,7), the quotient state
reduces to Pi,N,Q plus the new remainder R3=LN-DQ; the seventh tail equation
forces an extra degree drop. This is an author-proof producer, not yet an
unrestricted JC2 result. The beta=11, degree-20 boundary is one quotient level
farther and remains OPEN.

## What has been tried and what survived

| Route | Current verdict | Record |
|---|---|---|
| Actual finite normalization, polynomial descent, boundary carrier | Valid consumer and structural inputs; producer still missing | docs/proof.md, docs/proof-graph.yaml |
| General block generating function, differential chain, ladder, Hankel chain | Exact author identities; best current p,q-independent structure | research/general-pq-carry-20260911/ |
| p=6,q=9 polynomial-part and source-descent exclusions | Valid at stated remainder ranges; not universal | research/polynomial-part-carry-20260910/ and research/second-polynomial-quotient-20260910/ |
| p=6,q=9 next remainder R3 | OPEN but structurally sharper | research/next-69-remainder-20260911/ |
| Massive finite-field block search | Completed; 4,089,600 samples, 1,704 verified artifacts, exactly two modular survivors | research/general-pq-carry-20260911/search/massive-README.md |
| Exact replay of massive survivors | The two records pass the searched rows but fail the full tail at order 25: \([t^{-25}]S=-7/384\); no source-descent branch remains | search/massive-survivor-report.md |
| Two-ended resultant integer squeeze | Repaired inequality still too weak; not a proof mechanism | PLAN.md and historical two-ended packet |
| Coefficient-cover cyclicity as geometric monodromy | Refuted; coefficient, source-root, and Keller covers differ | PLAN.md and residual globalization history |
| Fixed row-minor restoration | Fixed template fails; degree-adapted low-remainder obstruction survives only in its stated family | research/row-template-restoration-20260910/ |
| Leading-degree first-tail proxy | Refuted by exact Laurent countercontrol | research/general-pq-carry-20260911/actual-first-orders.md |
| CX counterexample property-mining | Closed/dead | research/cx-20260910/ |
| Hilbert/Groebner experiment | Closed/dead or vacuous in selected excluded sectors | docs/history/ |
| Binary-form/family coincidence geometry | Useful controls, no universal counterexample producer | research/two-line-compatibility-20260910/ |
| Resonance regularity, raw subresultants, coefficient ring alone | Insufficient at the first missing bridge | research/resonance-regularity-reformulation-20260910/ and PLAN.md |

The historical dashboard snapshots in docs/history/ preserve closed lanes and
their first failed inferences. Do not retry a closed lane without a new theorem
or an exact falsifier.

## Cluster campaigns: why and how

The cluster runs are for conjecture mining, not proof. They stress the complete
constant-Magnus tail matrix over prime 1009, expose exceptional rank/order
strata, and supply enough exact order data to interpolate a p,q-independent
syzygy. They are valuable because the full order vectors are retained with
deterministic seeds; they are not valuable as characteristic-zero exclusions
by themselves.

The completed massive launch is recorded in
research/general-pq-carry-20260911/search/massive-launch.json:

- scluster job 2617935, 852 tasks;
- acluster job 21750374, 852 tasks;
- 32 workers on 32 CPUs, 64 GB, eight-hour scheduler limit;
- 2,400 samples per task, 4,089,600 samples total;
- gzip-compressed raw JSON with SHA-256 sidecar receipts.

The run uses the shared bounded runner at
research/cx-20260910/two-ended-falsify/counterexample-attack/massive-specialized/wave3/batch/batch.py.
The reproducible local tools are:

    python3 research/general-pq-carry-20260911/search/make_massive_manifest.py
    python3 research/general-pq-carry-20260911/search/submit_massive.py
    ssh ert@scluster.tugraz.at squeue -u ert
    ssh ert@acluster.tugraz.at squeue -u ert
    python3 research/general-pq-carry-20260911/search/aggregate_stream.py
    python3 research/general-pq-carry-20260911/search/merge_stream.py

aggregate_stream.py reads every compressed artifact and retains bounded
column/rank/order histograms plus a streaming digest of every order vector.
Raw results remain at
/home/ert/jc2-runs/20260911-general-pq-massive/results on the two cluster
hosts; the repository commits the manifest, launch receipt, reducers, merged
summary, and exact survivor replay, not multi-gigabyte raw artifacts.
repair_receipts.py is available for older output sets.

The massive result is now integrated in
research/general-pq-carry-20260911/search/massive-summary-20260911.json:
all 1,704 artifacts are valid. Exactly two samples were modularly consistent;
both are the same beta=3 sparse family. The exact replay is run with
uv run --with sympy python search/replay_massive_survivor.py. The replay
checks the searched rows and then probes orders 1 through 40; each record has
its first omitted nonzero coefficient at order 25, \(-7/384\). They are
truncated-tail controls, so no source-descent or genuine Keller-map analysis
is required for them.

## Formalization, proof map, overview, and Palomar plan

No jc2-formal checkout is currently a dependency of this paper repository. The
available formal reference is the pinned external HC4/Formal source in
external/hc4-formal-source/, whose own rules and release contract are
external/hc4-formal-source/AGENTS.md and
external/hc4-formal-source/release/PALOMAR.md. It explicitly keeps Palomar
human-gated and does not claim a submitted solution.

The update sequence toward a future Palomar move is:

1. Finish and independently review a paper-level unrestricted producer. Until
   then, do not add a Solution.lean, formal theorem, or Palomar metadata.
2. Freeze the paper theorem and exact source commit. Update
   docs/proof-graph.yaml with theorem nodes, hypotheses, controls, review
   status, and the exact first gap; update docs/proof.md and the root overview
   (to be created as docs/overview.md when the theorem stabilizes) so they agree
   with PLAN.
3. Prepare a separate itpplasma/jc2-formal checkout from its pinned base.
   Re-express only the proved theorem and adapters in Lean, with no research
   conjectures or hidden axioms. Record the source revision, imports, and
   checker commands in that repository's map.
4. Add the exact Palomar Challenge theorem, a distinct Solution.lean,
   comparator.json, and formalization.yaml only after the formal statement is
   reviewed. Run the official validator, pinned Comparator, lean4export,
   NanoDa, and Landrun workflow from a fresh public clone.
5. Human reviewers control authorship, originality, registration, and release.
   The paper proof map, root overview, PLAN, and formal repository must all
   point to the same frozen theorem and commit before any Palomar submission.

## Integration rule

One controller owns the dashboard, provenance, integration, and promotion.
Workers and cluster jobs return evidence; they do not promote claims. Preserve
all coefficient-zero strata, actual source maps, marked data, endpoints,
boundary components, and residue degrees. Continue only with a new identity,
forced composition, justified descent obstruction, full scalar classification,
or exact falsifier. If a computation merely renames the residual sector, keep
it as evidence and leave the mathematical status OPEN in PLAN.md.
