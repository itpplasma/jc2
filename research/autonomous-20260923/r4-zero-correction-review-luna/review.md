# Independent review: Theorem ZC / R4 f=2, mu=11 bridge

Verdict: **INDEPENDENT-PASS-WITH-SCOPE** for Theorem ZC on the stated actual plane Keller carrier, and for the R4 `D'` smoothness implication. No unrestricted JC2 conclusion follows.

The previous draft of this review used an invalid cusp control against the endpoint premise. An ordinary cusp's embedded SNC resolution has exceptional chain E1(-3)-E3(-1)-E2(-2), with the strict transform attached to the middle E3; the full dual graph including the arrow is branched. It therefore does not satisfy ZC's full endpoint linear-chain premise. I withdraw that objection.

## Frozen inputs

- Checkout HEAD at review start: `0e45682c7cd22def94ad3639b283b066cdb3e710`.
- `docs/zero-correction-cyclic-germs.md` SHA-256: `3b8452189a68878f8ea5bc0593e8bac913e15ba31bd7800ec7da5a20345ab8da`.
- Cited scope review `research/coord-20260922/bl1-review-bb6-r4f2-r1r2/review.md` SHA-256: `8cd406d72830cd893e27e39a15a1831d2b84145135a01bc971c596a1e430d6bf`.
- Primary source inspected: Orevkov, “On three-sheeted polynomial mappings of C^2,” Lemma 2.1 and Lemma 5.2 (PDF `https://www.math.univ-toulouse.fr/~orevkov/jc86.pdf`). Its opening assumes a locally invertible polynomial map with constant Jacobian; Lemma 2.1 is not restricted to degree two or three.

The shared checkout had unrelated uncommitted edits in PLAN, proof-graph, results-registry, and research notes during review. The theorem and cited review files were clean relative to the frozen HEAD. No authority files were edited here.

## Proof audit

The boundary budget gives a finite normal local summand of degree `ell`. Over a generic point of the selected irreducible image branch, the boundary contributes `e*k` points counted with transverse multiplicity, and all other nearby sheets lie in U and are unramified. Thus `ell=e*k+b`; when b=0 the selected branch has no other reduced preimage component in this summand. Finiteness and purity of the pullback of a Cartier curve rule out isolated extra components. This proves the full-preimage assertion in ZC3.

The Orevkov resolution applies to the actual plane Keller source. Its finite-boundary components lie in linear chains, with the unique dicritical at an end and the other chain components contracted to an affine point. Factoring the proper birational map through the same full finite normalization identifies the local exceptional fiber over z with the corresponding constant chain; the strict transform of E meets its terminal component as a curvette. This is the precise chain/end configuration used in Orevkov Lemma 5.2, not an arbitrary embedded resolution of a curve. Its plumbing presentation gives the source link-complement group Z. The empty-chain case is the smooth transverse disk. The earlier cusp objection does not meet this configuration.

With b=0, the full reduced preimage of C is E, so deleting it gives a connected finite unramified cover of the target branch complement. Connectedness follows from the irreducible normal source germ and the endpoint complement. A singular irreducible plane branch has a nonabelian free subgroup in its link-complement group, so that group has no finite-index cyclic subgroup; consequently C is smooth. For smooth C, the connected degree-ell cover of a punctured bidisc is the unique cyclic cover `(u,w) -> (u^ell,w)`. Uniqueness of finite normal extension identifies the original germ with its normalization across C. Comparing its transverse index with e yields `ell=e` and `k=1`.

I found no invalid bridge in this argument, conditional on the repository's proved finite-normalizer/factorization and local-length inputs cited by ZC. The proof uses the actual plane endpoint geometry at the only plane-specific step. It does not use a dimension-free assertion.

## R4 application

For the residual R4 component E' in the cited bb6 carrier, `e'=2` and residue degree `f'=1`. Its normalization map has degree one, hence `k=1`; with `b'=0`, the local length is `ell=2=e'`. This is exactly Orevkov Lemma 5.2's equality hypothesis `mu_x f*=mu_l f*`, so the smoothness of the selected branch D' follows even from the original endpoint theorem, without relying on the extension from `ell=e` to general `ell=e*k`. The local normalizer is the same one: the resolved source map factors through the full integral closure of the target ring in the original source function field, and its generic dicritical component maps to E'. This discharges the conditional D'-smoothness step in bb6 at its stated R4 scope.

## Controls and limits

The hostile local model `w^2=r^3-s^2` (equivalently `w^2=x^2-y^3` after coordinates/sign) remains a valid warning that finite flatness plus b=0 alone does not force smoothness: it has `ell=e=2`, `k=1`, b=0, but a singular normal source and cuspidal image. It is not an actual Keller carrier and lacks the endpoint-chain condition. It therefore does not contradict ZC.

The three-dimensional control in `docs/control-normalization.md` is also compatible. At generic double-root points the local map has an ordinary cyclic fold; the triple-root locus has positive local excess along a positive-dimensional C* stratum. ZC's boundary is a curve on a surface and its endpoint-chain/link argument has no corresponding surface-boundary version there. The control blocks dimension-free overreach but is not a counterexample to the plane theorem.

Scope remains local: smooth cyclic germs do not give a polynomial inverse or exclude positive-correction points elsewhere. The R4 result promoted here is only the reviewed `mu=11`, `e=3,f=2` carrier with its specified residual component and the cited consumers.
