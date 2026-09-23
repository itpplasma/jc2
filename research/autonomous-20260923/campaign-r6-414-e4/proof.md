# Actual (4,14), I=1 exclusion at normal index e=4

23 September 2026. AUTHOR-PROOF; fresh independent review requested.
Owner: Luna Max. Exact base and dependency hashes are in `freeze.json`.

## Claim and residual cells

No actual plane Keller source with a complete irreducible nonproper
divisor, finite birational normalization degrees `(4,14)`, intrinsic
finite branch excess `I=1`, and normal index `e=4` exists.

The carrier is the original finite normalizer `X=A2_C -> Y -> Spec
C[P,Q]` and its source boundary `S3`. The reviewed C414 sections 1--3
give the level ceiling; the reviewed actual-source small-gcd result
removes `G=gcd(4,17-j)<=2`. The only residual levels are
`j=1,5,9,13,17,21`, all with `G=4`. This argument does not use the
pending e=3 theorem or the conditional T(2,7) transplant in C414 §4.

The same-source prime bridge is reviewed for every odd `1<=j<28` at this
degree and `I=1`. SP1/SP3 followed by CAP-SI and Bridge B supplies, on the
same normalizer, the marked cable `C_(2,a)(T(2,7))`, the missing cap, the
original source `S3`, and the complete retained cable/companion star.
Its literal signed data are

| `j` | `a=28-j` | `c_inf=39-j` | `B=17-j` | `G` | `N=4/G` | `A=B/G` |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 27 | 38 | 16 | 4 | 1 | 4 |
| 5 | 23 | 34 | 12 | 4 | 1 | 3 |
| 9 | 19 | 30 | 8 | 4 | 1 | 2 |
| 13 | 15 | 26 | 4 | 4 | 1 | 1 |
| 17 | 11 | 22 | 0 | 4 | 1 | 0 |
| 21 | 7 | 18 | -4 | 4 | 1 | -1 |

All six cells must be checked at the actual marked-cap contract; an
abstract cable equation alone does not give the source `S3`.

## Cap profiles, with the fibre filling separated

For `B!=0`, Bridge B gives the primitive lifted cable fibre and the
missing filling slope. The componentwise identities below are the general
structural equations from the reviewed signed companion derivation; this
argument does not invoke that theorem's `G<=2` exclusion. Specializing the
covering Euler characteristic of the distinguished cable piece to `G=4`
gives

```text
4g + 2(t-1) + v = G-k = 4-k,
0<=k<=4,  t>=1.
```

Here `k` is the number of retained boundary tori directly on the
distinguished cable lift, `t` is the number of its outer boundaries,
`g` is its base genus, and `v` is the number of inherited order-two
cones. After the actual cap is filled, this connected piece embeds in the
original `S3` with `t` torus boundaries. Mayer--Vietoris for it and its
complement forces its first Betti number to be `t`; its Seifert homology
then forces `g=0` and at most one inherited cone. When `|A|=2` or `4`,
the cap cone is also even, so an additional inherited even cone would give
2-torsion and hence `v=0`. Thus:

* for `j=1,9` (`|A|=4,2`), the only profiles are `(k,t,v)=(4,1,0),
  (2,2,0), (0,3,0)`;
* for `j=5,13,21` (`|A|=3,1,-1`), these three profiles remain, and the
  additional profiles `(3,1,1)` and `(1,2,1)` are allowed.

For `j=17`, `B=0` and `A=0` is a fibre filling, not a cone order. Bridge
B's separate van-Kampen calculation forces genus zero and no genuine
cones, with

```text
D_* = 2(e-t+1),       k = D_*-e = 6-2t.
```

Since also `D_*=N(G+k)=4+k`, the only possibilities are
`(k,t)=(4,1),(2,2),(0,3)`. No division by `B` is used at this endpoint.

## Exact companion-record census

The actual Bridge B star retains every companion component and every
attached solid-torus leaf. Its component degrees give the full-sheet
identities below. Each companion has a lifted `T(2,7)` Seifert structure;
embedded homology permits at most one exceptional fibre of each order 2
and 7. Write their indicators as `epsilon_2,epsilon_7 in {0,1}`. Orbifold
Euler multiplicativity before the `r_i` regular leaf fillings is

```text
1-epsilon_2/2-6epsilon_7/7
    = (q_i+r_i)(2-7)/14 + r_i.
```

Multiplying by 14 gives `9r_i=5q_i+E_i`, where
`E_i=14-7epsilon_2-12epsilon_7` is exactly `{14,7,2,-5}`. This
componentwise derivation and the ordinary-cover parity below do not depend
on `G`; the signed-companion theorem's `G<=2` exclusion is not used.

```text
L_i = n_i q_i,       D_i = n_i(q_i+r_i),
sum_i L_i = N(G+k) = 4+k,       sum_i D_i = 2e = 8,
9r_i = 5q_i + E_i,   E_i in {14,7,2,-5}.
```

Here `n_i,q_i>=1` and `r_i>=0`; `L_i` is the actual splice-edge degree
and `D_i` counts the whole companion together with all `r_i` restored
leaves. For `r_i=0`, the Euler equation forces `q_i=1`; then the companion
fibre acts as one full `D_i=n_i` cycle. The reviewed relation `x^2=h_0`
in the torus-knot group makes `D_i` odd, since an even cycle is an odd
permutation and cannot be a square. No leaf or sheet is discarded from
either sum.

Because `L_i<=sum L_i<=8`, we have `q_i<=8`. The exact equation has only
these records for `1<=q<=8`:

