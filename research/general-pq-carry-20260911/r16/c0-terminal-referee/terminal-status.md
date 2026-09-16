# R16-C0 hostile terminal referee

Date: 2026-09-16. Checkpoint 2: independent mathematical reconstruction and live-head refresh.
Branch: `worker/r16-c0-terminal-referee-20260916`.
Base main: `9da00616268507be84b6c548bdf1ef222c43dde5`, rechecked unchanged before this checkpoint.
Previous checkpoint: `2504fb1590b43004b6c7009a75c6fedd3042a87e`.

## Terminal contract

PROOF requires arbitrary complex polynomial Keller inputs, polynomial inverse construction and all four identities. COUNTEREXAMPLE requires explicit characteristic-zero polynomial coordinates, an exact constant nonzero Jacobian, and independently verified noninvertibility. Otherwise OPEN. Every reviewed result receives exactly one of INDEPENDENT-PASS, AUTHOR-PROOF, CONDITIONAL, EXACT-COMPUTATION, NEGATIVE-CONTROL, INVALID, DUPLICATE, OPEN. A checked implication is not construction of its antecedent.

This is the assigned worker's review packet, not an unreviewed replacement for main/PLAN.md or a formal promotion. Main and sibling branches are not written.

## Six requested compositions

| Composition | Review label | First unestablished input |
|---|---|---|
| U3 coverage + U4 divisibility + termination -> unrestricted JC2 | OPEN | Universal plane coverage and JD; the passed fixed-B2 decreasing invariant is not a changing-source invariant. |
| G1 finite-end theorem + P1 componentwise descent -> degree one | OPEN | Unramifiedness of every finite-Q missing end on the actual geometric generic fibre. P1 controls a different residue-field/boundary-value question. |
| D1 zero different -> degree one | OPEN | A full finite stable lattice, or zero different itself, in the original finite-Q normalization. Infinite stable localizations do not supply it. |
| P3 attachment impossibility + P2 dictionary -> degree one | OPEN | Both the attachment exclusion and coverage/exhaustion by selected finite-image components satisfying the exit antecedents. |
| HC3 coprime obstruction + U4 induction -> no B2 pair / plane descent | OPEN | No all-tail coprime obstruction at the inspected HC3 head; (2,3) is not a proved representative of every pair. Surface-to-plane coverage remains separate. |
| X3 exact pair + X2 decoder -> counterexample | OPEN | No actual polynomial surface bracket-one pair. The exact decoder is independently passed as an implication. |

## Independently reconstructed results

The review in `review-02.md` passes the scoped U2 surface-extension, all-power one-unsaturated-row and repeated-block arguments; U3's literal two-ended rows, finite-w end order, geometric-generic-fibre construction and ramification inventory; P1's native transverse identity; P2's guarded exit contraction; the native X2 decoder; and the no-constant-quadratic-separator certificate. Application of the divisibility, unramifiedness and degree-one consumers remains conditional. The full P1 image classification, the one-shot nodal-pencil theorem and the new producer's all-Hamiltonian descent are not promoted merely from their surrounding summaries.

The especially consequential distinctions are:

- JD on the fixed B2 surface would exclude that producer, not by itself settle unrestricted JC2.
- On the actual geometric generic fibre, finite-end unramifiedness would already imply degree one by Riemann-Hurwitz. It remains unproved.
- Inverse-different poles disappear after multiplication by dQ: they can give regular exact differentials, so they are not automatically detected by P1 principal parts.
- P2's positive-exit argument explicitly assumes a selected finite-image component with c_E>=2. It does not prove that every nonautomorphism supplies such a component.
- A sum of brackets, a nondecomposable two-vector, a rational Keller model, and necessary nodal-pencil data are not counterexamples.

## Provenance and evidence

`branch-sha-table.md` distinguishes the three observed snapshots from the mathematical files actually inspected. All seven requested R16 producer branches are now published; X3 still matches the inspected main, and several other heads contain only working packets. Publication and local worker activity must not be confused.

The local exact referee checker passed 2,761 assertions under Python 3.13.5 / SymPy 1.14.0. It includes a byte-verified replay of the short separator certificate and independent ambient-Poisson and exterior-coordinate oracles. The first checker run completed its assertions but failed during JSON serialization because a byte variable was reused as an integer; that harness bug was repaired and the complete command rerun successfully. No mathematical assertion failed in that run. The executable evidence files will be committed in the following evidence checkpoint; this checkpoint records the completed local result without claiming they are already in its tree.

No full checkout, repository-wide gate, Lean build, merge to main, or unrestricted inverse/counterexample was produced. Main's referenced X2 decoder path returned 404 at the frozen base; its actual worker source was retrieved instead. That is a provenance defect, not a mathematical refutation.

OPEN
