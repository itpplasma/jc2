# All-valuation allocation and the Picard–cohomology correction

2 October 2026. Task 6/7; author proof, fresh independent review pending.
Outcome: exact integral Cartier correction and rational canonical Chern
coordinates; scoped no-go for inferring B0 marked conductor allocation from
this comparison. No mathematical status promotion.

## Exact source and inherited inputs

Use ONE arbitrary polynomial Keller pair `R=C[P,Q]⊂S=C[x,y]`,
`J(P,Q)=κ≠0`, fields `K⊂L`, degree μ, and full finite normalization A.
Write `Y=Spec A`, `X=Spec S`, and retain ALL missing divisors `D_1,…,D_m`.
There is no degree cutoff or properness hypothesis. Source normalizer Y is
not the projective T-curve carrier, and missing primes are not silently
identified with its omitted normalized branches.

Existing `docs/finite-boundary-carrier.md` §6 supplies
`Cl(Y)=⊕Z[D_j]` and `K_Y=Σ(e_j−1)[D_j]`. Existing
`docs/normalization-boundary-budget.md` §§2–3 supplies the actual rational
completion W, the connected rational boundary tree D_infty, and the
resolution `ρ:V=W\D_infty→Y`. Its Euler characteristic statement is NOT
new here. Existing `docs/ramification-controls-normalization-singularities.md`
§§1–2 supplies disjoint smooth missing A¹ curves and, on each D_j, at most
one singular point, with analytic pair

    (C²,{u=0})/μ_n,  (u,v)↦(ζu,ζ^qv),
    gcd(q,n)=1,  q≡−e_j mod n,  1<n<e_j.

These input documents retain their independent-review qualifications. The
statements below are exact consequences of those inputs, not a new proof
of their source adapters.

## Integral local correction: Pic is not Cl at quotient points

Put n_j=1 if D_j has no singular point, and otherwise let n_j be its
cyclic quotient order. The analytic local class group is Z/n_j, and the
class of the image of u=0 is a generator: u^n is invariant and defines
nD, while the normal character is faithful. Local algebraic Cartierness
is equivalent to analytic Cartierness here. Indeed, for a rank-one
reflexive module, analytic freeness implies freeness after completion;
faithfully flat completion then gives freeness over the algebraic local
ring. The reverse implication is immediate.

Since every global class has its unique missing-divisor expression and
the D_j are disjoint, restriction to singular germs is diagonal. Thus

    0 → Pic(Y) → Cl(Y)=⊕_j Z[D_j]
      → ⊕_j Z/n_j → 0,
    (a_j)_j ↦ (a_j mod n_j)_j,                         (1)
    Pic(Y)=⊕_j n_j Z[D_j].                            (2)

