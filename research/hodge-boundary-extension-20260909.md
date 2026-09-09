# Hodge compatibility and the boundary extension

Author argument, 9 September 2026; independent review pending. **No global invariant is forced by the Keller companion in this attempt.** The actual weight extension has a precise geometric obstruction to lifting invariant puncture classes. Under the constant-unit hypothesis this obstruction is nonzero for every nonzero invariant puncture divisor. The remaining implication would have to use the actual companion to contradict that nonvanishing.

This is a cohomological interpretation of the project's divisor argument, with an explicit connecting class. No novelty over the existing Picard calculation is claimed. It does not use a dimension estimate or an Euler-characteristic identity.

The actual relative-module input is [keller-gauss-manin-poles.md](../docs/keller-gauss-manin-poles.md); generic units and the rational source compactification are established in [irreducible-fiber-genus.md](../docs/irreducible-fiber-genus.md) and [generic-fiber-mordell-weil.md](../docs/generic-fiber-mordell-weil.md).

## The actual family and its two weights

Keep the reduced original Keller pair `(P,Q)` after the checked target-coordinate reduction: every closed fiber of `P` is irreducible, `dP` is nowhere zero on the original plane, and `Jac(P,Q)=κ≠0`. Let `k=C(P)` and let `C_η` be its affine generic fiber. Its coordinate ring has units exactly `k*`.

Resolve the pencil of `P` on the projective source plane. This gives a smooth projective rational surface `W`, obtained by point blowups of `P²`, and a morphism `f:W→P¹` extending `P`. Its boundary is the complement of the original affine plane. Further point blowups over finitely many fibers may be made to give normal-crossing supports where needed; they preserve rationality and the generic curve.

Choose a nonempty open set `B⊂A¹` so that `f_B:W_B→B` is a smooth projective family of connected curves and the horizontal boundary `D_B⊂W_B` is a disjoint finite étale divisor over `B`. All vertical boundary components lie in the removed fibers. Thus

    U_B = W_B \ D_B = P⁻¹(B) ⊂ A².

The punctures need not be individual sections. A connected component of `D_B` can have any finite degree over `B`, with nontrivial permutation monodromy. The argument keeps these components and their degrees.

The cohomology of the open fibers forms an admissible, **graded-polarizable** variation of mixed Hodge structure. Write its rational local system as `V`, with weight-one part `V₁`. The residue sequence is

    0 → V₁=R¹(f_B)*Q → V → L → 0,
    L=ker((D_B→B)*Q → Q)(−1).                         (1)

Here the map defining `L` sums the coefficients of the geometric punctures. The fibers of `V₁` are polarized weight-one Hodge structures, and `L` has weight two and Hodge type `(1,1)`. Its monodromy is a finite permutation representation restricted to the degree-zero subspace. These are the curve specialization of the logarithmic residue and mixed-Hodge construction in Deligne's *Théorie de Hodge II*, Sections 3.1–3.2. This is not a single pure polarized variation; pure semisimplicity cannot be applied to all of `V`.

The compact part has no global invariant:

    H⁰(B,V₁)=0.                                      (2)

Indeed, the global invariant-cycle theorem identifies its invariants with the image of `H¹(W,Q)`. The latter vanishes because `W` is rational. The exact applicable statement is Deligne, Theorem 4.1.1(ii), pp.40–41: a smooth proper morphism over a smooth base, together with a smooth compactification of its total space. Here these are `f_B` and `W`. Pure semisimplicity, Theorem 4.2.6, does not turn (2) into a positive fixed-part statement.

## The connecting class is a divisor class

The first obstruction to lifting an invariant puncture class is the connecting map

    ∂:H⁰(B,L) → H¹(B,V₁).                            (3)

For `λ∈H⁰(B,L)`, an invariant lift to `H⁰(B,V)` exists exactly when `∂λ=0`. This follows from the long exact sequence of (1), without identifying pointwise invariants with a globally fixed vector.

There is a concrete interpretation of (3). Let `D₁,…,D_r` be the irreducible horizontal boundary curves in `W`, and let `d_i` be their degrees over the base. An invariant rational puncture class is a divisor

    D_λ=Σ_i c_i D_i,       c_i∈Q,
    Σ_i c_i d_i=0.                                   (4)

The degree condition in (4) uses the degrees of the closed points of the generic curve. It does not replace them by one after choosing local labels.

The Gysin class

    c₁(D_λ|W_B) ∈ H²(W_B,Q)

