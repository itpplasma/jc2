# Auxiliary ramification is not an original-plane dicritical

12 September 2026. AUTHOR PROOF with exact SymPy replay. Original unrestricted
plane JC2 remains OPEN.

## Derivation-kernel interface

Let R=C[x,y], L=Frac(R), and let

    J(P,Q)=kappa != 0,
    D_Q=kappa^(-1) J(P,-),
    D_P=kappa^(-1)(Q_y*d/dx-Q_x*d/dy).

Then D_Q(P)=0, D_Q(Q)=1, and D_P(P)=1. If an algebraic element T over L
satisfies D_Q(T)=c in C, put H=T-cQ. Then D_Q(H)=0. Differentiating the
minimal polynomial of H over L shows that all its coefficients lie in

    ker_L(D_Q)=C(P),

using the established geometrically integral generic P-fibre. Therefore

    L(T)=L(H),       C(P)(H) is a finite extension of C(P).    (1)

## Universal ramification obstruction

Let C' be the normalization of the P-line in C(P)(H). If the cover has degree
d>1 and were unramified over every finite point, Riemann-Hurwitz for the
projective cover gives

    2g(C')-2=-d-r_infinity,

where r_infinity is the number of points over infinity. This is impossible for
d>1. Hence a nontrivial cover has a finite ramification point.

Since P:A^2 -> A^1 is smooth for a Keller pair, its normalized pullback to C'
is smooth and integral. At a ramified place over P=a, with local parameter u,

    P-a=u^e*unit,       e>1,

and D_P(P)=1 implies

    ord_u(D_P(u))=1-e<0.                                (2)

Thus preservation of the complete affine normalization by D_P would force the
cover to be trivial. This is a useful route to plane-field membership if that
preservation can be proved from the actual retained equations.

## The harmless derivative normalization shift

For the finite Magnus expression

    S=sum_r a_r P^(r/p),

the direct derivation-kernel identity is

    D_Q(S)=0.

The existing Keller-kernel consumer is normalized at 1, but this is not a
separate obstruction when the actual retained polynomial part is the Keller
coordinate Q. Define

    T_tilde=Q+S=2Q+S_-.

Then

    D_Q(T_tilde)=1,
    T_tilde in Frac(C[x,y]) iff S in Frac(C[x,y]),

and adding the polynomial Q does not remove or create an affine pole. Thus the
consumer can be applied to T_tilde once the exact complete S and its plane
field membership are established. The real missing premise is that exact
identification and pole control, not the value 0 versus 1 of the derivation.

Moreover, if

    g=gcd(p,{r:a_r != 0}),       d=p/g,

then the exact stabilizer gives L(S)=L(U) with U^d=P on the relevant branch.
For d>1, this auxiliary cover is ramified over the affine divisor P=0, exactly
as (2) predicts. That ramification is an affine source centre, not a dicritical
valuation of the original map at infinity.

The remaining G1 obligation is therefore sharper:

    construct an actual original-plane valuation from a nontrivial
source/Kummer projector or pole of the complete retained object, or prove a
Keller-specific preservation theorem for the normalized auxiliary cover.

Neither endpoint regularity nor auxiliary-cover ramification supplies that
attachment. The three-puncture control and the singular zero-resultant controls
remain hostile to any shortcut through generic-fibre etaleness alone.

Replay: check_auxiliary_ramification_fixed_field_obstruction.py.
