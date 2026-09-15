# R8 terminal: the first source-sensitive spectral row is exactly `ell0-3`

15 September 2026. GPT-5.6 Sol. **AUTHOR PROOF; independent review pending.**
Branch: `worker/r8-jc2-terminal-adjoint-cokernel-gpt-5-6-sol-20260915`.

This note continues the exact H5 A/B source-cokernel program.  It consumes the
review-pending statements of

- `r7-h10-critical-six-overlap-resonance-gpt-5-6-sol-20260915.md`, and
- `r8-h10-two-endpoint-source-primitives-gpt-6-astra-pro-20260916.md`

only at their stated scopes.  It does **not** prove H10 A/B emptiness or JC2.
Its purpose is to identify, without a finite-degree scan, the first spectral
row at which the inhomogeneous source differs from the primary homogeneous
resonance.

## 1. Notation

Put

    K = mn-m-n,
    E = 3(m+n)-2,
    ell0 = 6K+4.

At the finite terminal contact let `H` be the monic degree-six angular
polynomial and let `R` be the polynomial source primitive of degree at most
four:

    3 R' - 2 (H'/H) R = kappa,                kappa != 0.       (1)

Write

    H = z^6 + h5 z^5 + h4 z^4 + h3 z^3 + ...,
    R = r4 z^4 + r3 z^3 + r2 z^2 + r1 z + r0.                 (2)

The critical finite source coefficient is `H^K R`.  The primary polar
source-free resonance which absorbs its critical-row source direction has the
same angular exponent as the formal finite homogeneous mode

    r4 H^(K+2/3).                                           (3)

Here `H^(2/3)` means the unique Laurent expansion at infinity with leading
term `z^4`; no global rationality is asserted.

At the polar end put

    L_c = ((z-c)^2 (z-4c)/z)^3,

and let the unique rational source primitive be

    S_c = -kappa z(z-4c)/(12(z-c)).                         (4)

The direct polar source is `L_c^K S_c`.

## 2. Finite source: three rows are homogeneous, the fourth is forced

Let

    U := H^(2/3) = z^4 + u3 z^3 + u2 z^2 + u1 z + O(1).     (5)

Taking the binomial expansion at infinity gives

    u3 = 2 h5/3,
    u2 = 2 h4/3 - h5^2/9,
    u1 = 2 h3/3 - 2 h4 h5/9 + 4 h5^3/81.                  (6)

Equivalently, `U` is the formal homogeneous solution of

    3 U' - 2(H'/H) U = 0.                                  (7)

Multiplying (1) by `H` and comparing the coefficients of `z^8,z^7,z^6`
gives, successively,

    r3 = r4 u3,
    r2 = r4 u2,
    r1 = r4 u1 - kappa/9.                                  (8)

The first two identities include the previously used
`r3/r4=(2/3)h5`.  The third is the first place where the constant source in
(1) can enter: the leading action of the operator
`3 d/dz - 2 H'/H` on `z^j` is `(3j-12) z^(j-1)`, so the inhomogeneous
constant occurs at `j=1` and has coefficient `-9`.

Therefore

    R - r4 H^(2/3) = -(kappa/9) z + O(1/z^0),              (9)

and multiplication by the monic degree-`6K` polynomial `H^K` yields:

**Theorem 1 (first finite source mismatch).**

    H^K R - r4 H^(K+2/3)
      = -(kappa/9) z^(6K+1) + O(z^(6K)).                   (10)

In particular the coefficients at the three spectral rows

    ell0, ell0-1, ell0-2

are exactly those of the primary homogeneous resonance, while the first
source-sensitive remainder is at

    ell0-3 = 6K+1.                                         (11)

This explains the exact resonance of the critical six-overlap row and the
automatic compatibility of the next row, and strengthens them by one more
spectral row on the finite side.

## 3. Polar source begins in the same row

From (4) and `L_c=z^6+O(z^5)` one has

    S_c = -(kappa/12) z + O(1),
    L_c^K = z^(6K) + O(z^(6K-1)).                          (12)

Hence:

**Theorem 2 (first polar source row).**

    L_c^K S_c
      = -(kappa/12) z^(6K+1) + O(z^(6K)).                  (13)

Thus the direct polar source also first appears at `ell0-3`; it is absent in
`ell0,ell0-1,ell0-2`, exactly as required by the earlier two-endpoint source
primitive theorem.

If no other globally linked source-free forcing intervened, the normalized
finite and polar particular solutions would differ in that first row by the
nonzero scalar

    -kappa/9 - (-kappa/12) = -kappa/36.                    (14)

Equation (14) is **not** asserted to be the terminal obstruction.  The prior
resonance audit correctly warns that a new even polar resonance begins at
`ell0-2` and that lower rows of the same global first component acquire free
marked coefficients.  Those contributions must be transported with the same
`F,G` before (14) can be promoted to a cokernel.

## 4. Exact next target

The source-cokernel problem may now be started at the three-row block

    ell0-2, ell0-3, ell0-4,                                (15)

rather than at the already resonant critical row.  A valid continuation must
include simultaneously:

1. the primary resonance whose scalar is fixed at `ell0`;
2. the new even resonance with leading angular power `L_c^(K+1/3)` at
   `ell0-2`;
3. every free marked row of the same global first component which enters the
   primary resonance in (15);
4. the direct polar source (13);
5. the finite remainder (10), transported through the exact row dictionary.

The desired terminal statement is that the resulting globally linked
source-free image does not contain the source remainder.  No local resonance
constant may be chosen independently at the two endpoints.

## Evidence boundary

The proof of (8)--(13) is formal coefficient algebra and is independent of
family A/B beyond the already established existence of the source primitive.
The companion checker reconstructs the coefficient identities symbolically
for a generic monic sextic and audits the polar expansion.  It is regression
evidence only.
