# Second power row with the first-layer representative

## Scope

This is a narrowing calculation for the fixed strict profile
`d=2, h=2, k=3, r=s^3(s-1)`, with `A_0=r^2`, `B_0=r^3`,
`G_0=c_0r^2`, `c_0,kappa != 0`. It uses the already-recorded first-layer
representative

```text
A_1=4r^2/s^2,  B_1=6r^3/s^2,
G_1=(4c_0-kappa)r^2/s^2.
```

It does not claim that this representative satisfies the endpoint slope
conditions for nonempty content, nor that it extends to a full array.

## Exact R2 equation and a membership-compatible lift

The coefficient of `z^2` in `B^2-A^3` is

```text
2B_0 B_2 + B_1^2 - 3A_0^2 A_2 - 3A_0 A_1^2 = 0.
```

Substitution of the fixed first layer reduces this exactly to

```text
2 B_2 - 3 r A_2 = 12 r^3/s^4 = 12 s^5(s-1)^3.
```

In particular, `A_2=-4r^2/s^4=-4s^2(s-1)^2`, `B_2=0` solves R2.
The `E_2` row for this choice is

```text
2(r^2)'G_2 - 4r^2 G_2' - 4s^7(4c_0+3kappa)(s-1)^3 = 0.
```

Equivalently, `(G_2/r)'=-(4c_0+3kappa)/s^2`, so its full rational
solution is

```text
G_2 = r * (C + (4c_0+3kappa)/s),  C in C.
```

Every polynomial solution vanishes at both `s=0` and `s=1`. If a P-content
endpoint is either root, however, `W=Q^2` on that fibre and its `t^2`
coefficient is `c_a^2 != 0`; this is exactly `G_2(a)`. Thus this particular
first-layer representative, lifted through R2, cannot have nonempty `V_P`.
For a Q-content endpoint, the same representative already has `G_1(b)=0`,
whereas `W=-P^3` requires its `t^3` coefficient `-c_b^3 != 0`; hence it
cannot have nonempty `V_Q` either. These are conditional exclusions of this
first-layer representative, not exclusions of all first-layer solutions.

For the corresponding ordinary `t` coefficients, the displayed rows are
`a_4=r^2`, `a_3=A_1`, `a_2=A_2` and `b_6=r^3`, `b_5=B_1`, `b_4=B_2`.
Each nonzero isolated term `a_l(s)t^l` or `b_l(s)t^l` has
`deg_s <= 2l`; hence every one of its literal rows

```text
(-1)^(l-j) binom(l,j) u^(2l+j) a_l(1/u)
```

is in `C[u]`. Thus the `P,Q` H rows for these assigned coefficients impose
no contradiction at R2. The `E_2` calculation rules out nonempty content
for this representative before all lower array coefficients are determined.
The `Pi=1` boundary remains open because lower coefficients and all later
power/Jacobian and membership rows have not been solved.

## Endpoint limitation and boundary

The chosen first-layer representative has `B_1(0)=B_1(1)=0` and
`A_1(0)=A_1(1)=0`. Since these are array indices, they are the `t^5`
coefficient of `Q` and the `t^3` coefficient of `P`, respectively. The
stronger endpoint contradictions above use the exact fibre values of `W`.
If `Pi=1`, there are no endpoint conditions and the content divisibilities
are vacuous, as required by the package boundary.

The assigned universal discriminator remains open: allow the full family of
first-layer solutions and couple R2/E2, all array coefficients, both
endpoint slope/residue systems, and every literal `H` row on the same pair.
No promotion or shared-state edit was made.

## Family-wide R2 consequence

For an arbitrary polynomial first layer satisfying the first power row, write
`A_1=f` and `B_1=(3/2)r f`. Keeping `A_2,B_2` free, the exact R2 equation is

```text
2r B_2 - 3r^2 A_2 = (3/4) f^2.                 (R2-family)
```

Consequently any polynomial lift through R2 requires `r | f^2`. In this
profile `r=s^3(s-1)`, so `s^2(s-1) | A_1`. The forced multiplicities are
`ord_0(A_1)>=2` and `ord_1(A_1)>=1`; at a multiple root these follow from
`2 ord_a(A_1)>=ord_a(r)`. This family-wide condition is compatible with both
candidate content endpoints: the P-content endpoint already requires
`A_1(a)=A_1'(a)=0`, and at a Q-content endpoint the high `t` rows of P vanish,
including `A_1(b)=0`. Thus R2 adds a genuine restriction on a free first layer,
but its forced endpoint zeros do not exclude either kind of content fibre.

There is no implied solution of R2 solely from this divisibility: polynomial
`A_2,B_2` must solve the full identity (R2-family), then `E_2`, later power and
Jacobian rows, both fibre specializations, and all literal membership rows
must still hold on this same pair. The previous fixed-representative E2
exclusion remains conditional on that representative. For `Pi=1`, the
content-endpoint requirements are absent; (R2-family) remains a power-row
condition, not an endpoint obstruction. No finite prefix has been promoted to
a full source pair.

## Endpoint split from the full first-layer family

The R2-family condition has an equivalent valuation form. For
`r=s^3(s-1)`, a polynomial first layer `A_1=f` lifts through R2 only if
`r | f^2`, hence exactly if `s^2(s-1) | f`. Write
`A_1=s^2(s-1)g(s)`.

At the multiple root `s=0`, both content endpoint types already require only
`A_1(0)=0`, and a P-content endpoint's stronger
`A_1'(0)=0`; both hold for every such R2-compatible `A_1`. At the simple root
`s=1`, P-content requires `A_1(1)=A_1'(1)=0`, so it adds exactly
`g(1)=0`. Q-content requires `A_1(1)=0`, which R2 already supplies. Thus
R2 plus the P-content endpoint narrows that stratum to
`s^2(s-1)^2 | A_1`; R2 plus either Q-content endpoint, and R2 plus P-content
at zero, yield no further first-layer narrowing. This does not test E2 or later
rows, so none of these strata is excluded. For `Pi=1`, there is no endpoint
condition, while the R2 divisibility still applies.

**Status:** scoped narrowing only. The next falsifier remains an extension (or
incompatibility proof) for these endpoint-compatible first-layer families under
E2, all later R/J rows, both endpoint specializations, and every membership
row on the same polynomial pair. No full extension is claimed.
