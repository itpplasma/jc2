# Full-array obstruction for the fixed boundary representative

**Scoped narrowing; no general class-vanishing claim.** I imposed successive
same-pair power rows on the complete `P` and the exact nonzero boundary class
from `worker-principal-part-boundary-20260926`. The fixed data are

```text
H=s^6*t^3+t^2
E=s^2*t*(s^3*t+s)^3
P=H^2+E,   r=s^6,   (h,k,d)=(2,3,3),   U=1.
```

The complete `P` lies in the unchanged literal source ring, has top rows
`A0=s^12`, `A1=2s^6`, and gives `V=s^5/2`; its boundary transform is the
nonzero allowed principal part `V_inf=1/(2u^2)`.

Suppose a polynomial `Q=sum q_j(s)t^j` had degree 9, the required top rows
`q9=s^18`, `q8=3s^12`, and full defect degree at most 5. The power rows
`t^18` down to `t^11` then determine `q7,...,q2` successively: at row
`t^(9+j)`, the new coefficient enters as `2q9*qj`, so there is no freedom
to choose a different `qj` after the higher coefficients are fixed. Exact
recursion gives polynomial `q9,...,q3`, but the required `t^11` row forces

```text
q2 = -3*(3s^15-40s^12-s^11+30s^8-12s^4+2)/(16s^2),
lim_(s->0) s^2*q2 = -3/8.
```

Thus this fixed `P` cannot be completed to a polynomial `Q` even under the
power identity alone. It fails literal membership before the Jacobian and
endpoint equations are imposed. The exclusion uses a later full-array row,
not only the known `R4` failure; the nonzero boundary principal part remains
present in the fixed `P` throughout.

This does not show that every nonzero element of the global principal-part
space is excluded, nor that a variable `P` with nonzero boundary component
cannot satisfy the full system. It gives no universal vanishing of the
boundary summand and no W16 profile verdict. Reproduction:
`python3 research/jobs/W16_REFILL/d1-obstruction-operator/prefix-lift-boundary/worker-full-array-boundary-20260926/verify.py`
prints the exact row certificate.