restricts to zero on a fiber, by (4). The Leray sequence for the smooth projective family over the affine curve `B` identifies this kernel with `H¹(B,V₁)`:

    0 → H¹(B,V₁) → H²(W_B,Q)
      → H⁰(B,R²(f_B)*Q) → 0.                         (5)

There is no base-cohomology term in degree two because `B` is a noncompact smooth curve. The residue/Gysin sequence for `U_B⊂W_B`, compared with the Leray sequences, identifies `∂λ` under (5) with `c₁(D_λ|W_B)`, up to the harmless global sign convention for the connecting morphism. Concretely, local lifts of the residue vector differ on overlaps by classes from compact-fiber cohomology; that cocycle is exactly the obstruction to making the horizontal divisor's Gysin class zero on the total family. Both constructions come from the same localization sequence.

This also locates its weight. The connecting class is represented by the class of an algebraic divisor. It has type `(1,1)` in the weight-two part of `H¹(B,V₁)`. Weight one for `V₁` does not make this cohomology group have the wrong weight: the cohomological degree raises the relevant weight to two. Thus the puncture class and its possible nonzero obstruction have compatible weights.

A polarization pairing does not turn this class into a vanishing theorem on the open base. In particular, the equality `H²(B,Q)=0` does not make a nonnegative curvature form vanish: such a form on an open curve can be exact and nonzero. An integral over the completed base would have to retain the extension and boundary contributions at every removed value and at infinity. No zero-degree or zero-boundary assertion for that extension follows from the relative exactness of `dQ`.

## Constant units force nonzero obstruction

**Proposition.** Under the compactification and generic-unit hypotheses above, the map (3) is injective.

Suppose `∂λ=0`. Equation (5) gives

    c₁(D_λ|W_B)=0.                                   (6)

The complement `W\W_B` is a union of complete fibers, including the fiber at infinity. Localization in cohomology says that the kernel of

    H²(W,Q) → H²(W_B,Q)

is spanned by the classes of the irreducible components of those removed fibers. This can also be read from cohomology with support: in degree two, the supporting divisors contribute their fundamental classes. After resolving the support, intersections do not add generators in that degree.

Therefore (6) implies that the class of `D_λ` in `H²(W,Q)` is a rational linear combination of vertical divisor classes. Since `W` is a blowup of the projective plane,

    Pic(W)⊗Q → H²(W,Q)

is an isomorphism. Clear all denominators. Some nonzero integer multiple `nD_λ` is linearly equivalent to an integral vertical divisor `Z`. In particular, a rational function `h∈C(W)*` satisfies

    div_W(h)=nD_λ−Z.

Restrict to the generic compact curve. Vertical components disappear, giving

    div_(C̄_η)(h)=n(D_λ)_η.                          (7)

The divisor on the right is supported only on punctures. Hence `h` restricts to a unit on the affine generic curve `C_η`. The hypothesis `O(C_η)*=k*` makes this unit a scalar in `k*`, whose divisor on `C̄_η` is zero. Equation (7) forces `(D_λ)_η=0`. The distinct horizontal curves give distinct closed points of that generic curve, so all coefficients `c_i` vanish. Thus `λ=0`, proving the proposition.

This argument uses rational coefficients throughout the cohomology calculation and clears them before invoking a rational function. It does not infer that a cohomologically trivial divisor is principal on an arbitrary surface: the stated Picard-to-cohomology isomorphism for this rational `W` is the required input. It also does not assume that the generic curve has constant units after arbitrary field extension. Only the actual `k`-rational divisor and the actual `k`-unit group enter.

Combining (1), (2), and this proposition gives `H⁰(B,V)=0`. Thus the absence of a fixed class has a geometric explanation already at the level of the nonsingular polynomial with irreducible fibers. Constant units obstruct the proposed lift; they do not supply a splitting of the mixed extension.

Equivalently, a degree-zero divisor supported on the boundary defines an Abel–Jacobi normal function for the compact family. The underlying local-system extension has class (3). This is the standard extension interpretation of a family of homologically trivial divisors; Hain, *Normal Functions and the Geometry of Moduli Spaces of Curves*, Sections 5.1–5.2, spells out both the Abel–Jacobi construction and its associated `H¹` class. The proposition proves nonvanishing of that class here directly; it does not confuse a nonzero fiberwise Abel–Jacobi value with a nonzero monodromy cocycle.

## A puncture class from the same finite normalization

The actual noninvertible Keller geometry would provide nonzero invariant puncture classes, but the preceding proposition prevents them from lifting without an additional contradictory input.

