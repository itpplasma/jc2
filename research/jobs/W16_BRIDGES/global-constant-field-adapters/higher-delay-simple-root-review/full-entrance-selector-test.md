# Full chart-entrance selector test

Base: `8f80d6be36f361b5f86190bea776a5c936a6eca6`.
Consumer: `W16_SCOPE_ASSEMBLY` only. This tests whether the exact source and
chart-entrance equations select a simple root of the leading source Euler
coefficient. It does not change the source, any actual prime, or a chart.

## Result: narrowed; selector remains unproved

Retain the same source pair `P,Q`, with
`deg_t(P)=dh`, `deg_t(Q)=dk`, common leading forms
`lc_t(P)=alpha*r^h`, `lc_t(Q)=gamma*r^k`, and exact delay `ell>=2` as in
`higher-delay-simple-root-chart.md`. Let `A(s)` be the leading coefficient of
the actual source Euler component `U`; `A` is proportional to `g0/r^L`.
The full power identity gives the polynomial identity

    ell*A*r' = d*A'*r,       r^ell = C*A^d,       C != 0.

At a zero `a` of `A`, writing `q=ord_a(A)` and `m=ord_a(r)`, these imply
`ell*m=d*q`. The full identities therefore constrain orders, but the
displayed universal source equations do not establish `q=1`; they also do
not ensure that `A` has a zero.

There is a precise distinction between this source selector and local chart
entrance. The local theorem assumes the actual source `t`-degrees equal
`ell*m*h` and `ell*m*k`, while the actual degrees are `d*h,d*k`; hence its
entrance order is `m=d/ell`. The leading coefficient at `a` has order
`ord_a(r^h)=mh` only when `q=1`, since `ord_a(r^h)=dqh/ell`. Thus a repeated
root cannot be silently passed into that theorem with the same `d,ell` and
same source. This checks the exact entrance hypotheses; it does not prove
that a repeated-root or root-free branch is impossible for a Keller pair.

The other full local identities (R),(E) and their complete arrays enter only
after this order-compatible entrance is supplied. Their reviewed Newton,
boundary, residue, and normalizer conclusions are conditional consequences
of that entrance. None selects a root of `A` globally. In particular, the
residue kills `b_1` and forces some `b_n` for `n>=2`; it gives no additional
condition on the multiplicities of zeros of `A`.

## Hostile falsifier and branch accounting

The hostile check is the valuation equation `ell*ord(r)=d*ord(A)`: it must be
used before identifying a root with a valid local entrance. For `q>1`, the
chart theorem's fixed source-degree/order match fails; declaring that root a
chart would change the source data. This is not a counterexample to selector
necessity, because no full Keller source in that branch is exhibited.

Branches left open by this test are: (i) `A` constant/nonzero (no root),
(ii) all roots repeated, with orders compatible with `ell*m=d*q`, and
(iii) any further exclusion of these branches by lower coefficient rows of
the same `P,Q`. The local theorem's `ell=2` contradiction applies only after
simple-root entrance; it does not close (i) or (ii). For `ell>=3`, its
nonzero higher shifts likewise do not supply a selector or delay descent.

Disposition: precise block on a source-wide selector. No formal polynomial
choice is asserted to satisfy the complete Keller/power system. No source
counterexample, chart derivation, or prime transport is claimed. Remaining
suffix: prove from the complete lower coefficient/Jacobian/power rows of the
same hypothetical source that `A` is nonconstant and has a simple zero, or
replace this selector with a consumer uniform over the root-free and
repeated-root branches while retaining every actual prime and the distinction
between source and cover fields.
