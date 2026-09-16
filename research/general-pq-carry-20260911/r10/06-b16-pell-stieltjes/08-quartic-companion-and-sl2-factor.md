# Source-preserving quartic companion and exact SL2 factor allocation

Status: AUTHOR PROOF, independent review pending. This is an exact reformulation of the FULL `m0=0` actual-source equation and its differential quotient. It is not yet the terminal emptiness theorem.

Fix `d>=5` and one retained paired leading/source branch. Put

    n=2d-1,
    b=xi^2!=0,
    U=A/(b*y),
    C=q/(xi*y^2),
    s=q/(2*xi*y)=y*C/2.

Then

    deg U=n, U(0)=1, U'(0)=-3,
    deg s=d-1, s(0)=0,
    lc(U)=lambda/b, lc(s)=1/(2*xi).

All identities below hold before any squarefreeness or root separation.

## 1. Full residual as a factor with a differential cofactor

Define

    G=4*U'-2*(U-1)/y+12*s^2.                              (1)

The quotient is polynomial because `U(0)=1`. Direct substitution into the ORIGINAL corrected source residual gives the off-shell identity

    3*y*[16*(y*s^4+s^2-1)-(8/3)*U*G]
      = 8*E/(b^2*y^2),                                   (2)

where the left side is understood after `s=yC/2`; equivalently, on every full solution,

    U*G = 6*(y*s^4+s^2-1).                               (3)

Set

    T=1+y*s^2,
    V=G/6.

Then (3) is the exact polynomial Pell/Bezout identity

    s^2*T-U*V=1.                                         (4)

The differential row has not been dropped: by (1),

    3*y*V=2*y*U'-U+1+6*y*s^2.                            (5)

Conversely, (4)-(5), with the displayed definitions and marked data, recover (3), hence the full corrected scalar equation. Thus the zero-source target is an `SL_2` factorization WITH a differential lower-left entry:

             [ s^2   U ]
    S(y)  =  [         ] in SL_2,
             [  V    T ]

    det S=s^2*T-U*V=1,    T=1+y*s^2.                     (6)

The degrees are exact:

    deg(s^2)=deg V=n-1,
    deg U=deg T=n.                                       (7)

At the marked origin

    S(0)=[[0,1],[-1,1]],                                 (8)

because G(0)=-6.

## 2. No localization is needed to invert the source element modulo U

Work over the complete coefficient algebra of a hypothetical actual-source solution; the constants `b,lambda,xi` are units. In

    L = S_coeff[y]/(U/(lambda/b))

multiplication by `y` is invertible explicitly because

    y*((1-U)/y)=1-U=1 mod U.                             (9)

Likewise (3), modulo U, gives

    s^2*(1+y*s^2)=1,                                     (10)

so `s` is a unit with the explicit inverse

    s^(-1)=s*(1+y*s^2).                                  (11)

Define

    z=s^(-1).                                             (12)

Then (10) gives the UNIVERSAL quartic companion relation

    y=z^4-z^2=:P(z),                                     (13)

and the source definition gives

    q(y)=2*xi*(z^3-z).                                   (14)

No square root, discriminant, resultant or coefficient minor has been localized. Repeated roots and nilpotents remain in L.

## 3. The selected fixed-point polynomial and its exact factor H

Write

    h(y)=q(y)/y^2,                                       (15)

which is monic of degree d-2, and define

    J(z)=z^3*(z^2-1)*h(P(z))-2*xi.                       (16)

Then

    q(P(z))-2*xi*(z^3-z)=z*(z^2-1)*J(z).                (17)

The polynomial J is monic of degree

    4d-3=2n-1,                                           (18)

and its three fixed endpoint values are

    J(0)=J(1)=J(-1)=-2*xi.                               (19)

Let Z denote multiplication by z in L and put

    H(z)=det(z*I-Z).                                     (20)

H is monic of degree n. Equations (13)-(14) give J(Z)=0. Because y=P(z), z generates L. Therefore the natural map

    S_coeff[z]/(H) -> L                                  (21)

