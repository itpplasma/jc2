# R16-C0 hostile terminal referee

Date: 2026-09-16. Checkpoint 4: inspected snapshot S4 and independent review of the new R16 results.
Assigned branch: `worker/r16-c0-terminal-referee-20260916`.
Base main: `9da00616268507be84b6c548bdf1ef222c43dde5`.
Previous checkpoints: `2504fb1590b43004b6c7009a75c6fedd3042a87e`, `f99b1c0fe4f094a8a519c41852b5e7ef30933240`, `d2122c66192b08a7f7d88f2eaaa927e2f36f0a11`.

## Terminal contract and verdict

No inspected result or cross-lane composition establishes unrestricted JC2 or an explicit polynomial-plane counterexample. PROOF requires arbitrary complex polynomial Keller input, polynomial inverse construction and all four identities. COUNTEREXAMPLE requires explicit characteristic-zero polynomial coordinates, an exact constant nonzero Jacobian and independently verified noninvertibility. Everything else is OPEN.

Each reviewed result has exactly one label from INDEPENDENT-PASS, AUTHOR-PROOF, CONDITIONAL, EXACT-COMPUTATION, NEGATIVE-CONTROL, INVALID, DUPLICATE, OPEN. A checked implication is not a construction of its antecedent. The worker review is not an automatic promotion on main or a formal verification.

## What changed since checkpoint 2

The published workers advanced while this review was running. The final inspected snapshot S4 is pinned in branch-sha-table.md; it is not a claim that remote heads will remain fixed. Earlier statements about absent branches or working packets apply only to their recorded snapshots.

INDEPENDENT-PASS: U4's negative-end exact-differential theorem, its exclusion of coprime negative depths, its all-prime-depth exclusion, and its polynomial reciprocal certificate. Every hypothetical actual B2 pair must have two composite negative depths with gcd greater than one. Positive-end JD is still unproved. Necessary bottom-(4,6) data survive and have bracket ZERO, not one.

INDEPENDENT-PASS: U3's exact three-term repeated-face classification. A nonzero trinomial A Z^D+B Z^E+C, 0<E<D, has no simple root precisely when D=2E and B^2=4AC. Its application to a Keller pair remains conditional on a literal pre-parameter face and every actual-source graph hypothesis. This does not classify four-term faces or provide universal coverage.

INDEPENDENT-PASS: D1's explicit local trace-dual/stability calculations and the exact native torsion obstruction for P=x+x^(e+1)y; G1's same-family primitive gluing and rational-pullback obstruction. They explain precisely why rational/local models do not become polynomial Keller pairs. They do not produce a finite stable lattice or prove universal finite-end unramifiedness.

DUPLICATE: X3's independently reconstructed bottom-(2,3) exclusion has a valid direct two-row proof, but its excluded stratum is subsumed by U4's broader theorem. It is not an exclusion of all pairs with positive maximum weights (2,3), and is not a bracket-one construction.

AUTHOR-PROOF: P3's new tangent-exit, finite-cluster and class-group package retains unreviewed full model and geometric interfaces. Its local polynomial formulas were checked separately as a NEGATIVE-CONTROL: the proposed original-plane coordinates still have affine poles of orders 6 and 8.

The full X1 halfspace proof has now also been independently reconstructed, so the earlier import-only label is upgraded at exactly that scope. Earlier passed U2 family exclusions, the literal X2 decoder, the finite-end inventory and four-inverse consumer are preserved.

## Six requested compositions

| Composition | Label | First missing input |
|---|---|---|
| U3 coverage + U4 divisibility + termination -> unrestricted JC2 | OPEN | Universal original-plane coverage and positive JD. Static coverage into a fixed surface can use the already checked fixed-grading termination; only an iterative changing-source route needs a separate common invariant. |
| G1 finite-end theorem + P1 componentwise data -> original degree one | OPEN | Unramifiedness of every finite-Q missing end of the actual geometric generic fibre. P1's finite-P boundary residue field is a different ramification problem. |
| D1 zero different -> original degree one | OPEN | A full finite stable lattice or unit different at every original finite-Q place. Local impossibility of a stable lattice when ramified does not construct one globally. |
| P3 attachment impossibility + P2 dictionary -> original degree one | OPEN | Actual-plane attachment exclusion and coverage/exhaustion by configurations meeting the dictionary's guarded antecedents. P2 assumes a selected finite-image component with c_E>=2. |
| HC3 obstruction + U4 induction -> universal surface no-pair / possible plane descent | OPEN | A complete obstruction to all required residual types or a valid reduction to them. The inspected HC3 head contains provenance only. JD is a proposed output, not an additional redundant premise of that producer. |
| X3 actual bracket-one pair + X2 decoder -> explicit counterexample | OPEN | No actual finite polynomial surface pair with bracket one. X2's exact decoder and collision are independently passed, but its input is absent. |

The normalized generic-fibre identity remains

    sum_(finite missing v)(e_v-1)=2g-2+d+number_of_Q_poles.

If every such end is unramified, this forces d=1. The degree-one consumer constructs rational inverse representatives, proves their denominators constant and establishes A(P,Q)=x, B(P,Q)=y, P(A,B)=U, Q(A,B)=V separately. Neither the zero ramification contribution nor original degree one is established for arbitrary input.

## Exact execution and limits

The first referee run passed 2,761 exact assertions and the byte-pinned short Pluecker certificate replay. The S4 supplementary run passed 470 further assertions. Total scoped referee assertions: 3,231. The supplement includes an independent derivative-gcd oracle for 396 trinomial cases and both surviving U4 algebraic certificates. These finite regressions calibrate the written proofs; their counts do not prove universal quantifiers.

The final worker DAG has 50 nodes and six compositions; its schema, references and 21 encoded dependency edges were checked, and the graph is acyclic. This is structural validation, not a mathematical proof or repository-wide gate. The published first checker blob was read back and matches the exact executed local bytes. Exact commands, counts and digests are in the checker/result files and evidence-checkpoint-03.md. The earlier output-serialization harness failure and successful full rerun are documented there.

No full repository checkout, repository-wide gate, Lean build, merge to main, unrestricted inverse, or actual polynomial counterexample was produced. Main and sibling branches were not written. The graph's missing X2 file path at the frozen main was not silently replaced by a summary: the exact X2 worker file was retrieved and rechecked at its pinned commit.

## Maintained records

- review-02.md: independent reconstruction of the inherited and early R16 inputs, R01-R16.
- review-04.md: new S4 results, R17-R23, including exact scope and overlap.
- live-proof-dag.yaml: corrected alternative routes and open terminal inputs.
- branch-sha-table.md: exact observed heads versus inspected files.
- contradiction-falsifier-registry.md: preserved failed inferences and new controls.
- verify_referee.py, verify_refresh.py and result JSON: executed exact regressions.
- validate_review.py and validation-results.json: worker-DAG structural checks.

Hourly follow-up reviews have been scheduled to inspect meaningful newly published changes and preserve this contract. This is a scheduled check, not an assertion of continuous background execution or an atomic live snapshot.

OPEN
