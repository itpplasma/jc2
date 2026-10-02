# Independent Luna review: periodic source curve

**REVIEW / RESULT** — The conditional theorem is valid under the stated A and B1 inputs, and the candidate also supplies the needed zero- and one-singular-parameter arguments directly. I found no gap in its conditional conclusion. It proves a result only for a curve already satisfying the return hypothesis; it does not produce such a return for a selected Keller nonproper component.

## Frozen review inputs

- Candidate result: `research/jobs/VALUATIVE_DYNAMICS/normalized-curve-collision/periodic-source-curve/astra-ultra-wave-20260926/result.md`, SHA-256 `cbb8bc4ab01e5e266c2e845fce035588ad2d76a7c8e089a5f67fa7f65144dc9d`.
- Capsule output from `python3 scripts/proof_context.py job VALUATIVE_DYNAMICS/normalized-curve-collision/periodic-source-curve`; queue source `docs/lane-queue.yaml`, SHA-256 `db113e15e84bc57aa11201bb267784fc1722792a33a46aaa972228ca3808b28a`; accompanying graph context `docs/proof-graph.yaml`, SHA-256 `7908cecdfee8b1358a78b886de14c59c712eddce219310434205764b5ab4624a`.
- Review base: `d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`.
- Tracked worktree patch SHA-256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` (empty tracked diff).

I treat A (the actual A¹ normalization isomorphism along the image orbit) and B1 (the complete branch/contact cocycle) as conditional inputs, as scoped. The candidate’s affine-length increment is also proved there by the exact sequence for `B_(i+1) ⊂ B_i ⊂ C[t]`; the argument only needs its global quotient-length consequence. No status from the sibling A/B packets is promoted by this review.

## Quantified result and audit

For every entire polynomial Keller map `F: A²_C → A²_C` with constant determinant `κ ∈ C*`, every irreducible reduced plane curve `C` whose normalization is `ν: A¹ → C`, and every integer `m ≥ 1` such that `F^m(C)=C`, put `H=F^m` and `Σ=ν⁻¹(Sing C)`, retaining every normalization parameter over every singular point. Under A and B1:

1. The actual pullback algebras `B_i=(F^i∘ν)^*O(C_i)` lie in the common `T=C[t]` and satisfy `B_(i+1)⊂B_i`. The finite quotient lengths telescope from `i=0` to `m`; since `C_m=C_0`, their total drop is zero. Each inclusion is equality, so each `F:C_i→C_(i+1)` is an isomorphism of singular curves. This does not infer isomorphy from injectivity or from a finite bijection. The endpoint equality of lengths does not assume `B_m=B_0`; the return lift first identifies it as an affine reparametrization, and equality follows from the zero sum.
2. The lift `h(t)=at+b` of `H|C` preserves the actual subalgebra `B_0`, its conductor, its conductor quotient and local algebras, and the full normalization identification relation. Hence it permutes the entire finite set `Σ`. The étale local ambient isomorphism of `H` carries every local branch and every pairwise contact, including branches based at the same singular point. The complete branch/contact preservation claimed in B1 is consistent with, and also follows locally from, this argument.
3. If `k=|Σ|≥2`, `h` has finite order `r≤k` and `F^(mr)|C=id`. For nonidentity `h`, after centering its unique fixed point `c`, every nonfixed orbit has size exactly `r`; thus `r | (k−ε)`, where `ε=1` when `c∈Σ` and `0` otherwise. The proof uses all parameters, not the number of singular image points. If `h=id`, take `r=1`.
4. If `Σ=∅`, `ν` is an isomorphism and `C≅A¹`; no finite-order conclusion follows. If `Σ={s}`, `h` fixes `s` but may scale about it with infinite order. These cases are not conflated with the `k≥2` orbit argument.
5. For `Σ={s}` and infinite scaling multiplier `a`, the Vandermonde argument isolates each monomial in the stable actual algebra `B=ν^*O(C)`. Thus `B=C[u^S]` for a cofinite additive numerical semigroup `S`, where `u=t−s`. The cotangent dimension at the sole singular point is two; indecomposable positive semigroup elements give a basis modulo the square of its maximal ideal. Hence `S` has exactly two minimal generators `p,q≥2`, with `gcd(p,q)=1`, and the actual algebra is `C[u^p,u^q]`. The ambient-to-curve cotangent map is an isomorphism at the singular point because the reduced plane equation has no linear term. The eigenvalues there are `a^p,a^q`, so `κ^m=a^(p+q)`. Therefore if `κ` is a root of unity, every singular periodic curve has finite-order return restriction, including the `k=1` case. If `κ` is not a root of unity, every singular periodic curve must have `k=1` and infinite-order return; the displayed monomial and determinant conclusions apply.
6. If a positive iterate `F^N` fixes any irreducible singular `C` pointwise, writing its reduced equation as `g=0` gives `F^N−id=(gA,gB)`. At a singular point `dg=0`, so `D(F^N)=I` there and `κ^N=1`. This is a restriction on the determinant and the map on `C`, not an ambient identity or finite-order assertion.

The local contact step is sound: a Keller map is étale, and over `C` its map on completed ambient local rings at a point and its image is an isomorphism. Combined with the curve isomorphism, this transports the full branch germs and their intersection multiplicities. The one-parameter semigroup proof uses stability under the actual return pullback and finite codimension; neither requires an assumed ambient coordinate change.

## Gap, surviving suffix, and nonclaims

**First gap: none inside the conditional theorem.** The first missing bridge beyond its hypotheses is a proof of some `m≥1` with `F^m(C)=C` for an actual selected nonproper source curve. The translating cusp control `F=(x+1,y)` correctly falsifies deriving periodicity from A/B1 or constant affine conductor alone; its curves are all distinct and it is not a nonproper-source curve. It therefore does not refute a future source-specific periodicity producer.

**Surviving suffix:** the complete conditional periodic-curve conclusion, including singular-curve isomorphy, full `Σ`, branch/contact transport, the `k=0,1,≥2` cases, the finite return restriction, and the root-of-unity/monomial-semigroup refinement, survives under A and B1. Finite containment of an orbit would yield an eventual cycle only; applying the theorem to that eventual curve does not establish return of the original preperiodic curve.

**Nonclaims:** no periodicity, collision, source-forced bounded defect, or recurring collision is obtained from nonproperness; no singular normalization map is declared injective; no ambient `F^N=id`, inverse, or finite ambient order follows from a finite-order restriction to `C`; no singular curve is substituted for a line in an injectivity theorem; no Jacobian-conjecture obstruction is claimed.

**Next information target:** for one specified nonproper component admitted by the source, prove that its forward orbit lies in an explicit finite family and prove the induced action on that family. To conclude return of that original component, also rule out a preperiod or prove it is itself on the cycle. Test the first proposed source-specific invariance statement and record its first failure if it does not hold.

**Review scope:** independent audit of the candidate result and live capsule only, with A and B1 used as conditional inputs; no source periodicity claim and no parent or shared-state promotion.
