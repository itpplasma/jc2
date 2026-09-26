# Withdrawn: invalid (z=0) endpoint cut

26 September 2026. This proposed cut is withdrawn. It incorrectly read the
strict-array notation `W=t^w G(s,t^-1)` as divisibility by `t^w`. With
`G(s,zeta)=sum_(i=0)^w G_i(s) zeta^i`, the ordinary expansion is
`W=sum_i G_i(s)t^(w-i)`, so the actual endpoint derivative is
`W_t(s,0)=G_(w-1)(s)`, which need not vanish. Full power support fixes the
top degree and its coefficient rows; it does not imply `W_t(s,0)=0`.

Consequently, the divisibilities `r'|g^(h-1)` and `r'|f^(k-1)` and both
root-stratum exclusions in the earlier version of this note are invalid and
must not be used. The degree-16 defect control also does not justify that
step: it fails the prescribed top degree, while the valid finite-array
endpoint equation retains the actual coefficient `z=G_(w-1)`.

The corrected first-coefficient analysis, including the exact same-pair
constraints

```text
z = h*g^(h-1)*v - lambda*k*f^(k-1)*u,
f'*z - u*r' = h*kappa*g^(h-1),
g'*z - v*r' = lambda*k*kappa*f^(k-1),
r' | (f'*z-h*kappa*g^(h-1)),
r' | (g'*z-lambda*k*kappa*f^(k-1)),
deg z <= w+2,
```

and the separate shared-root / double-root analysis is recorded in
[`continuation-luna-low-coefficient-constraint-20260926/result.md`](../continuation-luna-low-coefficient-constraint-20260926/result.md).
The first exact discriminator that remains is to combine these actual
`G_(w-1)` constraints with the full same-pair power rows, all Jacobian rows,
membership rows, and both endpoints. This note claims no exclusion or
automatic-lift conclusion.

Provenance: the strict-array convention is in
`research/jobs/W16/strict-delta-one/strict-membership/result.md`; the exact
finite degree-16 and zero-J controls are in
`astra-xhigh-20260926T013522Z/result.md`, with arithmetic checked by
`astra-xhigh-20260926T013522Z/verify_endpoint.py` (PASS: degree 16 versus
required degree 5; separate zero-J full-support control). This withdrawal
supersedes the prior invalid version of this file. No shared state or parent
status is changed.
