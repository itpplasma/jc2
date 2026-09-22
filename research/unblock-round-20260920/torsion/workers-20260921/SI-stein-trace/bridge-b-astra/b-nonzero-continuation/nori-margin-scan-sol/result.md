# Exact Nori-margin scan for the two-pair Bridge-B residual

22 September 2026. Computational discovery packet. Base initially inspected:
`d61389352c380d24675088dfed67eca81696e42f`; the checkout is shared and may
advance independently. This directory is not authoritative state. Nothing
here promotes a theorem or constructs a Keller source.

## Question and result

The tested implication was:

> Do the exact two-Puiseux-pair infinity multiplicities, together with the
> presently listed local/source scalar identities, force the strict Nori
> margin `M=3d-2-sum m_b` to be positive in the all-`X_j != 0` Bridge-B
> residual?

The infinity formulas are confirmed exactly, but scalar-forced positivity is
false. There is a small actual polynomial target with one cusp and two nodes
whose compatible local/source scalar record has margin `-2`. It does **not**
construct the global finite source, source sphere, marked cap, companion edge
data, all-`X_j` action, or a Keller pair. Consequently it is a falsifier only
for an implication from the listed target/local/scalar data; an actual-source
or global-action relation can still force positivity or give a different
contradiction.

## Exact infinity formulas

Put

```text
n1=mr,  n2=ms=d,  gcd(r,s)=1,  m>=2,
beta<ms,  gcd(m,beta)=1,  Delta=ms-beta.
```

For the actual chart `(p/q,1/q)`, the first characteristic block is the
subtractive Euclidean resolution of `(m(s-r),ms)`. For coprime `u,v`, its
unscaled list, including the equal-order blowup, has linear sum `u+v-1` and
square sum `uv`. Thus the first block contributes

```text
S1=m(2s-r-1),        T1=m^2 s(s-r).
```

After translating the unit ratio, the second block has coprime orders
`(m,Delta)` and contributes

```text
S2=m+Delta-1,        T2=m Delta.
```

Therefore

```text
sum_infinity m_b     = 3ms-mr-beta-1,
sum_infinity m_b^2   = m^2 s(s-r)+m(ms-beta),
3d-2-sum_infinity m_b = mr+beta-1 = B_infty.
```

The main executable derives the sequence by literal rational chart blowups,
including the full boundary flags and terminal multiplicity-one blowups. It
reproduces the reviewed nine-sheet sequence

```text
[4,4,4,4,4,4,4,4,4,4,1,1,1,1],
sum=44, square sum=164, B_infty=2.
```

It also checks four literal mutations. A second oracle uses quotient-form
integer Euclid, rather than rational chart substitution or subtractive
Euclid.

## Small exact hostile target/local/scalar record

Take

```text
p(t)=t^4+t^3,
q(t)=t^6+(3/2)t^5+(3/8)t^4-(1/16)t^3.
```

Exact certificates in `scan_nori_margin.py` show:

- `gcd(p',q')=t^2`; the branch at zero has characteristic `(3,4)` because
  `ord p=3` and `q+p/16=(7/16)t^4+...`.
- After removing the diagonal from `p(s)=p(t),q(s)=q(t)`, elimination in `s`
  gives

  ```text
  -(t^6/4096)(192t^4+480t^3+408t^2+168t+49).
  ```

  The quartic is squarefree. Modulo it the unique partner is
  `s=-144t^3-204t^2-85t-35`, a fixed-point-free involution. The tangent
  wedge is a unit modulo the quartic. Hence there are exactly two ordinary
  nodes, no triple image, and no further finite singularity.
- The infinity resolution is `[2,2,2,2,2,1,1]`, corresponding to
  `(m,r,s,beta)=(2,2,3,1)` and `B_infty=4`.
- Resolving the `(3,4)` cusp to a smooth transverse branch costs
  `[3,1,1,1]`, so `E_fin=6`; ordinary nodes are left untouched in the Nori
  ledger.

The compatible scalar record

```text
e=2, mu=5, I=2, h=1, P_pol=0
```

satisfies

```text
mu-1=e+sum Delta_y=4,
mu=(I+1)(e-1)+2-P_pol=5,
E_fin=e(I+h)=6,
M=B_infty-E_fin=4-6=-2.
```

The finite germs can be modeled locally by the rank-one type producing the
`(3,4)` branch and by two smooth folds at the nodes. This is compatibility of
local records and scalar counts, not their gluing to one global cover.

## Stop rule and interpretation

No degree cutoff is used for a universal inference. The formula proof is
symbolic. The parameter scan is a mutation/falsification oracle and stopped
once the literal hostile target and scalar record were verified.

For the signed infinity quantity alone, `B_infty=-1` is impossible: it would
give `beta=-mr`, contradicting `gcd(m,beta)=1` for `m>=2`. Negative values can
start at `-2`, but no negative-`B_infty` row can pass the Nori test even before
finite costs are added. The stronger positive-`B_infty` control above is more
informative: finite resolution cost can exceed a positive infinity budget.

The first unresolved adapter is exactly the global one:

```text
actual original finite source + marked cap + simultaneous all-X action
    => E_fin < B_infty,
```

or a different source contradiction when this inequality fails. Independent
companion passports or the local scalar ledger do not supply that map.

## Scope

Status: `EXACT-COMPUTATION-SCOPED` for the displayed algebra. The two-block
formula has a short mathematical derivation above; universal applicability
still uses the exact two-pair marked convention and actual-cap hypotheses of
the reviewed Bridge-B packet. Nori's theorem, its topological applicability,
and the source-to-cap entrance are not certified by these scripts.
