# Briançon double cover: full fixed adjoint unit ideal without a constant

Status: AUTHOR-PROOF; independent review required. Owner: briancon_double_cover_low.
Source base: 28f19566fb3eeab8d2a34c99e74668c6b950328e.

## Exact implication tested

On the original S=C[x,y], nonsingularity of a polynomial u, the FULL geometric
source boundary E, and source-unit-ideal generation by the FULL fixed adjoint
space U_E do not imply 1 in U_E. In this example the full coefficient space
also avoids K=C(u), has a fixed constant basis and a saturated C[u]-lattice.
There is no rational Hamiltonian primitive. Thus this defeats the proposed
geometric implication with the mate omitted, not the actual Keller producer.
The closest Briançon control had 1 in its full space; this double cover
removes that feature on the same original affine plane. The consumer is the
geometric adjoint producer in PLAN; the decisive checkpoint is simultaneous
full-boundary membership, unit ideal, and exclusion of 1.

Define

    X=x², s=Xy+1, p=Xs+1,
    u=p²(s²+y)−5ps/3−s/3.

The degree of u is 16. The checker computes the exact gradient Groebner basis
[1] over Q, proving that du is nowhere zero over C. Alternatively, away from
x=0 this follows from the reviewed Briançon submersion under the étale map
(x,y) -> (X=x²,y), and on x=0 one has u_y=1. We use the direct exact gradient
computation, so no all-special-fibre literature premise is needed.

## Source-pinned elliptic dependency and double cover

Use only the generic-curve theorem of
`../briancon-volume-low/checkpoint.md`, independently passed in
`../briancon-volume-low/review-astra/review.md`. Its frozen source checkpoint
SHA256 is ae725f58c7565ae693a9b7ed470f39bab77846f9e166b9525c1020cc5dd713c0.
In this paragraph their x is our X and their u is our u. Over K=C(u), its
smooth projective elliptic curve C has

    w=6p³s−(8p²−4p−1),
    w²=(8p²−4p−1)²+36u p³(p−1),
    alpha_old=−3 dp/w,

where alpha_old has divisor zero. The complete missing divisor is P+I_++I_-:
P is the branch p=0,w=−1; I_± are the two infinity points. The retained point
R is p=1,w=+3, equivalently X=0,y=u+1. The reviewed expansions give

    div_C(X)=3P+R−2I_+−2I_-.

Indeed X=(p−1)/s has order 3 at P, order 1 at R, order −2 at each infinity,
and no other zero or pole. All divisors and local orders may be checked over
an algebraic closure of K; the displayed functions and spaces descend to K.

The new generic curve has function field K(C)(x), x²=X. The odd valuations
at P and R prove X is not a square even after extension of constants. Its
smooth projective completion T is therefore geometrically integral. The
map pi:T->C has degree two, ramified exactly at P and R. Riemann–Hurwitz gives
2g(T)−2=2(2g(C)−2)+2=2, hence g(T)=2.

The source affine curve is exactly the finite double cover x²=X of the old
source curve. It is smooth by the gradient certificate; it is consequently
its own normalization. The FULL missing divisor is

    E=P' + I_{+,1}+I_{+,2}+I_{-,1}+I_{-,2}.

Here P' is the unique ramified preimage of P, the infinity points split into
two geometric points each, and R' is retained. Finiteness over the old affine
curve proves that no other missing point occurs. This also follows by
checking poles of x and y: over P, y has a pole; over old infinity x has a
pole; over every old retained point both are regular.

## Volume divisor

The relative volume on the new plane is

    alpha=pi*(alpha_old)/(2x)=−3 dp/(2xw),
    du wedge alpha=dx wedge dy.

This follows from dX wedge dy=2x dx wedge dy, or directly by the independent
source identity −3 Jac(u,p)=2xw. At a ramification point the pullback of a
nonvanishing differential has order one. The complete local data are

| point on T | ord(x) | ord(alpha) | ord(p) |
|---|---:|---:|---:|
| P' (missing) | 3 | −2 | 2 |
| R' (retained) | 1 | 0 | 0 |
| each of four infinity points (missing) | −1 | 1 | −1 |

At all other points alpha has order zero. Thus div(alpha)=−2P'+sum I_{j,a},
whose degree is 2 as required for genus two. In particular alpha is not
logarithmic at P', and no nonzero K-scalar multiple of alpha is logarithmic.

## Full fixed space and entire source lattice

Set B=C[u], V_14={source polynomials of total degree at most 14}, and

    W_E={f in K(T): f alpha in H0(T,omega_T(E))},
    U_E=W_E intersect V_14,     M_E=W_E intersect S.

