# q=3 extreme degree rows and legal target-shear descent

19 September 2026. AUTHOR DISCOVERY / EXACT-COMPUTATION-SCOPED. This note
rederives the extreme-row proposal from the polynomial Jacobian identity. It
uses only the attained normalized P-corner and does not use an Astra result
as evidence. It does not derive a q=3 maximal face, the packet residual
lambda, a constant prefix, or an advertised passport scale.

## Frontier packet and exact claim

Assume

~~~text
P,Q in C[x,y],       J(P,Q)=kappa != 0,
supp(P) subset [0,4] x [0,6],
[x^4 y^6]P = 1.
~~~

Put n=deg_x(Q), e=deg_y(Q), and let

~~~text
p4(y) = [x^4]P,       p6(x) = [y^6]P,
A(y)   = [x^n]Q,       B(x)   = [y^e]Q.
~~~

The attained corner makes p4 monic of degree six and p6 monic of degree
four. The target statement is that n,e are positive and the two extreme
Jacobian rows imply

~~~text
deg(A)=3n/2 <= e,       deg(B)=2e/3 <= n.
~~~

Consequently

~~~text
n=2s,  e=3s,  s>=1,
[x^(2s)y^(3s)]Q = beta != 0.
~~~

This is an actual-degree statement. It does not identify s with any
advertised upper rectangle parameter.

## Extreme x-row

If n=0, then Q=q(y). Since J(P,Q)=P_x q'(y)=kappa is a nonzero constant
in the UFD C[x,y], both factors would be units. This contradicts
deg_x(P_x)=3, forced by the attained x^4 y^6 corner. Thus n>0. The same
argument with y interchanged gives e>0.

For n>0, the coefficient of x^(n+3) in J(P,Q) has no contribution from
lower P or Q bands and is

~~~text
4 p4 A' - n p4' A = 0.                              (1)
~~~

In C(y), (1) says

~~~text
d/dy (A^4 / p4^n) = 0.
~~~

Hence A^4=c_x p4^n for c_x in C*, and degree comparison gives

~~~text
4 deg(A)=6n,       deg(A)=3n/2 <= e.                 (2)
~~~

The same equation also rules out a constant A when n>0; no division by a
vanishing leading coefficient is being made.

## Extreme y-row

For e>0, the coefficient of y^(e+5) is

~~~text
e p6' B - 6 p6 B' = 0.                               (3)
~~~

Thus B^6=c_y p6^e for c_y in C*, and

~~~text
6 deg(B)=4e,       deg(B)=2e/3 <= n.                 (4)
~~~

Combining (2) and (4) gives equality:

~~~text
3n/2 <= e <= 3n/2.
~~~

Therefore n is even, e is divisible by three, and n=2s, e=3s for a
positive integer s. Equality in both coefficient-degree bounds gives
deg(A)=e and deg(B)=n. Their shared northeast monomial has a common
nonzero coefficient beta, so the actual Q corner is nonzero.

## Even s: the legal target shear

Let s=2r. Equations (1) and (3), now with n=4r and e=6r, integrate
without any root choice to

~~~text
A = beta p4^r,       B = beta p6^r.                  (5)
~~~

The coefficient beta is the same in both identities because both are the
coefficient of x^(2s)y^(3s) in Q. Since P has the normalized corner,
P^r has x-leading band p4^r and y-leading band p6^r. Hence

~~~text
Q_new = Q - beta P^r
~~~

has deg_x(Q_new)<2s and deg_y(Q_new)<3s. It is nonzero, because otherwise
J(P,Q)=J(P,beta P^r)=0. Its support remains in the same actual rectangle.

The operation is a legal triangular target automorphism:

~~~text
(P,Q) -> (P,Q-beta P^r),       inverse (P,Q_new)->(P,Q_new+beta P^r).
~~~

It preserves both the Jacobian and the generated subalgebra:

~~~text
J(P,Q_new)=J(P,Q)=kappa,
C[P,Q_new]=C[P,Q].
~~~

Reapplying the extreme-row lemma after each shear gives a strictly smaller
positive scale. Equivalently, the total degree of Q drops because the only
monomial in [0,2s]x[0,3s] of total degree 5s is the cancelled northeast
monomial. Iteration therefore terminates at an odd positive s. This is a
target-side descent statement, not a proof that every odd s is impossible.

## The s=1 and minimal-degree-sum edge

At s=1, deg(Q)=5 and the nonzero top forms are

~~~text
Q_top = beta x^2 y^3,       P_top=x^4 y^6.
~~~

The two extreme equations retain a little more information at this edge:

~~~text
2 p4 A' - p4' A = 0,       A^2 = beta^2 p4,
p6' B - 2 p6 B' = 0,       B^2 = beta^2 p6.
~~~

Thus the leading P bands are squares in this terminal case (with their
monic normalization), although no square-root target shear is being used.

Thus the reverse target shear

~~~text
P_new = P - beta^(-2) Q^2
~~~

is also legal and preserves J and C[P,Q]. The support rectangles imply that
the only total-degree-ten monomial of P is x^4 y^6 and the only
total-degree-ten monomial of Q^2 is beta^2 x^4 y^6. Therefore

~~~text
deg(P_new)<10,       P_new != 0.
~~~

This does not preserve the attained P-corner, so it is not a new application
of the normalized extreme-row lemma. It does give the following precise
minimality corollary. If a nonautomorphic Keller pair with the displayed
corner were chosen globally minimal for deg(P)+deg(Q), the s=1 reverse shear
would contradict minimality when deg(P_new)>=2. If deg(P_new)=0 it
contradicts J!=0; if deg(P_new)=1, an affine source change makes P_new one
coordinate and J(P_new,Q) constant makes Q triangular, so the pair is an
automorphism. Hence a globally degree-sum-minimal nonautomorphic pair in
this slice cannot have s=1.

The surviving conclusion is only that such a minimal nonautomorphic pair,
if it exists, would have odd s>=3. No assertion is made that a general pair
has a minimal representative in this normalized slice.

## Scope, first gap, and nonclaims

The exact lemma is source-faithful at its stated polynomial hypotheses and
does not require a face root, a prefix, a packet-13 reconstruction, or
Keller-specific q=3 passport language. The first open application bridge is
from a literal passport/source sector to an attained normalized P-corner and
to the actual scale s used here. That bridge is not supplied by this note.

Nonclaims: no maximal q=3 face theorem; no lambda nonvanishing; no
prefix-removal theorem; no advertised-scale identification; no exclusion of
odd s>=3; no construction of a mate or nonautomorphism; and no JC2
conclusion. The checker includes non-Keller controls only for the exact
coefficient and shear identities.

## Reproducibility

Base commit:

~~~text
6393f616ff67678fb932804bb44df2ac41dbc2b0
~~~

Run:

~~~text
python3 research/r30-general-polar-rules/check_q3_extreme_degree_shear_descent.py
~~~

The checker output and SHA-256 are recorded after the run.
