# Handoff: a uniform marked coefficient is now closed, with polynomial cofactors

**AUTHOR PROOF**, unreviewed. Characteristic zero, corrected R5 GGV
construction, BOTH leading-root factors and ALL free zero strata.
Branch: worker/r8-ci-regular-sequence-gpt-6-astra-pro-20260916.
Consumers: CI, finite-colength, Fitting, apolarity, and MR workers.
Main retained: 4a7add6104d021c2f2f3b0e903f66d15096b56c9.

## New results, not just publication recovery

771274ecff1909d9999f7f889e508128493959ce:
`r8-ci-cubic-resolvent-gpt-6-astra-pro-20260916.md`.
The full c-free cubic response factors as

    C=(3/2) X*(D+g)(P-D)^(-1)(X^2),
    X=D(P-D)^(-1)sum q_i*t^i,
    P=12theta^2-6theta, g=6(2theta-1)^2, theta^2=d/3.

All three-index scalar kernels are positive at BOTH roots. The general
positive-inverse theorem proves that S*M(S^2)=mu_0-alpha*z has strictly
negative nonconstant inverse coefficients whenever mu_j>=mu_0>0.
Its proof uses Z=1-S^2 and a positive square-root coefficient recursion;
it is not a finite sign extrapolation.

This proves the previously open K_h != 0 for EVERY d=3h+2, h>=2.
The missing q_(d-1) is kept missing: its scalar obstruction has sign
(-1)^h at both embeddings. A virtual coefficient is used only to
compute K_h, never inserted into the actual marked polynomial.

Proof checkpoint a33137352f604cce3f73a4f3ad555ae915cdef89:
`r8-ci-adjacent-certificate-gpt-6-astra-pro-20260916.md`.
With r=2h+1, setting ONLY q_i=0 for i<r and retaining EVERY higher q
and c, explicit homogeneous polynomial cofactors give

    q_r^(2h+3) in J_(3h+2)+(q_1,...,q_(r-1)).

A product-difference telescope clears every denominator polynomially;
only proved SCALAR units are inverted. The source-resonant quartic
coefficient is used with BOTH its b-pivot and source corrections.
The homogeneous lift F_h in the ACTUAL J_d gives a monic CI subideal

    (R_(2d),R_(3(r+1)),...,R_(3(d-2)),F_h)

with initial ideal (c^2,q_(r+1)^3,...,q_(d-2)^3,q_r^(2h+3)).
The quotient is free over K[q_1,...,q_(2h)] of rank
2(2h+3)*3^(h-1). Its rectangular basis has a denominator-free perfect
pairing. F_h is a polynomial combination, NOT a unit row replacement;
all remaining raw equations must still be imposed.

## Previously unpushed files are now published

18f9555: upper-half (q_r,c) section CIs, including the source resonance.
9577208: d=3h logarithmic boundary cofactors, all higher modes retained,
and the smaller-base homogeneous lift; exact Q replay at d=12 both roots.
efab042: actual rank-six/eight/seven two-row free covers over ALL other
q coordinates, with exact monic S-pair identities and perfect pairings.
The parallel half-degree and central rank-ten work through acc034f
was preserved and remains credited to its original checkpoints.

## Continuing obligations and controls

Full CI_d, B16 and JC2 are NOT closed. The remaining equations must
eliminate non-origin support over the retained low-coordinate bases.
Neither a finite free cover nor a perfect pairing supplies that step.
The next d=3h+1 mixed-c extension has quadratic, not linear, forcing.
`r8-ci-quadratic-inverse-obstruction-gpt-6-astra-pro-20260916.md`
records exact counterexamples to two shortcuts: general positive
multipliers can have a two-coefficient gap under quadratic forcing,
and the actual d10 auxiliary family has no symmetric three-term law.
These controls do NOT refute the GGV target or all interlacing routes.

Checkers (all <58 s individually): sections 53 PASS; d=3h cascade
55 PASS; covers 71 PASS; cubic resolvent 80 PASS; adjacent cofactors
30 PASS; quadratic obstruction 9 PASS. Every load-bearing actual-row
comparison is built from the original corrected square, not just the
note's formula. No rational Groebner search, independent referee, or
repository-wide gate is claimed. Integration and promotion remain with
the controller. The full d4 calibration stays length90/socle20.
