# R12-14 predictions before the next exact computations

Base: main 4e547206fa4cb54efb3dbe521851959da1bd8575; worker packet 9ab7a5692581f1c62504a92c08547083b4581509. Status: predictions, not results. The R10 nonzero-m worker was compared against main and has no newer commits.

## Corrected two-square candidate

With the literal actual E from note 00, set

    U=4A-q^2+m*q-2b*y,
    V=m*q+2b*y*(2y-1).

Prediction: the OFF-SHELL identity is

    8E = 3(U^2-V^2)-32y*A*(A'-b)-48b^2*y^3*(2-y).

The first provisional expression had A' instead of A'-b and failed by -32Aby. That expression is withdrawn before use. Even the corrected identity is a reformulation, not emptiness.

## Mixed boundary: do not infer it from the pure-m axis

At b=c=0 the exact equation is

    3(4A-q^2)(4A-q^2+2m*q)=32y*A*A'.

At a root alpha of A, alpha!=0 because A(0)=-m^2/4. The root must lie over q=0 or q=2m. If s=ord_alpha q and r=ord_alpha A at q=0, the predicted alternatives are r=s+1 (with the endpoint case handled separately) or r=2s. At q=2m the predicted bound is r<=ord_alpha(q-2m). These are multiplicity restrictions, not a global exclusion.

Probe the FULL boundary equation on cyclic sections q(y)=Q(y^k), A(y)=a(y^k), retaining every coefficient of Q and a. In particular k=3, deg Q=4 gives d=12, paired leading coefficients 1/20 and -1/12. This section is not the previously excluded cubic Q section. Its outcome is NOT predicted to be empty: the purpose is to test whether the mixed boundary can genuinely survive. Retain m=1 using the boundary grading, monic Q, a(0)=-1/4, and all lower coefficients. Enforce all coefficient rows, not only the high prefix. Degree tables, whether empty or nonempty, have no all-d implication without proof.

## Terminal status

The uniform actual-source ideal on m!=0 is still OPEN. A surviving boundary point is not an actual-source solution and cannot be used as one; an empty boundary section is not the entire projective boundary. Exact symbolic tests must be checked against the original square independently of the proposed factor forms.
