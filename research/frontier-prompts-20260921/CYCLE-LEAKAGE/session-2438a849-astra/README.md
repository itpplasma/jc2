# Cycle-leakage author handoff

Author: Astra, assigned by the Codex coordinator. 21 September 2026.
Mode: DISCOVER / REPAIR. No commit, push, authoritative edit, or self-review.

    LIVE SHA: 04b870fafef02b513a6ff5a4a7407f8ec513b4d5
    TARGET: some actual component-tube connector has epsilon_i<=r;
      immersed case: p_1 and p_2 lie on one retained component, for some i.
    STATUS: UNIVERSAL TARGET OPEN; bounded signed-incidence theorem AUTHOR-PROOF.
    NEW RESULT: failure forces 1+r=sum_Z a_Z c_Z, |c_Z|<=f_Z, with actual
      missing-prime indices and residue degrees. Thus exclusion of 1+r
      from that finite set proves the connector bound. Immersed: f_Z=1,
      r=0. This covers common gcd>1 and bounded-sum cases such as (2,5).
      Also corrects the inverse-matrix sign and the predecessor's linking
      quantifier: lk=1 means at least one failure, not both.
    FIRST OPEN IMPLICATION: prohibit both actual unit-divergence prime
      incidence graphs and the retained cross-linking matrix I_2 in one
      plane-source completion with its actual volume/infinity decoration.
    DOWNSTREAM CONSUMER: C/287--288 / C/300; still requires geometric
      generation or a no-common-fixed-sheet certificate in the CHOSEN frame.
    EXACT CONTROLS: six explicit blowups of P2 realize the undecorated I_2
      matrix in the actual source A2; a degree-three rational curve map and
      its reflected copy realize leakage with indices (2,3). Neither is
      a global finite Keller source. The missing hypotheses are listed.
    RESIDUAL CLASS: both bounded signed-sum conditions hold and are realized
      by actual incidences; immersed: both endpoint components differ,
      the cross pairing is I_2, and the two weighted graphs carry unit flow.
    FILES: proof.md; check_boundary_balance.py; this README.md.
    COMMITS: none; scratch evidence handed to the coordinator.
    REVIEW REQUEST: independently reconstruct the finite-curve source
      adapter, bounded multiplicities, connector existence, completion
      convention and sign, and every nonclaim about the two controls.

## Frozen review inputs

Exact base: `04b870fafef02b513a6ff5a4a7407f8ec513b4d5`.
The source assignment was inspected at `06e42a33`; none of the listed
mathematical dependencies or predecessor packets changed between those
commits. Shared dirty script edits and other workers' files were preserved.

Candidate SHA-256:

    proof.md
    a197aaade70b056a2b91c367250ef3596a42be399858a0d4c2c0a47d21f0bd76
    check_boundary_balance.py
    e20b1c46fd34788b54d809651e61da402b97c1b0f9f5fb758525f6f4d48c62ff

Review patch SHA-256:

    075e62989c1043022ec71b4a70cf2f663d149b60f20d857390c7b893815795f2

This is the concatenation, in the above order, of `git diff --no-index --
/dev/null <repo-relative-path>` for the two candidate files, executed from
the repository root. They were untracked, so the exact base plus this
two-file patch reproduces the mathematical review input. This handoff is
metadata outside that patch, not a hidden proof dependency.

## Actual verification

Command, executed from `/Users/ert/proj/jc2`:

    python3 research/frontier-prompts-20260921/CYCLE-LEAKAGE/session-2438a849-astra/check_boundary_balance.py

Result: exit zero, **163 assertions passed**, Python 3.14.6, SymPy 1.14.0.
The output says `PASS: author exact controls only`. Oracles are direct
affine intersections, explicit blowup transformations and exact rational
function fibres/derivatives. The arithmetic checks inspect cancellation,
bounded prime multiplicities, residue-degree bounds, and the `1+r` reserve.
These are not independent review of topology or a Keller-realization test.
No predecessor permutation scan was repeated. No full repository gate or
Lean run was performed for this worker-only author packet.

`proof_context.py --node C_20260921_FOREST_LOCAL_CORE_SOURCE_EULER --deps 1`
returned the intended forest, arbitrary-singularity-budget and reducible
unibranch-saturation nodes. It reported no unknown dependencies in the
index and explicitly warned that this is not dependency certification.
C/201--202, C/284--285, C/287--288, C/299--300 and their directly used
source proofs were separately read at their exact scopes.

