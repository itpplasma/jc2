# Fresh Luna audit: full actual (4,10), I=1, literal j=5 composition

Date: 23 September 2026. Reviewer: fresh Luna, independent of the composition author.

## Freeze

The composition is reviewed as an uncommitted packet over base
`0bc7d6ac4b29d13c93fce9924191c6689d026378`, with candidate patch SHA-256
`5feab4c852441b0a7f274318d91107b5676b348f9d85fbcd690e56304ec512d1` and
`proof.md` SHA-256
`fa38042df9e2501e8a3bb60f3ec060baca7eb3ce03e6affc31a8e4fea2d51928`.
Both hashes match `composition/freeze.json`; the frozen base is an ancestor of
the fetched `origin/main`. All ten dependency SHA-256 entries in the manifest
match the inspected files. The patch adds only the composition proof. No
project authority file was edited.

## Verdict

**INDEPENDENT-PASS-WITH-SCOPE.** The proof validly excludes the whole actual
special-infinity `(4,10)`, intrinsic `I=1`, literal `j=5` source sector,
without an assumed bound on the normal index `e`, under the stated complete
irreducible actual-Keller-source and reviewed cap/source-interface hypotheses.
I find no unsupported bridge in the composition.

## Reconstruction of the decisive chain

1. **Source entrance.** The reviewed source extension applies to the original
   complete irreducible nonproper divisor with `I=1` and at least one finite
   multibranch point, with no coprime coordinate-degree premise. At its stated
   actual-source/C126/C287 scope it gives `mu=2e`, `e>=2`, a smooth actual
   normalizer, one residue-one missing line `M ~= A1`, and a finite cusp of
   type `(2,2e-1)`. The earlier review's FAIL concerns its later marked-cap
   composition and node-free branch, not source-extension sections 0--3 used
   here. Thus the composition is entitled to use the entrance and has not
   inferred it from an abstract cover.

2. **C410 applies to that same finite branch.** The source's birational
   normalization is a polynomial pair `(p,q)` with exact degrees `(4,10)` and
   `C(p,q)=C(t)`, exactly C410's carrier. In a chosen formal parameter
   `u=q^(-1/10)`,
   `p=u^(-4) sum_i a_i u^i` is the same expansion as
   `p=sum_i a_i q^((4-i)/10)` in C410; changing a tenth root only rescales
   coefficients and leaves their vanishing unchanged. Literal first odd
   exponent `j=5` gives `a_1=a_3=0`, so the reviewed `j>=5` case applies.
   The exponent `N` in C410 is the finite cusp exponent, not the cable fibre
   degree or the number of branches. Source entrance identifies it as
   `N=2e-1`. The independently reviewed C410 algebraic theorem therefore
   gives `2e-1<=11`, hence `2<=e<=6`. Its proof and review use exact symbolic
   algebra with a separate Sage/Singular oracle; the composition consumes the
   scoped theorem, not the finite-field cross-check.

3. **Small indices.** The reviewed all-level low-index exclusion has carrier
   the actual complete irreducible A1-normalized `(4,10)`, `I=1` source and
   excludes `e<=4` for every end level. Its repaired level adapter establishes
   `a_2=20-j=15` here and places that level in the reviewed census range. It
   does not rely on C410, on author-level Lemma W, or on a subgroup count
   outside that review. Thus it covers `e=2,3,4`.

4. **Remaining indices.** The fresh Luna-reviewed literal `j=5` cap theorem
   covers the same finite-multibranch actual-source contract and excludes
   every `e` with `4` not dividing `e`, using the full source-S3
   cable/companion assembly. In particular it covers `e=5,6`; its proof has
   no C410 dependency. Among `2,...,6`, this and the low-index result cover
   every integer. The only index in this range divisible by four is `e=4`,
   already excluded by the all-level result. No claim about `e=8` or other
   larger multiples of four is needed.

5. **Exhaustiveness.** If there is no finite multibranch point, the separate
   reviewed node-free theorem excludes the complete irreducible A1-normalized
   actual nonproper divisor without degree or infinity restrictions. If one
   exists, the source entrance and preceding split apply. These alternatives
   cover the candidate's full stated finite-singularity dichotomy.

The five inputs have compatible source carriers: the same actual plane map,
complete irreducible divisor, birational normalization, and (where needed)
original S3 boundary and retained labels. The proof does not transfer an
abstract cable realization into a Keller source. The node-free input is used
only in its own everywhere-unibranch case.

## Exact boundary

The exclusion does not address other `j` levels, other degree profiles,
`I>=2`, reducible support, or unrestricted JC2. The cap theorem alone leaves
indices divisible by four open; only the bounded `e=4` case is closed by the
other reviewed input. The C410 per-curve algebraic bound is used only at its
reviewed `(4,10)` and finite `(2,N)` branch scope. The three-dimensional
control has no plane divisor normalization and no source-S3 boundary meeting
these hypotheses.

**FIRST BAD BRIDGE: none.**
