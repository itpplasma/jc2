# R8 CI: complete nonresonant Newton certificates for `k=8,...,12`

**Hypotheses and scope.** Characteristic zero; exact corrected R5 descending
presentation; BOTH leading roots and all coefficient-zero strata. For each
fixed response order `k in {8,9,10,11,12}`, let

    (k-1)r <= 2d < kr,
    A=2d-(k-1)r,   B=kr-2d,                               (1)

so

    r=A+B,   2d=kA+(k-1)B.                                (2)

The theorem below covers every nonresonant integer point `A>=2`; `A=1` is
the corrected source resonance `(k-1)r=2d-1`, and `A=0` is the divisible
boundary. Neither face is deleted. All statements are **AUTHOR PROOF**,
unreviewed. They prove scalar one-mode pivots, not the mixed-fiber unit
theorem and not uniform `CI_d`.

Branch: `worker/r8-maximal-rank-gpt-6-astra-pro-20260916`.
Inputs: the all-response denominator/degree Lemma 1 of
`r8-ci-k7-newton-pivot-gpt-6-astra-pro-20260916.md` and the exact R5
one-mode recurrence. Checker: `check_r8_ci_k8_k12_newton.py`,
**31 PASS, 0 FAIL** in about 20 seconds.

    TERMINAL CLAIM: recursive normalized-fiber unit generation.
    CHECKPOINT: every nonresonant pure response through k=12 is a scalar
      unit at both leading roots; each complete norm polynomial has every
      Newton coefficient in its full degree simplex strictly positive.
    FIRST GAP: prove this positivity for arbitrary k and consume it in the
      full mixed normalized finite algebra.
    FALSIFIER: one negative/zero Newton coefficient inside the allowed
      simplex, a bad divisor, or failure of the denominator theorem.
    FORBIDDEN: fixed k<=12 => arbitrary k; scalar axis pivot => mixed unit.

## 1. Exact finite certificate supplied by the denominator theorem

Use the notation

    theta^2=d/3, P=4d-6theta,
    F_j=jr-P,
    E_k=prod_(j=1)^k F_j^floor(k/j),                        (3)

and let `l_k` be the kth coefficient of the exact one-mode formal solution
of the corrected R5 equation. The preceding denominator theorem proves

    C_k=E_k l_k in Q[d,r,theta]/(3theta^2-d),              (4)

and, with

    S_k=sum_(j=1)^k floor(k/j),

it proves

    G_k(d,r)=-Norm(C_k) in Q[d,r],
    deg G_k <= D_k := 2S_k-1.                              (5)

After (2), put

    H_k(A,B)=G_k((kA+(k-1)B)/2,A+B).                       (6)

Its total degree is at most `D_k`. Therefore exact values on the square

    A=2+i, B=j,    0<=i,j<=D_k                             (7)

uniquely determine the complete polynomial. Forward differences give

    H_k(2+x,y)=sum_(a+b<=D_k) c^(k)_(a,b)
                         binom(x,a) binom(y,b).            (8)

The implication from (7) to (8) is exact polynomial interpolation under the
proved degree bound (5). It is not an extrapolation from finitely many
physical degrees.

## 2. Complete certificates

The checker obtains the following data:

| k | S_k | D_k | nonzero Newton coefficients | SHA256 of ordered `(a,b,c)` |
|---:|---:|---:|---:|:--|
| 8 | 20 | 39 | 820 | `93c4f825e052dad43c679a7df45acb5c7bf62be399e29a5a6ce480929cbc7b9f` |
| 9 | 23 | 45 | 1081 | `8ed35623af7454068dd5a55db92c79c89fc2a6e090dda92e480cf2af3d57df8b` |
| 10 | 27 | 53 | 1485 | `79b173687e8786a42b5fbe9733923e053f8b4bff09b6ebcea87d8cd73a5e0771` |
| 11 | 29 | 57 | 1711 | `3fb9f70137b5bdccab2c0db70512b194ac65a4b2dd98c886f526cd7a3022afb0` |
| 12 | 35 | 69 | 2485 | `6495f8fcde805871219e02fa861ea88bf91cad931501c49784d1bcbdbf9b7b98` |

