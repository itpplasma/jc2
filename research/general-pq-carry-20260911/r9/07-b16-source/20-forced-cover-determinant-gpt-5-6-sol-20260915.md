# R9-07 exact forced determinant on the canonical quadratic cover

Status: AUTHOR PROOF of the polynomial matrix identity below. It reformulates the FULL shifted-source equation at the actual source value; it is not yet an emptiness theorem.

Retain checkpoint 19 notation:

    h=q-m,
    U=A+m^2/4,
    D=U/y,
    S=h/y,

and impose the actual representative value

    c=[y^2]U=-3b.                                         (1)

Define

    T=4D'-2(D-b)/y+3S^2,                                  (2)

    R1=-3U+3h^2/4+3by-3by^2,
    R2=-3U+yU'+3h^2/4+2by-3by^2.                          (3)

Then

    R1-R2=y(b-U').                                        (4)

The full corrected equation is exactly

    8DT-(3yS^4+12bS^2-48b^2)
      =(8/y^3)(m h R1+m^2 R2).                            (5)

The right side is polynomial: `ord_0 R1>=2`, `ord_0 R2>=4`, `ord_0 h>=2`.

## 1. Canonical cover identity independent of the ODE

Put

    z^2=1+4y,
    y=(z^2-1)/4,                                          (6)

and

    P(z)=2b-(1-z)S(y)^2/4,
    P^-(z)=P(-z).                                         (7)

A direct multiplication, using `1-z^2=-4y`, gives the polynomial identity

    -12 P(z)P(-z)
      =3yS^4+12bS^2-48b^2.                               (8)

This step uses no equation of motion and no factorization hypothesis.

Substituting (8) into (5) yields

    3 P(z)P(-z)+2D(y)T(y)
      =(2/y^3)(m h R1+m^2 R2).                            (9)

## 2. Exact 2x2 determinant completion

Define the polynomial matrix on the cover

               [ 3P(z)     2D(y) ]
    M(z)  =    [                  ].                       (10)
               [ -T(y)     P(-z) ]

Then every FULL actual-source solution satisfies

    det M(z)
      =(2/y^3)(m h R1+m^2R2).                             (11)

Using (4) and `q=m+h`, the forcing factors by the source constant:

    hR1+mR2
      = q R2 + h y(b-U'),                                 (12)

so equivalently

    det M(z)
      =2m * C_m(y),                                       (13)

where

    C_m(y)= [q R2+h y(b-U')]/y^3 in C[y].                 (14)

Polynomiality of (14) is integral: `R2=O(y^4)`, `q=m+O(y^2)`, `h=O(y^2)`, and `b-U'=O(y)`. No division by `m` is used in deriving (13).

Thus:

- at `m=0`, `det M=0` identically, and (10) is exactly the rank-one/norm factorization of checkpoint 07;
- at `m!=0`, the same matrix has determinant prescribed by one explicit polynomial `2m C_m`, not by a free cover divisor.

This gives a single matrix identity valid across both source strata.

## 3. Useful expressions for the forcing entries

Because `U=yD`, one has

    R1/y = -3D+3b +(3/4)yS^2-3by,                         (15)

    R2/y = -2D+yD'+2b +(3/4)yS^2-3by.                    (16)

Using (2), (16) can be compressed further to

    R2/y = (y/4)T -(3/2)D +(3/2)b -3by.                  (17)

Equation (15) is related to (17) by

    R1/y-R2/y=b-D-yD'=b-U'.                               (18)

Hence the determinant forcing can be expressed entirely through the cover data `(D,S,T)` and the marked scalar `b`; no independent `A,q` coefficients are needed after the shift.

## 4. Endpoint rank-one marks

At the two cover points over the marked origin,

    y=0, z=+/-1,

one has

    S(0)=0,
    D(0)=b,
    T(0)=2c=-6b,
    P(+/-1)=2b.                                           (19)

Therefore

    det M(+1)=det M(-1)=0,                                (20)

as also follows from `C_m(0)=0`. Explicitly each endpoint matrix has rank one because `b!=0`:

              [ 6b  2b ]
    M(+/-1)= [         ].                                 (21)
              [ 6b  2b ]

Thus even for `m!=0` the full matrix is forced onto the rank-one divisor at both marked endpoints. The determinant is an even polynomial in `z`, hence a polynomial in `y`, and is divisible by `y=(z^2-1)/4`.

No conclusion about its other zeros is inferred here.

## 5. Scope and next obstruction

Equation (11) is a reformulation, not a new constraint beyond the full ODE. In particular:

- one may NOT set `det M=0` when `m!=0`;
- the zero-source factor-selection theorem does not transfer unless the forcing is shown to vanish;
- zeros of `C_m` give additional rank-one points, but their number/multiplicity must be derived from the differential/source equations rather than assumed.

The new attack surface is nonetheless sharper: the nonzero-source problem is a prescribed-determinant deformation of the zero-source rank-one matrix, with two fixed rank-one endpoint values and determinant `2m C_m`.

## PERSISTENCE DECISION

FOLLOW THROUGH. The next executable step is to compute the exact origin order and leading coefficient of `C_m`, then derive the differential relation satisfied by the two row/column ratios of `M`. If the determinant forcing supplies enough extra zeros or a fixed Wronskian to contradict the degree budget, use that. If not, retain (11) as the all-support bridge and return to the source relation module without pretending rank one persists for `m!=0`.
