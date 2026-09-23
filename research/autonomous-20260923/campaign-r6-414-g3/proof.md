# Actual (4,14), I=1 exclusion at normal index e=3

23 September 2026. AUTHOR-PROOF; fresh independent review requested.
Owner: Luna Max. Frozen against the exact base and dependencies in
`freeze.json`.

## Exact claim and source

There is no actual plane Keller map whose complete irreducible nonproper
divisor has finite birational normalization of exact degrees `(4,14)`,
intrinsic finite branch excess `I=1`, normal index `e=3`, and literal first
odd infinity index `j`.

The carrier throughout is the original map `X=A2_C -> Y -> Spec C[P,Q]`
and its actual source boundary `S3`. The curve parametrization is used
only to identify the marked cable end; it is not substituted for the
Keller source.

## Residual recomputation

The reviewed C414 result gives the level range `j=1,3,...,21` and the
respective ceilings `e<=12,11,9,8,7` for `j=1,3,5,7,j>=9`. Intersecting
those ceilings with the fresh actual-source theorem excluding
`G=gcd(e,17-j)<=2` gives this complete `G>=3` list:

| `j` | `B=17-j` | remaining `e` values |
|---:|---:|:---|
| 1 | 16 | 4, 8, 12 |
| 3 | 14 | 7 |
| 5 | 12 | 3, 4, 6, 8, 9 |
| 7 | 10 | 5 |
| 9 | 8 | 4 |
| 11 | 6 | 3, 6 |
| 13 | 4 | 4 |
| 15 | 2 | none |
| 17 | 0 | 3, 4, 5, 6, 7 |
| 19 | -2 | none |
| 21 | -4 | 4 |

Thus the only residual cells at `e=3` are `(j,e)=(5,3),(11,3),(17,3)`.
This recomputation uses only C414 sections 1--3 and the reviewed actual
small-gcd theorem; it does not rely on C414 section 4's conditional
`T(2,7)` G-lemma. The prime actual-source theorem independently includes
the already closed `j=15,19` levels.

## Reviewed same-source cap and its three specializations

The reviewed prime actual-source bridge applies to every odd `j<28` at
degrees `(4,14)`, `I=1`: the unrestricted SP1/SP3 producer followed by
CAP-SI and Bridge B constructs the literal `C_(2,a)(T(2,7))` cap on the
same finite normalizer, with the specified missing disk filling the
original source `S3`. Every retained end and companion cover stays in
that source star. Its signed data are

```text
a = 28-j,       c_inf = 39-j,       B = 2a-c_inf = 17-j,
G = gcd(3,B),   N = 3/G,             A = B/G.
```

At the three candidate levels:

| `j` | `a` | `c_inf` | `B` | `G` | `N` | `A` |
|---:|---:|---:|---:|---:|---:|---:|
| 5 | 23 | 34 | 12 | 3 | 1 | 4 |
| 11 | 17 | 28 | 6 | 3 | 1 | 2 |
| 17 | 11 | 22 | 0 | 3 | 1 | 0 |

For `j=5,11`, the reviewed signed prime-companion consumer applies at
`s=7`. Write `k` for the number of restored retained boundaries on the
distinguished lifted cable piece, and `t>=1` for its outer boundaries.
The source-`S3` homology equation is

```text
4g + 2(t-1) + v = G-k,       0<=k<=G,
```

where `g` is its base genus and `v` counts inherited order-two cones.
Since `G=3` and `|A|=2` or `4`, the embedded-piece homology calculation
forces `g=0` and `v=0`: a second even exceptional order would leave
2-torsion in the actual `S3` piece. Hence

```text
2(t-1)=3-k,
```

whose only integer solutions with `t>=1`, `0<=k<=3` are
`(k,t)=(3,1)` and `(1,2)`.

For `j=17`, retain the fibre-filling case separately. Here `B=0`, so
Bridge B gives `N=1` and the missing slope is `lambda=-h_*`. Its
van-Kampen calculation forces genus zero and no genuine cones on the
distinguished cable base, and gives

