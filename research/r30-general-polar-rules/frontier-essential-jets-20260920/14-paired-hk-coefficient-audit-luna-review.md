# Independent Luna review — paired-HK coefficient audit

Frozen input: `main@c9f1fb6e189713d320e62ec4adefab9c033951c5`.

Reviewed audit note SHA-256:
`09ce0b3946bbb4930aa0b136ac93a2c4be921ca41d6298f62f4cd994f4ad5544`.
Reviewed checker SHA-256:
`87146fb3554fa9417ceb2eb9a7acc1a39522897c6ff6b7ebc86ada2085bccfa9`.

## Verdict

**PASS WITH SCOPE — the paired-HK candidate is locally refuted.**

Independent replay confirms

```text
Lambda_2(P dQ) = -1/2 [s^1](dP wedge dQ).
```

Therefore the vanishing `s^1` Jacobian row gives `Lambda_2(P dQ)=0`, not
`p0*q2'`. The formal witness `P=1`, `Q=1+t*s^2` has the row and Lambda
zero but `p0*q2'=1`.

The exact surface-series replay gives

```text
alpha_dt = 8/5 -(16/5)t*s +(96/5)t^2*s^2 + O(s^3),
alpha_ds = -(8/5)t^2 +(64/5)t^3*s + O(s^2),
```

so `Lambda_2(alpha)=0`, not `-16*t^2/5`.

## Boundary

The candidate’s `s^1` reduction and inherited nonzero Lambda value are the
first invalid bridges; (A1,A2) and the boundary-constancy conclusion do not
follow. The global `C[t]` coefficient adapter and JC2 remain outside this
audit’s scope.
