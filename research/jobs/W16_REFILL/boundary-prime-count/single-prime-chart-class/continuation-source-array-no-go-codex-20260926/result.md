# q=1, e>=3: complete-array no-go boundary

26 September 2026. Consumer: `W16_SCOPE_ASSEMBLY`.

**Disposition: precise scoped no-go.** I found no new Keller-specific
restriction on the singleton `q=1,e>=3` branch from the source coefficient
arrays. The known normalized-chart restriction `b_(n-1)=0`, where `n=e+1`,
does not eliminate the branch or determine the remaining coefficients. The
class-only route is already ruled out by the frozen hostile-family review;
that family is not a Keller source and is not used here.

## Exact source and chart scope

Keep one unchanged source pair `P,Q in S=C[x,y]` with
`J_(x,y)(P,Q)=kappa in C*`, literal target ring `R=C[P,Q]`,
`L=Frac(S)`, and `A` the integral closure of `R` in `L`. Set
`Y=Spec(A)` and `X=Spec(S)`. Assume the complete actual complement
`Y\\X` is the singleton height-one prime `M`, and fix an admitted source
chart at that prime. Its chart multiplicity is the actual `q=1` and its
normal ramification index is the actual `e>=3`; these are source-normalizer
data, with no identification of a chart/Kummer cover field with `L`.

After the reviewed lawful source shear removing only beta terms divisible
by `s^n`, write `n=e+1>=4` and

```text
c = s^n*t + beta(s),       u=s^(-1),
beta(s) = sum_(1<=k<=n-2) beta_k*s^k.
```

The exact-J row gives the known necessary condition `beta_(n-1)=0`;
equivalently, in this normalized chart `beta` has degree at most `n-2`. The
chart must still satisfy its actual interior-support condition. No further
beta restriction follows from the full-array reductions checked for this
continuation.

## Same-pair full system retained

Write the complete terminating arrays of that same pair in the chart frame as

```text
P=sum_(i=0)^p A_i(s)*t^i,       Q=sum_(j=0)^q B_j(s)*t^j.
```

For every coefficient, literal source membership at the `c=0` endpoint is
the Laurent-support condition

```text
G^P_l(s) = sum_(i=l)^p binom(i,l)*A_i(s)*s^(-ni)*(-beta(s))^(i-l)
             in C[s^(-1)]                  (0<=l<=p),
G^Q_l(s) = sum_(j=l)^q binom(j,l)*B_j(s)*s^(-nj)*(-beta(s))^(j-l)
             in C[s^(-1)]                  (0<=l<=q).
```

These impose the full membership lists, including both endpoint data; the
`u=0` endpoint is retained in the coefficient arrays and is not deleted by
localization. On these identical arrays, exact constant Jacobian is exactly

```text
J_m = sum_(i+j=m+1) (j*A_i'(s)*B_j(s)-i*A_i(s)*B_j'(s)),
J_0=kappa!=0,       J_m=0 (1<=m<=p+q-1).
```

The terminal degree filter `p=d*h`, `q=d*k`, `gcd(h,k)=1`, `h,k>=2`,
`gcd(d,deg(rho))>=3` is necessary under its reviewed lawful terminal-shear
hypotheses, but it does not remove `n` or the lower `beta_k` from the
membership rows. No bound uniform in all `n>=4` and admitted beta, no exact
nonzero-J obstruction, and no complete compatible actual-source array is
established here. Finite prefixes and arrays from another pair do not decide
this system.

## Scope boundary

The only supported conclusion from this continuation is that the extant
coefficient reduction does not decide whether a source satisfying the
displayed full system exists. In particular, this report neither proves
`r>=2` nor constructs an `r=1` Keller source; it makes no transfer from a
cover field, from a different polynomial pair, or from a nonconstant-J
finite-normalization control. The unresolved falsifier is uniform
incompatibility of the displayed complete same-array membership, endpoint,
and exact-J equations for every admitted `n,beta`, or one complete compatible
actual-source array with `kappa!=0`.

Inputs inspected: the dispatched `W16_REFILL/boundary-prime-count/single-prime-chart-class`
packet; `luna-source-gap-20260926/result.md`; the prior full-array reduction
`continuation-codex-luna-20260926/result.md`; and the exact hostile-family
result plus frozen review under `astra-xhigh-20260926T013522Z/`. I make no
fresh review or promotion claim.