Both predecessor README/target/result packets were read in full. Their
permutation and low-index receipts are not imported as mathematical
premises here; their raw numerical braid/cover computations have not been
independently reconstructed by this author. The scalar identity is
rederived from the source partition; the connectivity and corrected
linking claims are proved directly in `proof.md`.

BP21 was inspected after main advanced to `e1719c74`. Its exact overlap
identity is compatible with this packet, but supplies no new geometric
input for the unit-flow residual. Its unreviewed support programme is not
used as a proof premise.

## Source hashes

All paths starting `C/` below are relative to
`research/frontier-global-20260920/`. W3 and W4 denote the two predecessor
directories under `research/unblock-round-20260920/torsion/workers-20260921/`.

    C/201-actual-keller-source-interface.md
    1894446186b2eb2de07599a12f03140c36812f53e221f84ab314a8a125e409be
    C/202-luna-review-actual-keller-source.md
    ae6dd997fc7d5bbb31089c180ebe8ea44fa075c15ccb6de70f799d93dafb7236
    C/284-heavy-r1-tube-frame-repair.md
    0b8fd3a76e5f10bb5c67e5be6bcb7afd6270934c3f7b97477d3bfcddeadef2b7
    C/285-luna-review-heavy-r1-tube-frame-repair.md
    8b660150b97f41c134d3faba158238cc0a92088de52894d516062d6362848bc5
    C/287-intersecting-union-source-core-budget.md
    ec5748361dc1cc66558ca64043289bf564d46aa13a6c20b2f1565b91b468652f
    C/288-luna-review-intersecting-union-source-core-budget.md
    f4c1140baaa8bc2fdb2399a28952ac213934b7706a53c75d4dc14321559105a7
    C/299-luna-review-immersed-source-extension.md
    4425574b50598d5951f4529431087f9ece9b330e3ff9b6e191c1548aea179bb4
    C/300-luna-review-forest-local-core-source-euler.md
    0ac4f9f64f38858784c3efbd00e738bfe0764b9a3cae01a5a5f552b119365187
    C/immersed-source-extension-20260921.md
    d74d8cf2be6751ae8bb0208108bbdb21deb7e140a0bdeb9a13077fb172dc6573
    C/forest-local-core-source-euler-20260921.md
    bace602c578ce2d35788893056cd5ed50513f3450eb9f31c39322e3dba8a75de
    C/31-local-retention-and-source-euler.md
    426f1de9af3536a9cdb5ea81b90515ef72b4646d1503dcea19cd3b425bc6e5f0
    C/126-luna-review-t123-branch-separation.md
    6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065
    W3=RED-two-point-cycle/01-target-and-bridge.md
    b2f9dd815cdaa0d6f57abafa980eb698bbacec7245c8419a74f912d7c4079ca6
    W3=RED-two-point-cycle/02-result.md
    ed9da56902a805b337b4560a6f402337f48aacdaa6a040e339d3fd6716bc4c9b
    W4=RED-cycle-bridge-X/01-target-and-bridge.md
    ea256d74264b51f99b210f500d41e652c024003ced40006f11dbbdd310aaea1a
    W4=RED-cycle-bridge-X/02-result.md
    68a8c1e1481d906a9fcaed889455f15cae6c2934a9fce76be3548aca6990a77c

## Literature and evidence boundary

For orientation and possible stronger constraints, the author inspected
Borisov's primary [Stein-factorization paper](https://people.math.binghamton.edu/borisov/documents/papers/ampleramification.pdf),
notably Theorems 3.4--3.8, and the repository's
`T123/actual-gluing/04-canonical-ramification-slope-coupling.md`.
No Borisov theorem or whole-Seifert assertion is imported into the new
connector proof. Equations (11)--(13) are directly derived from the actual
intersection matrix, projection formula and adjunction. The proof needs
no speculative filling, no new source map, and no reinterpretation of
the predecessor's test-bed group. Novelty remains unresolved.

The math-frontier skill's falsification and source-contract discipline
led to preserving the universal target as open while isolating a stricter
source incidence residual. A fresh Luna review, requested above, is the
next step before any promotion of the author theorem or the repairs.
