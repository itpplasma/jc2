# Whole-polynomial membership does not split by Y-row

26 September 2026. Scoped audit of the proposed next test in the conditional
`q=2,e=1,beta=w^2`, `0<R<d` capsule. The source and cover fields remain
`K_source=C(w^2,Y) subsetneq K_cover=C(w,Y)`.

## Exact membership coupling

For a whole source polynomial `F=sum_(a,j) c_(a,j) X^aY^j`, q=2 membership
requires, for each positive weight `nu`,

```text
C_(nu,F)(z)=sum_(2a-j=nu) c_(a,j)z^j,
(z+1)^ceil(nu/2) | C_(nu,F)(z),
C_(nu,F)(-z)=(-1)^nu C_(nu,F)(z).
```

This is a condition on the sum across all Y-degrees in that weight. It does
not imply the same condition on a Y-coefficient slice or on a subdiagonal
block of coefficients.

The smallest explicit witness is

```text
F=X^2Y^2-X,       C_(2,F)(z)=z^2-1.
```

This is a q=2 member, since `z^2-1` is even and divisible by `z+1`. Its two
Y-slices have weight polynomials `z^2` and `-1`, neither divisible by `z+1`.
Thus whole-polynomial membership cannot be intersected separately with
`A,B,C,D` as though each block were itself a member. In particular, the
correction module for `(W,T)` in the prior packet is an exact Jacobian/lift
module, but its intersection with standalone membership subspaces for `C,D`
is not a consequence of `P,Q` membership.

This coupling is already active in the nonzero-J endpoint control. For
`-kappa*(X^2Y^2-X)`, the weight-2 polynomial is
`-kappa*(z^2-1)`. It supplies both endpoint coefficients `p_(1,0)=kappa`
and `p_(2,2)=-kappa`; the two terms cancel at `z=-1`. More generally, if
`p_(1,0)=kappa`, the weight-2 row requires

```text
sum_(2a-j=2) c_(a,j)=0,
```

where all such `j` are even. This is a genuine same-polynomial restriction,
but it is met by the displayed endpoint term and does not constrain the
weight-zero exceptional correction below.

## What remains exact, and what it does not close

The correct combined system keeps membership on whole `P,Q` and uses the same
coefficient arrays in every Jacobian row. If
`P=sum_i p_i(X)Y^i`, `Q=sum_j q_j(X)Y^j`, those rows are exactly

```text
J_m=sum_(i+j=m+1) (j*p_i'*q_j-i*p_i*q_j'),
J_0=kappa != 0,       J_m=0 for m>=1.
```

No new implication from these intervening rows to `chi=0` is established
here. The exceptional stratum from the preceding control remains a live
next-row correction: for even `d`, `R=d/2`, `rho=c0 X^(d/2)`, the monomial
`C=alpha*c0^h*chi*X^(p/2-1)` at `Y^(p-2)` has weight zero. Therefore it
satisfies whole-polynomial membership regardless of other coefficients.
The pair consisting of the top terms, this correction,
`-kappa*(X^2Y^2-X)` in `P`, and `+Y` in `Q` has whole-polynomial membership,
the prescribed endpoints, and the stated high-row cancellations for every
`chi`; it is still only an endpoint/top-row control, not a full Keller pair.

Accordingly the standalone `(W,T)`-membership intersection is a no-go as
stated. The valid next discriminator must solve the coupled whole-polynomial
membership conditions and all same-array Jacobian rows together, retaining
all lower Y-slices that can cancel at the same weight. This scoped correction
does not prove that a full completion exists for nonzero `chi`, and does not
exclude one using the intervening rows. It gives no chart-admission, W16, or
JC2 conclusion.
