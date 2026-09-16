# R10-10 predictions: full resultant factor duality

Status: frozen before the next symbolic/resultant computation. No theorem is claimed in this file.
Decision: FOLLOW THROUGH on the `H/K` factor split from notes 05--07.

Retain

    P(z)=z^4+u*z^3-z^2+u*z=z*C(z),
    R(z)=q(P(z))-2*xi*C(z)=H(z)K(z),
    u=m/xi,  b=xi^2,

with `H,K` monic of degree `2d`. The complete differential equation is

    D=(8/3)A*B,
    B=4*y*A'-6*A+3*q^2-3*m*q+2*b*y.

## Predictions

1. For an independent target variable `s`, the complete quartic norm should satisfy the literal identity

       Res_z(P(z)-s, R(z)) = D(s).

   This must hold without assuming squarefreeness of `P-s`, `R`, `H`, or `K`.

2. The selected scheme factor should satisfy

       Res_z(H(z), P(z)-s) = A(s)/lambda.

   This should be a direct consequence of the algebra isomorphism `S[z]/(H) ~= S[y]/(A/lambda)` from note 06 and must remain valid over the nonreduced source algebra.

3. Multiplicativity should then force the complementary identity

       Res_z(K(z), P(z)-s) = (8*lambda/3)*B(s).

   Thus `K`, not an unidentified residual factor, is the exact source-cover avatar of the full differential cofactor `B`.

4. At `s=0`, Predictions 2--3 must reproduce the already proved source norms and constant-term relations rather than create a new condition.

5. Differentiating Predictions 2--3 at `s=0` should reproduce the marked reciprocal-root moments. In particular the `H` factor should carry

       sum_(H-roots alpha) 1/P(alpha) = 4*b/m^2,

   while the `K` factor should carry zero first reciprocal moment because `B'(0)=0`.

## Falsifier / boundary

A sign, leading-coefficient, or resultant-orientation mismatch kills the stated formulas and must be repaired before use. Even if all predictions pass, factor duality alone is not emptiness: the next step must use the differential relation between the two resultants, not merely their product.