```text
D_* = 2(e-t+1),       d_* = k = D_*-e.
```

The same covering degree is `D_*=N(G+k)=3+k`, so `k=5-2t`. Nonnegativity
of `k` and `t>=1` again leaves exactly `(k,t)=(3,1)` and `(1,2)`. In
particular, no cone of order zero is inserted and no division by `B` is
used.

## Complete companion accounting and contradiction

For all three cases the reviewed source star counts every companion
component and all its restored retained leaves. For companion `i`, let
`n_i>=1` be the fibre degree, `q_i>=1` the distinguished edge degree
factor, and `r_i>=0` the number of restored leaves. The full identities
and the `T(2,7)` orbifold Euler equation are

```text
L_i = n_i q_i,       D_i = n_i(q_i+r_i),
sum_i L_i = N(G+k),   sum_i D_i = 2e = 6,
9r_i = 5q_i + E_i,   E_i in {14,7,2,-5}.
```

No companion is omitted from either sum. If `r_i=0`, the last equation
forces `q_i=1`. Such an ordinary companion has `D_i=n_i` an odd number:
its regular fibre is a full `D_i`-cycle, while the torus-knot relation
`x^2=h_0` makes an even full cycle impossible.

If `(k,t)=(3,1)`, then `sum L_i=6` and `sum D_i=6`. The sole companion
has `D_i-L_i=n_i r_i=0`, hence `r_i=0`, `q_i=1`, and `D_i=L_i=6`. This
contradicts the odd-degree conclusion for an ordinary companion.

If `(k,t)=(1,2)`, then `sum L_i=4` and `sum D_i=6`. Each positive `L_i`
is at most `3`. The exact arithmetic oracle below shows that the
companion equation has no record with `q_i<=3` and `r_i>0`; hence every
companion has `r_i=0`, then `q_i=1` and `D_i=L_i`. It follows that
`sum D_i=sum L_i=4`, contradicting `sum D_i=6`.

This proves all three `e=3` cells impossible, and thus closes the entire
`e=3` residual sector for this degree and branch profile.

## Exact arithmetic oracle and controls

`q_le_3_oracle.py` independently enumerates the small equation. For
`q<=3`, any solution has `r<=3`, since `r>=4` would give
`9r-5q>=21>14`. The direct table of `5q+E` is

| `q` | values as `E=(14,7,2,-5)` |
|---:|:---|
| 1 | 19, 12, 7, 0 |
| 2 | 24, 17, 12, 5 |
| 3 | 29, 22, 17, 10 |

Only the last value at `q=1` is divisible by `9`, and it gives `r=0`.
The script checks the equation directly for all `q=1,2,3` and `r=0,1,2,3`;
its recorded output is `q_le_3_oracle.log`.

The decisive two-dimensional input is the boundary of this original
plane source, which is `S3`; the companion pieces embed there with their
actual edge maps and fillings. The `3D` control supplies no plane
nonproper curve or this source-sphere decomposition, so no conclusion is
claimed for it. The hostile valid `s=7` companion record `(q,r)=(4,3)`
with `D/L=7/4` is not discarded: its edge degree is at least `4`, which
cannot occur in the two-companion case where each `L_i<=3`; the one-
companion case is forced to be ordinary. No `5/3` bound is used.

## Handoff

Exact implication: actual complete irreducible `(4,14)`, `I=1` Keller
sources with `e=3` do not exist. Original carrier: the actual finite
normalizer and source `S3`. Added information beyond C414 and the signed
filter: actual source-star sheet totals eliminate all three minimum-index
survivors, including the `B=0` fibre filling. Consumer: the `(4,14)` R6(b)
residual list. First meaningful checkpoint: fresh independent
reconstruction of the `t=1,2` source-star cases and the `T(2,7)` companion
equation. Owner: Luna Max. No conclusion is claimed for `e>=4`, `I>=2`,
other degree profiles, reducible support, or unrestricted JC2.

## Frozen dependencies

The exact proof/review bytes are listed in `freeze.json`; the referenced
reviews supply the stated scopes. No authority documents or repository
status files are changed by this packet.
