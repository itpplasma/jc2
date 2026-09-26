# Reverse endpoint audit against the q=1 full-array recurrence

26 September 2026. Consumer `W16_INTEGRALITY`. **Scoped narrowing and precise
block; no uniform exclusion.** This audit keeps one pair `P,Q` in the marked
source ring `I=C[t,st,s^2*t,c]`, `c=s+s^3*t`, and uses its complete finite
arrays. It does not transfer to q>1, change the source frame, or promote a
parent result.

## Comparison with the reviewed recurrence

Write `W=Q^h-lambda*P^k`, `p=dh`, `q=dk`, `w=d(hk-h-k)+2`, and use ordinary
coefficients

```text
P=sum a_j(s)t^j, Q=sum b_j(s)t^j, W=sum g_j(s)t^j.
```

The reviewed q=1 compression in
`research/jobs/W16_REFILL/d1-obstruction-operator/membership-end-row-rank/astra-xhigh-20260926T013522Z/result.md`
shows that complete power support is equivalent to
`deg_t(h*P*Q_t-k*P_t*Q)<=1`. With that full support imposed, the *entire*
Jacobian condition is exactly

```text
C0 = a0'*b1-a1*b0' = kappa in C*,
C1 = 2*a0'*b2+a1'*b1-a1*b1'-2*a2*b0 = 0.
```

All higher Jacobian rows follow from these identities and the complete
power relation. The actual reversed/high endpoint is dependent: the chain
rule gives `J(P,W)=h*Q^(h-1)*J(P,Q)`, so its coefficient is precisely
`h*b0^(h-1)*C0`. This remains true when `b0=0` (then the high row is weaker).
Thus the reverse endpoint adds no independent Jacobian equation once the
full q=1 recurrence and low endpoint are retained. This dependency does not
make the low endpoint automatic on a full membership/power array.

## Exact low endpoint operator and its limit

At the actual bottom of the same pair put

```text
f=a0, g=b0, u=a1, v=b1, r=g^h-lambda*f^k, z=g1=[t]W.
```

The full power identity fixes the *actual* coefficient
`z=h*g^(h-1)*v-lambda*k*f^(k-1)*u`; complete support does not set it to zero.
The two chain-rule endpoint equations, using `C0=kappa`, are

```text
f'*z-u*r' = h*kappa*g^(h-1),
g'*z-v*r' = lambda*k*kappa*f^(k-1).
```

Equivalently these yield the corrected low-coefficient divisibilities

```text
r' | f'*z-h*kappa*g^(h-1),
r' | g'*z-lambda*k*kappa*f^(k-1).
```

For saturated profiles, the separate reverse endpoint calculation in
`continuation-luna-20260926/result.md` also forces the exact bottom Wronskian
`h*f*g'-k*g*f' = ell*(s-xi)`, with its stated nonzero `ell`. Its root
classification and the displayed divisibilities narrow the endpoint locus,
but do not eliminate its shared-simple-root, all-simple, or permitted
double-root strata. The stronger divisibility `r'|g^(h-1), f^(k-1)` would
follow only by imposing `z=0`; that is invalid because `z=g1=G_(w-1)` is an
ordinary low-t coefficient. I use neither that claim nor the withdrawn
support-cut file.

## What the exact controls establish

The capsule verifier passes. Its one nonzero-J endpoint control has the
prescribed top endpoints, every literal membership row, `C0=1`, and linear
bottom Wronskian, but its actual same-pair power defect has t-degree 16,
above required `w=5`. The separate full-support/member control has `C0=0`.
These controls remain separate: neither supplies a full nonzero-J pair, and
they do not certify a uniform obstruction. They do falsify an automatic lift
from endpoint jets and membership, and from endpoint Wronskian compatibility
alone to complete support.

## Precise next falsifier

Decide the same-array feasibility problem on the saturated linear-Wronskian
locus: do there exist finite `P,Q in I` with the prescribed actual top
coefficients, the exact support `deg_t W=w`, every coefficient of
`W=Q^h-lambda*P^k`, the actual low endpoint `C0=kappa!=0`, its dependent
reversed/high endpoint, the exact constant-Jacobian condition (equivalently
`C0=kappa!=0` and `C1=0` under full support), and every literal membership
row? Retain
`z=g1=G_(w-1)` as an unknown tied to the power row, and split the
shared-simple-root and coprime strata (including the possible one-double-root
case). A concrete full-array solution or an all-strata exclusion is the
falsifier. A finite prefix, a pair with the wrong support degree, or combining
the two existing controls does not decide it.

No source admission, q>1 transfer, literal target-ring integrality, W16, or
JC2 conclusion follows. Decisive mathematics requires fresh independent
Luna review before controller promotion.
