# Compact orbit invisible to completion on a punctured plane

22 September 2026. AUTHOR-PROOF, independent review pending. Owner:
primitive_principal_parts_low. This is a control on Spec C[x,y,y^(-1)],
NOT an original A² Keller source and NOT a JC2 counterexample.

## Carrier and exact implication tested

Set R=C[x,y,y^(-1)], B=C[u], K=C(u), and

    u=y²−x³, v=x, Ω=du∧dv=−2y dx∧dy,
    δ=∂x+(3x²/(2y))∂y, ε=(1/(2y))∂y, a=1/y.

Both derivations preserve R, δu=0, δv=1, εu=1, εv=0 and [δ,ε]=0.
Thus H=R/δR has connection ∇[f]=[εf]. The volume Ω is an invertible
regular volume on this carrier. The primitive v is regular and even an
ambient polynomial; the multiplier −2y is a nonconstant unit of R.

We refute the inference, in this enlarged category of smooth affine
surfaces, from connected fibres, a regular primitive, an entire saturated
marked coefficient lattice generating the source unit ideal, and vanishing
of a compact connection orbit after u-adic completion, to finiteness of
that orbit over B. “Formal vanishing” here means this module completion
or its image in the completed H. It does NOT mean an unproved collection
of local conditions, nor that the entire H completion vanishes. This
control cannot refute an implication which retains the original A² source
and its constant standard Jacobian volume.

## Fibres, generic marking, and full marked lattice

The affine fibres y²=x³+c with y≠0 are smooth: the derivative with respect
to y is 2y, a unit. For c≠0 the polynomial x³+c is not a square in C(x),
so the curve is integral and remains so after removing y=0. For c=0,
x=t²,y=t³ identifies the fibre ring with C[t,t^(-1)]: t=y/x is defined
because x³=y² is a unit, and t^(-1)=x/y. Thus every fibre is connected,
integral and nonempty. Generic geometric integrality follows by the same
nonsquare argument over an algebraic closure of K.

The smooth generic completion E is the plane cubic Y²Z=X³+u Z³,
with unique point at infinity. It has genus one, and x has a double
pole exactly at infinity. Thus the complete reduced pole marking of v
is D={infinity}. The differential dx/y is a nonzero holomorphic differential:
at finite branch points use 2y dy=3x² dx with x≠0, and at infinity the
orders of x,y are −2,−3, giving regular nonzero dx/y. Consequently

    H⁰(E,ω_E(D))=K dx/y,    W=H⁰(E,ω_E(D))/dv=K/y.

Indeed genus one gives dim H⁰(ω(D))=1 (Riemann–Roch), and this displayed
holomorphic differential spans it. In particular all residues are zero.
The actual generic source has MORE punctures: infinity plus the three
points with y=0, x³=−u. These finite points are not poles of v and are
not in D. No claim is made about the coefficient space for the full
source-puncture divisor.

The entire literal marked lattice is

    M=W∩R=B/y.

To prove this, K∩R=B: a reduced fraction p(u)/q(u) in R with q(c)=0
would, upon reducing q(u)f=p(u) in the nonzero fibre ring R/(u−c),
give 0=p(c)≠0. Thus q has no root and is constant. Since y is a unit,
f in W∩R is equivalent to yf in K∩R. Intersection with a K-vector
space proves B-saturation. Its source ideal is R M=R, since y a=1.
This is the full D-marked lattice, not a selected submodule.

## Literal torsion-freeness and nonzero compact class

The kernel of δ on the generic function field is K. A nonconstant
δ-constant would make the transcendence-degree-one field finite separable
over K(r), forcing δ=0; constants algebraic over K lie in K because
the generic curve is geometrically integral. Therefore ker(δ:R→R)=B.
On each fibre δ is nonzero (δx=1), so its function-field constants and
its ring constants are C. If (u−c)[f]=0 in H, write (u−c)f=δg.
Modulo u−c, g is a constant λ. Hence g−λ=(u−c)h in R, and cancellation
gives f=δh. Thus H has no (u−c)-torsion; factoring an annihilating
polynomial proves that H is B-torsion-free.

The class e=[a] is nonzero after localization to K, hence in H.
If a=δh with h in R_K, then d_rel h=dx/y on the generic curve. Viewed
as rational functions on E, a pole of h of order m>0 would give a pole
of dh of order m+1 in characteristic zero. Since dx/y is holomorphic,
h could have no poles, hence would be constant on E, a contradiction.
Thus e is nonzero in compact-curve cohomology, not a logarithmic residue
class masquerading as a compact class.

## Exact global recurrence and infinite divisibility

Direct calculation in R gives

    u ε(a)+(1/6)a = δ(−x/(3y)).                         (1)

Apply ε^n, using [δ,ε]=0 and εu=1. For every n≥0,

    u ε^(n+1)(a)+(n+1/6)ε^n(a)=δ ε^n(−x/(3y)).         (2)

This is an all-n algebraic proof, separate from the bounded oracle.
Let e_n=∇^n e and c_n=∏_(j=0)^(n−1)(−j−1/6), with c_0=1.
All c_n are nonzero. Equation (2) and torsion-freeness embed

    e_n=c_n u^(−n)e in H⊗_B K.

For N=Σ_(n≥0) B e_n, injectivity H→H⊗K proves the literal isomorphism

    N ≅ B[u^(-1)] e ⊂ H,

rather than merely a generic equality. Independence of e over K proves
injectivity of the displayed rank-one parameterization. A finite set of
Laurent polynomials has uniformly bounded negative u-exponents; B-linear
combinations cannot increase their poles. Therefore N is not B-finite.
Also uN=N, so N/u^kN=0 for every k≥1 and its u-adic completion is zero.
Since N⊂u^kH for every k, its image in the completion of H is zero too.
In particular H is not u-adically separated, despite being torsion-free.

The completion of H itself is NOT zero. For b=x²/y², on u=0 the coordinate
t gives dv=2t dt and b dv=2dt/t. The derivative of a rational function
has zero residue, so b is nonzero in

    H/uH = (R/uR)/δ(R/uR).

The compatible sequence ([b] modulo u^kH) is therefore a nonzero element
of the completion of H. This distinguishes the invisible compact orbit
from the surviving full quotient.

## Exact evidence and limits

check_compact_orbit.py works in Q(x,y) with y inverted. It independently
differentiates the stated rational functions for n=0,…,4, verifies (2),
and rejects replacing 1/6 by 1/5 or changing the primitive sign. It also
pulls the special fibre back to Gm and verifies the derivation and nonzero
residue 2 of b dv. results.json records the successful run. The all-n
claim is the Leibniz/commutator proof, never an extrapolation from five
checks. No numerical or characteristic-p inference is used.

Closest source-pinned dependencies: the affine-fibre torsion dictionary
and its independent review, the canonical connection-orbit proof, and
the previous principal-part checkpoint. Their original-plane conclusions
are not transplanted silently: every algebraic step needed on R is proved
above. The decisive lost hypotheses are the global A² carrier and standard
constant volume; the control retains a regular primitive but has extra
source punctures beyond D. No unit-section theorem, bound for actual Keller
orbits, inverse identity, or theorem novelty is asserted. Only the controller
may promote this author proof after a fresh scoped review.