Keep the full finite normalization `π:X→A²_(P,Q)` and all its boundary components `E_j`. The checked target choice makes each `P|E_j` nonconstant. In the generic curve, each `E_j` gives a closed point `p_j` of degree

    d_j=[κ(p_j):k]=f_j δ_i,
    δ_i=[C(π(E_j)):C(P)]      when E_j lies over D_i.

These points have finite `Q` value. The remaining punctures are the poles of `Q`. Write their full pole divisor as

    D_∞=(Q)_∞=Σ_l n_l q_l,
    deg(D_∞)=μ,

where every `n_l>0` is the actual pole order and every `q_l` retains its residue degree over `k`. The degree is `μ=[C(x,y):C(P,Q)]`, the degree of this generic-fiber map to the `Q` line.

If `N>0`, put

    D_fin=Σ_j e_j p_j,
    a=deg(D_fin)=Σ_j e_j f_j δ_i,
    λ_Q=μ D_fin−a D_∞.                               (8)

The two supports are disjoint and nonempty. Thus (8) is a nonzero `k`-rational divisor of degree zero, and it gives an actual invariant section of `L`. Every finite-normalization component occurs, including components with `e_j=1`. The multiplicities `n_l`, the residue degrees, and the degree factors `δ_i` are retained. Formula (8) is not the normalization's sheet-budget identity; no point correction is redistributed into it.

The proposition gives

    ∂λ_Q ≠ 0.                                       (9)

This is a statement about the punctures of the same actual generic curve, rather than an abstract representation chosen to resemble them.

## Exactness of the actual companion

The Keller identity makes the relative differential `dQ` a nowhere-zero generator of `Ω¹_(C_η/k)`, and makes its relative de Rham class zero. Its meromorphic extension to `C̄_η` has no residues: differentiation of a Laurent series has zero coefficient of `du/u`.

At a pole `Q=c u^(−n)+…`, with `n>0`, the differential has a pole of order `n+1`. Consequently it is not a holomorphic differential, nor a logarithmic differential with a nonzero residue class. The weight-one polarization pairs cohomology classes; the exact class `[dQ]=0` provides no nonzero vector to which positivity can be applied. Integrating its positive area expression across a compactification would also require the boundary terms at these poles.

More explicitly, the actual finite map on the generic curve gives

    div(dQ)=Σ_j (e_j−1)p_j − Σ_l(n_l+1)q_l.           (10)

At a generic boundary point, `P` is a transverse base coordinate along its image, so the ramification index of `Q` on the generic `P`-fiber is the actual `e_j`. The original plane contributes no zero of `dQ`. Formula (10) is a divisor of a meromorphic canonical section, hence represents the canonical class; it is not a principal divisor of a function. Exactness of a meromorphic differential does not change that distinction. It gives no implication from (10) to the vanishing of the degree-zero class (8) or of its Gysin class.

Trying a logarithmic derivative of a target polynomial does not remove this problem. If `H(P,Q)` vanishes on a boundary image, its divisor on the full generic curve includes the zeros on the original affine source as well as the puncture contribution. In symbols, its principal divisor has the form

    div(H(P,Q)) = D_puncture + C_retained,

with all coefficients and pole terms included in `D_puncture`. The retained zero divisor `C_retained` supplies the companion class that balances the puncture class. The form `dlog H(P,Q)` has residues there as well. It cannot be used as a class on the unpunctured original fiber after silently deleting those interior poles. The given exact form `dQ` is not being replaced by this logarithmic form.

The exact first missing bridge is therefore:

    actual Keller primitive Q
       ⇒ ∂λ=0 for some nonzero actual invariant puncture divisor λ,

or some distinct construction of a nonzero global class in the compact weight-one part. Neither follows from (10), from `[dQ]=0`, or from the graded polarizations. Equation (9) shows exactly the contradiction such a new argument would need to produce.

For the local statement in the input report, every finite pole space still has size governed by the **full** `rank(T_a−I)`. The weight filtration is preserved by monodromy, but passing to its graded pieces can lose the extension data. Semisimplicity of the global pure weight-one representation does not make each local monodromy matrix have finite order, and it does not split (1). No vanishing of the local pole spaces was obtained.

## Briançon supplies an actual geometric control

The relevant named example can be checked in primary literature. Set

    s=xy+1,       p=xs+1,       u=s²+y,
    g=p²u−(5/3)ps−(1/3)s.

