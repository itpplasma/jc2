# B0-20 Astra content-sensitive Euler-pencil control

20 September 2026. **AUTHOR-DERIVATION; fresh Luna review required.**
No JC2 counterexample or closure is claimed.

For a Keller pair define

\[
Y_1=P(Q_y\partial_x-Q_x\partial_y),\qquad
Y_2=Q(-P_y\partial_x+P_x\partial_y).
\]
Then the fields commute, have divergence one, satisfy
`Y_1(P)=P`, `Y_2(Q)=Q`, and have determinant `P Q`. For polynomial vector
fields let `c(Y)` be the gcd of the two coefficients and set
\[
\Delta(Y_1,Y_2)=\det(Y_1,Y_2)/(c(Y_1)c(Y_2)).
\]
An actual polynomial Keller source has `c(Y_1)=P`, `c(Y_2)=Q`, hence
`Delta` is constant. This is stronger than finite fixed-point tests.

## Exact control

In temporary coordinates `a,b`, put
\[
T=1+a^2b,\qquad p=a/T^2,\qquad q=bT^3.
\]
Direct differentiation gives `J(p,q)=1`. The commuting polynomial fields
\[
D=2a^3b\partial_a-3a^2b^2\partial_b,\quad
Y_1=a\partial_a+2D,\quad Y_2=b\partial_b+D
\]
have divergence one and the correct finite pencil eigenvalues, with only the
origin as a finite zero for every positive pair of weights. Yet
`c(Y_1)=a`, `c(Y_2)=b`, and `Delta=T` is nonconstant.

Transport by the polynomial automorphism
\[
a=x+y^2,\qquad b=y+a^2
\]
and use the required canonical correction
\[
K=y^3/3+2a^3/3,qquad
S=-s a b+(2r+s)a^3b^2+(r+s)K.
\]
The highest term of the Euler orbit is
\[
\operatorname{in}(X_{r,s}^kS)=-(r+s)(2r+s)^k
  (12\cdot13\cdots(11+k))a^{6+2k}b^k/3,
\]
so no constant-coefficient spectral polynomial annihilates `S`.

## Meaning and boundary

This is a localized rational Keller control, not a polynomial Keller pair: it
has invariant coordinate curves and fails the literal RNS support rectangles.
It falsifies the adapter
“polynomial commuting Euler pencil + correct finite fixed points + formal
Keller compatibility implies finite canonical-potential orbit.” The surviving
native bridge is the stronger, unproved implication
\[
\text{complete coupled RNS rectangles and }\Delta=1\Longrightarrow O=0.
\]
Luna should replay `J(p,q)`, commutation/divergence, gcd content, the canonical
correction and the leading-orbit formula before considering any promotion.
