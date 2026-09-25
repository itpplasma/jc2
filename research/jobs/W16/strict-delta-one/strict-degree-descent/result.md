# W16 delta-one approximate-root descent: exact no-go

25 September 2026. Scoped to the reviewed `q_chart=1,n=3,beta=s` strict
`delta=1` carrier. The approximate residual is a polynomial in the source ring
and belongs to `I`, but replacing an output by it does not preserve the
literal target ring. More generally, no polynomial source automorphism
preserving that target ring can lower the selected `t`-degree invariant.
This does not exclude the full delta-one system.

## Carrier and proposed replacement

Let `S=C[s,t]`, `T=C[u,c]`, `u=1/s`, `c=s^3*t+s`, and
`I=S intersect T`. Assume one unchanged `P,Q in I` has
`J_(s,t)(P,Q)=kappa in C*` and the reviewed strict-case leading data

```text
in_t(P)=alpha*(r*t^d)^h,  in_t(Q)=beta*(r*t^d)^k,
alpha,beta in C*, r in C[s] nonzero, deg_s(r)<=3d,
p=dh, q=dk, gcd(h,k)=1, h,k>=2, d>=1.
```

Write `lambda=beta^h/alpha^k`, `L=hk-h-k`, and use the delta-one residual

```text
W=Q^h-lambda*P^k,  deg_t(W)=w=d*L+2.
```

The strict coefficient system gives
`D=dhk-w=d(h+k)-2>0`. The raw cancellation therefore gives the strict
power-residual degree drop
`deg_t(Q^h)=dhk -> deg_t(W)=w`. This is a drop from a power to its residual,
not a degree descent between generators of the same source or target ring.

## What is preserved

Since `I` is a ring and `P,Q in I`, the polynomial `W` lies in `I`. Hence
`C[P,W] subseteq C[P,Q]` and both displayed outputs still satisfy the
selected-chart membership condition. This proves membership of the new
expressions, not that a substitution is an automorphism of `S` or of `I`.

The exact Jacobian identity is

```text
J(P,W)=J(P,Q^h-lambda*P^k)=h*kappa*Q^(h-1).
```

If the replacement preserved the target ring, then `Q in C[P,W]`; write
`Q=F(P,W)` for a polynomial `F in C[X,Y]`. The chain rule gives

```text
kappa = J(P,Q) = F_Y(P,W)*J(P,W),
1 = h*F_Y(P,W)*Q^(h-1).
```

But `Q` is nonconstant, so `Q^(h-1)` is a nonunit of `C[s,t]`; the last
identity is impossible. The precise failed inclusion is

```text
C[P,Q] not subseteq C[P,W]   (equivalently, Q not in C[P,W]);
```

the reverse inclusion `C[P,W] subseteq C[P,Q]` holds. Therefore
`C[P,W]` is a proper subring of `C[P,Q]`. The symmetric calculation shows
`P notin C[Q,W]` as well: if `P=G(Q,W)`, then
`-1=lambda*k*G_Y(Q,W)*P^(k-1)`, again impossible. Thus neither one-output
replacement by `W` preserves `C[P,Q]`.

In particular `(P,W)` is not a polynomial source automorphic replacement of
the Keller pair: its Jacobian is the nonconstant polynomial
`h*kappa*Q^(h-1)`. A formal or toric root extraction from
`Q^h=W+lambda*P^k` does not repair the missing ring inclusion; it counts only
if it actually proves `Q in C[P,W]` and is a polynomial automorphism on the
source, both of which fail here.

## No degree descent by any ring-preserving source automorphism

Use the fixed selected-frame integer invariant

```text
M(P,Q)=max(deg_t(P),deg_t(Q))  over C(s).
```

The input degrees are `p=dh`, `q=dk`. Since `gcd(h,k)=1` with `h,k>=2`,
neither degree divides the other. Suppose a polynomial source automorphism
`phi` preserves `I` and `R=C[P,Q]` setwise. Its restriction to `R` is a
polynomial automorphism of `R`: `P,Q` are algebraically independent by the
nonzero Jacobian, and `phi(P),phi(Q)` are another pair of generators of the
same polynomial ring. Therefore this pair is obtained by a target-plane
polynomial automorphism applied to `(P,Q)`. The reviewed Jung degree lemma,
over the characteristic-zero coefficient field `C(s)`, says its sorted
`t`-degrees are componentwise at least `(min(p,q),max(p,q))` when neither
input degree divides the other. Hence `M` cannot strictly decrease (and
neither can the sum of the two `t`-degrees). The extra condition
`phi(I)=I` cannot evade this obstruction.

This is the boundary between source and target operations: an exact source
automorphism preserving `R` induces a target automorphism, so the reviewed
degree obstruction applies. The residual `(P,W)` escapes that lemma only
because it loses the target ring, as the failed inclusion above shows.

## Delta-one controls and scope

The reviewed first-correction equation is inhomogeneous:
`2*S_ode*Z'+S_ode'*Z=eta`, `eta!=0`, and `Z` is only known to lie in `C(s)`.
The reviewed survivor `S_ode=s^3(s-1), Z=eta/s^2` is an ODE solution but not a
polynomial correction coefficient in `C[s]`; it is not a full pair. Thus the
ODE alone cannot turn a formal approximate root into a source polynomial.
The arbitrary-jet/all-target-moment control is hostile to inferring literal
`C[P,Q]`-integrality from `I`-membership, pair-only conductor vanishing, all
target moments, or a fixed-order boundary jet. Its determinant is not
constant, so it is not a Keller counterexample.

**Disposition:** exact no-go for the proposed residual replacement as a
ring-preserving descent, and for strict decrease of `M` under any source
automorphism preserving `R`. The delta-one coefficient system itself remains
open. This result constructs no Keller pair, excludes no full strict-degree
case, and makes no source-admission, q>1-transfer, literal-integrality, or
JC2 claim. No graph, queue, or plan state is changed.

## Provenance

- Worktree base commit: `7c5a216578e7f41fe57226079e6d3c55d95c809a`.
- Selected strict-residual result SHA-256:
  `22bc4a8f53e8527ce1f03e51f457ff024066246e6080b2a30bfb592742f4fd8f`.
- Reviewed delta-one ODE SHA-256:
  `0a3d5e988a40f5d8eeca7b6f467097855165b7cd6c42a97c37bb7d3fe924a560`.
- Exact same-pair membership system SHA-256:
  `7c80b8270331c9b4573b4feb77665400b50f4b26564fa9b39ce0f3c2c27ccc39`.
- Approximate-root degree argument SHA-256:
  `ebffe512d38ab38cbb965811d100d8533f671f24173a8c99e98af49ec3096bc4`;
  its independent review SHA-256:
  `e305446238f8e60cc54047e3675b2a885d836da891d40b741abe47a30a5688d9`.
- The independent review is historical (source commit
  `4101a003b05439a75cbe456d4a66ee21128dd6df`); the cited file is absent from
  the current worktree. Its reviewed scope is target automorphisms, not source
  automorphisms; the source-to-target restriction argument above is given
  explicitly here.
- Luna route note: this capsule was handled in the assigned Luna agent. No
  separate external model route or independent fresh reviewer was used.
