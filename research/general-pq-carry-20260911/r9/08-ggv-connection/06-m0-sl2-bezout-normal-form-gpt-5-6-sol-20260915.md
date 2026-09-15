# R9-08 new path: an exact polynomial SL2 / Bezout normal form for the full m=0 equation

Status: AUTHOR DERIVATION. This is a root-free reformulation of the full scalar residual in the `m=0,c=0,b!=0` stratum. It is not an exclusion theorem and is not promoted beyond worker evidence.

Assume a FULL corrected normalized scalar solution with `m=0`, `b!=0`,

`T=N/P` reduced, `P` monic, `P(0)!=0`, `deg P=ell`, `deg N=ell-1`,
`D=P-2yN`, and `3 theta^2=d` at infinity.

Use only the reviewed reconstruction

`4 A D=(q^2+4by)P`                                                   (1)

and the reviewed full residual

`F_T=A'-6yT^2A-b(1+3yT)=0`.                                         (2)

Because `gcd(P,D)=gcd(P,2yN)=1`, equation (1) forces `P|A`. Write

`A=b P Z`, with `Z in C[y]`.                                        (3)

Then (2), after multiplication by `P/b`, is exactly

`P(PZ)'-6yN^2 Z=P+3yN`.                                             (4)

Modulo the complete, possibly nonreduced quotient `C[y]/(P)`, both `y` and `N` are units. Equation (4) therefore gives

`P | (2NZ+1)`.

Define the polynomial

`Y=(2NZ+1)/P`.                                                       (5)

Then the full residual (4) collapses to the two polynomial identities

`P Y-2N Z=1`,                                                       (6)
`(P Z)'=1+3y N Y`.                                                  (7)

Indeed `2NZ=PY-1` turns `6yN^2Z` in (4) into `3yN(PY-1)`, and the `-3yN` cancellation leaves exactly `P(PZ)'=P(1+3yNY)`.

Conversely, (6)-(7) imply (4) by the same algebra. Thus after the reconstruction (1) and the polynomial-square condition below, (6)-(7) retain the WHOLE residual rather than a prefix or principal-part relaxation.

## SL2 form

Equation (6) is the unimodular identity

`det [[P,2N],[Z,Y]]=P Y-2N Z=1`.                                    (8)

Consequently the connection data determine a polynomial `SL_2` matrix. Its degree pattern is exact:

`deg P=ell`, `deg N=ell-1`,
`deg Z=2d-ell`, `deg Y=2d-1-ell`.                                   (9)

The last two degrees follow from `deg A=2d` and (5); the leading term of `2NZ` cannot cancel the constant 1.

Perform the determinant-preserving column operation `C1 <- C1-y C2`. Put

`W=Z-yY`.                                                            (10)

Then

`det [[D,2N],[W,Y]]=D Y-2N W=1`.                                   (11)

At the same time the reconstruction (1) becomes a global square identity. From `A=bPZ` and `D=P-2yN`,

`q^2/(4b)=ZD-y`.

Using `PY=1+2NZ`, one gets

`ZD-y=P(Z-yY)=P W`, hence

`q^2=4b P W`.                                                        (12)

This derivation uses no factorization of roots and no squarefreeness hypothesis.

If the reviewed pole factorization is subsequently inserted,

`P=H^2 S`, with `S` squarefree,

then (12) says in the UFD `C[y]` that

`W=lambda S R^2`                                                     (13)

for some `lambda in C^*` and polynomial `R`, with every zero stratum and every multiplicity retained. Moreover

`deg W=2d-ell`, `deg R=d-h-s`.                                      (14)

This is just the parity content of the actual square (12), not an assertion that any root is real.

## Why this is not the old denominator-square tautology

The earlier congruence `P|q^2` follows immediately from (12) and is compatible with `P=H^2S`; by itself it excludes nothing. The new retained structure is the simultaneous system

`D Y-2N W=1`,
`P Y-2N Z=1`,
`Z=W+yY`,
`(PZ)'=1+3yNY`,
`P W=q^2/(4b)` square.                                               (15)

Thus the full equation is a polynomial `SL_2` completion whose lower-left entry has a prescribed square class. It may be attacked by Euclidean/continued-fraction or polynomial-abc methods without naming individual roots.

## General solution of the unimodular row

For fixed coprime `(P,2N)`, choose one Bezout completion `(Y0,Z0)` with

`P Y0-2N Z0=1`.

Every polynomial completion is uniquely

`Y=Y0+2N K`, `Z=Z0+P K`                                             (16)

for a polynomial `K`. Hence where `ell<=d`, the high-degree part is compressed to a single connection polynomial with expected degree

`deg K=2d-2ell`,                                                     (17)

unless cancellation lowers it. When `ell>d`, the required lower-row degrees in (9) are below the first-row degrees; existence becomes a constrained Padé/continued-fraction condition rather than a free polynomial `K`.

No conclusion from (16)-(17) is asserted yet; this is the next attack surface.

## Falsifier / controls

- Dropping (7) leaves arbitrary Bezout completions and is not the full GGV equation.
- Dropping the square condition (12) loses the polynomial `q` source entirely.
- `P|q^2` alone must not be used to infer `S=1`.
- No discriminant, reality, local-prefix, or modular argument enters the derivation.

## Persistence decision

**INVENT A NEW PATH / FOLLOW THROUGH.** The two preceding global-divisor attempts collapsed to known identities; (15) instead packages the full residual plus square source as a polynomial `SL_2` completion. Next executable step: test polynomial-abc and continued-fraction consequences of (11)-(14), exploiting the high marked-origin multiplicity of `N` and the square class of `W`. If degree counting is again too weak, derive the differential equation for the single completion polynomial `K` in (16) and seek a strict termination condition.
