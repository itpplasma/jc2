# REVIEW / RESULT — normalization base change

**Disposition:** The candidate claim is proved. I found no invalid bridge in the normalization, full-pullback, or infinity arguments. This review accepts only the stated conditional curve lemma; it does not promote the result elsewhere.

## Frozen inputs

- Review base: `d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`.
- Tracked patch digest supplied for this review: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
- Candidate `result.md`, SHA-256: `4081a1921f0f864ee658ff0f8798d629eacb7c09200156e0610f85e65d379414`.
- Job capsule: `python3 scripts/proof_context.py job VALUATIVE_DYNAMICS/normalized-curve-collision/normalization-basechange-proof`; it is generated output, with no standalone input file hash.
- Frozen proposal `normalized-curves-proposal.md`, SHA-256: `4b039cc4ae0f7f52e331ba9b447234ddb59ffa3fc3f20861ce8382ded0c6ed89`.
- Proposal `freeze.json`, SHA-256: `ec5a049d583b814e777fa132dba7ff622c6d83656d9f110316ec9538b49df748`.

## Exact quantified claim audited

For every polynomial map (F:\mathbb A^2_{\mathbb C}\to\mathbb A^2_{\mathbb C}) étale at every point of an irreducible reduced closed curve (C\subset\mathbb A^2) whose normalization is (C^\nu\simeq\mathbb A^1\), let (D\) be the reduced closed image of (F(C)). Then the induced map (h:C^\nu\to D^\nu) is finite étale and an isomorphism, and (D^\nu\simeq\mathbb A^1\). This includes the globally étale case. The claim requires étaleness at every finite point of the whole source curve.

## Independent audit and first gap

**First gap: none.** The proof’s essential bridges are valid:

1. For a polynomial normalization parametrization (\gamma(t)), at least one coordinate (p(t)) of (F\gamma(t)) is nonconstant: otherwise (C) lies in a positive-dimensional fibre, contrary to étaleness along (C). The monic equation obtained from (p(T)-p(t)) makes (t) integral over (A=\mathbb C[p,q]\). Thus (\mathbb C[t]) is finite over (A), and the parametrization is finite onto (D=\operatorname{Spec} A\). The normalization ring (A^\mathrm{nor}\subset\mathbb C[t]), so the induced (h\) is finite and surjective.

2. The full scheme pullback (E=F^{-1}(D)\) is étale over reduced (D), hence reduced. Every irreducible component dominates (D): remove the other components to obtain a nonempty open subset of that component; étaleness makes its image open, hence dense in irreducible (D\). Since (C\) is closed in the étale locus and is one-dimensional, it is a component of this full pullback. This remains valid if (F\) is only étale along (C\), by taking the open étale locus containing all of (C\).

3. After forming (N=E\times_D D^\nu\), the map (N\to E\) is finite and (N\to D^\nu\) is étale. Thus (N\) is normal. Each component dominates (D^\nu\), and over (D_\mathrm{reg}\) the finite map (N\to E\) is an isomorphism. It is therefore componentwise birational and is the normalization of all of (E\), including when (E\) is reducible or its components cross. Only now selecting the open-and-closed normalized component over (C\) gives (C^\nu\); restriction of the étale map (N\to D^\nu\) proves that (h\) is étale. Finiteness of this selected map was separately established in item 1.

4. The finite nonconstant (h\) extends to a finite surjective map of smooth projective completions. Riemann–Hurwitz forces the target completion to have genus zero. The complement of (D^\nu\) in that completion is nonempty since (D^\nu\) is a positive-dimensional affine curve. Every point of that complement has a nonempty fibre under the extended map, and all such preimages must be the sole point (\infty\) outside (\mathbb A^1\). Disjointness of fibres therefore forces exactly one target point at infinity. Hence (D^\nu\simeq\mathbb A^1\), with no omitted infinity point. Finally (h\) is a polynomial with nowhere-vanishing derivative, so in characteristic zero it is affine linear.

The explicit reducible-pullback control is consistent with this argument: crossing components are not selected before normalization, and all four finite parameter pairs above its two crossings remain present.

## Surviving conditional suffix and nonclaims

For any actual whole-plane étale polynomial (F\), induction gives that every forward image (C_n=F^n(C)\) has normalization (\mathbb A^1\), and every successive normalization map has degree one. The same one-step result also holds under the weaker, exact hypothesis that (F\) is étale at every point of the current source curve.

This does **not** prove that (C\to D\) is injective: distinct points of (C^\nu\) can still be identified at a singular point of (D\), while the induced map of normalizations is an isomorphism. It supplies no point collision, periodicity, fixed-source conductor bound, injectivity of a singular-curve restriction, or ambient inverse theorem. Étaleness along a single curve also says nothing about Jacobian defects away from that curve.

## Next distinct information target

The next target remains a producer of an actual off-diagonal identification on a specified unrestricted Keller source or its orbit: determine whether the off-diagonal fibre product (C_n\times_{F,C_{n+1}} C_n\) has a point away from the diagonal. This is additional information not supplied by normalization rigidity. Do not infer it from the normalization isomorphism.
