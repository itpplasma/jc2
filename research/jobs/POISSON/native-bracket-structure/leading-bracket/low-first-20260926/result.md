# Exact first-row conditions for a finite native Laurent bracket

26 September 2026. Scoped necessary conditions for an exact bracket-one
candidate in the native B2 chart; these do not produce a mate or establish
sufficiency.

Write finite Laurent expansions in the localization as

```text
F = sum_i q^i A_i(w),       G = sum_j q^j B_j(w).
```

The bracket coefficient at q-exponent `k` is exactly

```text
C_k = sum_(i+j+1=k) (i*A_i*B'_j - j*A'_i*B_j).
```

Thus `{F,G}=kappa` requires `C_0=kappa` and `C_k=0` for every `k != 0`.
These are coefficient identities, not a finite-jet criterion. For B2
membership each `A_i` and `B_j` must also obey
`T^max(0,ceil(-i/2)) | A_i` and
`T^max(0,ceil(-j/2)) | B_j`, respectively, where `T=w(w-1)`.

Let `p=min supp(F)` and `s=min supp(G)`, with nonzero endpoint profiles
`A=A_p`, `B=B_s`. The bottom-bottom term is the unique contribution to the
lowest row `k=p+s+1`, so its exact endpoint condition is

```text
p*A*B' - s*A'*B = kappa   if p+s+1=0,
p*A*B' - s*A'*B = 0       otherwise.
```

In particular, if `p<0<s` and `p+s+1 != 0`, the zero endpoint identity
forces `A` and `B` both to be constant. To see this, on the complement of
their roots it says `p B'/B = s A'/A`; at a root `w0`, orders satisfy
`p*ord_w0(B)=s*ord_w0(A)`, which is impossible for positive root orders
because `p,s` have opposite signs. Neither polynomial has roots, hence both
are constant over C. But native B2 membership for `p<0` makes `A` divisible
by the nonconstant polynomial `T`, a contradiction. Therefore this endpoint
configuration cannot occur in an exact constant bracket. This obstruction
does not apply when `p+s+1=0`, where the endpoint row equals the nonzero
constant and the logarithmic-derivative argument is unavailable.

The next row makes the first mixed interaction explicit without assuming any
continuation of the endpoint cancellation. Let `delta_F` and `delta_G` be the
positive gaps from `p,s` to the next exponents in the respective supports,
using infinity if an endpoint is the only term. Put
`m=min(delta_F,delta_G)`. The coefficient at `k=p+s+1+m` is exactly:

```text
[p+delta_F=p+m] * ((p+m)*A_(p+m)*B' - s*A'_(p+m)*B)
+[s+delta_G=s+m] * (p*A*B'_(s+m) - (s+m)*A'*B_(s+m)),
```

where a term with an infinite gap is omitted. It must equal `kappa` if
`p+s+1+m=0`, and zero otherwise. In particular, if only one side has the
first gap, that single displayed summand must vanish in every nonzero row;
if both gaps agree, only their sum is forced to vanish. Later rows contain
new coefficients and are not consequences of this identity. If both gaps are
infinite, there is no next row and the endpoint condition is the entire
bracket equation for these monomial-in-q profiles.

This gives an exact endpoint exclusion and exact first-nonzero-row test for a
new finite profile. It neither shows that a surviving candidate has a mate,
nor controls later rows, nor rules out cancellation among later profile pairs.
The family in `research/lane-depth/POISSON/native-candidate-admission/three-way-mixing/result.md`
remains rejected by its critical point; the conditions here are intended for
a distinct admitted profile. Next distinct test: specify such a profile and
apply the endpoint dichotomy before deriving its full finite row system.
