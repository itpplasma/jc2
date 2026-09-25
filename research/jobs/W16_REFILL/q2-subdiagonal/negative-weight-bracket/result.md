# q=2 subdiagonal: exact B2 support and the mixed-weight bracket ledger

26 September 2026. This packet treats only `0<R<d`, `2R<=d`, with the
conditional chart `q=2,e=1,beta=w^2`, `p=dh`, `s=dk`, `gcd(h,k)=1`,
`h,k>=2`, and `gcd(d,R)>=3`. It is a support/compatibility result inside the
reviewed chart intersection, not an actual-source admission or a Keller-pair
exclusion.

## Exact leading-weight alternatives

For the top source rows write

```text
P = alpha*rho(X)^h Y^p + terms of Y-degree < p,   p=dh,
Q = gamma*rho(X)^k Y^s + terms of Y-degree < s,   s=dk,
deg(rho)=R,  alpha*gamma != 0.
```

Put `A=hR`, `C=kR`, `D=p`, `E=s`, and write
`rho(X)^h=sum_(a=0)^A c_a X^a`, `c_A!=0`; analogously use coefficients
`d_b` for `rho^k`. The exact q=2 chart weight is `nu=2a-j`. Every monomial
in the top `Y^D` row has

```text
nu_a = 2a-D <= 2hR-dh = h(2R-d) <= 0.
```

Thus the exhaustive alternatives in this subrange are:

* `2R<d`: every nonzero top-row term has strictly negative q=2 weight;
  the terminal term has `nu_* = -h(d-2R) < 0`.
* `2R=d`: the terminal term has q=2 weight zero; all lower-X-degree terms
  in that top row have negative q=2 weight. This requires even `d` and
  `R=d/2>=3` under `gcd(d,R)>=3`.

Under the reviewed B2 transfer, B2 weight is the opposite sign,
`wt_B2(X^aY^j)=j-2a=-nu`. Consequently the entire *top Y-row* has
nonnegative B2 weights, and its lowest possible B2 weight is

```text
m_P = h(d-2R),     m_Q = k(d-2R).
```

The corresponding forced summands in the B2 intersection ring are

```text
alpha*c_A*x^(m_P) Z^A = alpha*c_A*x^(m_P)(1-v)^A,
gamma*d_C*x^(m_Q) Z^C = gamma*d_C*x^(m_Q)(1-v)^C,
Z=1-v,  x=Y,  r=B=X^2Y^2-X.
```

They are strictly positive-weight summands when `2R<d`, and weight-zero
summands when `2R=d`. Their top-Y pieces are powers of the same expression
`x^(d-2R) Z^R`, so their mutual Poisson bracket is zero. Lower-Y corrections
in those same B2 degrees are not fixed by this observation and can alter the
full graded bracket.

## Complete degree-bounded support in the intersection ring

The reviewed equality `I=S intersect T=C[Y,Z,B]` and its B2 presentation are
used only as a ring-coordinate transfer; source and Kummer-cover fields remain
distinct. Write the B2 ring as

```text
I = C[x,v,r]/(x^2 r-v(v-1)),
wt(x,v,r)=(1,0,-2).
```

For an element `F` with source `deg_Y F<=D`, its unique reduced B2 normal form
is

```text
F = sum_(m=0)^D x^m f_m(v)
  + sum_(k=1)^floor(D/2) r^k g_(2k)(v)
  + sum_(k=0)^floor((D-3)/2) x r^(k+1) h_(2k+1)(v),
```

where zero summands are allowed and

```text
deg f_m       <= floor((D-m)/2),
deg g_(2k)     <= floor((D-2k)/2),
deg h_(2k+1)  <= floor((D-(2k+3))/2).
```

The B2 weights are respectively `m`, `-2k`, and `-(2k+1)`. These degree
bounds are exact: in source coordinates `v=1-XY^2`, `r=X^2Y^2-X`, the
respective maximal Y-degrees are `m+2 deg(f_m)`, `2k+2 deg(g_(2k))`, and
`2k+3+2 deg(h_(2k+1))`, with nonzero top coefficients. This gives the full
allowed support band: nonnegative weights `0,...,D`; negative even weights
`-2,-4,...,-2 floor(D/2)`; and negative odd weights `-1,-3,...` down to the
largest odd `n` satisfying `n+2<=D`. The terminal top row further fixes its
Y^D coefficients: for every `0<=a<=A`, the weight `m=D-2a>=0` component's
top-v coefficient is the one prescribed by `alpha*c_a(1-v)^a` (zero when
`c_a=0`); weights corresponding to `a>A` and all negative-weight components
have zero Y^D coefficient. Lower-degree coefficients in every component
remain free subject to the displayed bounds.

In particular, exact membership does **not** put the whole polynomial in
the halfspace containing its top Y-row. Negative B2 weights are permitted
in lower Y rows; the top-row terminal data only says their degree-D
coefficient is zero. The normal form records precisely where a mixed-weight
repair can live instead of discarding it.

## What a constant bracket actually requires

The transferred Poisson brackets are

```text
{x,v}=x^2,  {x,r}=2v-1,  {v,r}=2xr.
```

Each generator bracket has weight one more than the sum of its input
weights, so `{I_i,I_j} subset I_(i+j+1)`. If
`P=sum_i P_i`, `Q=sum_j Q_j` are their complete B2 weight decompositions,
then `{P,Q}=kappa != 0` is exactly the infinite-looking but finite
weight-convolution system

