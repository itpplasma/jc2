# Global ruling pivot: unfinished handoff

Status: research stopped at the user's request. No universal producer, boundary exclusion, or polynomial inverse was obtained. The calculations below are author arguments without independent validation. The direct ruling construction in Section 4 was still being checked when the stop arrived and is not an admitted theorem.

Input read: `/Users/ert/proj/jc2` at the controller's initial `c491ae23f58c959d4f9df8e4130a191778fcc011`. The controller subsequently reported `6efef61`; this worker did not reintegrate against that revision. No repository file, dashboard, commit, or formalization was changed. This is the sole output artifact.

The fixed object is the actual normalization `R=C[P,Q] ⊂ A ⊂ S=C[x,y]`, `X=Spec A`, with finite `π:X→A²`, original open plane `U=Spec S`, and the entire boundary `E₁,…,E_N`. The actual residue degrees `f_j`, ramification indices `e_j`, and point corrections remain in

    μ−1 = Σ_j e_j f_j + B.

No ruling degree, fiber multiplicity, or local quotient index is substituted for any `f_j` or for `μ`.

## 1. What negative logarithmic Kodaira dimension supplies

For a smooth resolution `X̃→X` that is an isomorphism over `U`, the inclusion `U⊂X̃` gives an injection of logarithmic pluricanonical sections after a common smooth compactification. Since the logarithmic Kodaira dimension of `A²` is minus infinity, that of `X̃` is also minus infinity. The same monotonicity applies to the smooth locus `X_reg`, which contains `U`.

This does not justify applying the smooth **affine** surface ruling theorem to `X̃` or `X_reg`: a resolution with exceptional complete curves need not be affine, and deleting isolated singular points from an affine surface need not leave an affine surface.

For **smooth affine** `X`, the checked classification statement does provide an affine-line fibration `X→C`, with generic fiber `A¹` over the function field of the base. The base can be complete. It does not identify the restriction to `U` with a source coordinate projection, prove that boundary components are vertical, give reduced special fibers, or make a second source coordinate integral over `R`.

