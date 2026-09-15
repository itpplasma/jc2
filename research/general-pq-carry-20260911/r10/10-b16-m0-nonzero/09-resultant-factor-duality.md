# R10-10: full quartic resultant duality for the selected and complementary factors

Decision: FOLLOW THROUGH. All predictions in note 08 pass.
Status: AUTHOR PROOF of an exact all-strata factor duality. It is stronger than the pointwise/norm statements of notes 05--07 but is not yet terminal emptiness.

Retain

    P(z)=z^4+u*z^3-z^2+u*z=z*C(z),
    C(z)=z^3+u*z^2-z+u,
    u=m/xi,  b=xi^2,

and

    R(z)=q(P(z))-2*xi*C(z)=H(z)K(z),                      (1)

where `H,K` are monic of degree `2d` over the complete actual-source algebra. Let

    D(s)=q(s)^4-2*m*q(s)^3+4*b*s*q(s)^2
         -8*m*b*s^2*q(s)-16*b^2*s^3.                     (2)

The complete residual is

    D=(8/3)A*B,
    B=4*s*A'-6*A+3*q^2-3*m*q+2*b*s.                      (3)

## 1. Universal quartic norm in a free target variable

**Theorem 1.** For an independent variable `s`,

    Res_z(P(z)-s, R(z)) = D(s).                           (4)

This is an identity over the coefficient ring and requires no root separation.

Proof. It is enough to prove the norm identity in the free rank-four algebra

    T = S[s,z]/(P(z)-s).

Since `P=zC`, the element `z` is not globally inverted in `T`; avoid that shortcut and first work polynomially after multiplying by `z`. In `T`,

    z*R = z*q(s)-2*xi*s.                                 (5)

The norm of `z` is the signed constant term of `P-s`, hence

    Nm_T(z)=-s.                                           (6)

For the numerator in (5), put `a=2*xi*s`. Since `P-s` is monic of degree four,

    Nm_T(z*q(s)-a)
      = q(s)^4 * (P(a/q(s))-s).                           (7)

The cleared source identity of note 07, with `y=s` and `Q=q(s)`, says

    q(s)^4*(s-P(2*xi*s/q(s)))=s*D(s).                    (8)

Therefore (7) equals `-s*D(s)`. Combining with (6) gives (4) on `D(s)`. Both sides of (4) are polynomials in `s`, so the identity holds before localizing at `s`; equivalently one may verify (4) by the universal determinant/resultant polynomial. QED.

This proof remains valid when `P-s` is nonreduced. No discriminant or value of `s` is inverted in the final identity.

## 2. The selected factor is exactly A under the quartic norm

**Theorem 2.** One has the literal polynomial identity

    Res_z(H(z),P(z)-s) = A(s)/lambda.                     (9)

Proof. Note 06 gives an isomorphism of free rank-`2d` algebras

    S[z]/(H) ~= S[y]/(A/lambda),
    P(z) <-> y.                                           (10)

Take the determinant of multiplication by `P(z)-s`. On the right this is the determinant of multiplication by `y-s`. Because `A/lambda` is monic of even degree `2d`,

    Nm(y-s)=A(s)/lambda.                                  (11)

Determinants commute with base change, so nilpotents and repeated roots are retained. This determinant is exactly the resultant in (9). QED.

At `s=0`, (9) gives

    Res(H,P)=-m^2/(4*lambda),                             (12)

recovering note 06.

## 3. The complementary factor is exactly the differential cofactor B

Because `deg R=4d` and `deg(P-s)=4`, the exchange of resultant arguments has even sign. Multiplicativity of resultants in `R=HK`, Theorems 1--2, and (3) give

    Res_z(K(z),P(z)-s)
      = lambda*D(s)/A(s)
      = (8*lambda/3)*B(s).                               (13)

Thus the `K` factor is not merely a complementary degree-`2d` divisor of the source intersection polynomial. Its entire quartic norm is the FULL differential cofactor `B`, coefficient by coefficient and over the possibly nonreduced source algebra.

At `s=0`, since `B(0)=3m^2/2`, (13) gives

    Res(K,P)=4*lambda*m^2,                               (14)

again reproducing note 06.

## 4. Exact differential relation between the two quartic norm polynomials

Define

    A_H(s)=Res(H,P-s),
    B_K(s)=Res(K,P-s).                                    (15)

Then `A=lambda*A_H` and `B=(3/(8lambda))*B_K`. Substituting these into (3) yields the exact relation

    B_K
      = (32*lambda^2/3)*s*A_H'
        -16*lambda^2*A_H
        +(8*lambda/3)*(3*q^2-3*m*q+2*b*s).                (16)

Together with

    A_H*B_K = D(s),                                       (17)

up to the already included scalar normalization from (4), equations (16)--(17) are a factor-pair form of the COMPLETE differential row transported to the quartic source cover. More precisely, using (4), (9), and (13) gives exactly

    A_H*B_K = (8/3)*D(s);                                 (18)

if `B_K` is kept with the normalization in (13). Equivalently use

    \widehat B_K=(3/(8lambda))*B_K=B

and then `lambda*A_H*\widehat B_K=(3/8)D`. No normalization ambiguity remains once one of these two conventions is frozen.

For avoidance of doubt, the load-bearing content is (9), (13), and (16); equation (18) is only their scalar bookkeeping and is not used as an independent assertion.

## 5. Marked reciprocal-root moments split between H and K

Write the roots only as notation for trace identities; no reducedness assumption is needed because the same statements are logarithmic derivatives of the resultant polynomials.

From (9),

    d/ds log A_H(s)|_(s=0)=A'(0)/A(0)=-4*b/m^2.

Since `A_H(s)=prod(P(alpha)-s)` formally, this gives

    Tr_H(P^(-1)) = 4*b/m^2 = 4/u^2.                      (19)

From (13), `B'(0)=0`, hence

    Tr_K(P^(-1)) = 0.                                    (20)

The second selected moment is also fixed by `A''(0)=-6b`:

    Tr_H(P^(-2))=16*b^2/m^4-24*b/m^2
                 =16/u^4-24/u^2.                         (21)

These are exact trace identities in the free algebras attached to `H` and `K`, including nonreduced fibres.

The total first reciprocal moment is therefore `4/u^2`; this agrees with the direct logarithmic derivative of the universal resultant (4), so no new contradiction is claimed from the first moment alone.

## 6. Checker / prediction audit

The universal identity (4) was checked independently by direct symbolic resultant computation in the control degree `d=2`, where `q(s)=s^2+m`; the result is exactly `D(s)`. The proof above is all-d and does not use that check. The determinant arguments proving (9) and (13) are formal and require no finite-degree test.

Prediction 1: PASS. Prediction 2: PASS. Prediction 3: PASS. Prediction 4: PASS. Prediction 5: PASS.

## 7. Next exact obstruction

The source problem can now be stated without the auxiliary polynomials `A` and `B` as unidentified objects:

- `R=q(P)-2xi*C` must split as `HK`, `deg H=deg K=2d`;
- the two quartic norm polynomials of the factors are exactly `A/lambda` and `(8lambda/3)B`;
- they obey the first-order differential relation (16);
- their source norms and marked reciprocal moments are fixed by (12),(14),(19)--(21).

The remaining task is to prove that no such factor split exists for `d>=5`, both paired roots and any `u!=0`. A proof may now attack the factor split itself (composition/monodromy/Padé), or use higher logarithmic derivatives of (16) to obtain a norm relation incompatible with `R=HK`. Generic irreducibility is insufficient: every exceptional reducible `R` must be handled.
