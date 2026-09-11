# Finite root-block cutoff for the cheapest genuine (72,108) tuple

11 September 2026. AUTHOR PROOF; independent review pending. This applies the full D-adic block calculus to

    (alpha,beta,p,q)=(4,5,8,12),
    n=40, m=60,

which is the computationally cheapest of the eight recorded two-line tuples realizing the genuine total-degree frontier (72,108). This file CORRECTS its first version: direct negativity of F_k/D^k for k>=9 does NOT mean those blocks cannot contribute after later multiplication by D^j. The corrected root-block cutoff below retains exactly that possibility.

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

Because every C_h has t-degree at most four,

    **deg_t F_k <= 4 floor((k+12)/2).**                   (6)

This all-k bound is the load-bearing statement.

## 2. Direct D-negative terms

The denominator D^k has degree 5k. For k>=9,

    4 floor((k+12)/2) < 5k,                              (7)

so

    F_k/D^k

is directly strictly negative in t.

This does NOT delete F_k from later root blocks: multiplying by D^j reduces the denominator power and can expose a polynomial part. The first version of this note incorrectly promoted direct negativity to such a deletion. That inference is retracted here.

## 3. Correct finite cutoff for each root block

Consider

    [D^j S_-]_+,
    1<=j<=8.

A raw negative-D block contributes through

    F_k D^(j-k).

For k>j this can have a nonnegative t-part only if

    deg F_k >= 5(k-j).                                   (8)

By (6), a necessary condition is

    4 floor((k+12)/2) >= 5(k-j).                         (9)

For fixed j this fails for all sufficiently large k. Solving the elementary integer inequality gives the exact last k not excluded by the degree bound:

    j :                 1   2   3   4   5   6   7   8
    maximal k :          9  10  12  14  16  18  19  20. (10)

For example, in the forced-scalar block j=8, every F_k with k>=21 is too small in t-degree to contribute even after multiplication by D^8.

Consequently the ENTIRE first-eight root-block problem is determined by the finite list

    **F_1,...,F_20.**                                    (11)

No F_k with k>=21 can affect any of the seven zero root blocks or the eighth forced-scalar carrier.

## 4. Forced-scalar boundary

The universal root-block theorem gives

    [D^j S_-]_+=0,             j=1,...,7,                (12)

and

    [D^8 S_-]_+=sigma t+rho,
    sigma=eta z,
    rho in C.                                             (13)

Thus the complete pre-scalar carry problem for this genuine frontier tuple is finite before any coefficient specialization:

- seven zero polynomial identities;
- one degree-one forced-scalar identity;
- only the twenty universal block numerators F_1,...,F_20 can enter them;
- every F_k is given explicitly by the full seven-digit compiler;
- the exact full-D-adic syzygy

      F_8=-(1/8)sum_(h=1)^6 h C_h F_h

  removes F_8 as an independent block.

This is a finite algebraic system over the seven digit polynomials C_0,...,C_6 and fixed Magnus constants.

## 5. Useful direct degree budgets

For orientation, the first eight raw blocks obey

    k :              1  2  3  4  5  6  7  8
    deg F_k <=      24 28 28 32 32 36 36 40.            (14)

These numbers are only direct numerator budgets. Root block j can also receive carried contributions from F_k with k>8, up to the limits in (10).

## 6. Why this matters

The genuine (72,108) tuple does not require a campaign over approximate-root remainder degrees. Its entire remainder is the seven-digit state (1), and its full pre-scalar polynomial carry is captured by twenty universal blocks.

The next exact task is to perform the finite monic-D carry reduction of F_1,...,F_20 into the seven zero equations and the one forced-scalar carrier, exploiting the multi-digit differential identities and boundary syzygy before any brute-force coefficient elimination.

No finite-field search result is used here and no inconsistency is claimed.