| `q` | `r` | `E` | allowed `n` under `D_i<=8` and ordinary parity | `(L_i,D_i)` |
|---:|---:|---:|:---|:---|
| 1 | 0 | -5 | 1, 3, 5, 7 | `(n,n)` |
| 4 | 3 | 7 | 1 | `(4,7)` |
| 5 | 3 | 2 | 1 | `(5,8)` |
| 8 | 6 | 14 | none (`D_i>=14`) | — |

All other `q=2,3,6,7` give no integer `r>=0`. The table follows by
checking `9r=5q+E`; for `q<=8`, `r<=6` since `5q+E<=54`.

Composing these records with the allowed cap profiles leaves a single
arithmetic star profile:

```text
j in {5,13,21}:      (k,t,v)=(1,2,1),   sum L_i=5, sum D_i=8,
companion 1:          (q,r,E,n)=(4,3,7,1),  (L,D)=(4,7),
companion 2:          (q,r,E,n)=(1,0,-5,1), (L,D)=(1,1).
```

For `j=5`, the missing cap contributes an order-three cone and the one
inherited cone has order two. For `j=13,21` the cap is regular (`A=1` or
`A=-1`), and the inherited order-two cone remains. The companion with
`(q,r,E)=(4,3,7)` has one order-two and no order-seven cone; the ordinary
companion with `E=-5` has both. The distinguished cable lift has degree
`N(G+k)=5`, with one direct retained boundary. The companion degrees are
`7` and `1`; their three-plus-zero attached leaves, together with that
one direct leaf, account for all four retained sheets. Thus the total
source degree remains `mu=8`, with missing orbit four and no hidden
companions.

Every other profile has no companion records with the required sums.
For `t=1,k=4`, the total edge budget is eight: an ordinary degree-eight
companion is forbidden by parity, while the only degree-eight
nonordinary record has edge degree five. For `t=2,k=2`, an `(4,7)` record
would need an ordinary `(2,2)` record, forbidden by parity; `(5,8)` plus
any second companion exceeds the degree sum. For `t=3,k=0`, a
nonordinary record already uses at least four edge sheets and the other
two companions need at least one each, while all ordinary records sum to
only four sheets. For `(k,t)=(3,1)`, the required total edge degree is
seven and total companion degree eight, which no single record has. The
same three-profile check excludes `j=17`'s fibre-filling cases.

## Same-edge peripheral lattice obstruction

The sole arithmetic profile cannot be a marked cover of the actual
splice torus. Let `T_0` be the common cable/companion torus with its
reviewed positive basis `(m_0,ell_0)`, and let `Lambda_i` be the
fundamental-group lattice of the `i`th actual edge-torus cover. Its index
is the full edge degree `L_i=n_iq_i`. The two sides of the source
cover are glued on this same torus with this same lattice.

First, the cable fibre is in `Lambda_i` for every outer edge. On the
missing orbit of size `e=4`, Bridge B gives
`rho(h_C)=rho(m_1)^B`, whose cycle length is `e/G=N=1`. Hence it fixes a
point of the missing orbit. The distinguished cable lift is connected,
and `h_C` is central in its cable-space group. A central permutation
fixing one point in a transitive action fixes the entire connected lift.
Therefore `h_C` acts trivially on that lift and lies in every boundary
stabilizer, including each `Lambda_i`. This centrality is used only in
the cable-space action.

Second, `n_i h_0` lies in the same `Lambda_i`: on the actual connected
companion cover its torus-knot fibre `h_0` has cycle length `n_i`, so
`n_i h_0` fixes a point of that boundary orbit. Bridge B's full source
star identifies the cable and companion boundary covers on the same
marked splice torus, so these are inclusions into one lattice, not two
independently chosen subgroups.

The reviewed peripheral slopes on `T_0` are

```text
h_C = a m_0 + 2 ell_0,       h_0 = 14 m_0 + ell_0.
```

Their determinant after multiplying the companion fibre by `n_i` is
`n_i |a-28| = n_i j`. Thus

```text
<h_C,n_i h_0> <= Lambda_i,
n_i j = [Z^2:<h_C,n_i h_0>]
      = [Z^2:Lambda_i] [Lambda_i:<h_C,n_i h_0>]
      = L_i [Lambda_i:<h_C,n_i h_0>].
```

Since `L_i=n_i q_i`, cancellation gives the exact necessary condition
`q_i | j` for every companion edge in this `N=1` profile. In the sole
arithmetic star, one edge has `q_i=4`; but `4` divides none of
`j=5,13,21`. This contradicts same-edge lattice compatibility and
eliminates the final profile. Hence all six actual `e=4` sectors are
excluded.

## Exact arithmetic oracle, controls, and scope

`e4_oracle.py` enumerates the companion equation for `q<=8`, `r<=6`,
composes the records with every allowed nonzero-`B` cap profile, and
handles `B=0` with Bridge B's separate `k=6-2t` equation. Its bounded
output is stored in `e4_oracle.log`. The manual eight-row equation table
above and the lattice-divisibility calculation are independent checks of
the finite enumeration and its only candidate.

The dimension-two input is the actual original-source `S3` and its full
marked torus-splice decomposition. No conclusion is transferred to the
3D control, which has no such plane source boundary or companion star.
The valid hostile companion record `(q,r)=(4,3)`, with `D/L=7/4`, is
retained in the census; the new obstruction is its edge-lattice index,
not a false `5/3` companion bound.

Exact implication: no actual complete irreducible `(4,14)`, `I=1`
Keller source has `e=4`. Original carrier: its same finite normalizer,
marked cap, and original source `S3`. Information beyond the earlier
signed Euler census: the shared cable/companion fibre slopes force
`q_i|j`, which eliminates its only arithmetic candidate. Consumer: the
17-cell `G>=3` residual after e=3. First checkpoint: independent review
of the same-lattice edge inclusion and its index. No claim is made for
`e>=5`, `I>=2`, other degree profiles, reducible support, or unrestricted
JC2.
