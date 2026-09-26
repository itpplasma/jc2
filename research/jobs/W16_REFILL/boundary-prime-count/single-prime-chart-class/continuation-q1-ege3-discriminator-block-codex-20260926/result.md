# q=1, e>=3 singleton discriminator: precise remaining block

26 September 2026. Consumer: `W16_SCOPE_ASSEMBLY`.

**Disposition: precise block.** On one unchanged source pair, the reviewed
same-source data force the full different onto the unique missing prime, but
neither this divisor identity nor the highest exact-J row distinguishes
`q=1,e>=3`. The class-only hostile family is not an actual Keller source.
No actual compatible singleton pair or uniform exclusion is obtained.

## Fixed source data

Keep the original `P,Q in C[x,y]`, with `J(P,Q)=kappa in C*`,
`R=C[P,Q]`, `L=C(x,y)`, and `A` the integral closure of `R` in `L`.
Assume `Y` minus the source plane consists of the one actual prime `M` and
its admitted chart has `q=1,e>=3`. Write `n=e+1>=4` and retain the same
complete chart arrays

```text
c=s^n*t+beta(s),  u=s^(-1),
beta(s)=sum_(1<=k<=n-2) beta_k*s^k,
P=sum_(i=0)^p A_i(s)*t^i,  Q=sum_(j=0)^q B_j(s)*t^j.
```

Here `beta_(n-1)=0` is the exact-J cancellation already established by the
lawful chart reduction. Membership requires, for every `ell`,

```text
sum_(i=ell)^p binom(i,ell)*A_i(s)*s^(-ni)*(-beta(s))^(i-ell)
in C[s^(-1)],
```
with the corresponding full list for `Q`. The same arrays satisfy
`J_0=kappa!=0` and `J_m=0` for every `1<=m<=p+q-1`, where

```text
J_m=sum_(i+j=m+1)(j*A_i'(s)*B_j(s)-i*A_i(s)*B_j'(s)).
```
No cross-source or cover-field replacement is involved.

## Invariants checked and why they stop

The source volume form is unchanged and nonvanishing on the source plane.
Since that plane is the complement of `M`, its divisor on the normalization
is supported there; the admitted chart computes it as

```text
div_Y(dx wedge dy)=(e-1)M.
```
Thus `[K_Y]=(e-1)[M]`. The localization calculation gives
`Cl(Y)=Z[M]`, so for `e>=3` this is a nonzero, nonprimitive canonical
class. These identities record the candidate branch; they do not contradict
it or force canonical primitivity. The class-zero interior-different control
in `astra-xhigh-20260926T013522Z/result.md` cannot supply the missing
source relation: its displayed unchanged pair has nonconstant Jacobian.

For the same full arrays, the top exact-J row is
`q*A_p'*B_q-p*A_p*B_q'=0`. With `p=d*h`, `q=d*k`, `gcd(h,k)=1`, it yields
`A_p=alpha*rho^h`, `B_q=gamma*rho^k` and the endpoint rows give
`deg(rho)<=n*d`. Since `n=e+1` is unbounded, this is not a contradiction.
It also does not eliminate lower endpoint cancellations or the remaining
exact-J rows. I found no further invariant in the dispatched and cited
same-source evidence that constrains those rows uniformly in `n,beta`.

The separate proposed `d=1` exclusion is not used here; its old
`H^Q_2` leading-term argument has a cancellation after `R_1` and
`H^P_1`, as recorded by the lead. Nothing in this block depends on that
superseded step.

## Exact unresolved implication

A reopening must either eliminate the complete membership, endpoint, and
exact-J equations above uniformly for every actually admitted `n,beta` on
this one source pair, or provide a complete array arising from an actual
unchanged polynomial Keller pair with its actual singleton prime. Finite
prefixes, class data, and arrays assembled from distinct pairs do not meet
either condition. This result makes no claim about `r>=2`, chart admission,
source-to-cover transfer, or W16 closure.

Evidence used: the dispatched job packet; its full-array continuation
`continuation-single-prime-codex-luna-20260926/result.md`; the frozen
Astra result and independent review under
`astra-xhigh-20260926T013522Z/`; and the lead's cancellation correction
received for this capsule. This is a scoped block, not a promotion claim.
