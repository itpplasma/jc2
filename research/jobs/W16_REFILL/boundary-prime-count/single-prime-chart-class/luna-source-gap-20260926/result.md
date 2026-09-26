# Source-level gap at q=1, e>=3

26 September 2026. Consumer: `W16_SCOPE_ASSEMBLY`.

**Outcome: precise block / no new source theorem.** The reviewed actual-source
identities give, for one actual missing prime `M`,

```
Cl(Y)=Z[M],    [C0]=q[M],    [K_Y]=(e-1)[M].
```

Thus `q=1` makes `[C0]` primitive, while `e>=3` makes `[K_Y]` a positive
multiple of `[M]` of size at least two. These identities do not connect the
two coefficients. In the singleton case, the actual Keller equality
`dP wedge dQ = kappa dx wedge dy` also means the complete different is
supported on the boundary: the source open is etale, and by hypothesis its
complement has only `M`. The chart computes its coefficient as `e-1`; this
is consistent for every `e>=2`, rather than an obstruction to `e>=3`.

The uniform family in the preceding reviewed result is a valid test against a
class-only bridge. For each `n>=4`, it has a smooth finite normalization,
exactly one boundary prime, `q=1`, `e=n-1`, a global regular primitive of
its volume form, and the same canonical class coefficient formula. Its
principal interior Jacobian divisor has class zero, so ramification class
alone cannot distinguish the case. But its full Jacobian is
`-(n*x^(n-1)*y+1)`, not a nonzero constant. It therefore does not preserve
the original Keller pair and is not a counterexample to a Keller-specific
claim. I make no transfer from that control to a Keller source.

For an actual pair, the remaining discriminator must use its complete
polynomial source data: `J(P,Q)=kappa` on the literal source plane, the full
finite `P,Q` arrays and their chart expansions, and the actual membership
and endpoint conditions. No reviewed class, regularity, exactness, or
ramification-class identity supplies the missing implication. In particular,
`q=1` alone gives no source-level reason that the order of `dx wedge dy` at
`M` is one.

**Next falsifier.** On the same admitted polynomial Keller pair, expand the
complete `P,Q` arrays in its `q=1,e>=3` chart and test the full constant-J
coefficient equations, including both literal source endpoints and every
actual missing prime. Either derive a contradiction from those equations or
exhibit a complete compatible array with `J=kappa!=0`; a class ledger or a
finite prefix is insufficient. Until that source bridge exists, retain the
`q=1,e>=3` branch.
