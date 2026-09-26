# Same-array q=1, e>=3 continuation: scoped no-go

26 September 2026. Consumer: `W16_SCOPE_ASSEMBLY`.

**Disposition: precise scoped no-go.** The complete same-pair equations retain the unresolved singleton branch. Their highest-degree rows give a common leading factor, but the resulting degree bound grows with `n=e+1`; I derive no uniform elimination of the lower membership, endpoint, and exact-J rows and construct no actual-source array.

## Fixed source and full equations

Keep one unchanged pair `P,Q in C[x,y]` with `J(P,Q)=kappa in C*`, literal source field `L=C(x,y)`, literal target ring `R=C[P,Q]`, and the actual normalization of `R` in `L`. Assume its complete actual complement is one height-one prime, and the admitted chart has actual `q=1`, `e>=3`. No auxiliary chart or Kummer field is substituted for `L`.

Set `n=e+1>=4` and use the lawful normalized chart

```text
c=s^n*t+beta(s),   u=s^(-1),
beta(s)=sum_(1<=k<=n-2) beta_k*s^k.
```
The prior exact-J reduction gives `beta_(n-1)=0`; the actual interior-support condition remains. Write the full terminating arrays of this same pair as

```text
P=sum_(i=0)^p A_i(s)*t^i,     Q=sum_(j=0)^q B_j(s)*t^j.
```
For each output and every `ell`, literal membership at the `c=0` endpoint requires

```text
sum_(i=ell)^p binom(i,ell)*A_i(s)*s^(-ni)*(-beta(s))^(i-ell) in C[s^(-1)]
```
(and the identical condition with `B_j,q`). The full exact-J rows on those same arrays are

```text
J_m=sum_(i+j=m+1)(j*A_i'(s)*B_j(s)-i*A_i(s)*B_j'(s)),
J_0=kappa!=0,   J_m=0 (1<=m<=p+q-1).
```
The arrays and equations retain both endpoint data and every coefficient.

## What the top rows give

At `m=p+q-1`, the exact-J equation is

```text
q*A_p'*B_q - p*A_p*B_q' = 0.
```
Using the already required terminal degree form `p=d*h`, `q=d*k` with `gcd(h,k)=1`, this says `(A_p^k/B_q^h)'=0`. Since the leading coefficients are nonzero polynomials over `C`, there are nonzero constants `alpha,gamma` and a polynomial `rho(s)` such that

```text
A_p=alpha*rho^h,    B_q=gamma*rho^k.
```
The `ell=p` and `ell=q` membership rows require `A_p*s^(-np)` and `B_q*s^(-nq)` to have no positive powers of `s`, hence `deg(A_p)<=np` and `deg(B_q)<=nq`. Consequently `deg(rho)<=nd`. This is not a contradiction: the bound depends on unbounded `n`, and the calculation supplies no restrictions eliminating the lower `A_i,B_j` membership rows or the exact-J rows below the top row. In particular it does not resolve the beta-dependent cancellations in the endpoint lists.

I therefore have neither a uniform rank/valuation argument against the complete system for all admitted `n,beta`, nor a complete compatible pair with `kappa!=0`. Finite prefixes or arrays belonging to different pairs do not decide it.

## Hostile-family check and scope

The cited family in `astra-xhigh-20260926T013522Z/result.md`, reviewed in `review-astra-xhigh/review.md`, remains only a class-data control: its unchanged pair has nonconstant Jacobian, so it is not a compatible array here. It does show why an argument using only `[C0]=q[M]` and `[K_Y]=(e-1)[M]` cannot eliminate `q=1,e>=3`; its interior different has class zero. I do not use it as a source witness.

**Reopening condition:** prove incompatibility of the complete same-pair membership, both endpoint, and exact-J equations uniformly for admitted `n,beta`, or exhibit one complete compatible array from an actual unchanged polynomial Keller pair with its actual singleton prime. No conclusion on `r>=2`, no source-to-cover transfer, and no primitivity implication follows here.

Inputs: dispatched `W16_REFILL/boundary-prime-count/single-prime-chart-class` packet; its exact-array continuation; and the cited hostile-family result and review. This is a scoped no-go report, not a decisive theorem or promotion claim.
