# Independent review: fixed first-jet (J_2) valuation obstruction

25 September 2026.

**VERDICT: PASS.** This is a valid no-go for the single frozen first jet at
`d=4,h=2,k=5`, with marked roots `2,5`, original coordinate `s`, and
`eta!=0`. It proves that no polynomial `G2` solves the correctly indexed
`J2` row for any polynomial `A2`. The candidate does not claim exclusion of
other first jets or of the two-cubic-root profile uniformly.

## Reviewed scope

The fixed data are `R=(s-2)^3(s-5)^3`, `A0=R^4`, `B0=R^10`, `G0=R^7`,
`QA=floor(R^4/s^2)`, `A1=8QA`, `B1=20R^6 QA`, and
`G1=R^7 Z+(7/4)R^3 A1`, where
`Z=-4 eta(s-7/2)/(9(s-2)^2(s-5)^2)` and `kappa=-4 eta!=0`.
`A2` and `G2` range over all of `C[s]`. No `R2` or membership restriction
on these second coefficients is needed for the stated obstruction.

## Reconstruction

From the full Jacobian identity, its `z^m` row is

```text
sum_(i+j=m) ((w-j) A_i' G_j - (p-i) A_i G_j')
    = h*kappa*[z^(m-1)] B^(h-1).
```

At `m=2`, `w=14`, `p=8`, `h=2`, this is exactly

```text
12 A0' G2 - 8 A0 G2'
+ 13 A1' G1 - 7 A1 G1'
+ 14 A2' G0 - 6 A2 G0' = 2*kappa*B1.
```

The weights follow from the output index `j` and input index `i` separately.
The candidate's `J1` normalization is nonzero: direct substitution gives
`E1=2*kappa*B0` with `kappa=-4 eta`; thus `eta!=0` is not a zero-J control.

Put `V=G2/R^6`. Since `A0=R^4` and `G0=R^7`, the two terms containing
`G2` combine exactly to `-8 R^10 V'`. Hence `J2` would require

```text
V' = (13 A1'G1 - 7 A1G1' + 14 A2'G0 - 6 A2G0' - 2*kappa*B1)
     /(8 R^10).
```

At either root `r`, write `R=c_r(s-r)^3+O((s-r)^4)`. Here `c_2=-27` and
`c_5=27`. The exact quotient values are `QA(2)=3950000000000` and
`QA(5)=1640000000000`, so `A1(r)!=0`. The two summands of `G1` have orders
`19` (`R^7 Z`) and `9` (`(7/4)R^3 A1`). Thus the order-9 leading term of
`G1` is `(7/4)c_r^3 A1(r)(s-r)^9`. In
`13 A1'G1-7 A1G1'`, the order-8 coefficient is therefore
`-(441/4)c_r^3 A1(r)^2`, which is nonzero at both roots. The `A2` expression
has order at least `20`, for every polynomial `A2`; `B1` has order `18`.
They cannot cancel this order-8 term. The numerator has order exactly `8`,
while `R^10` has order `30`, forcing a pole of order `22` in `V'`.

If `G2` is polynomial, `V=G2/R^6` has pole order at most `18` at each
root, so `V'` has pole order at most `19`. This contradiction rules out a
polynomial `G2` for every polynomial `A2` in the stated fixed first jet.

## Verifier and scope

I independently ran `verify_j2_obstruction.py`; it passes. It checks the
exact `J1` normalization, both `QA(r)` values, vanishing of the cross term
below order `8`, a nonzero order-8 coefficient at each root, and the order-18
term of `B1`. The general `J2` indexing and the arbitrary-polynomial order
bounds above are established directly in this review; the script does not
solve or sample the arbitrary `A2,G2` problem. That is appropriate because
the valuation proof handles them symbolically.

No unsupported bridge remains within the fixed-jet claim. The single fixed
first jet cannot extend through `J2`, even before `R2` or membership is
imposed. A different `R1/J1`-compatible `A1,G1`, other roots or parameters,
or another profile remain open; no full-array, source-admission, W16, or JC2
conclusion follows.

## Proof-audit summary

- **FIRST BAD BRIDGE:** none within the stated fixed first-jet scope.
- **REPLACEMENT ARGUMENT:** none needed.
- **CONDITIONAL SUFFIX THAT SURVIVES:** the exact local-order obstruction for the frozen first jet.
- **UNNECESSARY DEPENDENCIES:** `R2`, membership rows, endpoint conditions, and source transfer are not used.
- **REOPENING CONDITION:** analyze other compatible first jets before making any profile-uniform claim.