Surjectivity follows because D_j itself generates its one local summand.
No global principal multiple of D_j is asserted: n_jD_j is Cartier,
and its line bundle is still nontorsion. The distinction between rank-one
reflexive classes and line bundles is the standard normal-scheme one;
see [Stacks, §31.30](https://stacks.math.columbia.edu/tag/0EBK), especially
Lemma 31.30.2. Read depth: that lemma and its proof, 2 October 2026.

In particular K_Y is Cartier exactly when every n_j divides e_j−1.
Its global Q-Cartier index is

    r=lcm_j n_j/gcd(n_j,e_j−1).                       (3)

This is an index calculation, not torsion or vanishing of K_Y.

## The actual integral Chern comparison

For this rational resolved carrier, the algebraic Chern map is

    c1:Pic(Y) → H²(Y(C),Z),   an isomorphism.          (4)

Here is the source-specific proof, including the descent step.

First `Pic(W)→H²(W,Z)` is an isomorphism: W is a sequence of point
blowups of P², and both groups have the pullback-line/exceptional basis.
Divisor localization identifies Pic(V) with Pic(W) modulo the classes of
the components of D_infty. Topological localization gives the same
quotient because

    H³_{D_infty}(W,Z)=H_1(D_infty,Z)=0.

The equality is integral support duality on the oriented compact
four-manifold W; the vanishing uses the actual tree of rational curves.
The image of `H²_{D_infty}(W,Z)` is exactly their component classes.
Consequently `Pic(V)→H²(V,Z)` is an isomorphism, without assuming V affine.

Every exceptional fiber of ρ is a rational tree, so `R¹ρ_*Z=0`.
The low-degree Leray sequence makes `ρ*:H²(Y,Z)→H²(V,Z)` injective,
with image the classes restricting to zero on all exceptional curves.

A line bundle on V with these zero exceptional degrees descends
algebraically to Y. To see the required local step, choose a small Stein
contractible neighborhood B of each quotient point. Its resolved inverse
image retracts onto the exceptional tree. Quotient singularities are
rational, so `H¹(ρ⁻¹B,O)=0`; also `H²(ρ⁻¹B,O)=0`, by proper Leray over
the Stein base and fiber dimension one. The exponential sequence therefore
identifies its analytic Picard group with H². Zero exceptional degrees
make the line bundle analytically trivial there. For algebraic L on V,
proper analytification comparison makes the coherent algebraic module
`ρ_*L` analytically invertible near that point. Faithfully flat analytic
local extension makes it algebraically invertible. The pullback evaluation
is an isomorphism locally at the fibers and off them. Hence L descends.

This proves surjectivity in (4). Injectivity follows from the corresponding
injectivity on V and `ρ_*O_V=O_Y`: a trivial pullback of an algebraic line
bundle on Y is already trivial. The proof does NOT apply to arbitrary
normal affine surfaces with arbitrary singularities or arbitrary completion
graphs; the rational tree and rational quotient hypotheses are used.

Let `η_j=c1 O_Y(n_jD_j)`. Equations (2) and (4) say the η_j form an
integral basis of H²(Y,Z). The canonical reflexive module has the rational
Chern class, defined using a Cartier multiple from (3),

    c1^Q(ω_Y)=Σ_j ((e_j−1)/n_j) η_j.                (5)

One must not assign an integral ordinary line-bundle c1 to ω_Y unless
its Cartier index is one. Equation (5) is nonzero whenever some e_j>1.
Thus the cohomology comparison records the positive canonical boundary;
it does not annihilate it.

## Same-carrier falsifier and its exact limit

`sol-20261002-controls.md` constructs ONE smooth affine Y containing
the FULL original X=A², finite and globally rank-three free over an
explicit target R=C[r,t], with constant units, one missing A¹ E,
`Cl(Y)=Pic(Y)=Z[E]`, and `K_Y=[E]>0`. Its multiplication table is

    x²=rx−tz,  xz=t(t−1),  z²=(t−1)(r−x).

Here n=1 and (4) identifies the nonzero canonical class with a nonzero
integral H² class. Thus topology plus full-plane geometry plus finite
R-freeness plus finite-normalizer multiplication cannot force canonical
torsion. The actual same-source failure is explicit retained ramification:
`J(F)=x−2w`, not a constant. Nothing in this control falsifies a theorem
using the Keller hypothesis to forbid that retained critical curve.

## Why the conductor allocation bridge is still missing

For an admitted literal RNS source, B0-P concerns the COMPLETE projective
curve `T=Q^r−β^rP^s`, all its analytic branches, their original-plane
infinity orders ell_p, and the ACTUAL marked set `z_i(p)∈C*`:

    Σ_{B_fin} c_p ≥ (deg T−3) Σ_{B_fin} ell_p.         (6)

Neither (1) nor (5) contains those branch labels, z_i-values, or contact
orders. Missing-divisor valuations on Y determine normal-domain
membership and the divisor of each multiplication identity. They do not
contain the second coordinate of a curve/point flag valuation on a common
resolution, nor the original-plane infinity valuations absent from Y.

More explicitly, in a smooth local plane chart with reduced
`T=∏_α f_α`, the normalized branch conductor satisfies

    c_α = c(f_α) + Σ_{β≠α} I(f_α,f_β).             (7)

Here the factors are LOCAL ANALYTIC branches, not merely global T_i.
The cross terms are orders of one branch equation on another normalized
branch. The class of a divisor or its generic surface valuation loses
these point orders. Formula (7) explains exactly what information an
all-valuation bridge would have to restore; it is not a marked lower bound.

An exact A multiplication table together with the embedded P,Q and all
required resolution/flag data can in principle retain the full source.
No impossibility theorem for such a richer method is claimed. The scoped
no-go is the inference from its divisor-class, determinant, and Chern
identities alone to (6). Even total adjunction and total contact sums
do not specify which summands belong to the SAME-source B_fin.

First unsupported bridge: an unbounded source-derived inequality forcing
enough orders in (7) specifically at the actual B_fin flags, using BOTH
polynomial outputs and excluding every retained/infinity alternative.
The finite3 control must not be used to transfer this failure to a Keller
source; conversely it excludes any proposed repair that never uses the
constant-Jacobian condition beyond generic finiteness.

Terminal gain: the explicit Cartier-index correction (1)–(5), conditional
on the existing actual-source quotient/tree inputs. No B0-P producer,
canonical-torsion premise, new sheet-budget theorem, or JC conclusion has
been established. Fresh independent review is required before promotion.
