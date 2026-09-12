# Carry-corrected `p=6,q=9` endpoint image

12 September 2026. PROVED-HERE scoped finite endpoint identity. Original
unrestricted JC2 remains OPEN.

This is the smallest explicit repaired endpoint object after the refutation of
ordinary square-convolution defects. It gives the canonical `D`-adic image of
the proper-power endpoint `A_0=G^2`, `B_0=G^3` for `d=3`.

## 1. Carry maps

Let `D` be monic of degree `beta` and let

    V= C[t]_<beta.

For `U,V` in this space define the unique maps

    U V=D Q_D(U,V)+R_D(U,V),
    deg_t R_D(U,V)<beta.                                (1)

Both `Q_D(U,V)` and `R_D(U,V)` lie in `V`. The quotient is the carry; the
remainder is the canonical digit product.

## 2. Exact square image

Write the monic approximate third-root form

    G=D^3+U D+V,
    U,V in V.                                           (2)

Put

    U^2=D q_U+r_U,
    U V=D q_{UV}+r_{UV},
    V^2=D q_V+r_V.                                       (3)

Then canonical reduction of `G^2` gives

    G^2=D^6+C4 D^4+C3 D^3+C2 D^2+C1 D+C0,               (4)

where

    C4=2U,
    C3=2V+q_U,
    C2=r_U+2q_{UV},
    C1=2r_{UV}+q_V,
    C0=r_V.                                               (5)

This is an exact identity in `C[t]`, not an ordinary convolution in an
independent `D` variable.

## 3. Exact cubic image by one carry circuit

Set `c_6=1`, `c_5=0`, and `c_j=C_j` for `0<=j<=4`. Define `B_0,...,B_8` by

    B_k=c_(k-3)
        +R_D(c_(k-1),U)+Q_D(c_(k-2),U)
        +R_D(c_k,V)+Q_D(c_(k-1),V),                     (6)

where an out-of-range `c_j` is zero, except `c_6=1`; use
`R_D(1,U)=U`, `Q_D(1,U)=0` and the analogous identities for `V`.
Then

    G^3=D^9+sum_(k=0)^8 B_k D^k.                          (7)

Indeed, multiply (4) by `D^3+UD+V` and reduce each product of two digit
coefficients using (1). The formula automatically gives `B_8=0`, as required
by the depressed approximate-root form.

Equations (5)-(7) are the faithful finite carry-corrected endpoint image for
the `p=6,q=9` proper-power stratum. They retain all coefficient-zero strata and
do not claim that the image has the naive Veronese equations.

## 4. Relation to the refuted defects

If all carry maps `Q_D` vanish, (5) specializes to the raw convolution
formulas. In general the carry terms are essential: the family in
`canonical-carry-square-defect-countercontrol.md` has `V=0`, `q_U` nonzero,
and therefore violates the naive relation while remaining an exact square.

The endpoint image is now explicit for this fixed `d=3` case. Its insertion
into the arbitrary-family tail equations, its two-ended coupling, and its
descent to an original plane polynomial remain open.

Exact replay:
`check_p6_carry_corrected_endpoint_image.py`.