These are the ENTIRE spaces for the entire geometric source boundary. Set
h=6p²s−8p+4; the reviewed old theorem gives
L_C(P+I_++I_-)=K span{1,p,h}.

The deck involution x->−x preserves W_E (and negates alpha), so every member
splits uniquely as A+xB0 with A,B0 in K(C), each summand still in W_E.
For the invariant summand A, the local orders above impose precisely

    A in L_C(2I_++2I_-−P).

For example at P' one needs 2 ord_P(A)−2>=−1, hence ord_P(A)>=1;
at each infinity one needs ord_I(A)+1>=−1; at R' no pole is permitted.
For the odd summand xB0, alpha*x=pi*(alpha_old)/2, and the condition is
precisely B0 in L_C(P+I_++I_-). At P' it reads 2 ord_P(B0)+1>=−1,
at R' it reads 2 ord_R(B0)+1>=0, and at infinity ord_I(B0)>=−1.
There are no additional constraints elsewhere.

The first divisor has degree three on an elliptic curve, so its Riemann–Roch
space has dimension three. A basis is {p,p²,X}: their required orders follow
from the displayed divisors, and X is not rational in p because it has unequal
orders at the two points above p=0 whereas every rational function of p has
equal orders there. This also proves independence from p,p². Therefore

    W_E=K span{p,p²,X,x,xp,xh}.

This has dimension six, agreeing with g(T)+deg(E)−1=6. The source degrees of
the six basis polynomials are respectively 5,10,2,1,6,14. In particular all
belong to V_14. Their distinct degrees also imply that every nonzero constant
combination has degree at most 14 and cannot be divisible by u−c, which has
degree 16, for any c in C. Reduction modulo u−c and cancellation now prove
that their B-span is saturated in S for every linear factor u−c. Factoring
denominators and clearing K coefficients proves

    M_E=Bp direct_sum Bp² direct_sum BX direct_sum Bx direct_sum Bxp direct_sum Bxh.

Moreover the degrees 16j+d_i, j>=0, for the six distinct d_i above never
coincide. Thus a member of M_E of degree at most 14 has only constant B
coefficients. This proves the exact FULL fixed space

    U_E=C span{p,p²,X,x,xp,xh},    W_E=K U_E,    M_E=B U_E.

The original source identity p−X*(Xy+1)=1 proves S U_E=S (already p,X
suffice). But 1 is not in W_E, hence not in U_E, since alpha has a double
pole at P'. More strongly W_E intersect K={0}. This proves the advertised
countercontrol including fullness, all-special-fibre saturation, and fixed
constant descent on the SAME original plane.

## Smaller complete polar marking and primitive obstruction

There is also a useful exact marked variant. Let D0=P', the entire pole
support of alpha; this is NOT asserted to be a mate-pole marking.
A differential on a complete curve cannot have just one simple pole, since
the residue theorem would force its residue to vanish. Hence
H0(T,omega_T(D0))=H0(T,omega_T), of dimension two. Both x alpha and p alpha
are everywhere holomorphic by the local table. They are independent since
x is odd and p is invariant under the deck involution. Consequently

    W_D0=K span{x,p},   M_D0=B x direct_sum B p,
    U_D0=C span{x,p}.

The same degree/saturation proof applies. Its source ideal is S because
p−x*(x³y+x)=1. All its differentials have zero residues; it still avoids K.
This variant defeats attempts based only on full alpha-pole marking and
constant residues, but makes no assertion of actual mate marking.

Finally there is no rational q on T with dq=alpha. A pole of order m of q
would give a pole of order m+1 of dq in characteristic zero. Since alpha has
exactly one pole, of order two, such q would have exactly one simple pole.
That is a degree-one morphism T->P1, impossible for a genus-two curve. Thus
there is no rational Hamiltonian slice and no polynomial Keller mate.

## Replay and limits

Run `python3 research/autonomous-20260922/briancon-double-cover-low/check.py`.
The coefficient field is Q; lex gradient variable order is x,y, with no
localization or saturation. The behavioral oracle differentiates the expanded
source polynomial, independently eliminates y to the old quadratic equation,
and computes the full gradient ideal. It rejects the wrong volume factor and
an actual critical-point control. The geometric ramification, Riemann–Roch,
and all-special-fibre saturation proofs above are not finite-search claims.
The generic elliptic geometry is reused at its already reviewed scope;
there is no new all-fibres irreducibility claim. No authority edits, novelty
claim, universal exclusion, actual mate, or JC2 counterexample is supplied.
