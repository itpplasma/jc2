# First non-top membership row admits a quotient-tail cancellation

## Scope and disposition

This is an exact narrowing of the H-row route in the selected strict
`q_chart=1,n=3,beta_chart=s` carrier. It shows that the first non-top row
`j=p-1` can always be satisfied by a suitable choice of the lower quotient
tail, for any fixed leading quotient `Ptilde_p`. It therefore supplies no
standalone improvement to the content budget. This is not a same-pair witness:
the choice need not satisfy the full power, Jacobian, exceptional membership,
or endpoint equations. The assigned full-array discriminator remains open.

## Exact cancellation

Write `K=deg(U_P)=2|V_P|+|V_Q|`, and `P_m=U_P*T_m` for `m>=2`. Suppose
`p>=3`, so the `j=p-1` row is among the factored rows. Directly from the exact
membership formula,

```text
Htilde_(p-1)^P(u)
  = u^(3p-3) T_(p-1)(1/u) - p*u^(3p-1) T_p(1/u).
```

The condition is that the coefficients of `u^r`, `0<=r<K`, vanish. The
second term contributes at `r=3p-1-n` from a coefficient `[s^n]T_p`; when
`r<K`, necessarily `n>3p-1-K`. Since `p>=3` and `K<=6` in the
delta-one budget-three case, these `n` are at least three. Define the polynomial

```text
T_(p-1)(s) = p * sum_(n > 3p-1-K) ([s^n]T_p) * s^(n-2).
```

For every `0<=r<K`, the first term then has coefficient
`p*[s^(3p-1-r)]T_p`, exactly canceling the second. Coefficients of
`T_(p-1)` outside this displayed high-degree tail do not affect these low-u
rows. Thus the entire `j=p-1` low-u system is solvable for arbitrary `T_p`;
its apparent constraints prescribe a tail of `T_(p-1)` instead of restricting
`T_p`.

The formula also respects the no-content boundary separately: if `Pi_P=Pi_Q=1`,
then `K=0`, there are no low-u equations, and no cancellation claim is needed.
The construction works for every nonempty delta-one content assignment with
`p>=3`: the content budget gives `K<=6`, so `3p-K>=3` and all required
`n-2` exponents are nonnegative. Because coprime `h,k>=2` cannot both be two,
at least one of `p=dh` and `q=dk` is at least three; the same calculation
applies on that output, with its own `K_P` or `K_Q` (each at most six).

## What remains coupled

The assigned elimination must show that the tail prescribed above conflicts
with the same pair's full common-power coefficient rows, every exact-J row,
the `j=0,1` membership rows (where only `Pi_P|P_0` and `Pi_P^2|P_1` are
available), and both endpoint residue systems. The prescribed coefficient
tail may also conflict with the next factored rows, so this calculation does
not establish simultaneous H-row solvability. Conversely, a full terminated
array satisfying those conditions would attain the budget. `Pi=1` remains an
explicit empty-row boundary throughout.

**Disposition: precise block.** The first non-top H row alone cannot sharpen
the budget in the delta-one content assignments: on at least one output,
quotient-tail cancellation absorbs it. No same-pair R/J/endpoint elimination
or complete terminated array has been produced. The next test remains a
coupled elimination on unchanged `P,Q`, or a full-array budget witness. No
source transfer or W16 conclusion follows.