For every row, the number displayed is exactly

    (D_k+1)(D_k+2)/2,                                     (9)

so **every** Newton monomial allowed by total degree `D_k` occurs. Every
coefficient is a strictly positive integer. Hence

    H_k(A,B)>0                                             (10)

for every integer `A>=2,B>=0`, since all binomial basis functions in (8)
are nonnegative there and the constant coefficient is positive.

Equation (10) proves `Norm(l_k)!=0` because `Norm(E_k)` is nonzero on the
same cone, as checked below. Thus `l_k` is nonzero at BOTH leading-root
embeddings for every nonresonant lattice point.

## 3. Uniform divisor inequality for all k>=4

The R5 factors are

    F_j=jr-4d+6theta.

At the positive root the largest, hence most delicate, is `F_k`. Using (2),

    F_k=-(kA+(k-2)B-6theta).                               (11)

It is negative if

    [kA+(k-2)B]^2 > 6[kA+(k-1)B].                         (12)

Set `A=2+v`. The left minus right side of (12) has coefficients

    v^2: k^2,
    vB: 2k(k-2),
    v: 2k(2k-3),
    B^2: (k-2)^2,
    B: 4k(k-2)-6(k-1),
    1: 4k(k-3).                                           (13)

Every number in (13) is strictly positive for `k>=4`. Thus all `F_j` are
nonzero at the positive root; at the negative root they are even smaller.
This proves the denominator condition uniformly, rather than separately for
the five certificates.

The corrected source index is also uniform:

    (2d-1)-(k-1)r=A-1.                                    (14)

Hence the source-free identification is valid precisely for `A>=2`.
Because `kr>2d`, the constructed polynomial has no kth one-mode coefficient,
and the actual residual coefficient is

    [q_r^k]R_(kr)=-D_(kr)l_k.                              (15)

The row `R_(kr)` belongs to the prefix: `(k-1)r<=2d` gives
`kr <= 2dk/(k-1) <= 8d/3 <= 3d-2` for `k>=4` whenever the integer cone is
nonempty (the small boundary cases are vacuous or covered by the existing
lower-k notes). Thus (10),(13),(15) establish the actual scalar unit.

## 4. What is now uniform, and what is not

Combining the cubic result, the direct `k=4,5,6` proofs, the `k=7` Newton
certificate, and this note gives nonresonant scalar pivots for every response
order

    3 <= k <= 12.                                         (16)

More importantly, the denominator lemma plus Newton construction is a
**proof algorithm for any prescribed fixed k**: its certificate size is
finite and determined a priori by `D_k=2 sum floor(k/j)-1`. This removes the
expression-swell obstruction at fixed order.

It does not replace the remaining infinite theorem by computation: response
order is unbounded as the first nonzero index decreases. Nor does it rule out
cancellation by higher internal coordinates on a normalized finite fiber.
Those are the two genuine remaining steps.

## Controls and first gap

No free coordinate is inverted. Both roots are retained through the exact
quadratic norm. `A=0,1` remain explicit boundary families. Newton
interpolation is invoked only after the all-k degree theorem, and every
coefficient is exact rational/integer arithmetic. Positivity concerns the
parameter certificate, not complex solution coordinates. No coverage,
perfect-power, finite-row, or generic-coefficient inference is added, so the
repository's hostile controls retain their scope.

**First gap.** Establish an all-k proof that the Newton coefficients of (8)
are positive (or another arbitrary-response nonvanishing theorem), and prove
that the corresponding element is a unit in every mixed normalized finite
fiber. Until those two points are closed, uniform `CI_d`, `(Res_j)`, B16 and
JC2 remain OPEN; independent review and promotion remain with the controller.
