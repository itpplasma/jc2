# Finite normalizer duality and the source-localization obstruction

2026-09-26. **Scoped no-go / precise narrowing; author result, fresh independent
review required.** Consumer `B0_NEW_GLOBAL_INPUT`; no promotion.
Base HEAD: `ae342cd1c6d02eea13f75dfa98ca61000ad1a6f3`.

**Main narrowing:** for a Noetherian domain R and an R-algebra domain S
whose fraction field is finite over `Frac R`, a nonzero R-valued dual of
the whole source exists **if and only if S is finite over R**. The proof
uses an arbitrary nonzero field functional, not integral trace-perfectness.
The explicit normalizer adapter and finite-stage repair below satisfy every
claimed duality identity but do not bypass this equivalence.

## 0. A nonzero whole-source dual already proves finiteness

**Theorem.** Let `R⊂S` be domains, R Noetherian, and
`[Frac S:Frac R]=μ<∞`. Then

    Hom_R(S,R)≠0  ⇔  S is finite over R.               (D)

Proof. Put `K=Frac R`, `L=Frac S`. Localizing S at the nonzero elements
of R gives L: that localization is a K-subalgebra of finite-dimensional L,
and multiplication by any nonzero element is injective and hence surjective.
Localize a nonzero `φ:S→R` to a nonzero K-linear `λ:L→K`. Choose a K-basis
`b_1,…,b_μ` inside S, clearing R-denominators of a basis of L if necessary.
The R-linear map

    S → R^μ,     s ↦ (φ(sb_1),…,φ(sb_μ))              (5)

is injective. If s≠0, the elements `s b_j` form a K-basis of L, on which
the nonzero λ cannot vanish identically. A submodule of the finite R-module
`R^μ` is finite, proving the forward implication. Conversely, if S is finite,
clear one common R-denominator from the values of any nonzero K-functional
on finitely many R-generators of S. The resulting nonzero functional sends
S into R. No separability, integral perfect pairing, or module freeness is
used. This is a universal proof; finite computations below only check the
separate explicit adapter.

The same obstruction applies to every S-module E: any nonzero `φ:E→R`
restricts, for an element e with `φ(e)≠0`, to the nonzero map
`s↦φ(se)` from S to R. Consequently, if S is nonfinite, then
`Hom_R(E,R)=0` for every S-module E, including the full ordinary or
logarithmic differential module. Finite R-submodules which are not S-modules
escape this statement; they need a separate reconstruction map.

For the actual Keller source, finite S/R gives a finite étale morphism
`C²→C²`. Analytically it is a covering of the simply connected target C²,
so has degree one; normality of R then gives S=R. Thus merely producing a
nonzero global R-valued source dual would itself prove the desired inverse
theorem. This does not forbid a new construction of such a dual; it states
the exact strength of that missing construction.

## 1. Frozen frontier and exact carrier

The intended source is `R=C[P,Q]⊂S=C[x,y]`, `K=Frac R`, `L=Frac S`,
with `J(P,Q)=κ≠0`; `A` is the normalization of R in L. Finiteness of S/R
and a perfect global source trace pairing are not assumed. The question is
whether duality on a genuine finite module supplies a new comparison between
different and conductor contributions at every actual missing branch.

**First gap under test:** a perfect pairing on the finite normalizer does
not by itself pair the entire nonfinite source. A successful repair must
construct its finite module and its boundary bounds from the same source.
The falsifier is the complete marked full-J control below. Scalar determinant,
norm and Fitting rewrites are not a new input.

Use the localized control, never identifying it with the intended S:

    B=C[x,y,1/(xz)], z=x²+1, h=xy−1, u=xz,
    P=z², Q=z³+h/(4x²z), J_(x,y)(P,Q)=1.

Since `y=1/x+4xz(Q−z³)`, its field is `L=C(x,Q)`. The actual normalizer is

    A=C[x,Q]=R[X]/(X⁴+2X²+1−P),       B=A[1/u].       (1)

