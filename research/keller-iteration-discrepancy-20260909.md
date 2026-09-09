# Keller iteration: an integer growth constraint and the escaping-orbit obstruction

9 September 2026. Author argument with independent review. Mathematical
input: `jc2@0e1912721de5c8189a673dfa394b9df7a133f54d`. No terminal JC2
claim or historical novelty claim. The elementary degree
bound and its hypothesis repair are already in
`research/family-liouville-infinity-20260909.md` at that input. The present
packet gives the additional dynamics adapter and its exact endpoint.
Independent review passed for the complete argument at SHA-256
`03dfd590609e362a99f213510fc8b84cd006d2ff9a287a842cdfe60ef2557c3b`,
using the separately checked degree bound and Favre–Jonsson premises.
It checked raw discrepancy scaling, local normal-form hypotheses, the unit
equation, and the curve recurrence. The notation below explicitly uses
primitive divisors and curves with affine-line normalization.

Let `F=(P,Q):A²_C→A²_C` have `J_F=κ∈C*`. Set

    μ=[C(x,y):C(P,Q)],   λ=lim_n deg(F^n)^(1/n).

The limit exists by submultiplicativity of polynomial degree. Assume μ>1
when using the strict dynamical-degree inequality below.

## The discrepancy calculation on actual divisors

Use the same affine volume form `ω=dx∧dy` on the source and target planes.
For a primitive divisorial valuation `v=ord_E`, represented by a prime
on a smooth model, write `A(v)=1+ord_v(ω)`. Suppose raw field pushforward has
the form `F_*v=e w`, where w is a primitive divisorial valuation of the
target function field. At the generic points of these divisors, the
ramification contribution to the order of a pulled-back two-form is
`e−1`: the residue extension is separable in characteristic zero. Hence

    A(v)+v(J_F)=e A(w).                                      (1)

In particular, every iterate of an actual Keller map satisfies

    A(v)=e_n A(w_n),  if (F^n)_*v=e_n w_n.                   (2)

This identity involves raw pushforward, including valuations centered on
the affine target. It does not assert that infinity valuations form an
invariant set.

Suppose v is a missing boundary divisor in the full finite normalization
of the actual Keller extension. Its finite target image is an affine
curve D, so `F_*v=e ord_D`. Since the affine volume form is a unit at the
generic point of D, `A(ord_D)=1`, and therefore

    A(v)=e>0.                                                (3)

Every subsequent image of D is again a curve: F is quasi-finite. The
normal ramification index on each subsequent affine curve is one, since
F is étale there. Thus, with `D_n=closure(F^n(D))`,

    (F^n)_*v=e ord_(D_(n−1)),   n≥1.                         (4)

There is no accumulating ramification index or discrepancy on this
escaping orbit. This was independently identified by
`moment_finiteness_max` before the present packet was frozen.

## The surviving constraint from all iterates

Each F^n is again Keller and has generic degree μ^n. The repaired
horizontal-boundary estimate applies directly to its original polynomial
components; no degree-changing reduction is needed. In particular,

    μ^n≤2 deg(F^n),  hence μ≤λ.                              (5)

For μ>1 this gives `μ<λ²` and `λ>1`.

