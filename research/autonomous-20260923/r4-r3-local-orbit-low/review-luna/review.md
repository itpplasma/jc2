# Independent review: R4 r=3 local orbit counter-model

23 September 2026. Fresh review of the frozen packet at base `3fcdf682a9dc44354add31e8e93e6eebc149a32`, candidate patch SHA-256 `9eea4947204dacb7b7ee24b80666c6d7f947c5f3306273eb73305743da50f9e7`.

## Verdict

**PASS WITH SCOPE** for the exact finite group-theoretic no-go stated in the proof: the two type `3^2 1^2` elements may satisfy the cusp braid relation and generate a transitive action on eight letters; after adjoining three transpositions they may generate a transitive action on eleven letters. Therefore the VOB orbit-count method alone cannot extend its r<=2 contradiction to r=3. This is not an actual Keller-source realization, and it does not refute VOB's reviewed r<=2 result.

The source files in `freeze.json` and all listed dependency hashes match. The independent VOB proof and Luna review were read, as were the C3 source note and its Luna audit. The contextual C3 control is useful calibration: it has the same local degree-eight cusp action with transitive cusp-meridian subgroup in a genuine finite plane-map control, while its Jacobian is nonconstant and it has no three additional sheets. Neither example supplies the missing global Keller-source relations.

## Reconstruction and checks

With right-to-left composition, the displayed permutations are

`a=(1 2 3)(4 5 6)`, `b=(2 7 5)(3 4 8)`.

Both have exactly two 3-cycles and two fixed letters. Direct composition gives the same permutation for `aba` and `bab`, with one-line values `(7,5,2,3,4,8,6,1)`. Starting at 1, the generated orbit reaches 2 and 3 under `a`, then 7 and 5 under `b`, 4 and 6 under `a`, and 8 under `b`; hence it is all eight letters. Extending both permutations by fixing 9, 10, 11 and adjoining `(1 9)`, `(1 10)`, `(1 11)` makes the 11-letter action transitive. With only the first two transpositions, the orbit misses 11, matching the VOB count's exact threshold.

The F3^2 construction independently checks the existence claim without relying on permutation convention or enumeration. For the given matrices, the actions are `(x,y)->(x+y,y)` and `(x,y)->(x,2x+y)`. Both cube to identity, are nonidentity, and each fixes exactly two of the eight nonzero vectors, so each has type `3^2 1^2`. Direct multiplication gives `ABA=BAB`. Starting at `(1,0)`, powers of the second matrix give `(1,1)` and `(1,2)`; powers of the first then give all six vectors with nonzero second coordinate. Applying the second matrix to `(2,1)` and then to `(2,2)` gives `(2,2)` and `(2,0)`, completing the orbit. Thus the action is transitive. The supplied exact checker independently reports orbit size 8 and verifies the 11-sheet extension; its exhaustive S8 search is corroborative and is not needed for the proof.

The argument does not assume that every abstract braid representation extends to the complement group. The proof explicitly leaves all further global relations and actual-source compatibility open. That limitation is necessary: VOB's transitivity contradiction used the full source complement representation, whereas this counter-model realizes only the cusp pair and three transposition generators as abstract permutations.

## C3 and scope boundary

The cited C3 model is a finite map of smooth planes with Jacobian `2(u+v^3)^2`, hence not Keller. Its degree-eight fibre and local cusp meridians demonstrate that the transitive eight-sheet local behavior is geometrically credible. Its source complement connectivity gives transitive full monodromy, but this does not establish that the displayed pair is its labelled monodromy, nor is such an identification needed. It has no extra three-sheet summand. The abstract 11-letter construction adds three fixed letters and transpositions, not sheets from C3 or a polynomial Keller normalization.

Accordingly, retire only the proposed implication that the two cusp meridians' type and braid relation force at least two orbits on the eight-sheet summand (and the resulting VOB r=3 exclusion by that orbit count alone). Preserve the reviewed VOB theorem for r<=2. The r=3 actual-source case remains OPEN; no assertion is made about r>=4, other carriers, or JC2.