Indeed the monic relation makes A finite over R, the degree of the rational
map `x↦(x²+1)²` is four, and A is a polynomial ring, hence normal. Any element
of L integral over R is integral over A and consequently belongs to A.
The formula for y and the original formula for Q prove both inclusions in
the second equality. This supplies the exact maps and carrier, not an
abstract cover chosen after marking its sheets.

In the R-basis `(1,x,x²,x³)`, multiplication by x and the trace Gram matrix are

    C = [[0,0,0,P−1], [1,0,0,0], [0,1,0,−2], [0,0,1,0]],

    G = [[4,0,−4,0], [0,−4,0,4(P+1)],
         [−4,0,4(P+1),0], [0,4(P+1),0,−4(3P+1)]].

The different is `(f'(x))=(4xz)=(4u)` and

    A∨ := {a∈L : Tr_(L/K)(aA)⊂R} = (4u)^(−1) A.      (2)

This can be checked without assuming trace-perfectness: the four elements

    (x³+2x)/(4u), (x²+2)/(4u), x/(4u), 1/(4u)

are trace-dual to the displayed basis. Their numerators are an R-basis of
A (unit triangular after reversal), proving (2) and perfection of
`A×A∨→R`. Also `det G=256P²(1−P)`; this is a consistency check only.
The finite-module differential presentation is
`Ω¹_(A/R)=A dx/(4u dx)`, so (2) and the different use the SAME A.

The actual finite-map marks are:

| target divisor | primes of A above it | index | mark in B |
|---|---|---:|---|
| P=0 | x=+i, x=−i | 2 each | both missing |
| P=1 | x=0 | 2 | missing |
| P=1 | x=+sqrt(−2), x=−sqrt(−2) | 1 each | both retained |

All residue degrees are one, with Q unchanged. The factorizations are
`P=(x−i)²(x+i)²` and `P−1=x²(x²+2)`. In particular B is NOT
`A[1/(P(P−1))]`: that target localization would erase the two retained
unramified primes above P=1. The normalizer Jacobian in coordinates `(x,Q)`
is `4u`, while `dx∧dy=4u dx∧dQ` on B. Its finite plane is therefore not
a polynomial Keller replacement for the original source frame.

## 2. First variant: transfer the finite trace pairing to the whole source

For every R-linear map `φ:B→R`, every b∈B and every n≥0,

    φ(b)=P^n φ(b/P^n) ∈ P^n R,

because `P^(−1)=z^(−2)∈B`. The intersection `⋂ P^nR` is zero (use the
P-degree in `C[P,Q]`), hence

    Hom_R(B,R)=0.                                    (3)

The conductor `(A:B):={a∈A:aB⊂A}` is also zero. If a belongs to it, then
`a/P^n∈A` for every n, so a is divisible by `z^(2n)` in `C[x,Q]` for every
n and is zero. More generally no nonzero fractional scalar c∈L has `cB⊂A`:
the valuation at x=i of `c/P^n` tends to minus infinity.

Thus a nondegenerate field trace and the perfect finite pairing (2) coexist
with a zero whole-source R-dual and zero source-to-normalizer conductor.
The first failed implication is the extension of the A-pairing to B with
values in R. Equivalently, any B-dual element would have to lie in every
finite submodule dual computed below. Theorem (D) now explains this vanishing
for every nonfinite source satisfying its hypotheses. It does not refute
new constructions of a nonzero dual from polynomial-source hypotheses.

## 3. Substantive repair: finite submodules and their exact inverse system

Set `M_n=u^(−n)A` for n≥0. Each is a finite free rank-four R-module inside
the SAME field, `B=⋃ M_n`, and direct use of the trace definition gives

    M_n∨=u^n A∨,     M_n×M_n∨→R perfect.              (4)

The transition `M_n→M_(n+1)` becomes multiplication by u after identifying
each M_n with A. The dual restriction maps are multiplication by u on A∨.
Their inverse limit is `⋂u^n A∨=0`, agreeing with (3). A dual element at
one finite stage need not extend even to the next stage. In particular
`1/(4u)∈A∨` fails at M_1: pairing it with `1/u∈M_1` has trace
`Tr(1/(4u²))=1/[P(P−1)]`, which is not in R.

