# R9-07 prediction record before the bounded gcd-two origin-jet computation

Status: PREDICTIONS ONLY. No computation has yet been run for this checkpoint.

Scope to be computed: the exact corrected ODE at an `m0!=0`, gcd-two actual-source point,

    d=2n+1>=5,
    q=m0+yR(y^2)=m0+r1*y^3+r2*y^5+...,
    A=-m0^2/4+b*y-3b*y^2+a3*y^3+a4*y^4+...,
    mu1=m0*b,
    mu0=-b^2,

with `b!=0,m0!=0`. Only a finite formal jet through low order in `y` will be expanded. This is an identity-discovery/calibration computation, not a fixed-degree theorem and not a Gröbner calculation.

## Predictions made before computation

1. Coefficients through `y^3` vanish identically once the corrected marked jets and source values are imposed; otherwise the source dictionary itself would be inconsistent.
2. Because `q-m0` begins only at `y^3`, the first nontrivial rows should determine successive `a_j` linearly before `r1` enters, analogously to the zero-source origin window.
3. Parity should be visible in the answers: odd `a_(2k+1)` should carry one factor of `m0`, while positive even `a_(2k)` should be expressible without an odd power of `m0` after writing `b=m0*beta` and imposing the fixed source.
4. The most likely outcome is a recurrence, not an immediate contradiction. A genuine contradiction would require a coefficient equal to a nonzero scalar times a monomial already known nonzero on the source open, with no free next jet available to cancel it.
5. If the first appearance of `r1` has a nonzero linear/quadratic pivot, the computation will be used only to identify the next exact symbolic target. It will not be extrapolated in `n` or promoted to sector emptiness.

## Computation contract

- exact symbolic expansion only;
- no rational Gröbner basis;
- stop well below 60 seconds;
- retain `m0,b,r1` and all zero strata not forbidden by the source open;
- commit the exact resulting identities and any failed prediction immediately before further work.

## PERSISTENCE DECISION

FOLLOW THROUGH. Next executable step: run the bounded symbolic expansion exactly as scoped above and compare each result against these predictions.
