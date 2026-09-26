# Exact endpoint constraints for the asymmetric q-cubed profile

26 September 2026. Necessary all-support conditions for the family in
`research/jobs/POISSON/native-candidate-admission/chart-asymmetric/low-first-20260926/result.md`.

Set `T=w(w-1)`, `H=lambda*T*w^2`, `K=a(w-u)^2+b`,
`L=c(w-v)^2+d`, with `lambda*a*c!=0` and `u!=v`. In the localization,
`F=q^-2 H+qK+q^3L`. Write any native mate as the finite Laurent sum
`G=sum_j q^j g_j(w)`; native membership requires
`T^max(0,ceil(-j/2)) | g_j` for every j.

From `{q^i A,q^j B}=q^(i+j+1)(iAB'-jA'B)`, the complete equation
`{F,G}=kappa` is, at each Laurent coefficient `ell`,

```text
-2H*g'_(ell+1) -(ell+1)H'*g_(ell+1)
+K*g'_(ell-2) -(ell-2)K'*g_(ell-2)
+3L*g'_(ell-4) -(ell-4)L'*g_(ell-4)
= kappa*[ell=0].
```

Equivalently, with `j=ell+1`,

```text
D_j(g_j)=R_j,
D_j=-2H*d/dw-jH',
R_j=-K*g'_(j-3)+(j-3)K'*g_(j-3)
    -3L*g'_(j-5)+(j-5)L'*g_(j-5)+kappa*[j=1].
```
This is triangular in increasing j. Every row is an exact polynomial identity
and must retain the native divisibility condition; it is not a finite-jet
sufficiency test.

Let `s=min{j:g_j!=0}`. The unique lowest row gives
`-2H*g'_s-sH'*g_s=0`, hence `g_s=C H^(-s/2)` in `C(w)`. Since H has a
simple zero at `w=1`, polynomiality forces either `s=0` and `g_0` constant,
or `s=-2k` for `k>=1` and `g_s=C H^k`. This bottom coefficient satisfies
native divisibility because `H^k` is divisible by `T^k`.

Let `n=max{j:g_j!=0}`. The unique highest row gives
`3L*g'_n-nL'*g_n=0`, hence `g_n=C L^(n/3)`. Since `L=c(w-v)^2+d` is
nonconstant, polynomiality forces `n>=0` and `3|n`: if `d!=0`, L has
simple roots; if `d=0`, its root has order two and integrality of `2n/3`
still requires `3|n`. Thus the top exponent is a nonnegative multiple of
three for every allowed d-stratum.

For negative bottom `s=-2k`, rows `j=s+1,s+2` have zero source because
`j-3,j-5<s`. They force `g_(s+1)=0` (its homogeneous solution has a
nonrational half-integral power of H) and `g_(s+2)=C H^(k-1)`. Later rows,
including the forced kappa row `j=1`, remain coupled and unresolved.

**First gap:** no argument here solves the interior rows or forces a
contradiction with `kappa!=0`. In particular the endpoint conditions do not
prove a bracket-one mate exists or fails. The next exact test is compatibility
of the recurrence from `s+3` through `j=1`, retaining all parameters and
native divisibility. No unrestricted B2 or JC2 claim follows.

Base commit: `8d79d4c75b1371c08145689836c485408e20c8ab`. SHA-256 for this
result and its exact candidate input are recorded in `freeze.json`.
