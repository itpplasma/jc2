# Independent review: unweighted residue primitive

**Disposition: PASS WITH SCOPE.** Reviewed the current frozen result and patch, not the earlier snapshot. The local-to-global argument is valid for the Astra memo's carrier: an affine normal surface whose singularities are all quotient (more generally, rational), resolved isomorphically over `X=A^2`, with complete SNC boundary `E`, regular extension of `dx wedge dy`, and vanishing normal residues on every component. This is an abstract conditional sufficiency result. It gives no new existence consequence or contradiction for actual Keller pairs.

## Freeze and provenance

The current bytes match `freeze.json`:

- `result.md`: `66d9cae2172c08861dacf705c32e044a29a101638874970b408e356a70957be7`
- `candidate.patch`: `3607d2d1d02578ecc92cf75bb4ba583d115cd8c5bba6af141be12ccacef18835`

The candidate patch is exactly the 115-line addition of the current result. The frozen Astra memo and volume-boundary input hashes also match. The current worktree versions of `docs/proof-graph.yaml` and `docs/queue/w16.yaml` differ from their freeze hashes; their contents at the pinned base commit `bb3bd1a3ab9a2deb78917c37715110999ae7828f` match the recorded hashes. Those current shared-state edits were not used in the mathematical review.

## Mathematical checks

1. **Direct-resolution `H^1` argument.** For a resolution of a rational surface singularity, `R^1 mu_*O=0` and `mu_*O=O_Y`. Since `Y` is affine, Leray yields `H^1(Ytilde,O)=0`. This avoids the invalid smooth-projective-compactification shortcut. The hypothesis must mean that every singularity of `Y` is quotient/rational; the result refers to quotient points and the memo specifies complete quotient singularities, which is the scope used here. Without rational singularities this vanishing is not established.

2. **Local polar primitive criterion.** With `d omega` regular, the polar part is closed. In smooth coordinates at a smooth component or an SNC crossing, Laurent integration removes all non-logarithmic polar terms in characteristic zero. The remaining obstructions are the normal logarithmic residues for each component. Conversely, a local meromorphic primitive is necessary. Including exceptional curves in `E` ensures quotient-resolution components are tested too.

3. **Global section and lift.** Compatible local primitives define a section of `PP^0_E`; on overlaps their differences have regular differential and hence cannot have a pole in characteristic zero, so their principal-part classes agree. The connecting class lies in `H^1(O)` and vanishes by the preceding resolution argument. The lift is regular on `X`; because `X=Spec C[x,y]`, it is a polynomial. Its differential cancels the full polar class, including crossing data.

4. **Actual Keller pairs.** The stated identity `P dQ-kappa*x dy=dH` already gives the polynomial primitive; after scaling, `x dy+d(H/kappa)=kappa^{-1}P dQ` is regular on the resolution. The packet correctly treats its abstract theorem as adding no existence consequence for actual Keller sources and claims no W16 exclusion.

The local example `x=u^-1, y=v` is a valid control: the normal residue vanishes, but `d omega` has a pole, which `dh` cannot alter. It is correctly not claimed to arise from the full finite-normalization carrier.

## Scope note

For citation, retain the rational/quotient-singularity hypothesis explicitly: affine normality alone does not imply `H^1(Ytilde,O)=0`. Under the memo's stated complete-quotient-singularity carrier, this is a scope clarification and not a gap in the sufficiency proof. No graph, queue, PLAN, or theorem status was changed.
