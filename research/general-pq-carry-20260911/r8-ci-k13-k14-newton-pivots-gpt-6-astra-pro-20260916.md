# R8 CI: complete nonresonant Newton certificates for `k=13,14`

**Hypotheses and scope.** Characteristic zero; exact corrected R5 descending
presentation; BOTH leading roots and every coefficient-zero stratum. For
`k=13` or `k=14`, put

    (k-1)r <= 2d < kr,
    A=2d-(k-1)r,   B=kr-2d,

so `r=A+B`, `2d=kA+(k-1)B`. The theorem covers every nonresonant integer
point `A>=2`; the source resonance `A=1` and divisible boundary `A=0` remain
outside the claim. All new results are **AUTHOR PROOF**, unreviewed. They
concern scalar one-mode pivots, not the still-open mixed normalized fiber.

The all-response denominator theorem of the k=7 note gives

    G_k(d,r)=-Norm(E_k l_k),
    E_k=prod_(j=1)^k(jr-4d+6theta)^floor(k/j),
    deg G_k <= D_k=2 sum_(j=1)^k floor(k/j)-1.             (1)

Thus the exact `(D_k+1)^2` Newton grid at `A=2+i,B=j` determines the whole
parameter polynomial. `check_r8_ci_k13_k14_newton.py` verifies:

| k | S_k | D_k | positive coefficients | frozen SHA256 |
|---:|---:|---:|---:|:--|
| 13 | 37 | 73 | 2775 | `acc160bcf3b4371bf7081e7bb8ac81addcfec336ef29f16568e96fec5563212a` |
| 14 | 41 | 81 | 3403 | `44276de4b01cbe6310b12e3ae326e761438c600109df32263fbd6409be0f09e3` |

In both cases the count equals `(D_k+1)(D_k+2)/2`: every Newton monomial
allowed by total degree occurs, and every coefficient is a strictly positive
integer. Therefore `G_k>0` on every integer `A>=2,B>=0`. The uniform divisor
inequality and source audit of the k=8..12 note apply unchanged for every
`k>=4`, hence

    [q_r^k] R_(kr) = -D_(kr) l_k != 0                      (2)

at BOTH leading roots throughout these two response bands.

The combined checker reports **11 PASS, 0 FAIL** in about 30 seconds and is
bounded below the repository's 58-second limit. Exact interpolation is used
only after the proved degree bound (1); there is no finite-d extrapolation.

Combining all current checkpoints gives complete nonresonant scalar pivots
for `3<=k<=14`. The pattern is stronger than mere nonvanishing: from k=7
through k=14 every coefficient of the full Newton degree simplex is positive.
This is substantial evidence for an all-k combinatorial positivity theorem,
but it is not promoted to one without a proof.

**First gap.** Prove positivity of the Newton simplex for arbitrary response
order and, independently, prove that the surviving mixed normalized finite
fiber cannot cancel the scalar pivot. Until both are done, uniform `CI_d`,
`(Res_j)`, B16 and JC2 remain OPEN. No free coordinate is inverted; `A=0,1`,
both roots and all zero strata are retained; all hostile controls keep their
upstream scope.