Every finite list of rational functions in B, including coefficients of
the complete factor residue data, lies in some M_n. This makes finite-stage
duality available automatically; the stage n and its allowed boundary poles
remain unconstrained. Every n has the same three missing primes and supports
the positive defects in Section 5. Passing to the whole algebra destroys
the R-valued dual. Requiring the increasing lattice chain to stabilize is
equivalent to requiring B finite over R, contradicted here by `1/P∈B`.

For the intended source, any finite R-module N⊂L containing S makes S finite
over R by Noetherianity. Thus a repair which contains the whole source algebra
in one finite module inserts a finiteness theorem. A finite collection of
source generators or forms does not contain their unrestricted products.

## 4. Completed derived repair and surviving finite-order identity

There is an explicit projective R-resolution of B, using that A is R-free:

    0 → ⊕_(n≥0) A → ⊕_(n≥0) A → B → 0,
    e_n a ↦ e_n a − e_(n+1) ua.

Applying `Hom_R(−,R)` gives the map on products of `M=A∨`
`(a_n)↦(a_n−u a_(n+1))`. Its kernel is zero. Its cokernel is

    Ext¹_R(B,R) ≅ M̂_(u)/M,       Ext^j_R(B,R)=0 (j≥2).   (6)

For the cokernel isomorphism send `(a_n)` to `Σu^n a_n mod M`.
Successive u-adic lifts show surjectivity. If this sum lies in M, the
recursion `b_0=Σu^n a_n`, `b_(n+1)=(b_n−a_n)/u` lies in M and gives a
preimage; here `u^n M̂∩M=u^nM`, immediate for the free A-module M and
its principal-ideal completion. Telescoping proves that the product map
has zero image in the quotient. This proves (6), not just a formal analogy.

Since `(u)=(x)(x−i)(x+i)` with pairwise comaximal factors,
`Â_(u)=∏_(a=0,±i) C[Q][[x−a]]` and `M̂=(4u)^(−1)Â` as a formal free
module. It is nonzero modulo M: the constant sequence `a_n=1/(4u)` maps
to `(4u)^(−1)/(1−u)`, which is not in M because `(1−u)^(−1)∉A`.
The derived dual therefore records completed data at precisely the three
omitted divisors, including their Q-coordinate. It is not a finite
R-valued pairing and does not vanish in this positive-defect control.
Demanding that its existence force the missing-defect sign is falsified by
the same branches below. No additional derived mechanism is claimed.

The valid finite-order conditional suffix is more modest. For finite
R-algebras `C⊂A⊂L` of the same fraction field, separable over K, suppose
their trace duals really satisfy `C∨=d_C^(−1)C` and `A∨=d_A^(−1)A`.
Then adjunction gives

    A∨=Hom_C(A,C∨)=d_C^(−1)(C:A),
    (C:A)=(d_C/d_A) A.                              (7)

Indeed an R-functional on A corresponds to the C-linear map
`a↦[c↦φ(ca)]`; field trace identifies this with multiplication by the same
fractional scalar. This proves the conductor/different comparison on the
same finite modules when the displayed dual generators exist. Neither C
being the whole nonfinite source nor global principal duals may be inserted
without proof. At each retained ordinary cusp the familiar finite pair
`C[[t²,t³]]⊂C[[t]]` has conductor `t²C[[t]]`; that conductor does not
control the separate missing branches in the recentered example.

## 5. Complete curve marks and behavioral calibration

For the SAME P,Q and B put `g=h+8x²z⁴`. The entire original cusp divisor is

    T=Q²−P³=hg/(16x⁴z²).

The denominator is an actual unit of B. Both factors are prime and
comaximal, since `g−h=8x²z⁴` is a unit. Both normalizations are
`C[t,1/(t(t²+1))]`, completed by `P¹_t`. On h and g, respectively,

    x=t, y=1/t,                 z_h=t²+1,
    x=t, y=1/t−8t(t²+1)⁴,       z_g=−(t²+1).

