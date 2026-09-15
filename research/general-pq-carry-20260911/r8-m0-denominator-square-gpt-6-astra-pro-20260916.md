# R8 continuation: exact denominator divisibility, and correction of an overreach

**Hypotheses/status.** Characteristic zero; the FULL corrected normalized scalar
GGV system in the notation of `r7-ggv-global-divisor-connection-gpt-6-astra-pro-20260915.md`, with
`m=q(0)=0`, `[y^2]A=0`, `b=A'(0) != 0`, both leading roots, arbitrary
complex finite locations and all multiplicities. Let `T=N/P` be reduced with
`P` monic and `P(0)!=0`, and let `V=A/b`. The identities below are **AUTHOR
PROOF**, unreviewed. The first publication of this file incorrectly inferred
`S=1` from `P|q^2`; that inference is retracted here. In the reviewed R6
notation `S` is a subfactor of the noncontact q-factor `J`, so its roots are
already roots of q.

Branch: `worker/r8-maximal-rank-gpt-6-astra-pro-20260916`.
Input: R7 global-connection Lemma 1 / Theorem 2, in particular

    V' - 6 y T^2 V = 1 + 3 y T,                           (1)
    R=1-2yT,   F=VR-y=q^2/(4b),                           (2)

and `P | V`. The pole dictionary is the reviewed one from R6/R7:
`q=y^k HJ`, `P=H^2 S`, with H the contact factor and S a squarefree
simple-A subfactor of J. Thus S-roots are noncontact q-roots, not points
outside q=0.

    TERMINAL CLAIM: exclude the complete m=0 mixed sector.
    CHECKPOINT: an exact differential identity and the congruence P|F.
      The latter is compatible with P=H^2 S and does NOT eliminate S.
    FIRST GAP: the arbitrary mixed regular/simple-A q-root sector remains.
    FALSIFIER: failure of either exact identity below.
    FORBIDDEN: infer S=1 from P|q^2; omit the S contribution when counting
      zeros of J_T; treat a rediscovered R6 identity as a new exclusion.
    CHECK: `check_r8_m0_denominator_square.py`, 10 PASS in <0.1 s.

## 1. Differential identity

Define

    B_T = 2y T' + T + 2y T^2.                              (3)

Every full solution satisfies

    F' + T(1-6yT)F + V B_T = 0,                           (4)

and therefore

    B_T = - q/(4A) * (2q' + q T(1-6yT)).                  (5)

Proof. Differentiate `F=V(1-2yT)-y`, substitute (1), and expand. From
`F=q^2/(4b)` and `V=A/b`, one has `F'=qq'/(2b)`, giving (5). No division
by q is used. QED.

This `B_T` is the same `J_T` already used in
`r6-mixed-moment-full-bounds-gpt-6-astra-pro-20260915.md`, Theorem 3.
The factorization (5) is a compact alternative derivation of its exact
order `2f-1` at a regular noncontact q-root of multiplicity f, but it does
not replace R6's separate simple-A calculation, where pole cancellation
changes the cleared-polynomial order.

## 2. Exact denominator divisibility

Write `V=PZ`, polynomial by the R7 connection lemma. Multiplying (1) by P
after substituting `T=N/P` gives

    P^2 Z' + P P' Z - 6y N^2 Z = P + 3yN.                 (6)

Because `gcd(N,P)=1` and `P(0)!=0`, y and N are units in K[y]/(P).
Reducing (6) modulo P yields

    2NZ+1 = 0 mod P.                                       (7)

Meanwhile

    F = Z(P-2yN)-y.                                        (8)

Therefore

    P | F, and hence P | q^2.                              (9)

This statement is exact in the full nonreduced quotient K[y]/(P). It is,
however, **compatible with the existing pole factorization**:

    P=H^2 S,     q^2=y^(2k) H^2 J^2,     S|J.             (10)

Thus (9) supplies a useful consistency identity but no new exclusion of S.
The previous version's claim `S=1` was based on the false assertion that an
S-root is not a q-root; R6 explicitly defines S as a subfactor of J.

## 3. What survives from the zero-count attempt

At infinity, if `deg P=ell=2h+s`, then

    P^2 B_T

has degree `2ell-1`, with leading coefficient `theta(2theta-1)`, exactly as
in R6. At the origin its order is `2k-2`. At regular noncontact q-roots,
(5) gives order `2f-1`. But at simple-A q-roots one must first account for
the pole structure and the cancellation proved in R6: after clearing P^2
and dividing the known S factor, the order is `2f-2`. Consequently the
correct global degree count is the already-established R6 bound

    2d <= 6h + u + 2s + 1,

not the stronger inequality printed in the superseded version of this file.
No new all-d numerical bound is claimed here.

## First gap

The useful new algebraic congruence (7)-(9) does not close the sector. The
active obstruction remains the arbitrary mixed q-root configuration after all
known local and degree conditions. Any next step must use additional full
origin rows, the polynomial-square test, or another global invariant; it may
not reuse the retracted `S=1` inference.

## Controls

The checker verifies (4), (5), (7), and (8) independently and retains the
rational inhomogeneous calibration `T=-1/(2(y-1)), V=y-1`. No root reality,
free-coordinate localization, chart coverage, truncation, or perfect-power
step is introduced. The d=3 and m!=0 sectors are outside the theorem.
