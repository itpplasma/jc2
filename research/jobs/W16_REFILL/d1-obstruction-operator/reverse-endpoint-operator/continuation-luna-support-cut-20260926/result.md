# WITHDRAWN — invalid linear-C endpoint support cut

This file is retained as a record of the attempted argument. Its claim that
complete support forces `W_t(s,0)=0` is invalid under the strict-array
coefficient convention; the resulting divisibility and exclusion claims must
not be used. See the lead's durable correction in
`erratum-lead-20260926.md`. The earlier endpoint-lift result
`continuation-luna-20260926/result.md` remains valid within its stated scope.

26 September 2026. Consumer W16_INTEGRALITY. This is a same-pair obstruction
on the saturated linear-C endpoint stratum. It rules out every finite
correction preserving the prescribed endpoints, top data, full power support,
and nonzero bottom Jacobian. It does not transfer between source and cover or
establish universal chart admission.

## Setup

Keep one pair `P,Q` in the marked source ring and the saturated endpoint data
from the preceding reverse-endpoint packet. Write

```text
f=P(s,0), g=Q(s,0), r=W(s,0),
u=P_t(s,0), v=Q_t(s,0), z=W_t(s,0),
kappa=f'v-u*g' != 0,
W=Q^h-lambda*P^k=t^w G.
```

Here `h,k>=2` are coprime, `d>=1`, `w=d(hk-h-k)+2`, and the saturated
endpoint assumptions give `deg r=w` and the linear-C classification recorded
in `continuation-luna-20260926/result.md`: either `gcd(f,g)=1`, or
`gcd(f,g)=s-xi` with both endpoint polynomials simple at `xi`. The coprime
case includes the possible one-double-root stratum (whether its double root
lies in `f`, `g`, or `r`).

Since `w>=3`, exact power support implies `z=0`. Differentiating the defining
identity for `W` and combining it with the same-pair endpoint Jacobian gives
the exact identities

```text
f'*z-u*r' = h*kappa*g^(h-1),
g'*z-v*r' = lambda*k*kappa*f^(k-1).
```

With `z=0`, `kappa!=0`, and nonzero `lambda`, they imply

```text
r' | g^(h-1),       r' | f^(k-1).                    (1)
```

No coefficient arrays have been changed between these equations: they concern
the one pair whose complete identity supplies `z=0` and whose endpoint row
supplies `kappa`.

## Separate root strata

If `gcd(f,g)=1`, then the two powers on the right of (1) are coprime. Hence
`r'` is a nonzero constant. But `deg r=w`, so characteristic zero gives
`deg r'=w-1>=2`, a contradiction. This excludes both the all-simple
coprime stratum and the possible double-root stratum, without needing to
locate its exceptional root.

If `gcd(f,g)=s-xi`, the classification says this is their only common root
and both are simple there. Thus

```text
gcd(g^(h-1), f^(k-1)) = (s-xi)^min(h-1,k-1).
```

Equation (1) forces `deg r'<=min(h,k)-1`. Put `m=min(h,k)` and `M=max(h,k)`.
Since coprime `h,k>=2`, `M>=3`; and

```text
w-m >= (hk-h-k)+2-m = (m-1)(M-2) > 0.
```

Therefore `deg r'=w-1>m-1`, again a contradiction. This excludes the
shared-simple-root stratum too.

## Conclusion and control

There is no finite lift on either linear-C root stratum that simultaneously
has the saturated endpoint degrees, full support `W=t^wG`, and a nonzero
bottom Jacobian. The discriminator is just the first support row `z=0` plus
the bottom Jacobian: they force `r'` to divide both endpoint powers, whose
common divisor has degree strictly below `deg r'` in both strata. Higher power
rows and the interior Jacobian rows are unnecessary for this conditional
exclusion.

The exact degree-16 endpoint control remains consistent with this result: its
same-pair `Q^2-P^3` has degree 16 instead of required `w=5`, so the premise
`z=0` from complete support fails. Running the capsule verifier reports that
defect and separately confirms the zero-J full-support control; those controls
are not spliced into a candidate pair. Verification command:
`timeout 120s python3 research/jobs/W16_REFILL/d1-obstruction-operator/reverse-endpoint-operator/astra-xhigh-20260926T013522Z/verify_endpoint.py`.

Scope: saturated linear-C profiles with the fixed source frame, same finite
`P,Q`, endpoint degrees and nonzero prescribed leading coefficients. Lower
endpoint-degree strata, other endpoint operators, q>1 source/cover transfer,
chart admission, literal target-ring integrality, W16 closure, and JC2 remain
open. Decisive mathematics still needs fresh independent Luna review before
controller promotion.