Primary source inspected: A. Dubouloz and T. Kishimoto, *Families of affine ruled surfaces: existence of cylinders*, arXiv:1408.1328v1, Introduction and Theorem 2 (initial pages), [author preprint](https://arxiv.org/pdf/1408.1328); published DOI [10.1017/nmj.2016.22](https://doi.org/10.1017/nmj.2016.22). It states the smooth affine equivalence and attributes the classical algebraically closed case to Miyanishi–Sugie. No extension of that theorem to our singular normalization was checked.

## 2. Wright identifies the precise historical obstruction

D. Wright, *Affine surfaces fibered by affine lines over the projective line*, Illinois J. Math. 41 (1997), 589–605, is directly relevant. The author-uploaded published-paper text was inspected at the following scopes:

- Conjecture 3.2 and Theorem 3.3, pp.599–601: exclusion of a Keller restriction on an affine `A¹` bundle over `P¹` is explicitly posed as a conjecture; a nonzero first gluing coefficient is excluded by the theorem.
- Theorem 4.3 and its construction, pp.603–605: a hypothetical Keller map yields a normal affine partial extension of the original plane with one added boundary curve and a morphism to `P¹` whose restriction to the plane is a source coordinate projection. The final remark leaves the multiplicity of the fiber at infinity unresolved, including in the smooth-integral-closure case.

Primary paper access: [author-uploaded published paper](https://www.researchgate.net/publication/258233253_Affine_surfaces_fibered_by_affine_lines_over_the_projective_line), DOI [10.1215/ijm/1256068982](https://doi.org/10.1215/ijm/1256068982). The direct publisher PDF request returned a security page; the inspected rendering was the ResearchGate text of Wright's own upload. Some formulas have poor OCR, so the calculation in Section 3 is supplied independently in its own notation.

The partial extension in this reduction must not be relabeled as the full normalization. In particular, retaining only one boundary component can lose finiteness of the morphism to the affine target. The full normalization, all `f_j`, and all correction terms remain necessary for any argument using the project's fixed budget.

This is a comparison with a precise published question, not evidence that the question has been resolved since 1997. No current-status literature audit was completed.

## 3. The gluing residue and why the existing positive-canonical control survives it

Here is the already-derived calculation in independent notation. Suppose an affine-line bundle is covered by plane charts `(t,z)` and `(s,ξ)`, with

    s=1/t,    z=s^m ξ+a(s),
    a(s)=a₁s+⋯+a_(m−1)s^(m−1),    m≥2.

The original plane is the `(t,z)` chart, and its complement is `E={s=0}` in the second chart. Direct differentiation gives

    ω=dt∧dz=−s^(m−2) ds∧dξ,
    α₀=−z dt=s^(m−2)ξ ds+a(s)s^(−2)ds,
    dα₀=ω.

The residue of `α₀` along `s=0` is `a₁`. If a global regular one-form `β` had `dβ=ω`, then on the original plane `β−α₀` would be a closed polynomial one-form and hence `df` for a polynomial `f(t,z)`. Viewed in the second chart, `f` is a rational function. Its differential has zero residue: termwise differentiation of its Laurent expansion cannot create a constant coefficient of `ds/s`. A regular `β` has zero residue as well. Therefore

    existence of a global regular primitive of ω ⇒ a₁=0.

If the chart coordinates support a polynomial Keller pair that extends regularly to this surface, then `P dQ/κ`, where `dP∧dQ=κω`, is such a global primitive. Thus the nonzero-first-coefficient obstruction applies to the coupled map itself.

It does not exclude the repository's actual surface control `X_d`, `d≥2`. That control has, up to a harmless sign in the fiber coordinate,

    m=2d,    a(s)=−s^d.

Here `a₁=0`, and the displayed primitive is regular. Its canonical zero divisor `(2d−2)E` is compatible with the ruling and the original open plane. Consequently, the newly checked ruling literature does not invalidate the existing positive-canonical/exactness control or produce the missing finite target morphism.

The restriction `a₁=0` is only a necessary condition. No exclusion of all remaining gluing data was obtained. Repeating canonical degrees or primitive exactness does not supply the next step.

## 4. Unfinished candidate for a ruling on the full actual normalization

Before the stop, the following direct construction had been reached but not fully audited.

On the project's resolved actual map `W→P²_source`, every component lying over the affine target and outside `U` is in a boundary forest over one of finitely many points of the original source line at infinity. Choose a linear source projection whose pencil base point on that line avoids those points. Resolve that projection at its base point. This additional modification lies over target infinity, so it should not change the open resolved surface above the affine target. The projection is then constant with value infinity on each of the affine boundary forests.

The intended next step was to descend this morphism through the proper birational map from the resolved affine-target surface to the **same** `X`. If the descent is valid everywhere, it gives

    τ:X→P¹,    τ⁻¹(A¹)=U,

with the restriction to `U` an actual linear source coordinate, and with a special fiber

    τ*([∞])=Σ_j m_j E_j,    m_j>0.

The `m_j` here would be source-coordinate pole orders. They are unrelated by definition to the target residue degrees `f_j`; neither list may replace the other. The special fiber could be disconnected and nonreduced.

The stopped attempt did **not** complete the descent/hypothesis audit or establish that this construction adds a theorem absent from the existing project. Do not promote it on the strength of this handoff. Even if proved, it would not give a regular source coordinate in `A`, a second polynomial coordinate regular across the boundary, reduced infinity fibers, or exclusion of the coupled finite `π`. The source coordinate defining `τ` has poles on the boundary and is a morphism to `P¹`, not an element of `A`.

## 5. Exact first gap and retained scope

The ruling pivot does not currently furnish the unrestricted proof. For the generic smooth affine classification route, the first missing bridge is compatibility of a supplied ruling with the particular original-plane boundary. The direct construction above may address that bridge, but was unfinished.

After such compatibility, the next obstruction is exact: a complete-type affine-line ruling with a boundary fiber and an exact canonical form still does not exclude a finite morphism `π` restricting to a Keller map on the original plane. Wright's Conjecture 3.2 already isolates an especially simple bundle version. The coefficient regime surviving the residue calculation contains the repository's explicit `X_d` controls. Finiteness of the **full** normalization has not been used to eliminate that regime, and deleting all but one boundary component would discard that premise.

No universal inequality, arbitrary-fiber rationality theorem, boundary-preserving additive-group action, or source-coordinate integrality theorem is asserted. No tests, external review, or formal checks were run for this handoff. The user stopped the research; there is no ongoing producer attached to this file.
