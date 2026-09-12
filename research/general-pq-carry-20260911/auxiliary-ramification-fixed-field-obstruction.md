# Auxiliary ramification is not an original-plane dicritical

12 September 2026. AUTHOR PROOF with exact SymPy replay; original unrestricted
plane JC2 remains OPEN.

## Derivation-kernel interface

Let (R=mathbb C[x,y]), (L=operatorname{Frac}(R)), and let

    J(P,Q)=kappa != 0,
    D_Q=kappa^(-1)J(P,-),
    D_P=kappa^(-1)(Q_y partial_x-Q_x partial_y).

Then (D_Q(P)=0, D_Q(Q)=1), while (D_P(P)=1). If an algebraic element
(T) over (L) satisfies (D_QT=cinmathbb C), put (H=T-cQ). Then
(D_QH=0). Differentiating the minimal polynomial of (H) over (L) shows
that all its coefficients lie in

    ker_L(D_Q)=C(P),

using the established geometrically integral generic (P)-fibre. Therefore

    L(T)=L(H),       C(P)(H) is a finite extension of C(P).    (1)

This is a valid finite-ramification reduction, but it is not yet a plane-field
descent theorem.

## Universal ramification obstruction

Let (C') be the normalization of the (P)-line in (C(P)(H)). If the cover
has degree (d>1) and were unramified over every finite point, Riemann--Hurwitz
for the projective cover gives

    2g(C')-2=-d-r_infty,

where (r_infty) is the number of points over infinity. This is impossible
for (d>1). Hence a nontrivial cover has a finite ramification point.

Since (P:mathbb A^2	omathbb A^1) is smooth for a Keller pair, its normalized
pullback to (C') is smooth and integral. At a ramified place over (P=a),
with local parameter (u),

    P-a=u^e*unit,       e>1,

and (D_P(P)=1) implies

    ord_u(D_P(u))=1-e<0.                                (2)

Thus preservation of the complete affine normalization by (D_P) would force
the cover to be trivial. This is a useful route to plane-field membership if
that preservation can be proved from the actual retained equations.

## Why it does not close the Magnus object

For the finite Magnus expression

    S=sum_r a_r P^(r/p),

the derivation-kernel identity is instead

    D_Q(S)=0,

not (1). The existing Keller-kernel consumer, which starts from an element
with (D_Q(T)=1), cannot be applied directly. Moreover, if

    g=gcd(p,{r:a_r != 0}),       d=p/g,

then the exact stabilizer gives (L(S)=L(U)) with (U^d=P) on the relevant
branch. For (d>1), this auxiliary cover is ramified over the affine divisor
(P=0), exactly as (2) predicts. That ramification is an affine source centre,
not a dicritical valuation of the original map at infinity.

The remaining G1 obligation is therefore sharper:

    construct an actual original-plane valuation from a nontrivial
    source/Kummer projector or pole of the complete retained object, or prove
    a Keller-specific preservation theorem for the normalized auxiliary cover.

Neither endpoint regularity nor auxiliary-cover ramification supplies that
attachment. The three-puncture control and the singular zero-resultant controls
remain hostile to any shortcut through generic-fibre étaleness alone.

Replay: `check_auxiliary_ramification_fixed_field_obstruction.py`.
