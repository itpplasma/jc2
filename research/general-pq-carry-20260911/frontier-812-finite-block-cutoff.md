# Finite block cutoff for the cheapest genuine (72,108) tuple

11 September 2026. AUTHOR PROOF; independent review pending. This applies the full D-adic block calculus to

    (alpha,beta,p,q)=(4,5,8,12),
    n=40, m=60,

which is the computationally cheapest of the eight recorded two-line tuples realizing the genuine total-degree frontier (72,108). It is a finite-structure theorem, not an exclusion of the sector.

## 1. Full digit state

The unique monic approximate eighth root D has degree five and

    A=D^8+sum_(h=0)^6 C_h D^h,
    deg_t C_h<=4.                                        (1)

For a block monomial with multi-index nu=(nu_0,...,nu_6), the full compiler gives

    k=sum_(h=0)^6 (8-h)nu_h-r,                            (2)

where the effective Magnus index satisfies

    -7<=r<=12,
    r not divisible by 8.                                (3)

Let N=|nu|. Since every digit deficit 8-h is at least two,

    2N <= k+r <= k+12.                                   (4)

Hence

    N <= floor((k+12)/2).                                (5)

Because every C_h has t-degree at most four, each monomial in F_k has t-degree at most

    4 floor((k+12)/2).                                   (6)

Therefore

    deg_t F_k <= 4 floor((k+12)/2).                      (7)

## 2. No polynomial contribution beyond F8

The denominator D^k has degree 5k. For k>=9,

    4 floor((k+12)/2) < 5k.                              (8)

Indeed the left side is at most 2k+24, and 2k+24<5k for k>8.

Consequently

    **F_k/D^k is strictly negative in t for every k>=9.** (9)

Thus the complete arbitrary-remainder D-negative expansion has only eight blocks which can contribute to a polynomial carry:

    F_1/D, ..., F_8/D^8.                                 (10)

There is no hidden ninth or later quotient state.

At k=8, (7) gives deg F_8<=40=deg D^8, so its polynomial part is at most a scalar. This is consistent with the full-D-adic boundary syzygy

    F_8=-(1/8)sum_(h=1)^6 h C_h F_h,                     (11)

and with the fact that the eighth root block is precisely where the prescribed scalar tail first enters.

## 3. Root-block boundary

The universal forced-scalar theorem gives

    [D^j S_-]_+=0,             j=1,...,7,                (12)

and

    [D^8 S_-]_+=sigma t+rho,
    sigma=eta z,
    rho in C.                                             (13)

Equations (9),(12)-(13) show that the complete carry problem for this genuine frontier tuple is FINITE before any coefficient specialization:

- seven full zero root-block equations;
- one forced-scalar root block;
- only F_1,...,F_8 can enter their polynomial parts;
- the eighth block is already linked to F_1,...,F_6 by (11).

Every higher F_k contributes only to the strictly negative post-scalar tail and is governed by the differential/source-character constant ladder, not by new polynomial quotient functions.

## 4. Exact degree budgets for the eight blocks

The crude all-digit bounds (7) give

    k :              1  2  3  4  5  6  7  8
    deg F_k <=      24 28 28 32 32 36 36 40
    deg(F_k/D^k)<=  19 18 13 12  7  6  1  0.            (14)

These are upper bounds, not assertions that every degree occurs. They show that the carry state decreases sharply toward the forced-scalar boundary.

## 5. Why this matters

The genuine (72,108) tuple does not require a campaign over approximate-root remainder degrees. Its entire remainder is the seven-digit state (1), and its entire pre-scalar polynomial carry is the finite eight-block system (10)-(13).

The next paper task is therefore exact and finite: eliminate the polynomial parts of F_1,...,F_7 under (12), retain the scalar part of F_8 at (13), and combine the resulting finite system with original signed-strip descent and the endpoint Magnus modes.

No finite-field search result is used in this proof and no inconsistency is claimed yet.