is surjective. Both sides are free of rank n over the coefficient algebra; a surjection between finite free modules of equal rank is an isomorphism. Hence H divides J LITERALLY, including every nonreduced stratum:

    J=H*K,    H,K monic,
    deg H=n, deg K=n-1.                                  (22)

## 4. The complementary z-factor is exactly the differential cofactor

The base fixed-point polynomial is

    D(y)=y*s^4+s^2-1=U*V.                                (23)

Here V=G/6 has degree n-1 and nonzero constant V(0)=-1. Therefore the same argument can be applied to the complete monic D-algebra and to its factor V: `s` and y are units on each factor because (4) gives `s^2*T=1` modulo U or V and V(0) is a unit.

On the whole rank `2n-1` algebra `S_coeff[y]/D_monic`, z=s^(-1) again satisfies (13)-(16), and z generates because y=P(z). Hence

    S_coeff[y]/D_monic  ~= S_coeff[z]/J.                 (24)

The monic factorization D_monic=U_monic*V_monic gives the standard exact sequence

    0 -> S_coeff[y]/V_monic --*U_monic--> S_coeff[y]/D_monic
      -> S_coeff[y]/U_monic -> 0.                         (25)

Multiplication by z preserves this sequence. Characteristic polynomials multiply, so the degree-(n-1) quotient K in (22) is EXACTLY the characteristic polynomial of z on the differential-cofactor factor `V=0`.

This is the key strengthening over a norm-only quartic allocation: H and K are not arbitrary complementary factors of J. H is the U factor and K is the full differential quotient G/6.

## 5. Exact norms and endpoint products

Because P(z)=z^4-z^2 and (19),

    Res(P,J)=J(0)^2*J(1)*J(-1)=16*xi^4=16*b^2.           (26)

On the U factor, multiplication by P(z) is multiplication by y. Since U/(lambda/b) is monic of odd degree n with constant b/lambda,

    Res(H,P)=Norm_U(y)=-b/lambda.                         (27)

Consequently

    Res(K,P)=-16*b*lambda.                                (28)

This also agrees directly with the differential cofactor: its leading coefficient is

    lc(G)=3/(8*b*lambda),                                 (29)

so V=G/6 has leading coefficient 1/(16*b*lambda), while V(0)=-1; because deg V=n-1 is even, its y-norm is exactly -16*b*lambda.

Finally (19),(22) retain all three endpoint products

    H(0)K(0)=H(1)K(1)=H(-1)K(-1)=-2*xi.                 (30)

None of (26)-(30) is by itself a contradiction.

## 6. Relation with the old two-sheet cover

The quartic is the rational refinement of the canonical quadratic cover. If `zeta^2=1+4y`, then on the selected branch

    zeta=1-2*z^2,
    y=z^4-z^2.                                           (31)

Substitution into P3 gives the exact difference-of-squares identity

    (q(P)-2*xi*(z^3-z))*(q(P)+2*xi*(z^3-z))
      =4*b*P(z)*[U(P(z))-z^2*M(1-2*z^2)].                (32)

Thus every H root is simultaneously a root of the selected old sheet factor M, with the ramified collision `2z^2-1=0` retained rather than divided away.

The full four-sheet pullback is explicit. Put

    X=z*s(P(z)).

Then

    z^2*D(P(z))
      =(X-1)*(X+1)*((z^2-1)*X^2+z^2).                   (33)

The selected factor X-1 is exactly J/(2xi). This explains why the quartic companion has degree 2n-1 rather than introducing a larger hidden solution set.

## 7. What remains and next decision

The complete m0=0 source problem is now equivalent to the existence of the special SL2 pair (4)-(5), or equivalently to a factorization J=H*K in which H and K are the characteristic polynomials of the two differential factors U and G/6.

The norm and endpoint equations are compatible, so declaring them an obstruction would be false. The next step is to transport the DIFFERENTIAL relation (5), not only the product (4), through the quartic companion and derive the induced Wronskian/Padé relation between H and K. A terminal proof must show that relation cannot hold with the three endpoint products (30) and the paired leading data.

PERSISTENCE DECISION: FOLLOW THROUGH on this exact factor pair. If the transported Wronskian is tautological, pivot to an algebraic discriminant/resultant of the same SL2 system rather than reverting to arbitrary ODE solutions.
