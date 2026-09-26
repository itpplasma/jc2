# Independent Luna Low review — special (4,6) I=2 carrier

Date: 2026-09-24.

## Freeze and replay

- Base: `356f339fa3d8b03c48f4e94ffa21b0cd3f82a15c` (present in the local object database).
- Frozen candidate patch SHA-256: `03471fed199bbaac463994533d111622699d7d2ed2f981024c2a18dd5a752a43`.
- Proof SHA-256: `c5f7dbbd604433468ee1e1a0475754175ae1341b5e58f498482646e91149b793`.
- The frozen proof, candidate patch, and cited proof/review dependencies match the hashes in `freeze.json`.
- Independent runs, each under the 120-second cap: the trace-pairing discriminant oracle; direct affine braid computations at `v=4` and `v=sqrt(2)`; and the separate Artin/GAP reconstruction on all three saved braid files (`v=1,4,sqrt(2)`). Logs are in this directory.

## Verdict

**INDEPENDENT-PASS-WITH-SCOPE.** For every nonzero complex `v`, the literal curve

`p=t^4-2t^2`, `q=t^6-3t^4+3t^2+v(t^3-3t)`

is excluded as the complete irreducible nonproper divisor of a noninvertible original plane Keller map under the reviewed source identities. The claim is uniform over all actual missing-prime indices and residue degrees. This does not prove protected-rigid membership, existence of a global cover, or exclusion of other special `(4,6)` families or all R6(c).

## Reconstructed argument

The resultant is monic of degree four in `y`. The discriminant factorization in the packet is independently confirmed by the trace pairing in `Q(v,x)[t]/(p(t)-x)`. For `v!=0` this discriminant is nonzero, so generic fibres have four distinct values and the parametrization is birational onto its image. The normalization is `A1`. The derivative gcd is `t^2-1`; the two parameters `+/-1` give distinct multiplicity-two branches and `I=2`. The displayed determinants `-96(v-4)` and `-96(v+4)` correctly isolate the higher-contact values `v=+/-4`.

For `v` outside `{0,+/-4,+/-sqrt(2),+/-4i}`, the reduced discriminant is `x(x-3)(x+1)H_v(x)`. Its leading coefficient is nonzero and its discriminant in `x` is the displayed product, so it has six distinct roots throughout that connected parameter set. The reviewed Lemma LC applies to the monic degree-four affine projection and transports the full affine complement group. At `v=1` the packet has a certified braid computation; the saved braids independently reconstruct through the separate Artin/GAP implementation to a one-generator, no-relator group. This gives `pi_1(C^2\\C_v)=Z` throughout that open set.

At `v=+/-4` and `+/-sqrt(2)`, direct certified affine braid computations give `Z`; I reran the rational representatives `4` and `sqrt(2)` and independently reconstructed their saved braids through Artin/GAP, again obtaining `Z`. The symmetry `t -> -t` identifies the two signs. Thus the reviewed abelian-image consumer applies for every parameter treated by complement groups: for an actual complete original-plane divisor, transfer gives a fixed sheet for each positive target meridian; a transitive abelian image with a fixed point is trivial, and normal generation plus transitivity forces `mu=1`.

For `v=+/-4i`, direct substitution verifies the three distinct smooth parameters `sqrt(3), -sqrt(3), i` map to `(3,9)` at `v=4i`; their tangent slopes are `3+sqrt(3)i`, `3-sqrt(3)i`, and `0`. The fourth parameter `-i` maps to `(3,-23)`. Hence there is an ordinary triple point; `v=-4i` follows by the sign symmetry. With actual `I=2` source data, the reviewed plane ledger gives `mu=1+3e-2c-L` and `n_y=mu-3e=1-2c-L<0`, impossible since `c>=1`, `L>=0`, and `n_y` counts source points. This uses the complete original divisor's actual prime data, not a formal passport. The excluded `v=0` factorization is correctly outside the theorem and is not treated as a reduced quartic resultant.

## Novelty, controls, and boundary

The exact novelty over the hostile scalar control is the full complement/source obstruction: the `v=1` two-cusp, four-node curve passes the reviewed `I=2, e=4, c=2, mu=9, L=0` scalar ledger, but its complement is `Z`. The parameter continuation and explicit exceptional handling remove every nonzero deformation in this literal family. The closest Q3 control instead uses a finite ordinary triple point and the same source count; the present triple-point branch at `v=+/-4i` follows that reviewed mechanism. The three-dimensional normalization control has neither plane-curve complement topology nor this `chi(A2)=1` branch ledger, so the proof does not transfer to it.

No first defect found within the stated theorem. Scope excludes `v=0`, other parametrized families, protected-rigid admission, and any class-wide R6(c) conclusion. The quotient/cover consumer is applied only conditionally to an actual complete original Keller source.
