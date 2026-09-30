# Source shear and retained branch support

The actual positive-coordinate reciprocal chart gives a complete original
source flow with a uniform extension threshold. Independent Luna/MAX review
passed the structural lemma and both consequences with their stated scopes.

For x=u^(-q), y=phi(u)+u^(q+e_chart)c, with nonzero prefix of order r>=1,
the source derivation y^a partial_x preserves the actual partial normalizer
whenever (a+1)r>=e_chart. Its chart lift is regular at exactly that threshold;
sharpness on the original intersection is asserted only for q=1.
At equality the flow translates the missing line, the partial normalizer
is smooth, and the chart boundary maps isomorphically onto the original
missing line. The last assertion removes cover residue multiplicity,
without identifying cover and source fields or target residue degrees.

For a Keller map, the same flow cannot preserve the entire pulled-back
equation of the missing line's target curve: it crosses at least one
retained source factor. The proof combines a horizontal-pullback lemma
with Chau's published affine-line obstruction for a nonproper component.
The original source/finite-normalizer adapter remains a dependency.

The existing non-Keller period/jet control carries the complete flow and
moving boundary too. Its target ring is not preserved by the derivation.
Thus the flow supplies no literal-R monic equation or algebra character.
No source-global obligation is discharged; the fixed-boundary and B-type
complements remain. JC2 and U1/U2/U3 remain open in the canonical graph.

The proofs are [result.md](result.md), [boundary-cover.md](boundary-cover.md),
and [branch-defect.md](branch-defect.md). Their independent audits are
[review.md](review.md) and [branch-review.md](branch-review.md). All frozen
candidate bytes retain their original pre-review headers. The corresponding
freeze files record base bc82132897b4b05d34e5d23f8315fc8a547db243 and the
empty patch digest; review files supply the subsequent verdicts. Temporary
paths and the logical `source-flow/` prefix in review manifests refer to
the unchanged files now in this directory. Repository inputs can be read
at that exact base commit.

Replay `python3 verify.py` from this directory. Its 102 bounded exact checks
compare source derivatives, inverse-Jacobian lifts, threshold failures,
boundary coefficients and non-Keller controls. The uniform statements
rest on the proofs and independent audits, not the check count.