The external dynamics input is Favre–Jonsson, *Dynamical compactifications
of C²*, Annals of Mathematics 173 (2011), 211–249,
[publisher PDF](https://annals.math.princeton.edu/wp-content/uploads/annals-v173-n1-p06-p.pdf).
Propositions 2.3, 2.5, and 2.6 supply an eigenvaluation ν* in V1, its
divisorial/irrational/infinitely-singular alternatives, and exclusion of
the divisorial alternative when μ<λ. The thinness convention is stated
on p.216; the Jacobian identity on all V1 is used on p.221. These precise
statements and their hypotheses were independently checked by
`moment_finiteness_max`.

Here V1 has `−2≤A≤0` and nonnegative skewness. Thus its thinness is finite,
including at its infinitely singular ends. On the eigenvaluation the
Keller identity gives

    A(ν*)=λ A(ν*),  so A(ν*)=0.                              (6)

An irrational valuation has irrational thinness, so ν* is not irrational.
The cited degree/type alternative therefore implies

    λ is an integer, and ν* is divisorial or infinitely singular. (7)

If ν* is divisorial, its normal ramification index under F is λ, and the
generic surface degree is at least this index. Combining with (5) gives

    ν* divisorial ⇒ λ=μ.                                    (8)

These are necessary restrictions, not an exclusion of either remaining
type. The paper's Proposition 2.8 itself identifies an eigenvaluation
with positive skewness and zero thinness as a criterion for a Jacobian
counterexample; it does not exclude its existence.

## The attracting theorem and the missing branch

Normalize an infinity divisor by `ν=v/b`, where
`b=−v(generic affine linear function)>0`. For a missing divisor (3) gives
`A(ν)=e/b>0`. Its target generic affine linear value is zero. Therefore
the normalizing denominator `d(F,ν)` is zero and ν lies outside V1.

Favre–Jonsson, *Eigenvaluations*, Ann. Sci. École Norm. Sup. 40 (2007),
309–349, [publisher PDF](https://www.numdam.org/article/ASENS_2007_4_40_2_309_0.pdf),
§7.1, Proposition 7.2, and Theorems 7.3–7.4 distinguish the positive-denominator domain
from its escaping endpoints. Their continuous extension at an escaping
endpoint uses the image curve's valuation at infinity. It is not the raw
affine valuation in (4). The invariant subtree's thinness range is in
Theorem A.7(iii), p.342. This domain check was made independently.

On approaching such an endpoint through valuations with `d(F,ν)>0`, the
Keller identity reads `A(F_•ν)=A(ν)/d(F,ν)`. Positive numerator and vanishing
denominator allow thinness to diverge. Replacing this limit by an equation
with a zero scalar multiplying a finite thinness value is invalid.

## The local-normal-form repair also stops exactly

For the infinitely singular alternative the 2011 paper, Theorem 3.1(b)
(pp.222–223), gives a tight compactification and an attracting fixed-point
germ, in local analytic coordinates,

    G(z,w)=(z^λ, a z^c w+B(z)),  c≥1, a≠0, B(0)=0.           (9)

The local boundary is z=0. Write the actual source form as
`ω=u(z,w)z^k dz∧dw`, with u a holomorphic unit and k an integer. Because
these coordinates describe the same lifted map on source and target,
`G*ω=κω`. Direct comparison of the divisor along z=0 gives

    λk+λ+c−1=k,  so c=(λ−1)(−k−1).                         (10)

Put `r=−k−1`; then r is a positive integer and `c=(λ−1)r`.
After canceling the power of z, the unit equation is
`λa u(G(z,w))=κu(z,w)`. Evaluation at the fixed point gives `a=κ/λ`.
Iteration toward the attracting point then forces u to be constant.

Consequently the exact constant-Jacobian condition is compatible with

    ω=u_0 z^(−r−1) dz∧dw,
    G(z,w)=(z^λ,(κ/λ) z^((λ−1)r)w+B(z)).                   (11)

This local identity supplies no contradiction. Its shape is compatible
with genuine polynomial automorphisms: generalized Hénon maps
`H_d(x,y)=(y,y^d−x)` have Jacobian 1, polynomial inverse
`(r,s)↦(r^d−s,r)`, generic degree 1, and degree growth d^n. Their expanding
infinity dynamics cannot be excluded using constant Jacobian alone.

The first missing implication would have to couple the escaping affine
orbit (4) to the separate zero-thinness eigenvaluation, or constrain (11)
using additional global polynomial information. No such coupling was
proved. The raw discrepancy-growth inference is retired.

## A bounded curve repair and its own endpoint

For any nonconstant polynomial parametrization `γ:A¹→A²`, let
`g_γ=gcd(γ'_1,γ'_2)`, defined up to a nonzero constant. Since
`DF(γ)∈GL₂(C[t])`, the chain rule gives equality of ideals

    ((Fγ)'_1,(Fγ)'_2)=(γ'_1,γ'_2),

and hence `g_(F^nγ)=g_γ` for all n.

For an irreducible curve C with normalization A¹, choose its normalization
parametrization ν_C:A¹→C and put `a(C)=1+deg g_(ν_C)`. This is independent
of an affine change of normalization parameter. If the induced map from
the normalization of C to that of F(C) has degree r, it is a polynomial
h of degree r. The chain rule and a Bézout identity between the two
normalized derivatives give

    g_(ν_C) = h'·g_(ν_(F(C)))(h) up to a constant,
    a(C)=r a(F(C)).                                        (12)

Thus the degrees of the successive normalization maps have product at
most a(C), and eventually every transition has degree one. This argument
was screened independently at Sol-low level; screening is not promotion.

For a nonproper-value curve, its forward images occur in the nonproper
sets of successive iterates. That occurrence does not force their
normalization degrees to grow. Nor does growth of their plane-coordinate
degrees imply growth of r. No available Chau leading-data premise supplies
the missing degree-growth assertion. The proposed contradiction at this
last bridge is therefore also retired.
