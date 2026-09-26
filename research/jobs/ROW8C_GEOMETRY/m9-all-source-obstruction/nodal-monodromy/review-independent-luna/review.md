# Independent review: source-complement meridian gate

25 September 2026. **ACCEPTED AS A PRECISE SCOPED BLOCK.** I independently checked the frozen digests and the topology and logical scope of `result.md`. I find no invalid bridge in the stated kernel criterion. The result does not decide the actual factorization question, and it correctly leaves the missing source permutations open.

## Freeze check

Every digest in the job `freeze.json` matches the named file, including the frozen `result.md`, `candidate.patch`, and all six listed mathematical inputs. The candidate patch is add-only and its content matches the result file. No frozen input or shared state was edited.

## Topology and descent audit

Assuming the stated same-source setup, with `D0 ⊂ S` and `S` an algebraic curve set, the inclusion `j: U = A²\\S → W = A²\\D0` is the complement inclusion obtained by deleting the additional relative curve set `E = S\\D0` from `W`. A loop in the complex surface `W` can be perturbed off a complex curve, so `j_*` is surjective. The relative complement theorem (equivalently, general position plus van Kampen around the smooth divisor locus) gives `ker(j_*)` as the normal closure of based positive meridians around the irreducible curve components of `E`. Isolated intersections and singular points have complex codimension two in the surface and introduce no further `π1` generators.

For any homomorphism `ρ_U`, factoring through the surjection `j_*` is equivalent to killing its kernel. Since the listed based meridians normally generate that kernel, identity image for every one is necessary and sufficient. A single nonidentity image witnesses failure. The vacuous `E = ∅` case is stated correctly. The review does not establish that this action or its meridians have been computed from the actual source.

## Word and local-cycle scope

The result keeps the seven local index-three inertia claims distinct from globally based words: conjugation by a chosen source access path determines a based source element and transports its sheet block, and neither is supplied by the target presentation. It also correctly says that a target filling relation in `π1(W)` need not be a source-sheet relation in `π1(U)` before kernel triviality is known. The double-root residue loop retains the square of its local meridian. No target relator is silently imposed on the source action.

The description of meridian evaluation identifies the needed same-source component, local boundary ramification, access path, and common-fiber transport. The frozen data listed in the result do not provide these for all components of `E`, so the scoped block is appropriate. This review supports only the topology criterion and the explicit narrowing; it supplies no factorization, nonfactorization, seven global based words, or `m=9` exclusion.

## Disposition

Accept the result as a correct statement of the meridian gate and a scoped block on its actual-source evaluation. No correction is required. Any reopening should preserve the result's hypotheses that `D0 ⊂ S` and the source is fixed, and should provide the complete component list and based source permutations before drawing a descent conclusion.
