# Marked content root: full-fibre argument blocked

26 September 2026. **Precise block; no full-fibre exclusion.** The selected
strict delta-one same-array system retains `gcd(d,M)>=3`, the full power and
Jacobian identities, literal membership, and `kappa!=0`. The earlier proposed
valuation contradiction incorrectly treated the reversed-array variable as
the original variable. Correct specialization leaves valid polynomial rows,
not a contradiction. The marked content-root question remains open in this
scope.

## Shared source arithmetic

Use `z=1/t` and the canonical arrays

```text
P=t^p A(s,z),  Q=t^q B(s,z),
W=Q^h-lambda*P^k=t^w G(s,z),
w=d(hk-h-k)+2,
```

where `G` is a polynomial in `z`. Assume one unchanged pair satisfies every
coefficient of the power and Jacobian identities and every literal
`I`-membership row, with `J_(s,t)(P,Q)=kappa!=0`, `p=dh`, `q=dk`,
`h,k>=2`, and `gcd(h,k)=1`.

For the retained selected-carrier profile, let `r` be the common leading
source polynomial, `M=deg_s(r)<=3d`, and let `S` be the nonzero polynomial
in the reviewed necessary ODE `2*S*Z'+S'*Z=eta!=0`. The order-zero row
identifies their root supports, and at each shared root `a_i`, with
`m_i=ord_(a_i)(r)` and `nu_i=ord_(a_i)(S)`, the profile gives

```text
d*nu_i=2*m_i,       N=deg(S)=sum nu_i=2*M/d.
```

The ODE shape list has positive-degree multiplicities `[1]`, `[3]`, `[4]`,
`[3,1]`, `[5]`, `[6]`, `[5,1]`, `[3,3]`, `[4,1,1]`; degree two is
impossible, and `[4,1,1]` has the simple roots symmetric around the
fourfold root. Intersecting with `gcd(d,M)>=3`: odd `d` forces even `N` and
even `nu_i`, hence only `[4]` or `[6]`, with `d>=3`. For even `d`, the
gcd threshold is `d>=4` for even `N` and `d>=6` for odd `N`. This arithmetic
concerns the same `r,S` pair and does not settle the polynomial system.

## Exact marked-fibre specializations

At a marked content root `s=a`, exactly one output vanishes identically as a
polynomial in `t`.

If `P(a,t)=0`, the exact Jacobian gives

```text
P_s(a,t)*Q_t(a,t)=kappa.
```

Both factors are units in `C[t]`, so each is a nonzero constant and
`Q(a,t)=ct+e` with `c!=0`. Specializing the complete power identity and then
writing `z=1/t` gives the exact reversed-array row

```text
G(a,z)=z^(w-h)*(c+e*z)^h.
```

If `Q(a,t)=0`, the exact Jacobian row is

```text
-P_t(a,t)*Q_s(a,t)=kappa.
```

Again both factors are nonzero constants, so `P(a,t)=ct+e` with `c!=0`.
The exact power identity gives

```text
G(a,z)=-lambda*z^(w-k)*(c+e*z)^k.
```

These formulas are compatible with polynomiality of `G` whenever `w>h,k`;
they do not imply a contradiction. In particular, the assertion that
`t^w G(a,1/t)` forces a zero of order `w` at `t=0` is invalid: `G` is a
polynomial in `z=1/t`, so its specialization is a reversed polynomial in
the original variable.

The retained source filter gives `d>=3`. For `K=max(h,k)>=3` and
`L=hk-h-k`, coprimality implies `L>=K-2`: if `min(h,k)=2`, equality holds;
if `m=min(h,k)>=3`, then `L-K=(m-2)K-m`, which is at least one for
`m=3` (coprimality forces `K>=4`) and positive for `m>=4`. Hence

```text
w-K=d*L+2-K >= (d-1)*(K-2)>0,
```

so `w>h,k`. This verifies polynomiality of both specialized rows; it does
not exclude them.

## Precise remaining block

The full-array problem must determine whether either displayed specialized
row can coexist with all remaining power, Jacobian, endpoint, and literal
membership rows for one same source pair. No unit-ideal certificate,
admissible nonzero-`kappa` point, or other full-array separator is supplied
here. The `Pi=1` no-content boundary is separate. No source admission,
universal coverage, reciprocal-integrality conclusion, or W16/JC2 promotion
follows.
