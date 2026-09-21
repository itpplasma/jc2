# UNION-CORE checkpoint: actual-source residues and canonical controls

Date: 2026-09-21. Status: **AUTHOR-PROOF / COMMITTED TO MAIN**.

## Exact source and claim

Repository: `itpplasma/jc2`.
Integrated on fresh main parent: `58323c98fdca759207f49c58e9f932f53c8d32d7`; original additive patch base: `19609ce84f4c3dbb87d4bd5205d5e5db6dbba400`.
Mathematical context read at `1152a77be530d514fde106d032ce84d59143a93a`
and `fa51a86f7c9ba8a3c564ae187a7512dd4e6ac45b`.

For an actual polynomial Keller source F=(P,Q), its specified open immersion
A2_(x,y) into its actual finite normalizer Y, and every missing prime M_j,
the residue functional L_j(b)=Res_(M_j)(eta_b), where d eta_b=b dx wedge dy
on A2, vanishes on the entire actual target subalgebra C[P,Q]. No assumption
on contacts, intrinsic singularities, degrees, or a based group is made.
This is a necessary theorem, NOT the universal nongraph exclusion.

## Results and controls

| Evidence class | Statement |
|---|---|
| AUTHOR-PROOF | Theorem 2.1: every target-polynomial-weighted source primitive has zero residue along every missing prime. |
| AUTHOR-PROOF | Propositions 3.1--3.2: explicit smooth affine Y_(m,k,A) with an open plane, arbitrarily many disjoint A1 boundaries, K=k sum M_j non-torsion, and exact extendible volume when m>=2. |
| REFUTED IMPLICATION, author proof pending review | Open plane + disjoint A1 boundary + smoothness + exact regular source volume does NOT imply torsion canonical class. This is not a refutation with full actual Keller hypotheses. |
| AUTHOR-PROOF | Proposition 4.1: explicit, independent residue functionals; all nonzero distinct complex parameters and all integers m>=k>=1 are handled by the paper proof. |
| EXACT-COMPUTATION-SCOPED, author checker | 278 exact assertions passed; six deliberate mutation controls detected. Python 3.13.5; SymPy 1.14.0. |
| CONDITIONAL | A nonzero residue witness in the ACTUAL C[P,Q] excludes that source; a nonzero residue somewhere else in O(Y) does not. |
| OPEN | Universal nonvanishing on actual target subalgebras; arbitrary intersecting-nongraph based generation/budget; torsion canonical class for arbitrary actual normalizers. |
| PENDING | Fresh independent mathematical and specification-to-code review. |

The explicit finite degree-three map of section 5.2 has L(1)=L(P)=0 and
L(Q)=1. It is NON-Keller: J=-x^3 y^2+x^2+2xy^2-1. This supplies a meaningful
repair of the failed unweighted test, not a JC2 counterexample.

## First still-open implication and next mathematical step

The source forces L_j(G(P,Q))=0 for all G. No proof has been obtained that
arbitrary intersecting nongraph source geometry forces one of those numbers
to be nonzero. In the explicit family, L is onto on O(Y), but it remains
unproved that the actual target subalgebra must meet its nonzero part.

The next concrete mathematical task is to extract a residue witness in that
actual subalgebra from finite-normalizer/contact/infinity data, preserving
ramification and all source labels. An arbitrary regular b with L_j(b)!=0
is not enough. In parallel, the original C/287 same-connector generator and
defect-budget obligation remains unchanged. No defect slack has been created.

## Source reads and synchronization

The relevant files actually read in the final source-pinned dossier were:
AGENTS.md; PLAN.md's initial assignments/priority section; docs/target.md;
docs/agent/research-workflow.md; C/287; C/288; and
C/immersed-source-extension-20260921.md. The C/287 proof and C/288 review
were read in full, not inferred from their titles. C/288 reviews only the
stated §§2--4.1 scope; the extension file remains AUTHOR-PROOF in its own
header. No later independent promotion is asserted in this packet.

Main was refreshed through 1152a77b, fa51a86f, and 19609ce8 during this
checkpoint. The compare endpoint reports the last as six commits ahead of
1152a77b. C/287, C/288, and the immersed extension were rechecked by whole-file blob
at 19609ce8 and are unchanged. C/287 is
`0cdd83ccdd375743d361b5ec4d14ff4182b9513d`; the other hashes are frozen
in review-manifest.json.

The full requested historical C/186--190, C/262--263, C/273--279,
C/287--292, C/297/root-unity dossier and live authoritative dependency-graph
closure were NOT completed as a fresh end-to-end audit. This packet claims
neither such an audit nor closure of any result relying on it. The new
residue theorem has its own elementary proof rather than treating those
unread dependencies as established.

A direct directory lookup for the assigned UNION-CORE path at 1152a77b
returned 404. The proposed files therefore use the additional unique suffix
`session-residue-1152a77b-a1f7`; a missing path was not treated as evidence
of mathematical absence. Existing authors' files were not edited.

## Execution and writes

Actual commits: **none**. Actual pushes: **none**. Remote writes: **none**.
The available GitHub connector exposed read actions, not a commit/ref-update
write action. The deliverable is an additive patch and archive, not a claimed
remote commit. No authoritative PLAN, graph, ledger, or other author's file
was changed. The coordinator integration proposal is local only.

Executed: the exact checker and its mutation controls (see run-log.md and
check-results.json). Not executed: repository scripts/gate.py, Lean, an
independent second verifier, or fresh Luna review. The author checker is not
an independent proof review. Patch replay is validated only in an empty
sandbox; live-checkout conflicts require coordinator checking on fresh main.

No polynomial inverses satisfying docs/target.md's four identities were
constructed for the arbitrary Keller source. Unrestricted JC2 and this
frontier remain OPEN.
