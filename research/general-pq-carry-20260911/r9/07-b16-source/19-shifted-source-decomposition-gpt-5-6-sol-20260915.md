# R9-07 shifted-source decomposition of the FULL corrected equation

Status: AUTHOR PROOF of an exact polynomial identity. No source-fibre exclusion is claimed yet.

This checkpoint is designed to connect the `m0=0` differential/norm machinery to the `m0!=0` source without dividing by `m0` and without a support-gcd assumption.

## Setup

Use the corrected scalar form

    E=H(A,q)-2byA+(3/2)byq^2+m c y^2 q+2bc y^3,           (1)

where

    H(A,q)=6A^2-4yAA'-3q^2A+3mqA+3q^4/8-3mq^3/4,         (2)

and

    m=m0=q(0),
    b=A'(0),
    c=[y^2]A.                                              (3)

The actual B16 source has `c=-3b`, but the identity below is first proved for arbitrary corrected `c`.

Translate away the constant terms:

    h=q-m,
    U=A+m^2/4.                                             (4)

Then

    h(0)=h'(0)=0,
    U(0)=0,
    U'(0)=b,
    [y^2]U=c.                                              (5)

## Theorem 1: exact quadratic decomposition in the source constant

Define the zero-source operator on `(U,h)` with the SAME `b,c` by

    E0(U,h)=6U^2-4yUU'-3h^2U+3h^4/8
             -2byU+(3/2)byh^2+2bc y^3.                   (6)

Define

    R1=-3U+3h^2/4+3by+c y^2,                              (7)

    R2=-3U+yU'+3h^2/4+2by+c y^2.                         (8)

Then the complete corrected equation satisfies the POLYNOMIAL IDENTITY

    E(A,q;m,b,c)
      = E0(U,h) + m h R1 + m^2 R2.                        (9)

No residual equation, localization, or nonzero assumption is used in (9).

### Proof

Substitute `q=m+h`, `A=U-m^2/4` into (2). The terms independent of `U` collapse as

    3m^4/8
    +3m^2(m+h)h/4
    +3(m+h)^3(h-m)/8
      = 3m^2h^2/4+3mh^3/4+3h^4/8.                        (10)

The terms involving `U` become

    6U^2-4yUU'-3h^2U
    +m[-3hU]
    +m^2[-3U+yU'].                                       (11)

The source terms outside `H` are

    -2byU+(3/2)byh^2+2bc y^3

plus

    m[3byh+c y^2h]
    +m^2[2by+c y^2].                                     (12)

Collecting (10)-(12) gives (6)-(9). QED.

## Theorem 2: the two forcing polynomials differ by a derivative defect

The definitions give immediately

    R1-R2 = y(b-U').                                      (13)

Hence the full equation may also be written

    E = E0 + m(m+h)R2 + m h y(b-U')
      = E0 + m q R2 + m h y(b-U').                        (14)

This form makes the two ways in which the nonzero source deforms the zero-source equation explicit: one scalar forcing through `q R2` and one through the derivative defect `U'-b`.

## Actual-source specialization

At the actual representative `c=-3b`,

    R1=-3U+3h^2/4+3by-3by^2,                              (15)

    R2=-3U+yU'+3h^2/4+2by-3by^2.                         (16)

Because of the marked jets (5),

    ord_0 R1 >=2,
    ord_0 R2 >=4.                                         (17)

Indeed the `y` term of both cancels; the `y^2` term of `R1` is `-2c=6b`, while in `R2` the coefficients of `U_j` occur with factor `j-3`, so its `j=3` term also cancels and `h^2=O(y^4)`.

Thus every quotient produced below from `m hR1/y^3` or `m^2R2/y^3` is polynomial at the marked origin; no hidden pole is introduced.

## Corollary 3: forced deformation of the zero-source norm identity

Put

    D=U/y,
    S=h/y,

and retain the zero-source complementary differential polynomial

    T=4D'-2(D-b)/y+3S^2.                                  (18)

The direct zero-source identity already reconstructed in checkpoint 07 is

    E0=-(y^3/8)
       [8DT-(3yS^4+12bS^2+16bc)].                         (19)

Combining (9) and (19), a FULL nonzero-source solution satisfies

    8DT-(3yS^4+12bS^2+16bc)
      = (8/y^3)(m hR1+m^2R2).                             (20)

The right side is polynomial by (5),(17). At `m=0` it vanishes and (20) reduces exactly to the previous norm equation. No `m`-division has occurred, so both source strata live in one identity.

For `c=-3b`, the unforced left factor is the canonical `z^2=1+4y` norm from checkpoint 07; equation (20) identifies the precise polynomial forcing that must be incorporated to extend that cover to `m!=0`.

## Why this is new/useful and what is not proved

- (9) is stronger than treating the `m!=0` parity/gcd-two lane separately: it is valid for EVERY support pattern.
- It does not assert that `R1` or `R2` vanishes. Setting either to zero would discard legitimate full solutions.
- It does not turn a zero-source exclusion into a nonzero-source exclusion; the forcing in (20) is the exact obstruction to such an inference.
- A successful continuation would absorb the right side of (20) into a matrix/norm identity or show that the actual fixed `psi` value makes that impossible.

## PERSISTENCE DECISION

INVENT A NEW PATH / FOLLOW THROUGH. Reason: the gcd-two low-jet route was nontriangular and the one-drop boundary is too narrow, while (9)-(20) preserve the entire nonzero-source problem and connect directly to the strongest zero-source structure. Next executable step: rewrite `R1,R2` on the canonical cover `z^2=1+4y`, seek a 2x2 determinant/norm completion whose determinant is the forced right side, and test whether the actual source value turns it into a square or a low-rank matrix identity. If no exact completion exists, retain (9) as the bridge and return to the relation module.
