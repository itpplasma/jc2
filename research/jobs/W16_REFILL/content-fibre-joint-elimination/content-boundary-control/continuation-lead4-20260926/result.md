# Same-pair content boundary: exact R2 narrowing, E2 remains open

## Disposition

**Scoped no-go on the proposed finite-prefix discriminator.** In the fixed
strict profile `d=2, h=2, k=3, r=s^3(s-1)` with `A_0=r^2`, `B_0=r^3`,
the full first-layer family and R2 do not exclude either kind of content
endpoint. A concrete R2 prefix has the required first-layer endpoint zeros.
The earlier E2 contradiction applies only to its chosen first-layer
representative. I do not have an E2-compatible full family, or an exclusion
of every such family. `Pi=1` remains separate and unconstrained by fibre rows.

## Exact rows and a hostile prefix

Write `f=A_1`. The `z^1` power row gives `B_1=(3/2)rf`. The exact `z^2`
power row is

```text
2r B_2 - 3r^2 A_2 = (3/4)f^2.                 (R2)
```

Thus a polynomial lift requires `r | f^2`, or equivalently
`s^2(s-1) | f`. This is compatible with the endpoint zero requirements: at a
P-content root, `A_1=A_1'=0`; at a Q-content root, `B_1=0`.

A concrete check against the claim that R2 alone excludes a P-content endpoint
is

```text
f=s^2(s-1), A_2=0, B_2=(3/8)s(s-1), B_1=(3/2)r f.
```

It satisfies R2 identically, and `f(0)=f'(0)=B_1(0)=0`, as required by the
first-layer P-content conditions at `s=0`. Call this the
`R2-P0-prefix` hostile control. It is only a prefix: it does not claim E2,
any later power or Jacobian row, endpoint completion of all coefficients, or
literal membership. A matching Q-endpoint R2 check is obtained by choosing
`f=s^2(s-1)` at `s=1`: `B_1(1)=0` and R2 still has the displayed polynomial
lift.

For comparison, the exact next Jacobian row for arbitrary first-layer data is

```text
2 A_0' G_2 - 4 A_0 G_2'
 + 3(A_1'G_1-A_1G_1') + 4A_2'G_0 - 2A_2G_0'
 = 2 kappa B_1.                                  (E2)
```

The fixed representative `A_1=4r^2/s^2`, `A_2=-4r^2/s^4`, `B_2=0` has
`G_2=r(C+(4c_0+3kappa)/s)`, hence `G_2(0)=G_2(1)=0`. This conflicts with
`G_2(a)=c_a^2 != 0` at a P-content fibre and with the required `G_1(b)=-c_b^3`
at a Q-content fibre. Those are valid exclusions of that representative. They
do not apply to `R2-P0-prefix`, where E2 has not been solved.

`verify_r2_prefix.py` independently expands the source R2 coefficient and
checks the fixture, the divisibility test, and the specified endpoint zeros.
Its oracle is the expanded polynomial identity, not a check of repository
state. It does not verify or claim later rows.

## Transfer and first missing implication

The exact edge is conditional on one unchanged source pair in the reviewed
selected `q_chart=1, n=3, beta_chart=s` carrier and the strict terminal profile
above. If an actually admitted W16 source pair has that profile and nonempty
content, its same-pair coefficient arrays must obey these rows. The calculation
neither proves that a source pair enters this chart/profile nor transfers chart
integrality to literal-ring integrality for the unrestricted target.

The first missing implication is from the family R2 and the arbitrary-family
E2 row, together with all later power/Jacobian rows, both endpoint
specializations, and every literal H row, to either a contradiction or one
fully terminated nonzero-`kappa` pair. No prefix is extended absent such a
mechanism. At `Pi=1` there are no endpoint conditions and the content
constraints are vacuous; R2 remains a power-row condition only.

## Named hostile falsifier

The `R2-P0-prefix` above is the hostile falsifier for any claim that the
family-wide R2 divisibility plus first-layer endpoint vanishing alone excludes
content. A hostile falsifier for a full-array exclusion would be an explicit
same pair extending this prefix through E2, every subsequent exact row, both
endpoint systems, and all H rows with `kappa != 0`; none is presently known.
This note establishes neither that such an extension exists nor that it is
impossible.
