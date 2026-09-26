# Independent review: W16 positive-M first-loss exclusion

**Disposition: PASS WITH SCOPE.** I reconstructed the identities from the
frozen coefficient definitions and checked each special-fibre case. I did not
use the existing Luna Low review as evidence. The first bad bridge: none in
the stated conditional coefficient theorem.

## Frozen object

- Result: `result.md`, SHA-256
  `57e1c3edaf6a8babf6fe0077ba98321183378696f24c378b51a0daa24b272aa7`.
- Candidate patch: `candidate.patch`, SHA-256
  `30c92e73fc4f0af82ecd99e1c77c819eee87c68f8cd1589dbb8125b955fb6e98`.
- Author base: `608cbe36ec7d0fa6b5958ff065f3b2368058a3eb`.
- Immutable result commit: `9d70ff7919097756f093bb479e51e565ed7570ff`;
  its result has the same SHA-256. The direct input hashes in the result
  freeze match the base commit. The live proof graph has unrelated edits and
  was not used.

## Reconstruction

Put `p=dh`, `q=dk`, `N=p+q-1`, and `L=hk-h-k`. The frozen equality data give
`w=dL+1`, `N+w=dhk`, `a_0=alpha*r^h`, `b_0=beta*r^k`, and
`b_0^h=lambda*a_0^k`. The top coefficient of
`J(P,W)=h*kappa*Q^(h-1)` is

```text
w*r'*gamma-d*r*gamma' = C*r^(L+1),  C=kappa*beta^(h-1)/alpha.
```

For `M=deg(r)` with `0<M<d`, a leading-degree cancellation would require
`deg(gamma)=wM/d=ML+M/d`, not an integer. Thus `deg(gamma)=ML+1`. At each
root of `r` of multiplicity `m<d`, local cancellation would require its
`gamma` order to be `wm/d=mL+m/d`, also nonintegral; the order is therefore
`mL+1`. Summing these orders against `deg(gamma)=ML+1` forces a single root.
Substitution gives `r=a*x^M`, `gamma=b*x^(ML+1)`, and
`b=C*a^L/(M-d)`, where `x=s-s0`.

In `C(s)[[z]]`,
`X=B^h/(lambda*A^k)=1+z^N*G/(lambda*A^k)`. Since
`D_z/(AB)=-(log X)_z`, the order and degree bounds (`deg_z D_z<=N-1`,
using `kp=hq`) give the exact identity

```text
D_z = -N*a_0*gamma/b_0^(h-1) * z^(N-1)
    = N*kappa/(d-M) * (s-s0) * z^(N-1).
```

The scalar check uses `hM+ML+1-kM(h-1)=1` and
`h+L-k(h-1)=0`. Separately, direct differentiation of
`P=t^pA(1/t)`, `Q=t^qB(1/t)` gives `J(P,Q)=t^N E`, hence the exact
polynomial identity `E=kappa*z^N`. Both identities have the signs and
exponents claimed.

## Special fibre at `s=s0`

Both `A0` and `B0` have zero constant term. The four cases are exhaustive.

1. **Both identically zero:** `x` divides `P,Q`, so it divides their
   Jacobian, contradicting `kappa != 0`.
2. **Only `A0=0`:** `P_t(s0,t)=0`; the Jacobian gives
   `P_s(s0,t)Q_t(s0,t)=kappa`, so both factors are nonzero constants. Write
   `Q(s0,t)=ct+e`, `P_s(s0,t)=kappa/c`. Differentiating the exact `D_z`
   identity in `s` gives
   `N*kappa/(d-M)=h*kappa`; the `e` term cancels by `kp=hq`. This would
   require `N-h(d-M)=dk+hM-1=0`, but `d,k,h,M>=1` and in fact
   `d>=2`, `k,h>=2`, `M>=1`, so this is positive.
3. **Only `B0=0`:** symmetrically `P(s0,t)=ct+e` and
   `Q_s(s0,t)=-kappa/c`. Differentiation gives
   `N*kappa/(d-M)=k*kappa`, requiring
   `N-k(d-M)=dh+kM-1=0`, again impossible.
4. **Neither zero:** the first-loss identity at `s0` gives
   `(A0^k/B0^h)'=0`; hence `A0=alpha0*R^h`, `B0=beta0*R^k` for a
   polynomial `R` with `R(0)=0` and `1<=deg(R)<=d`. Any nonzero root `rho`
   of `R` makes `A0,A0'`, `B0,B0'` vanish there because `h,k>=2`, forcing
   `E(s0,rho)=0`, contrary to `kappa*rho^N != 0`. Thus `R=c*z^m` with
   `1<=m<=d`. The special fibres are then constants if `m=d`, or have
   respective `t`-degrees `h(d-m), k(d-m) >= 2` otherwise. In either case
   both `t`-derivatives vanish at `t=0`, contradicting the constant
   Jacobian.

The exact membership rows and full convolution/Jacobian coefficient systems
are correctly stated, but are not needed for this contradiction; it follows
from the weaker polynomial and constant-Jacobian identities listed above.

## Scope

This pass covers only the selected `q_chart=1, n=3, beta=s` coefficient
system, conditional on its stated leading/key-form hypotheses and the
positive-M lower-bound equality data. It does not establish actual chart
admission; it says nothing about `M=0`, strict degree, `q_chart>1`, literal
integrality, or unrestricted JC2.
