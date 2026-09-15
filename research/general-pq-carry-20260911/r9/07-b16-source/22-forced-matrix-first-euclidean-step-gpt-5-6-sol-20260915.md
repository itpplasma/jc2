# R9-07 first simultaneous Euclidean step for the forced cover matrix

Status: AUTHOR PROOF of an exact determinant-preserving column reduction. It is the first step of a possible polynomial-matrix continued fraction; no terminal exclusion is claimed.

Retain the actual-source cover matrix

               [ 3P(z)     2D(y) ]
    M(z)  =    [                  ],                       (1)
               [ -T(y)     P(-z) ]

with

    y=(z^2-1)/4,
    P(z)=2b-(1-z)S(y)^2/4,                                (2)

and

    D=lambda y^(2d-1)+lower,
    S=y^(d-1)+lower.                                      (3)

The leading equation is equivalent to

    lambda tau=3/8,
    tau=[y^(2d-2)]T=(8d-6)lambda+3.                       (4)

## Theorem 1: one linear quotient reduces BOTH rows

Set

    K0(z)=(2lambda/3)(z+1).                               (5)

Perform the determinant-preserving column operation

    C2 <- C2-K0 C1.                                       (6)

The transformed matrix is

               [ 3P(z)      R(z) ]
    M1(z) =    [                  ],                       (7)
               [ -T(y)      Q(z) ]

where the two new entries have the exact forms

    R(z)=2[D-lambda*y*S^2-2lambda*b(z+1)],                (8)

    Q(z)=2b+(z+1)J(y),                                    (9)

    J(y)=(2lambda/3)T-S^2/4.                              (10)

### Proof

For the upper entry,

    R=2D-K0(3P)=2D-2lambda(z+1)P.

But

    (z+1)P
      =2b(z+1)-(1-z^2)S^2/4
      =2b(z+1)+yS^2,                                     (11)

which gives (8).

For the lower entry,

    Q=P(-z)+K0 T
      =2b-(z+1)S^2/4 +(2lambda/3)(z+1)T,

which is (9)-(10). QED.

## 2. The simultaneous degree drop is exact

The even polynomial

    D-lambda*y*S^2                                       (12)

has degree at most `2d-2` in `y`, because both terms have leading coefficient `lambda` in degree `2d-1`.

Likewise (4) gives

    [y^(2d-2)] ((2lambda/3)T)
      =(2lambda/3)tau=1/4,

which cancels the leading coefficient `1/4` of `S^2/4`. Hence

    deg_y J <= 2d-3.                                      (13)

Therefore

    deg_z R <= 4d-4,
    deg_z Q <= 4d-5,                                     (14)

whereas before the operation

    deg_z(2D)=4d-2,
    deg_z(P(-z))=4d-3.                                   (15)

Thus the SAME quotient (5) lowers the upper entry by at least two `z`-degrees and the lower entry by at least two. The lower-row cancellation is exactly the leading equation (4); it is not an independent assumption.

The first column is unchanged and the determinant remains the exact forced determinant of checkpoints 20-21:

    det M1=det M=2m C_m,
    deg_z det M=6d-6.                                    (16)

## 3. Why the quotient is the actual polynomial-division quotient

Let `N=2d-1`. Expanding at infinity,

    P(z)=4^(-N)[z^(4d-3)-z^(4d-4)+O(z^(4d-5))],          (17)

while

    D(y)=4^(-N)[lambda z^(4d-2)+O(z^(4d-4))].            (18)

Hence polynomial division of `2D` by `3P` begins with

    (2lambda/3)z + (2lambda/3),                           (19)

which is exactly (5). No free choice of quotient has been made.

The same quotient cancels the two leading lower-row terms because

    P(-z)=4^(-N)[-z^(4d-3)-z^(4d-4)+O(z^(4d-5))],        (20)

and `lambda tau=3/8`.

Thus the full leading ODE equation is precisely the compatibility condition saying that the Euclidean quotient determined from the upper row is simultaneously valid in the lower row.

## 4. Endpoint marks after the reduction

At `z=-1` (`y=0`),

    R(-1)=2b,
    Q(-1)=2b.                                             (21)

At `z=+1`, using `T(0)=-6b`,

    J(0)=-4lambda b,

so

    R(+1)=Q(+1)=2b(1-4lambda).                            (22)

The factor `1-4lambda` is nonzero on every legal leading branch. Thus both transformed-column endpoint values remain nonzero and equal row-by-row; the fixed rank-one marks are preserved rather than divided away.

## 5. Continuation target

After one step the two columns have degree profiles

    C1: (4d-3, 4d-4),
    C2: (<=4d-4, <=4d-5).                                (23)

This is the same one-degree stagger, with the second column now lower. It is therefore natural to alternate Euclidean column operations. If at each stage the quotient determined by one row also reduces the other, the full high residual system becomes a finite polynomial continued fraction / Padé descent.

What is NOT proved here is that the simultaneous cancellation persists at every stage. The next quotient will depend on the first active high coefficients and may fail unless the corresponding residual rows vanish. Establishing the all-stage recurrence would be an exact reformulation of those rows, not an automatic theorem.

## PERSISTENCE DECISION

FOLLOW THROUGH. Next executable step: derive the second quotient symbolically through the first top-drop coefficient and test whether simultaneous row reduction is exactly equivalent to the next high residual row. If so, formulate the general induction in the coefficient field and identify the terminal matrix forced by the marked source; if the induction merely repackages every residual without a terminal contradiction, record that boundary and pivot.
