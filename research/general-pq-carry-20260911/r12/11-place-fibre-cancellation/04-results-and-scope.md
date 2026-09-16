# R12-11 execution, provenance and exact remaining obligation

2026-09-16. Author: GPT-6 Astra Pro.
Own branch: worker/r12-11-place-fibre-cancellation-20260916.
Base main: 4e547206fa4cb54efb3dbe521851959da1bd8575, re-fetched unchanged before publication of this checkpoint.

## Published proofs

01 proves actual correction descent to the original generic fibre, the effective finite-different pullback after chart ramification subtraction, its exact global degree, and the degree-one consumer. It includes explicit proofs of generic connectedness and all four polynomial inverse identities once generic degree one is reached.

02 proves the discriminant-ideal theorem over arbitrary Q-algebras, retaining nilpotents, and independently reconstructs the equivalence between zero finite different and a finite full-rank derivation-stable lattice. Its incompatible local normalization row is explicitly CONDITIONAL on producing that stable structure from the source.

Evidence for both texts is AUTHOR PROOF, independent review pending. The dashboard and compact graph are updated only on this worker branch. No main, max, sibling, or formal-repository write is made.

## Executed regression evidence

Command, run twice with identical output and report:

    python check_place_fibre.py

Environment: Python 3.13.5, SymPy 1.14.0. Exact symbolic/rational arithmetic.

    PASS: 215 exact assertions
    Astra finite different: 6; covered automorphism original finite different: 0
    Repository-wide gate and independent review: NOT RUN

The predictions were pushed in 00-working-packet.md at 5d9ec947aba6f03750d3add641a049c6f0523abd BEFORE computation. The code was implemented/executed locally, then published at a3ad746b7c30456d7c5f84749a66930f1978883a and re-run locally. It is NOT claimed that the code itself was committed before its first execution.

The remote checker was read back and its Git blob equals the blob of the executed local bytes:

| File | Bytes | Git blob SHA1 | SHA256 |
|---|---:|---|---|
| check_place_fibre.py | 10352 | d55808d9d326de506e96874a35ad30c2e3228cf8 | bd4bd31893b59460cf3ed285e15c42ea5878cc69b5124e4a9bcd27bb18a8d956 |
| 03-exact-regressions.json | 10845 | 44d4811c859fa17f6499b9347005cee68c547bcb | 477d86f828b63e24c6f558b583c0c95941dbae4b1d949efe8df84aa712803547 |

The JSON report records all 215 assertion names. Re-running the checker regenerates it beside the script. The finite examples do not establish the universal degree/distribution theorem; that theorem has the written proofs in 01-02.

The checker deliberately detects the invalid alternatives: setting the correction to zero, dropping finite places, omitting residue-degree weights, retaining chart ramification as original different, and replacing an ideal identity by polynomial constancy on a nonreduced base. Its original automorphisms are controls, not admissible terminal H6 examples. Its Laurent and rational-mate examples are not polynomial Keller counterexamples.

Repository-wide gate.py, Lean verification, independent mathematical review and controller registration were NOT run. No PROVED HERE promotion is made. YAML syntax was checked for the added graph nodes; that is not a repository gate.

## Source provenance

Mathematical reading at the base pin included Astra-B's 00/00a/00b/00c/00d/00e and 01, core 01/02/05/06/06a, R10 source-defect notes 001-006, AGENTS.md, PLAN.md, docs/target.md and docs/proof-graph.yaml. The long Astra-B 01 continuation was fetched separately, including the rational-mate/different control and anchoring argument. Historical checker results are not counted as executions by this run.

Critical input scopes: the complete source map is R10/004 equations (37)-(38); the corrected source-place identity is Astra-B/00e, with the sufficient-versus-necessary wording repair in Astra-B/01. Core/05's unguarded top-term dominance is NOT consumed. Core/06a's warning that source stability does not produce a finite normalization lattice is retained.

Primary external foundations were checked against the Stacks Project: 0C1B (Riemann-Hurwitz and local different), 02RS (principal divisors and norm pushforward), 0BJF (finite locally free discriminant/etale criterion), and 0BIE (trace and separability). The source-specific and literal-ring identities are independently derived in the proof texts.

## Global consequence and the unresolved terminal step

The complete source system forces

    R_fin_corrected=pi^*(Different_finite),
    Bcorr=deg(Different_finite)=2g-2+d+r_infinity>=d-1.

Thus a hypothetical nonautomorphism must carry a strictly positive original finite-value boundary different. If its chart representative has t-pole order b, it must satisfy

    C_s-bZ/E-ell_s=ell_s*(e_Q-1)>=ell_s.

This is a global necessary distribution law and an effective noncancellation result. It does NOT yet make that distribution incompatible with every terminal marked configuration.

The exact remaining obligation is to obtain Bcorr<1 from all source marks, or equivalently to construct a finite full-rank lattice stable under partial_Q. The proved principal-divisor sum is zero but is not the needed upper bound. A module stable only in the nonfinite affine source algebra is not sufficient. Literal family normalization and stability are not supplied by geometric-fibre tests.

Consequently the universal alternatives A/B/C in the mission have not been proved unconditionally in this packet. H9 and H10 remain OPEN. The branch delivers the explicit place-preserving finite-different theorem, a nilpotent-safe discriminant constraint, the downstream degree-one implication, and the exact missing producer rather than a claimed terminal contradiction.