```text
sum_(i+j=t-1) {P_i,Q_j} = kappa  if t=0,
sum_(i+j=t-1) {P_i,Q_j} = 0      for every t!=0.
```

The constant slice uses only pairs with `i+j=-1`; every other slice must
cancel, including slices assembled from several mixed pairs. The forced
nonnegative top-Y weights alone cannot produce that constant slice. They do
not control the global maximal B2 degrees: lower source-Y rows can occupy
both signs in the exact band above. If both complete coordinates were
supported in one closed weight halfspace, the reviewed B2 theorem would
exclude a bracket-one pair. The exact chart data do not establish that
hypothesis, and the one-slice bracket identity cannot replace the full
convolution.

## Explicit hostile control for the leading-halfspace inference

For every allowed `(d,R,h,k)` in this subrange, take `rho=X^R`, `alpha=gamma=1`
and define source polynomials

```text
P = X^(hR)Y^(dh) + 2(Y+Y^2+Y^3+Y^4) + B,
Q = X^(kR)Y^(dk) + 2(Y+Y^2+Y^3+Y^4) + B,
B = X^2Y^2-X.
```

They lie in the exact intersection: the leading monomial has q=2 weight
`h(2R-d)<=0` (respectively `k(2R-d)<=0`), each `Y^j` has negative q=2
weight, and `B` is the weight-2 member whose polynomial `z^2-1` is divisible
by `z+1`. The top coefficients are exactly `(X^R)^h` and `(X^R)^k`. Here
`d>=6`, so `dh,dk>=12`; all added terms have Y-degree at most four. Thus the
top Jacobian row vanishes by the common-power identity, and the next row
vanishes because both first subleading coefficients are zero.

In B2 coordinates each coordinate has weights `-2,1,2,3,4` and the
additional nonnegative top-row weight `h(d-2R)` or `k(d-2R)` (possibly zero
or coincident with one of `1,...,4`). Hence each has both strict signs and at
least five distinct nonzero fixed-coordinate weights. This is outside the
fixed-coordinate one-sided, exactly two-/three-nonzero-layer, fixed `f(x)`,
constant-affine-`r`, and named reflection-constructor classes in the B2
crosswalk. The leading-profile and first-two-row data therefore do not force
entry into those classes. This is only an array/intersection control:
`{P,Q}` is not claimed constant, no shear-orbit nonmembership is claimed,
and it is not an actual admitted source. The B2 halfspace theorem remains
valid for a genuine bracket-one pair.

## Exact mixed control with the constant row and nonzero subdiagonal term

Here is a further direct control in the boundary case `(d,R,h,k)=(6,3,2,3)`.
Set `H=Z^3+Y^5` and, for `kappa!=0`, take

```text
P=H^2-kappa*B,       Q=H^3+Y+B.
```

Since `Z,Y,B` are in `I`, both full polynomials are in `I`. Their top rows
are respectively `X^6Y^12` and `X^9Y^18`, so their terminal data are
`rho=X^3`, `p=12`, `s=18`. The first subleading coefficients are `A=2X^3`
and `B_1=3X^6`; hence `A/a=2/X^3`, `B_1/b=3/X^3`, and
`k(A/a)-h(B_1/b)=0` despite `A/a!=0`. Their B2 supports have both signs:
P has weights `-2,0,5,10`, and Q has weights `-2,1,0,5,10,15`.

The exact source bracket is

```text
J(P,Q)=2H*H_X - kappa*B_X
        -3*kappa*H^2*{B,H} + 2H*{H,B},
{B,H}=B_X H_Y-B_Y H_X.
```

Here `H_X=3Z^2Y^2`, `H_Y=6XYZ^2+5Y^4`, and `B_X=2XY^2-1`. The lowest
Y-degrees of `2H H_X`, `H^2{B,H}`, and `H{H,B}` are respectively at least
11, 14, and 9. Therefore the exact coefficient rows are

```text
[Y^0]J = kappa,
[Y^2]J = -2*kappa*X != 0.
```

The control preserves the full membership, terminal profile, mixed signs,
top Jacobian row, next Jacobian row, and the desired nonzero constant
coefficient, yet fails the next low source-Jacobian row. Thus neither
nonzero `A/a` nor the high-row relation plus the constant row settles the
full mixed-weight convolution. It is not a Keller pair or actual admitted
source. (The coordinator also supplied `H=B^3Y^3+Y^8`; its profile has
`2R>d`, so it is outside this packet.)

## Frontier record

**MODE / RESULT:** FALSIFY / exact residual. The leading-halfspace inference
is false at the level of the exact q=2 intersection and the top two Jacobian
rows; the full mixed-weight constant-bracket system remains open.

**FIRST GAP:** derive a source-specific constraint on the lower B2 weight
components, or solve the full convolution with `kappa!=0`; the reviewed ring
adapter alone provides neither.

**NON-CLAIMS:** no full bracket-one pair, no exclusion of all B2 pairs, no
actual q=2 chart admission, no source/cover field identification, and no W16
or JC2 conclusion. Fixed-coordinate support does not decide whether a
polynomial Poisson shear reaches a named class.

**NEXT DISTINCT ACTION:** solve or obstruct the exact weight-convolution
system using an additional original-source hypothesis that is absent from
the support controls; do not infer global one-sided support from the top row.
