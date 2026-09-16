# R9-04 extraction: two-row positive-lag cokernel theorem

**Status: AUTHOR PROOF; independent review pending.**

This is the reusable theorem extracted from the repaired H5 argument. It is intentionally abstract and does NOT assert that an arbitrary H10 corner satisfies its hypotheses.

## 1. Common-row setup

Let `M` be a coefficient module for a globally linked finite-row system. Suppose two global rows carry distinguished common coordinates

    a0, a1 in M.                                          (1)

Assume both endpoint descriptions recover these SAME coordinates by exact injective row transforms; independently chosen endpoint germs are not allowed.

Let the finite source first occur at order `E`. Let the direct opposite source first occur at order `I`.

Assume the second selected coordinate `a1` is recovered at the opposite endpoint exactly one order before the direct source:

    opposite order(a1)=I-1.                              (2)

No assumption is made that the first selected coordinate is one order before source; it may occur earlier.

## 2. Complete-mode nuisance hypothesis

Assume every actual source-free common mode is contained in a family of complete algebraic modes

    C F^alpha                                             (3)

of the SAME global first component F. The modes need not be polynomials.

Assume furthermore that at each fixed total mode order, all nonlinear products collapse to one complete direction. At the finite source order E the total nuisance in the two selected coordinates is therefore one-dimensional:

    C*(1,h)                                               (4)

for some coefficient `h` determined by the marked leading data.

This hypothesis may be verified either globally from the exponent law of (3) or locally after proving that the local complete modes are the expansions of the same algebraic function (3).

## 3. Positive-lag separation hypothesis

Assume that after the primary direction (4):

1. every newly available source-free mode before the direct opposite source has selected vector zero;
2. every later mode has support below the selected rows;
3. the direct opposite source begins at order I and therefore has zero `a1` coefficient by (2), and also has zero `a0` coefficient by the row/support bound.

A convenient sufficient degree check for item 1 is:

    d_secondary <= I-2,                                  (5)

when `a1` is the coefficient at reversed degree `I-1`.

The strict one-degree gap in (5) is the positive lag.

## 4. Finite source-column hypothesis

Assume the first finite source coefficient, including arbitrary lower source-free nuisance, has selected coordinates

    (a0,a1)_finite
      =(r+C,
        h*(r+C)+sigma),                                  (6)

where `C` is the same aggregate nuisance scalar as in (4), `r` is an arbitrary homogeneous part of a particular source solution, and

    sigma != 0.                                           (7)

No nonvanishing is required of r, C, h, or any individual row coefficient.

## 5. The theorem

Define the two-row dual

    Lambda(a0,a1)=a1-h*a0.                               (8)

By (4) and the positive-lag separation, the entire opposite endpoint image through the selected order satisfies

    Lambda_opposite=0.                                   (9)

By (6),

    Lambda_finite=sigma.                                 (10)

Since the two endpoints recover the same global coordinates, (9)=(10), contradicting (7).

### Two-row positive-lag theorem

Under hypotheses (1)--(7), no nonzero-source globally linked completion exists.

The proof uses no dimension count, no generic rank, and no coefficient-dependent pivot. It remains valid when the primary source-free direction is resonant and when its scalar vanishes.

## 6. H5 dictionary

The repaired H5 lane is the specialization

    E=3(m+n)-2,
    I=2E+5,
    a0=a_E at ell0=6K+4,
    a1=a_E at ell3=6K+1,
    h=[z^ell3]H^(K+2/3),
    sigma=-kappa/9.                                      (11)

The exact row transfer gives `opposite order(a1)=I-1`.

The corrected Mobius calculation, including the omitted cubic term, gives the primary vector `(1,h)`.

The next even mode has residual degree at most `I-2`, and the direct polar source starts at I. Thus all hypotheses hold on H5 A/B at the stated marked scope.

## 7. H10 use contract

A future H10 worker may invoke this theorem ONLY after proving from that corner's ACTUAL marked support and source equation:

- exact common-row recovery at both endpoints;
- the first finite and opposite source orders E and I;
- a two-coordinate source column of the form (6) with explicit nonzero sigma;
- common-global-mode linkage (3), not independent formal endpoint modes;
- fixed-total nonlinear collapse;
- the strict secondary bound (5) and later support miss.

If any one of these fails, this theorem does not close that corner. In particular, H5's numerical slope, factor-two endpoint order link, degree-six H, and `-kappa/9` coefficient are NOT silently generalized.

## 8. Fallback when the lag is not one

If the selected opposite source begins L>=1 recovered coordinates after the first source-sensitive finite coordinate, stack the L overlapping global coordinates instead of guessing a rank. Compute the exact image of all complete nuisance modes on that block and seek a dual vector annihilating it but not the finite source column.

Thus failure of the one-lag criterion yields a finite cokernel problem; it is not evidence of nonexistence or existence by itself.
