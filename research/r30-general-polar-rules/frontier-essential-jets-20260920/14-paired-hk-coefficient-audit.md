# Paired-HK coefficient candidate audit

**Status: EXACT-COMPUTATION-SCOPED; independent Luna review required.**

The concurrent paired-HK candidate proposes, for

```text
P=sum p_i(t)s^i,  Q=sum q_i(t)s^i,
Lambda_2(theta)=a_2-(1/2)b_1',
```

that the vanishing `s^1` coefficient of `dP wedge dQ` reduces
`Lambda_2(P dQ)` to `p_0 q_2'`. That algebraic reduction is false under the
candidate's own definitions.

Writing primes for `t`-derivatives, direct expansion gives

```text
[s^1](dP wedge dQ)
  = 2 p0' q2 + p1' q1 - p1 q1' - 2 p2 q0',

Lambda_2(P dQ)
  = p0 q2' + p1 q1' + p2 q0'
    - 1/2 (2 p0' q2 + 2 p0 q2' + p1' q1 + p1 q1').
```

Therefore the exact identity is

```text
Lambda_2(P dQ) = -1/2 [s^1](dP wedge dQ).
```

So the `s^1` Jacobian equation forces `Lambda_2(P dQ)=0`, not
`p_0q_2'`. For example `p0=q0=1`, `p1=p2=q1=0`, `q2=t` has the stated
vanishing `s^1` Jacobian row, while `p0q2'=1` and `Lambda_2(PdQ)=0`.

The inherited value `Lambda_2(alpha)=-16/5 t^2` is also not reproduced from
the exact surface equations. Solving

```text
H A=s^2,  K A=t s,
A=(1+K)^3+2(1+K)H^2+H^4,
x=(1+K)/H,  y=s/H^2
```

with the original primitive
`R0=(3/5)xy-(8/5)yH` gives, through the coefficients relevant to
`Lambda_2`,

```text
alpha_dt = 8/5 -(16/5)t*s +(96/5)t^2*s^2 + O(s^3),
alpha_ds = -(8/5)t^2 +(64/5)t^3*s + O(s^2),
Lambda_2(alpha)=0.
```

This uses the exact surface relations and does not use the refuted inverse
from the concurrent HK quotient packet. The audit therefore suspends the
candidate's equations (A1,A2) and its boundary-constancy conclusion. It
does not refute the abstract surface or the separate global coefficient
adapter problem; it identifies the first invalid local bridge.

Replay:

```text
python3 research/r30-general-polar-rules/frontier-essential-jets-20260920/check_paired_hk_candidate.py
```
