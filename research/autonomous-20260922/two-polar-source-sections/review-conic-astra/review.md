# Independent conic and source-unit audit

22 September 2026. Fresh independent Astra Low review.

VERDICT: PASS, conditional on the source interface below.

REVIEWED SCOPE: Sections 2–4 of `continuation-max.md`, including singular total spaces and arbitrary nonzero `h`. Source applicability, directional-identity closure and novelty belong to the separate review.

FROZEN INPUTS: Base `abd26e9aa9fcd5307e6dcbdd0e12f73a166cf45c`;
proof SHA256 `ceafae0abd0a5413649285b752207e55448639631b012919891a23fe78477717`;
checker SHA256 `414abe5f41ae9f90239892b3fa16b8214c598bedaef61877892acb04bec11932`;
two-file patch SHA256 `4762b9cda3d9ef5e5fa8fe3c3b26833985c24452eed1ce50c759a8e5745f9ccc`.
All three hashes were independently recomputed.

CONDITIONAL INTERFACE: `Z` is an integral normal surface finite over `A1_u × P1_v`, with generic fibre `P1_C(u)`. Its entire reduced infinity inverse image consists of two disjoint sections, and `f` is smooth along them. Its finite chart `Y` contains the whole original plane `X` openly; every fibre component meets `X`; `u|X` is a submersion; `v∈O(Y)` and `du∧dv=κ dx∧dy`, `κ≠0`. The separate source review must justify these inputs, especially component retention and exhaustive infinity support.

FIRST BAD BRIDGE: none within this interface.

EVIDENCE: Torsion-freeness over `C[u]` gives flatness. Normal surfaces are Cohen–Macaulay; submersion at a retained point makes each component generically reduced, hence every fibre reduced. The hypotheses of [Stacks 0AY8](https://stacks.math.columbia.edu/tag/0AY8) hold, giving connected fibres. Proper flat cohomology via [Stacks 07VK](https://stacks.math.columbia.edu/tag/07VK) gives Euler characteristic one. Finiteness over the product forces each component to cover `P1_v`, hence meet one of the two smooth marked points: there are at most two components. Normalization then gives genus sum plus delta invariant equal to `r−1`. For two components, the unique necessary branch identification already consumes delta one, forcing precisely an ordinary node and smooth rational components.

The marked divisor is Cartier even if `Z` is singular elsewhere. Its line bundle has degrees two or `(1,1)`. Direct normalization gluing proves higher-cohomology vanishing, dimensions `2r+1`, and fibrewise very ampleness. The perfect base-change complex therefore gives free pushforwards and evaluation surjectivity. The induced map is proper with finite fibres, hence finite by [Stacks 02LS](https://stacks.math.columbia.edu/tag/02LS); base change and Nakayama kill its structure-sheaf cokernel. This establishes the relative closed immersion without a smooth-total-space assumption.

The divisor sequence splits over `C[u]`, supplying the section-compatible basis. Fibrewise quadratic multiplication is surjective; its rank-one kernel is free and base-change compatible. The quadratic coefficient of `ab` cannot vanish at any finite base value: that would put the whole infinity line in the conic, contradicting the two reduced zeros of the canonical section. It is consequently a nonzero constant. Product completion gives `xi eta=h(u)`. Flatness of both schemes and Nakayama identify this equation globally; generic smoothness excludes `h=0`.

The displayed volume forms agree, and at a simple root the third chart gives `−dxi∧deta/h′`. At multiple roots only `(xi,eta)=(0,0)` is singular; that point is outside the smooth open plane. Thus restriction is a nowhere-zero polynomial two-form, whose coefficient is a constant unit. The mate identity forces `D(v)=κ/c`.

Independently, mixed-monomial reduction embeds the quotient into `C(u)[xi,xi⁻¹]`: negative coefficients become `c_r h^r`, proving uniqueness for every nonzero `h`. Euler differentiation has zero Laurent constant coefficient, contradicting that identity.

CONTROLS: Blowing up an unmarked fibre point in `P1×A1` shows why two sections alone are insufficient. The punctured `h=1` control permits the nonconstant unit `t−t⁻¹`. The C3 control has surface fibres and does not satisfy this curve argument. The author checker reran successfully: 31 calibrations, not a global-geometry certificate.

REPLACEMENT ARGUMENT: none. UNNECESSARY DEPENDENCIES: squarefreeness of `h`, smoothness of all `Y`, irreducibility of every fibre. NON-CLAIMS: unrestricted JC2 or a fresh source-interface audit. REOPENING CONDITION: changed frozen proof or interface.
