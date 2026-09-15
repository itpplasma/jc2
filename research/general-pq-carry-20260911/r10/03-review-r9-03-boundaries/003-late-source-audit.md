# R10-03 late-source audit: an angular sign warning

2026-09-15. Decision: **FOLLOW THROUGH**. No project promotion.

The end-of-run H9 branch search now returns R10-01 and R10-02 in addition to the pinned R9 sources. This file records a newly encountered discrepancy immediately; it is not a new gap in our radial replacement.

## Sources pinned at this check

- R10-01 `worker/r10-01-h9-global-defect-20260915`: `cd1726755491f27ca2f6b500f3400ab929477159`.
- R10-02 `worker/r10-02-h9-marked-image-20260915`: `eb1141d60b8b087af16c0167b783b1a49a9516bb`.
- Our repair is already committed at `0887bafab0f6a8d536e7f62e4aebf99c4dbde33c`; its independent-from-R9 regression is `604fa5ca2634324abeee36179b1d14049e54ae65`.

R10-01 `r10/01-h9-global-defect/001-source-audit-and-pivot.md` independently flags the same angular-versus-radial interface mismatch. We do not import its author proofs. It reports a later R9-02 head `7faefa21ac7f823ac82b38911da2a33fc925cd85` and a new near-Keller marked contact control; those will be checked separately against our pinned consumer.

## Discrepancy committed before further use

R10-01 audit prediction 1 states that for

    delta=tau^(-a), t=tau^b*(gamma+z),

an old source C*t^p becomes POSITIVE a*C*tau^(b*(p+1)-a-1)*(gamma+z)^p with coordinate order (tau,z). With our and the repository's convention J(f,g)=f_first*g_second-f_second*g_first, this sign is negative:

    D(delta,t)/D(tau,z)
      = [[-a*tau^(-a-1), 0],
         [b*tau^(b-1)*(gamma+z), tau^b]],
    det=-a*tau^(b-a-1).

Thus the exact multiplier in order (tau,z) is

    -a*C*tau^(b*(p+1)-a-1)*(gamma+z)^p.

The positive sign is correct in the REVERSED order (z,tau). This is a coordinate-order correction, not a vanishing-source obstruction and not a counterexample to any boundary existence theorem. If a later sibling note fixes it, the older prediction is simply superseded; do not propagate its sign as written.

## Repair already used in R10-03

Our actual continuation is radial, with coordinate order (v,tau):

    delta=v*tau^(-a), t=tau^b,
    det D(delta,t)/D(v,tau)=b*tau^(b-a-1).

Therefore its complete source is exactly b*C*tau^(T-1), T=b*(p+1)-a, and after composition C=-H*kappa. This formula, the old angular negative determinant and actual unit/subunit contact signs are separately checked in `check_r10_03_radial_boundary.py`. The published replacement proof never uses the discrepant sibling prediction.

Do not edit another worker's branch to fix this warning. The controller may relay it or reconcile it with the latest sibling version. Continue the boundary-to-contact audit; full marked-contact exclusion is outside this boundary theorem and remains a separate mission.
