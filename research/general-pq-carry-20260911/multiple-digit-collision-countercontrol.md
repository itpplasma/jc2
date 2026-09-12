# Multiple-digit collision countercontrol

12 September 2026. AUTHOR PROOF / EXACT NEGATIVE CONTROL; independent review
pending. Original unrestricted JC2 remains OPEN.

This exact coefficient-algebra model targets the first unresolved producer
case left by the one-active-digit classification: several active digits with
coincident raw D-block indices.

## 1. State and complete retained columns

Take `p=4`, `q=7`, `beta=2`,

    D=t^2+1,
    C_0=C_1=C_2=t,
    A=D^4+C_2D^2+C_1D+C_0.

Retain the nine nonzero Magnus columns

    r=-3,-2,-1,1,2,3,5,6,7,

with exact coefficients

    (a_-3,a_-2,a_-1,a_1,a_2,a_3,a_5,a_6,a_7)
      =(-127879016319/60608413696,
        -57808229653/30304206848,
        -33224629969/30304206848,
        -8554702717/1894012928,
        -2079496307/1894012928,
        31919859/29593952,
        -211954263/14796976,
        1,1).                                           (1)

For each retained column use the exact generalized-binomial expansion of
`A^(r/4)`, compile raw blocks by the D-deficit weight, and Euclidean-carry
from block 7 down to block 1. No coefficient-zero stratum is saturated away.

## 2. Exact canonical survivor

The resulting canonical remainders, with `deg_t R_j<2`, are

    R_1=0,
    R_2=0,
    R_3=0,
    R_4=t.                                             (2)

Thus this state has all pre-scalar rows zero and a nonzero scalar carrier.
It is a multiple-digit state: all three `C_h` are nonzero. It also has
genuine raw-index collisions. The deficit weight six receives, for example,
the multi-indices

    (i_0,i_1,i_2)=(0,0,3),(0,2,0),(1,0,1),

corresponding to `C_2^3`, `C_1^2`, and `C_0 C_2`; these cannot be separated by
an index-by-index argument.

The root-block cutoff for the four canonical rows is

    (K_1,K_2,K_3,K_4)=(3,5,6,7),                         (3)

so the calculation is a finite exact block computation, not an infinite-tail
truncation claim.

## 3. Independent all-active calibration at p=3

The same mechanism already occurs below the p=4 example, without a repeated
factor in the polynomial being expanded. Take `p=3`, `q=5`, `beta=2`,

    D=t^2+1,
    C_0=C_1=t,
    A=D^3+C_1D+C_0,                                    (4)

and retain the modes `r=-2,-1,1,2,4,5` with

    (a_-2,a_-1,a_1,a_2,a_4,a_5)
      =(-5/243, 5/9, 0, 5/27, 0, 1).                   (5)

Exact descending Euclidean carry gives

    R_1=0,
    R_2=0,
    R_3=-136*t/2187.                                    (6)

The result is stable when the raw compilation cutoff is increased from 8 to
20. Here

    A=t^6+3t^4+t^3+3t^2+2t+1,
    disc_t(A)=-32911,                                   (7)

so the collision is not explained by a repeated factor of `A`. This second
calibration confirms that all-active digit collisions are already present in
the smallest nontrivial full digit state.

## 4. Source-compatible p=3 variant is eliminated

For the same `p=3,q=5,beta=2` state, impose the source chart
`x=z^2`, `w=zt` and replace the coefficient-algebra digits by

    D=t^2+1,
    C_0=C_1=zt=w.                                     (8)

This makes `A` source-invariant and gives polynomial hatted digits
`x^(3-h)w`. Using all effective modes `r=-2,-1,1,2,4,5`, the coefficient
matrix of the first two canonical blocks has an exact nonzero minor with rows

    (R_1,1), (R_1,z^2), (R_1,z^4),
    (R_1,tz), (R_1,tz^3), (R_2,1),                     (9)

and columns in the displayed mode order:

    det = 20/531441.                                   (10)

Consequently `R_1=R_2=0` forces all six effective Magnus coefficients to
vanish, so it cannot coexist with the normalized top coefficient `a_5=1`.
This closes this specific source-compatible deformation; it does not extend
to arbitrary source-compatible digit states.

The same calculation closes the full scalar source-compatible family

    C_0=kappa_0 zt,  C_1=kappa_1 zt.                    (11)

The complementary exact minors, using the same six effective modes, are

    det = 20*kappa_1^10/531441,
    det = 20*kappa_0^6/729.                             (12)

The first uses rows `(R_1,1),(R_1,z^2),(R_1,z^4),(R_1,tz),
(R_1,tz^3),(R_2,1)`; the second uses
`(R_1,1),(R_1,z^2),(R_1,tz),(R_2,1),(R_2,z^2),(R_2,tz)`.
Both minors are stable through root-block cutoff 20. Hence every nonzero
pair `(kappa_0,kappa_1)` is eliminated by `R_1=R_2=0`; the all-zero digit
stratum is retained and is not claimed closed by this control.

## 5. Source-compatible p=4 collision is eliminated

Return to the nine-mode `p=4,q=7,beta=2` collision and impose the source chart
`x=z^2`, `w=zt`, with

    D=t^2+1,       C_0=C_1=C_2=zt.                       (13)

The first three canonical blocks have a nonzero exact minor on the rows

    (R_1,1), (R_1,tz), (R_1,z^2), (R_1,tz^3),
    (R_1,z^4), (R_1,tz^5), (R_2,1), (R_2,tz), (R_3,1).  (14)

For the nine effective modes in the order used in the coefficient-algebra
control, its determinant is

    det = -2835/34359738368.                             (15)

The minor is stable when the root-block cutoff is extended from 12 to 16.
Consequently `R_1=R_2=R_3=0` forces every one of these nine modes to vanish.
This closes the displayed source-compatible p=4 collision only; arbitrary
source-compatible digits, moving `D`, and all endpoint/plane-descent
conditions remain open.

## 6. Boundary

This is not a source-compatible Keller pair and is not a counterexample to
JC2. It is an exact hostile control for the weaker implication

    zero canonical pre-scalar rows + nonzero scalar carrier
      => digit-defect divisibility or composition.

The actual producer still needs source-root characters, both proper-power
endpoints, the full scalar and post-scalar rows, and explicit original-plane
descent. In particular, this control does not promote a coefficient-field
survivor to a plane object.

Replay:
`check_multiple_digit_collision_countercontrol.py`.
