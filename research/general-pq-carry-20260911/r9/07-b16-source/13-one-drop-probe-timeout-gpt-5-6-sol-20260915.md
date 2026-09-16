# R9-07 failed one-active-drop probe: timeout checkpoint

Status: FAILED COMPUTATION / NO MATHEMATICAL OUTPUT ACCEPTED.

The bounded exact probe announced in `12-predictions-gcd2-one-drop-gpt-5-6-sol-20260915.md` was attempted with a naive SymPy implementation of the registered descending recursion, using explicit quadratic radicals for the leading coefficient and repeated global `factor` calls.

The run hit the 60-second execution cap while processing the sample sequence. Under the worker computation contract, **all partial output from that run is discarded and is not evidence**. No displayed intermediate sample, coefficient, factor, or apparent nonvanishing from the interrupted process is used downstream.

## What failed

The bottleneck was expression swell from factoring large elements represented with explicit square roots. This is an implementation failure, not a failure of the predicted mathematical one-drop reduction.

No rational Groebner basis was run and no repository data were changed by the computation.

## Repair

Retry only after changing the coefficient representation to the quadratic root algebra

    K_d=Q[theta]/(3 theta^2-d),

reducing every coefficient to `a+b*theta` after each arithmetic operation and avoiding global factorization inside the recursion. The required probe needs only:

1. the coefficient `B_d` of `m` in `b`;
2. the scalar `C_d=eta` at `u=1`;
3. the single top residual after the source substitution `m=-C_d/(3B_d)`.

There is no need to construct/factor the complete residual polynomial or simplify explicit radicals at every row.

Before retrying, the original predictions remain exactly those in checkpoint 12. This timeout neither confirms nor refutes them.

## PERSISTENCE DECISION

PIVOT TO A QUADRATIC-ALGEBRA IMPLEMENTATION. Reason: the route is still mathematically well-motivated, but the naive exact representation violated the execution budget. Next executable step: implement scalar arithmetic modulo `3 theta^2-d`, use sparse coefficient dictionaries in `y`, and compute only the three requested source quantities for `d=5,7,9,11`, with a hard internal deadline below the external cap.
