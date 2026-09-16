# R12-14: pure-cubic determinant and the Laurent two-fibre reformulation

Decision: FOLLOW THROUGH, but do **not** pursue determinant-only Euclidean descent.
Status: AUTHOR PROOF of exact identities and a fibrewise negative control.  No affine emptiness theorem is claimed here.

Retain the complete actual-source equation `E=0`, with

    q(0)=m != 0,
    A(0)=-m^2/4,
    A'(0)=b != 0,
    [y^2]A=-3b.

Use the R10-10 note 13 polynomial

    J_q=q^3-2m q^2+4byq-8Aq+8mA-8mby^2

and

    N=2yAA'-3A^2+byA+3b^2y^3.

R10-10 note 13 proves, for a full solution,

    N=(3/16) q J_q.                                      (1)

## 1. Pure-cubic 2x2 determinant

Define

    C_A=4yA'-6A+2by.                                     (2)

Then

    A C_A
      =4yAA'-6A^2+2byA
      =2N-6b^2y^3.                                       (3)

Combining (1) and (3) gives the literal identity

    A C_A-(3/8)qJ_q=-6b^2y^3.                            (4)

Equivalently,

                [ A          q   ]
    det         [                ] = -6b^2 y^3.           (5)
                [ (3/8)J_q  C_A  ]

No root separation, squarefreeness, or localization by a discriminant is used.  Identity (5) therefore survives collision and nonreduced source fibres.

The only localization implicit below is by the actual source units `m,b` and by `y` when viewing the resulting expression as a Laurent function.

## 2. Two distinguished fibres of one Laurent function

Put

    g(y)=q(y)J_q(y)/(16b^2y^3)
        =N(y)/(3b^2y^3).                                 (6)

Then (4) is equivalent to

    g-1 = A C_A/(6b^2y^3).                               (7)

Hence the complete source equation produces a single Laurent rational function whose two finite fibres factor as

    g=0  :  q J_q=0,                                     (8)
    g=1  :  A C_A=0.                                     (9)

The degree budgets are

    deg q=d,
    deg J_q=3d,
    deg A=2d,
    deg C_A=2d,                                           (10)

on the legal leading branches.  Thus both fibres have total degree `4d`, but split into the asymmetric partitions

    d+3d = 2d+2d.                                        (11)

At the marked origin none of `A,q,J_q,C_A` vanishes when `m,b!=0`.  Therefore `g` has a pole of exact order three at `y=0`.  At infinity its pole order is `4d-3`; equivalently the map has degree `4d` with poles supported only at `0` and `infinity`.

The leading coefficient comparison in (4) is exactly

    lambda(8d-6)lambda=(3/8)(1-8lambda),                 (12)

which is the known leading-root quadratic.  Thus the top cancellation in (5) is not an additional independent equation.

## 3. Exact marked principal part

Using only

    A=-m^2/4+by-3by^2+a_3y^3+...,

one obtains directly from the definition of `N`

    [y^0]N=-3m^4/16,
    [y^1]N= 3bm^2/4,
    [y^2]N=-3bm^2/2,
    [y^3]N=0.                                             (13)

Consequently

    g(y)
      =-m^4/(16b^2)y^(-3)
       +m^2/(4b)y^(-2)
       -m^2/(2b)y^(-1)
       +0+O(y).                                           (14)

The vanishing constant term in (14) is source-specific and exact.  It is not obtained by taking a generic Laurent normalization.

## 4. Why determinant-only Euclidean descent cannot be terminal

The matrix (5) makes precise why the simultaneous Euclidean phenomenon of R9-07 note 22 is real but, by itself, cannot exclude a source fibre.

Work first on an arbitrary geometric source fibre over a field.  R10-10 note 04 proves

    gcd(A,q)=1.                                           (15)

Hence the top row `(A,q)` is unimodular.  Divide `A` by `q`:

    A=pq+r,   deg r<d.                                    (16)

The determinant-preserving column operation

    C_1 <- C_1-p C_2                                     (17)

changes (5) to

                [ r                 q   ]
    det         [                         ]=-6b^2y^3,      (18)
                [ (3/8)J_q-p C_A    C_A ]

so automatically

    r C_A-q((3/8)J_q-pC_A)=-6b^2y^3.                     (19)

Thus once the quotient in the upper row is chosen, the same determinant identity forces the lower-row remainder relation.  Repeating Euclidean reduction of the unimodular upper row eventually reduces the matrix, fibrewise, to determinant invariant factors `1` and a unit multiple of `y^3`.  The existence of such a continued-fraction/Smith reduction is therefore a consequence of (5) and (15), not an emptiness obstruction.

This is a **fibrewise** statement.  No global Smith normal form over the possibly nonreduced coefficient/source ring is asserted.

In particular, extending R9-07 note 22 by proving only that every successive quotient simultaneously lowers the second row would repackage the determinant equation.  A terminal contradiction must retain information not contained in (5), for example the selected/complementary quartic factor allocation `R=HK`, its exact norm identities, or another source mark that is not invariant under arbitrary unimodular matrix reduction.

## 5. Relation to the q-trace identity

At a q-root, equation (4) reduces to

    A C_A=-6b^2y^3,

which is equivalent, after dividing by the proved units `A,y`, to the q-root Riccati relation recorded in R12 note 02.  Therefore the trace identity of note 02 and the determinant (5) are compatible faces of the same exact source equation.  The trace still retains nonreduced q-fibres, but one should not count it as an independent second equation unless it is paired with genuinely external structure such as the quartic H/K allocation.

## 6. Remaining target

The all-d affine source algebra is still OPEN.  The useful reformulation is now sharper:

> prove that no Laurent map (6) arising from the complete marked source data can simultaneously realize the two fibre factorizations (8)--(9) **and** the scheme-theoretic quartic selected/complementary factor split of R10-10 notes 05 and 09.

The determinant alone is insufficient; the quartic allocation is the next independent consumer.
