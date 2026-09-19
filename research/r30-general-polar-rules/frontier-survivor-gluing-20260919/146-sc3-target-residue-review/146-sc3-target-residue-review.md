# Independent review of the SC-3 target-residue audit

19 September 2026. Luna Max reviewed the exact residue/normalization
checkpoint at base `4a9509186c7423ab2a760f17e8d19aac0fb9b162`.

## Verdict

**PASS WITH SCOPE.** No repair is required. The final-byte hashes are:

| input | SHA-256 |
| --- | --- |
| `09-sc3-target-residue-audit.md` | `60aa5b1ddd5339b2e646dff1f9596e5dff95133965701b97e130f942545d1df7` |
| `check_sc3_target_residue.py` | `ce19e02b4fe51429b6d7a610fd19915431065ca2c8508647478d909d3ae0ea4d` |
| `sc3-target-residue-audit.json` | `8a77f97c6e39ecf6c07b86474c31221e50b66d5f4835a65ba29fdcc82513a95c` |

The checker returned
`PASS_EXACT_NORMALIZED_RESIDUES_WITH_SCOPE`.

## Independent checks

The reviewer independently verified \(\Delta(U(t),V(t))=0\), the squarefree
normalization polynomial \(E\), the function-field inverse for \(t\), and the
absence of cancellation at \(t=0,1\). The affine singular locus is exactly
\((1,0),(0,0),(0,\tfrac12)\), corresponding to \(t=0,1,\infty\). The four
simple roots of \(E\) are the affine-discriminant points at infinity.

The residue identities

\[
\rho_i=-9t^{i-1}\,dt/E(t),\qquad i=1,2,3,
\]

were independently reproduced. Each has nonzero simple residues at every
\(E\)-root and is regular at \(t=\infty\). Hence none is an exact rational
differential on \(\mathbb P^1\setminus\{E=0\}\), because rational derivatives
have zero residues at poles. The checker’s `parents[4]` repository-root path
also works when invoked outside the repository.

The checker relies on the frozen reviewed trace input for the earlier absolute
irreducibility statement about \(\Delta\); the reviewer independently checked
that input as part of the preceding field-trace review. This is not a defect in
the stated residue-audit scope.

## First remaining implication

The audit does not supply a residue/normalization comparison proving that the
original singular target two-forms define nonzero classes in target-complement
algebraic de Rham \(H^2\). It supplies no source-uniform transfer, polynomial
Keller counterexample, or unrestricted JC2 conclusion.
