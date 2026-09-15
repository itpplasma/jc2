# R9-08: unified full-equation connection identity and polynomial matrix form

Status: AUTHOR DERIVATION. This is valid for BOTH `m=q(0)` strata in the corrected `c=0,b!=0` scalar system. It is a full-residual equivalence, not a local or ramification-only condition.

Let

`R=1-2yT`, `T=N/P` reduced, `P(0)!=0`, `gcd(P,N)=1`,

and retain the reviewed exact reconstruction

`q^2-2mq+4by=4 A R`.                                      (1)

Retain the reviewed exact residual

`F_T=A'-6yT^2 A-b(1+3yT)+(3/2)m q T=0`.                   (2)

## Theorem 1 — the full residual is a one-line connection identity

From (2),

`A'-b = 3T[2yTA+by-mq/2]`.

But (1) gives

`A-q^2/4 = 2yTA+by-mq/2`.

Therefore

`A'-b = 3 T (A-q^2/4)`.                                  (3)

Conversely, substituting the second displayed reconstruction identity into (3) gives (2). Hence under (1), equation (3) is EQUIVALENT to the complete residual.

This is the sought connection formulation in its simplest form:

`T = (A'-b) / [3(A-q^2/4)]`                               (4)

as an identity of rational functions, with no division being used at an individual zero.

## Corollary 2 — two exact denominator divisibilities

Clear (3):

`P(A'-b)=3N(A-q^2/4)`.                                    (5)

Since `gcd(P,N)=1`,

`P | (A-q^2/4)`.                                          (6)

Independently, clearing (1) gives

`(q^2-2mq+4by)P=4AD` with `D=P-2yN`.

Because `gcd(P,D)=1`,

`P | A`.                                                   (7)

Combining (6)-(7),

`P | q^2`.                                                 (8)

Thus denominator-square divisibility holds in BOTH m strata and follows without naming contacts, simple-A roots or regular roots. Equation (8) by itself does not imply `S=1` and is not an exclusion.

Write the exact polynomial quotients

`A=P Z`,                                                   (9)
`A-q^2/4=P Y`.                                             (10)

Then

`q^2=4P(Z-Y)`,                                             (11)
`(PZ)'=b+3NY`.                                             (12)

Equation (11) retains the complete square class of the source polynomial.

## Theorem 3 — determinant/source matrix

Using (1), (9)-(11), a direct rearrangement gives

`P Y-2yN Z = by-mq/2`.                                    (13)

Indeed (11) inserted into (1) yields

`4P(Z-Y)-2mq+4by=4ZD`,

and `P-D=2yN` gives exactly (13).

Therefore every full solution produces the polynomial matrix

`M = [[P, 2yN], [Z, Y]]`                                  (14)

with

`det M = by-mq/2`,                                        (15)
`P(Z-Y)=q^2/4`,                                           (16)
`(PZ)'=b+3NY`.                                             (17)

Conversely, (15)-(17), together with the definitions `T=N/P`, `A=PZ`, recover (1), (3), and hence the full corrected residual. Thus (14)-(17) are an exact polynomial compatibility system.

The degree pattern is

`deg P=deg(2yN)=ell`,
`deg Z=deg Y=2d-ell`,                                     (18)

while the determinant collapses from the generic degree `2d` to degree at most d (`mq`) in the `m!=0` stratum, and to degree one (`by`) when `m=0`. This is a global Padé-type cancellation, not a finite-root assumption.

## Corollary 4 — completed-square Pell relation, both strata

From (1) and `A=PZ`,

`4DZ=q^2-2mq+4by`.

Complete the square:

`D Z - ((q-m)/2)^2 = by-m^2/4`.                           (19)

For `m=0`, `Z` has a marked factor y and (19) reduces, after the normalization of the preceding checkpoint, to the differential Pell equation `D K-yC^2=1`.

For `m!=0`, after the legal source rescaling `x=4by/m^2`, (19) is a two-marked-point polynomial Pell-Abel relation with right side proportional to `x-1`; no such rescaling is used to erase the original q/A source conditions.

## Corollary 5 — huge shifted-derivative gcd

Equations (5)-(10) give the exact factorization

`A'-b=3 N Y`,                                             (20)
`A-q^2/4=P Y`.                                            (21)

Thus the same polynomial Y of degree `2d-ell` is simultaneously the quotient of `A-q^2/4` by the pole denominator and the complete complementary factor of the shifted derivative `A'-b`. This is stronger bookkeeping than `P|q^2`; any terminal argument may attack Y directly without splitting complex roots.

## Adversarial controls

- (3) uses the COMPLETE residual and reconstruction; it is not a local-prefix identity.
- (8) is necessary but not terminal and cannot be upgraded to a squarefree claim.
- The determinant in (15) is not constant when `m!=0`; treating it as an SL2 matrix would be false.
- Cancellation of A or Z in a polynomial identity is only used as cancellation in the integral domain `C[y]`, never at a chosen root.
- The m=0 SL2 normal form in the prior checkpoints is the specialized, source-normalized form of (14)-(17), not a separate hypothesis.

## Prediction before the next attack

The new target is to combine the two factorizations through Y. In particular, zeros of Y are exactly points where `A=q^2/4` and `A'=b`; their total multiplicity is `2d-ell`. A strict obstruction would follow if the completed-square Pell relation (19) forces too many of those interpolation conditions for a degree-2d A, or if the Padé determinant (15) plus (17) makes the required polynomial Y impossible in the high-contact sectors.

For `m!=0`, the determinant degree d is still much smaller than the generic 2d and may be attacked by a subresultant/continued-fraction degree theorem. For `m=0`, the determinant degree one recovers the stronger SL2/Pell route already isolated.

## Persistence decision

**FOLLOW THROUGH.** Next executable step: derive the exact continued-fraction/Padé consequence of (15) with degree pattern (18), including all possible zero strata of `by-mq/2`; then test whether the differential equation (17) forces a forbidden next subresultant degree. If the Padé index can be arbitrary, record that and pivot back to the one-contact Laguerre recurrence with (3) as the simplified compatibility equation.
