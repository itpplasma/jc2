# Source projection on the full finite normalization

Author proof, 9 September 2026; [fresh independent review](../research/coord-20260922/bp1-normalizer-ruling-pilot/review-luna-max/review.md) passed at the stated `P¹`-projection scope on 24 September. Input repository: `/Users/ert/proj/jc2`, exact HEAD `43eb4a18b29635a8657b602c2afe26895dfcab2b`. This completes the descent construction in Section 4 of `research/stopped-global-ruling-20260909.md`; it does not establish degree one.

**PROVED HERE, at author-proof level:** a suitably chosen linear source projection extends to a morphism on the same full normalization, with exactly the original plane over the affine base chart. Neither boundary components nor singular points are removed. The only external descent inputs are the two standard scheme-theoretic facts cited below.

Let `F=(P,Q):U=A²→Y=A²` be the actual Keller map, let `L=C(x,y)`, and let `A` be the full integral closure of `C[P,Q]` in `L`. Put `X=Spec A`, with its actual finite map `π:X→Y` and original open immersion `U→X`. Write the entire reduced complement as `E=E₁∪⋯∪E_N`. The project establishes these objects and the following resolved model in `docs/plane-boundary-and-fibers.md` and `docs/normalization-boundary-budget.md`.

Resolve the rational extension of `F` by point blowups over the source line at infinity `H_s`, obtaining `p:W→P²_source` and `q:W→P²_target`. Set `W°=q⁻¹(Y)`. There is a proper birational morphism `ρ:W°→X`, and `ρ⁻¹(U)=U`, with `ρ` the identity there.

There is a nonempty Zariski-open set of linear source directions for which a source coordinate `t=ax+by`, with `(a,b)≠(0,0)`, extends uniquely to

    τ:X→P¹,       τ|U=t,       τ⁻¹(A¹)=U.

For every boundary component, `t` has a pole of strictly positive order `m_j`, and

    τ*([∞])=Σ_{j=1}^N m_j E_j,       m_j=−v_{E_j}(t)>0.

The equality is the associated Weil divisor of the actual effective Cartier fiber. The fiber may be nonreduced or disconnected. If `E` is empty, the fiber is empty and `τ` has image `A¹`.

## The source base point

Let `T⊂H_s` be the finite set of images under `p` of all exceptional curves of `p`. Every blowup center is over `H_s`, and there are finitely many point blowups, so `T` is finite and `p` is an isomorphism away from `T`.

The strict transform `H'_s` maps under `q` into the target line at infinity `H_t`. To verify this without any forest classification, put `d=max(deg P,deg Q)`. In homogeneous coordinates `[X:Y:Z]`, the rational map is represented by

    [Z^d : P^h(X,Y,Z) : Q^h(X,Y,Z)].

At least one degree-`d` homogeneous leading form is nonzero. Thus a dense open subset of `H_s` maps to `H_t`. Since `q` is a morphism on `W`, the entire strict transform maps to the closed set `H_t`. In particular, `H'_s∩W°=∅`.

The boundary of `W` consists of `H'_s` and the exceptional curves. Consequently

    p(W°\U)⊂T.

Choose `b₀∈H_s\T`. Choose the nonzero linear form `ℓ=aX+bY` whose zero on `H_s` is `b₀`. The pencil `[ℓ:Z]` has the unique base point `b₀`. Because `p` is an isomorphism above `b₀` and its preimage lies on `H'_s`, there is no point of `W°` above `b₀`. Hence

    h=[p*ℓ:p*Z]:W°→P¹

is already a morphism, without any additional blowup of `W°`. If one resolves the pencil on all of `W`, its additional blowup lies entirely above target infinity and leaves `W°` unchanged.

On `U`, the morphism is `t=ax+by`. Every point of `W°\U` has source image in `T`, where `Z=0` and `ℓ≠0`, so `h` equals `∞` on the entire boundary. Therefore `h⁻¹(A¹)=U`.

The choice can also avoid the finitely many zeros on `H_s` of the nonzero degree-`d` leading forms of `P,Q`. Complete `t` to linear coordinates `(t,z)` on `U`. The direction of a `t`-fiber is `b₀`; evaluating the degree-`d` leading forms on that direction proves `max(deg_z P,deg_z Q)=d`. This optional genericity does not alter the descent or the original finite normalization.

## Descent across every exceptional fiber

