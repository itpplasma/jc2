# Two cubic roots: the displayed R2 choice fails the next membership rows

25 September 2026. Scoped no-go for one coefficient choice only. Keep the
reviewed fixed sample `d=4,h=2,k=5,a=2,b=5`, marked coordinate `s`, and the
same `A0,B0,A1,B1` as in the R2 continuation. That packet sets `A2=0` and
`B2=120 R^2 Q_A^2` to solve `R2`. These two coefficients do not satisfy the
next literal membership rows.

For `u=1/s`, the exact membership expressions are

```text
H^P_6(u) = sum_(ell=6)^8 (-1)^(ell-6) binom(ell,6)
           u^(2*ell+6) A_(8-ell)(1/u),
H^Q_18(u) = sum_(ell=18)^20 (-1)^(ell-18) binom(ell,18)
           u^(2*ell+18) B_(20-ell)(1/u).
```

Substituting `R=(s-2)^3(s-5)^3`, `Q_A=floor(R^4/s^2)`, and the coefficients
above gives the negative Laurent parts

```text
H^P_6(u) = -28*u^(-2) + 2352*u^(-1) + polynomial in u,
H^Q_18(u) = -70*u^(-2) + 14700*u^(-1) + polynomial in u.
```

Both are therefore outside `C[u]`, so this particular R2 lift cannot be the
start of a literal-membership array. The coefficient identities were expanded
exactly over `Q` in the unchanged marked coordinate. This is not an exclusion
of the two-root profile: an alternative `A2` changes `B2` through `R2` and may
cancel these terms. `J2`, simultaneous choice of `A2,G2`, and the next
membership rows under that coupled choice remain unresolved.

**First remaining gap:** determine whether some polynomial `A2` can satisfy
`R2`, `J2`, and both literal rows `H^P_6,H^Q_18` for this same first-layer
array, with `G2` linked to the higher power row `R_(D+2)`. Later rows and all
other parameter values remain open.

## Provenance

Base commit: `6e35546e9a7f8ddf790db44a454f2db52398d515`. Reviewed parent R2
result SHA-256: `53be937c1e3ee591d7ab7f8a4d9af1671a22ce2667f229736d20d1268d1edfc5`.
Independent Luna review of that R2 result: PASS WITH SCOPE. This packet adds
only the exact next-membership failure of its specific `A2=0` choice; it does
not alter the reviewed R2 packet or claim a full-array obstruction.
