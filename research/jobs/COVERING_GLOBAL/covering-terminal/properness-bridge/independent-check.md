# Independent check: actual-source properness bridge

**Disposition: pass with scope.** I found no invalid step in the audited source-to-properness/normalizer argument or in its conditional finite-etale suffix. This does not establish source-complete coverage, that the actual complement is empty, properness, or degree one.

## Frozen inputs and provenance

- Exact base commit: `da0d187541b33bd1bb76cbef7d55369e29ca22f3` (the frozen job's base and observed HEAD).
- Existing candidate result SHA-256: `f78af3fcbe02d3c59ebcff5cab88144227418ee24a08f2439e10e2efe445c0dc`.
- Existing candidate patch SHA-256: `86cb5c818a2fa80f31368bd26ea89a0fd08ef4605d15b3883659b81b1cb027c2`.
- Reviewed actual-source contract `docs/proof.md` SHA-256: `fcf5feab4357cb00b28821aafbe53afd58478c5a0772f464b361b65b2bcc9534`.
- Full-normalization ruling `docs/full-normalization-ruling.md` was read in full at this base; its cited independent Luna review is `research/coord-20260922/bp1-normalizer-ruling-pilot/review-luna-max/review.md`.
- Assembly hint `research/coord-20260926/proof-paths/covering-assembly.md` §F was read. Existing worktree has unrelated dirty files; this check changes only this job subtree.

## Bridge audit

1. **Actual source and finite normalizer.** For the actual Keller inclusion `R=C[P,Q] ⊂ S=C[x,y]`, the trace argument gives the full integral closure `A` finite over `R`, `A⊂S`, and `Frac(A)=Frac(S)`. Thus the induced map from the original plane `U=Spec(S)` to `X=Spec(A)` is defined on this source and is quasi-finite, separated, and birational. The stated Zariski Main plus finite-birational descent to normal `X` supports the open immersion `j:U→X`; it is not a surrogate carrier.

2. **Complement and nonproper values.** For `M=X\j(U)`, the source contract establishes that the actual boundary has curve components and no isolated points. Since `π:X→Spec(R)` is finite, `π(M)` is closed. Its whole image is the nonproper-value locus: outside it, `F=π∘j` agrees with the finite map on the entire preimage, hence is proper locally; at any complex `z∈M`, density gives a sequence from `U` tending to `z`, whose images tend to `π(z)`. Such a sequence has no source-bounded subsequence, since a bounded subsequence would converge in `U` and its image under the analytic open embedding would also converge to `z`, contradicting `z∉U`. This violates the compact-preimage condition over every target neighborhood of `π(z)`. The branch locus is only contained in `π(M)`: omitted unramified sheets also lie in the complement, so equality is not warranted.

3. **Projection descent and points outside the plane.** The full-normalizer ruling constructs the projection from the actual resolved map, choosing its pencil base point away from the finite image set of exceptional curves on source infinity. Its morphism on `W°` is infinity on every point outside the original plane. For every `x∈X\U`, the whole `ρ`-fiber lies in that boundary and is sent to the same value infinity, including fibers over singular `x`; over `U` the fiber is the unique original source point. Therefore the reduced graph image has one set-theoretic point in each fiber over `X`. Proper plus finite fibers gives a finite map to `X`; it is birational over `U`, and normality of the full `X` makes it an isomorphism. No smoothness or reducedness of special `ρ`-fibers is being assumed. This gives `τ⁻¹(A¹)=U` and positive source-pole orders on all boundary divisors, not a regular element of `A` when `M` is nonempty.

4. **Conditional terminal suffix.** Only after an independent source-complete argument yields `M=∅` does `j` become all of `X` and `F=π` become finite. The Keller Jacobian makes that finite map etale. A finite etale map of complex `A²` is a covering; connectedness of `X` and simple connectedness of `A²` force degree one. The reviewed inverse consumer then yields the inverse identities. This suffix cannot be applied while `M` may be nonempty.

## Result and scope

No replacement argument is needed for these bridges. The source-complete implication eliminating all admitted exclusions and residual predicates remains the separate open discriminator. Do not promote this check to properness or the Jacobian conclusion.