For completeness, the properties of `ρ` used here have direct proofs. A rational function in `A` is integral over target regular functions, hence belongs to each normal local ring of `W°`. These functions define `ρ`. Its graph over `Y` is closed because `X→Y` is separated; projection from `W°×_Y X` to `X` is proper because `W°→Y` is proper. Thus `ρ` is proper. Its common function field with `X` makes it birational and surjective. On `ρ⁻¹(U)`, compare `p` with the source-plane morphism obtained from `ρ` and the source coordinates on `U`. They coincide on the dense original `U`, hence everywhere by separatedness. A point outside original `U` maps under `p` to `H_s`, so cannot belong to `ρ⁻¹(U)`.

For `x∈U`, the fiber of `ρ` is its unique original source point. For `x∈X\U`, the whole fiber lies in `W°\U`, where `h=∞`. In particular, every exceptional fiber, including every fiber over a singular point of `X`, is contracted by `h` to a single value.

To turn this into scheme-theoretic descent, take the reduced closed image `Γ` of `(ρ,h):W°→X×P¹`. The map `(ρ,h)` is proper: factor through its closed graph followed by the base change of `ρ`. Therefore its topological image is closed and equals the support of `Γ`. Projection `g:Γ→X` is proper, since `P¹` is proper. Its fiber over each point of `X` has exactly one point, by the preceding fiber calculation. Thus `g` is finite by the proper finite-fiber criterion, [Stacks, Tag 02LS](https://stacks.math.columbia.edu/tag/02LS).

The scheme `Γ` is integral because it is reduced and the image of integral `W°` is irreducible. Over `U`, it is the graph of `t`; hence `g` is birational. Normality of the unchanged `X` now makes the finite birational morphism `g` an isomorphism, [Stacks, Tag 0AB1](https://stacks.math.columbia.edu/tag/0AB1). Compose its inverse with the second projection to obtain `τ`. Then `τ∘ρ=h`, and surjectivity of `ρ` proves `τ⁻¹(A¹)=U` as open subschemes. Uniqueness follows because two morphisms to separated `P¹` agreeing on dense `U` agree everywhere.

This proof does not require a chosen exceptional fiber to be reduced, a chain, or smooth. It also does not replace the finite normalization by a partial extension: the graph projection is an isomorphism onto the original `X` itself.

## Multiplicities and retained scope

The local parameter `1/t` at infinity pulls back to a regular function near every boundary point, nonzero in the function field and vanishing there. Since `X` is integral, it defines an effective Cartier divisor. At each height-one boundary point, the local ring is a DVR by normality; its vanishing order is `m_j>0`. No other divisor occurs because the fiber support is exactly `E`.

Equivalently, let `D_j⊂W` be the divisor dominating `E_j`. Near its generic point, `p*ℓ` is a unit in a local trivialization, since its source image differs from `b₀`. Thus `m_j` is the coefficient of `D_j` in `p*H_s`. These are source pole orders. They do not identify the target residue degrees `f_j`, target ramification indices `e_j`, or field degree `μ`.

Every finite-base fiber is precisely a source affine line, including its scheme structure, because the whole inverse image of `A¹` is the original plane. No assertion about reducedness of the infinity fiber, regularity of `t` as an element of `A`, a second globally regular source coordinate, or exclusion of the coupled finite map `π` follows from this construction. The last exclusion remains the assigned task of the other producer.

The argument uses a plane-specific step: images of exceptional divisors under a sequence of surface point blowups form a finite subset of the source line at infinity. In dimension three, exceptional centers may be curves in the source infinity plane, and a linear pencil has a line of base points there; the same avoidance step is unavailable. The smooth finite-free three-variable control in `docs/control-normalization.md` therefore receives no degree-one conclusion from this argument. Independently, the dimension-free graph-descent lemma itself asserts no such conclusion.

## Sources and evidence

The actual normalization, original open plane, and resolved model were read from `docs/target.md`, `docs/plane-boundary-and-fibers.md`, and `docs/normalization-boundary-budget.md` at the exact repository commit above. The unfinished construction was read from `research/stopped-global-ruling-20260909.md`, Section 4; its Wright comparison is historical context, not an input to this proof. The three-variable control was read from `docs/control-normalization.md`.

The primary external sources actually opened on 9 September 2026 are Stacks Project Lemma 37.44.1, Tag 02LS, and Lemma 29.55.8, Tag 0AB1, linked at their uses. Only their theorem content is used; this proof text was written independently. No Wright partial-extension theorem, classification theorem, or boundary-chain theorem is used. This artifact is a paper argument with its hypotheses checked, not independent review or a computational test.