Both have `η_i=dt/t`, while `H_h=z²/(2t²)` and `H_g=−z²/(2t²)`.
Thus `H_i dz_i=z_i²η_i`. On EACH factor the missing points
`0,+i,−i,∞` have defects `+1,−2,−2,+1`; zero is clean and maps to the
nonzero cusp parameter +1 or −1. These are every factor and puncture.

The same-pair recenter `U=P−2`, `V=Q`, `T*=V²−U³` gives a stronger
within-factor check. Its complete normalization is

    t²=(x²+1)²−2, Q=t³, y=1/x+4xz(t³−z³), xz inverted.

The quartic is squarefree and nonsquare, giving one prime curve and genus
one; its two points at infinity satisfy `t~±x²`. All four t=0 cusp points
are retained because z²=2 makes xz nonzero. Each has the full conductor
`t²C[[t]]`. All six finite missing branches (two over each x=0,+i,−i)
have ramification index two for the map t and defect +1. Both infinite
branches also have defect +1. For

    F=(4x²z⁴+h)²−16x⁴z²(z²−2)³,
    T*=F/(16x⁴z²), η_F=dx/(8x³zt³), H_F=1/(16x⁴z²),

the exact identity is `H_F dt=t²η_F`, where `dt=2xz dx/t`. The orders
`(ord η_F,ord H_F)` are `(-3,-4)` over x=0, `(-1,-2)` over ±i,
`(9,8)` at both infinities, and `(-2,0)` at all four retained cusp points.
This simultaneously retains the finite surface normalization, actual marks,
full Jacobian one on B, all cusp conductors, and every curve branch. It
does not combine polynomiality from a different source model.

The exact certificate independently checks differentiation, both full curve
equations, the trace matrices and dual bases, the marked fiber factors,
and normalization substitutions. The positive polynomial calibration is
`P=x,Q=y+x²`, with R=S, trace-dual S, conductor S, and cusp normalization
`x=t²,y=t³−t⁴`; its only missing point is infinity. Two deliberate
mutations are rejected: adding y to the localized Q changes J to `1+4u`,
and dropping x from the claimed different changes the dual-basis pairing
determinant to `1−P`, losing perfection exactly over P=1. These checks
audit formulas; theorem (D) and (6) have the separate proofs above.

## 6. Disposition

**Result:** theorem (D), the exact marked finite-normalizer adapter, and a
scoped no-go for transferring its perfect pairing to the nonfinite source.
The finite-submodule repair is valid but has unconstrained boundary order;
its inverse-limit dual vanishes. The completed derived repair (6) retains
boundary data but imposes no sign in the complete positive-defect control.
The two substantive variants and the already-completed derived calculation
are now stopped; no claim about all possible duality methods is made.

**First gap:** construct from the actual polynomial Keller source either
a nonzero whole-source R-functional (already equivalent to finiteness), or
a finite module with a separately proved source reconstruction and a boundary
comparison that excludes the localized control. A pairing on A or on a
chosen finite list is not that construction.

**Surviving conditional suffix:** finite-order comparison (7) remains valid
with its hypotheses. An actual-source construction of a nonzero R-dual
would prove finiteness by (D). Independently, a genuine all-branch bound
`ord η_i≤ord H_i` would combine with the archived
`Δ=e/gcd(e,I)−1` and its reviewed positive lower bound in the exact RNS
scope. No such construction or bound is supplied here.

**Nonclaims:** no B0 sign proof, JC2 resolution, polynomial Keller admission
for B, perfect pairing on S, universal impossibility of duality, or
promotion of authoritative state. The actual pair and labels remain fixed.

**Next distinct test / strategy implication:** require any proposed finite
curve duality module to specify how its comparison reaches every marked
missing valuation while avoiding a whole-source functional. Test that
specific adapter against the recentered genus-one control, where all cusp
conductors already survive. Retire the automatic finite-normalizer pairing,
finite-stage existence and whole-source-dual shortcuts pending such input.
Fresh independent review and controller disposition remain required.

`freeze.json` records base revision and exact input/output hashes. Only this
capsule was written; no staging, commit, push, shared-state edit, or protected
host operation occurred.