Artal Bartolo–Cassou-Noguès–Luengo, *Exemples de polynômes dont toutes les fibres sont lisses et irréductibles* (1993), gives this expression on p.16 and analyzes the Briançon example on pp.11–15. It establishes smooth irreducible fibers and a generic compactification of genus one. The generic affine curve has three punctures. The two atypical values are `0` and `−16/9`. Dimca–Sticlaru, arXiv:2406.19795v4, equation (1.5), Theorem 1.7, and Remark 3.1, corroborates the exact coefficients and the smoothness, irreducibility, atypical values, and generic Betti number four. No assertion is made for the surrounding parameter family.

This genuine polynomial on the actual affine plane consequently has the rational compactification, polarized weight-one part, finite puncture representation, and generic constant-unit property used above. Its weight-one part is nonzero. It has nontrivial cohomology and atypical behavior at infinity despite having no affine critical point.

The full Gauss–Manin and minimal-extension features also do not require a companion in this situation. Dimca–Saito's Theorem 0.3 identifies the Brieskorn and full Gauss–Manin modules when the affine critical locus is empty. For any nonsingular plane polynomial with irreducible fibers, the generic-derivation argument gives torsionfreeness of the relative `H¹` module, and the absolute/relative de Rham sequence on `A²` makes its Gauss–Manin derivative bijective. One can see the latter without choosing a Keller frame: the two-column relative de Rham spectral sequence has `H⁰_rel=C[g]`, with base differential `d/dg`, and `H¹_rel` with its Gauss–Manin differential. Since `d/dg` is surjective and the positive-degree de Rham cohomology of `A²` vanishes, the differential on `H¹_rel` is bijective. This is an exact-complex argument, not a finite-rank assumption. The no-point-submodule and no-point-quotient argument in the input report then applies. Briançon therefore gives a geometric control for these ambient module properties, rather than a Kummer local system inserted by analogy.

It does **not** realize the full Keller hypotheses. Indeed it cannot have a polynomial companion: on its genus-one generic compactification choose a nonzero holomorphic differential `ω`. If a companion existed, `dQ/ω` would be a unit on the affine generic curve, hence an element of `k*`. Then `dQ` would be holomorphic on the compact curve, contradicting its pole at any pole of the nonconstant function `Q`. This is the checked genus-one argument already in the project. Thus the feature missing from this geometric control is precisely a nowhere-zero exact relative differential supplied by a polynomial companion. The control does not refute a mechanism that uses that feature successfully in genus at least two.

## Primary provenance and status

- Pierre Deligne, [*Théorie de Hodge II*](https://www.numdam.org/item/PMIHES_1971__40__5_0.pdf), Publications Mathématiques de l'IHÉS 40 (1971), 5–57. Inspected Sections 3.1–3.2, Theorem 4.1.1(ii), Corollary 4.1.2, and Theorem 4.2.6. The compact-family and rational-compactification hypotheses were matched above. Its pure semisimplicity theorem is not used on the mixed extension.
- Richard Hain, [*Normal Functions and the Geometry of Moduli Spaces of Curves*](https://arxiv.org/pdf/1102.4031v4), v4, arXiv stamp 19 October 2013; inspected Sections 5.1–5.2, pp.11–13 of the preprint, for the extension and Abel–Jacobi interpretation. The nonvanishing proof here uses divisor classes on the actual rational surface; it is not an imported normal-function vanishing theorem.
- E. Artal Bartolo, P. Cassou-Noguès, I. Luengo Velasco, [*Exemples de polynômes dont toutes les fibres sont lisses et irréductibles*](https://www.numdam.org/item/CIF_1993__S24__11_0.pdf), Cours de l'Institut Fourier S24 (1993), 11–23. Inspected pp.11–16 for the named example, genus and fiber checks, and the compact formula with the specified coefficients.
- Alexandru Dimca and Gabriel Sticlaru, [*Plus-one generated curves, Briançon-type polynomials and eigenscheme ideals*](https://arxiv.org/pdf/2406.19795v4), v4, 29 July 2024. Inspected equation (1.5), Theorem 1.7, and Remark 3.1 as an exact-formula and fiber-property cross-check.
- Alexandru Dimca and Morihiko Saito, [*Algebraic Gauss-Manin Systems and Brieskorn Modules*](https://arxiv.org/pdf/math/9906129v2), v2, 14 December 1999. Theorem 0.3 was checked with empty affine critical locus; the actual local minimal-extension calculation and full-rank pole formula are retained from the frozen input report.

All pages were inspected on 9 September 2026. The Gysin/Leray proof was derived for this task with the stated rational coefficients and source compactification. No broad literature-status or novelty claim is made. No computation or formalization is used as proof, and independent review remains pending. The actual Keller-to-extension-vanishing implication remains open.
