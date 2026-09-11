# Universal finite cutoff for the pre-scalar root-block system

11 September 2026. AUTHOR PROOF; independent review pending. This is the arbitrary-p,q,beta version of the corrected finite cutoff used for the genuine (4,5,8,12) frontier.

## 1. Full D-adic digits

Let

    n=beta*p,
    p<q<2p,
    beta>=2,

and write the complete approximate-root remainder as

    A=D^p+sum_(h=0)^(p-2) C_h D^h,
    deg_t C_h<beta.                                      (1)

For a block monomial with multi-index nu, the full compiler gives

    k=sum_(h=0)^(p-2)(p-h)nu_h-r,                        (2)

with effective Magnus index

    1-p<=r<=q,
    r not divisible by p.                                (3)

Every digit deficit p-h is at least two. Therefore, with N=|nu|,

    2N<=k+r<=k+q,

so

    N<=floor((k+q)/2).                                   (4)

Since each digit has degree at most beta-1,

    **deg_t F_k <=(beta-1) floor((k+q)/2).**              (5)

## 2. Contribution to a root block

Consider the j-th root polynomial part

    [D^j S_-]_+,
    1<=j<=p.                                              (6)

A raw block contributes through

    F_k D^(j-k).

For k>j a necessary condition for a nonnegative t-part is

    deg F_k >= beta(k-j).                                (7)

Combining (5),(7), a necessary condition is

    **(beta-1) floor((k+q)/2) >= beta(k-j).**             (8)

Hence for each fixed j only finitely many raw blocks can contribute.

Define

    K_j=max{k>=1 : (8) holds}.                            (9)

Then F_k with k>K_j cannot affect the j-th root block.

## 3. Uniform explicit upper bound

Since floor((k+q)/2)<=(k+q)/2, condition (8) implies

    2beta(k-j)<=(beta-1)(k+q),

hence

    (beta+1)k <= (beta-1)q+2beta j.                      (10)

Therefore

    **K_j <= floor(((beta-1)q+2beta*j)/(beta+1)).**       (11)

In particular, for every pre-scalar block j<=p,

    K_j <= floor(((beta-1)q+2beta*p)/(beta+1)).           (12)

Because q<2p,

    K_j < 4p.                                             (13)

Thus fewer than 4p raw universal blocks suffice for the ENTIRE pre-scalar carry system, independently of the approximate-root remainder degree.

This is a uniform finite-state theorem.

## 4. Forced-scalar boundary

The canonical D-adic normal form proves

    R_1=...=R_(p-1)=0,
    R_p=sigma t+rho,                                     (14)

where R_i are the canonical normalized D-adic tail coefficients, sigma is the prescribed nonzero scalar tail, and rho is a complex constant on an actual branch.

Equations (8)-(13) show that every R_i appearing in (14) can be computed from a finite prefix of raw universal blocks. No infinite carry hierarchy can appear before the forced scalar.

## 5. Example: genuine (4,5,8,12) tuple

For beta=5,p=8,q=12, the exact maxima from (8) are

    K_1,...,K_8 = 9,10,12,14,16,18,19,20,

agreeing with `frontier-812-finite-block-cutoff.md`.

The general bound (11) is slightly coarser but applies uniformly.

## 6. Scope

The theorem is a finiteness/architecture result, not an inconsistency theorem. The finite block system still has to be combined with the differential identities, fixed Magnus constants, original polynomial descent and the two proper-power endpoint conditions.

Its significance is that a universal carry proof may work with a finite state of size O(p), rather than a remainder-degree ladder or an unbounded sequence of quotient functions.
