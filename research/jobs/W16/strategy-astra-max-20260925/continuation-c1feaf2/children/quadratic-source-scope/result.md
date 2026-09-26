# Prior-theorem coverage for quadratic and terminal source profiles

25 September 2026. Exact applicability audit for `W16_SCOPE_ASSEMBLY`.
Status: unreviewed source result; no controller promotion.

## Imported theorem and exact hypotheses

I read the local primary copy of Vered Moskowicz, *A Variation on Magnus’
Theorem and its Generalizations*, arXiv:1810.08202v2 (24 October 2018),
Theorems 2.6–2.7 and definitions on pp. 2, 4–5; Theorem 1.1 on p. 1. The
article states throughout that the field has characteristic zero. In its
notation, for a Keller endomorphism `f=(p,q)` of `k[x,y]`, let `a_n(x)` and
`c_r(x)` be the leading coefficients in `y`, with

```text
n=deg_y(p), r=deg_y(q),
A=gcd(n,deg_x(a_n)), C=gcd(r,deg_x(c_r)).
```

Theorem 2.7 says that `f` is an automorphism if either `A` or `C` lies in
`{1,4} union Primes`. It has no nonzero-leading-coefficient-degree or
normalized-slope side condition. Theorem 2.6 additionally says that if the
two leading-coefficient degrees `u=deg_x(a_n)`, `v=deg_x(c_r)` are both
positive and `u/A=v/C`, `n/A=r/C`, then `f` is an automorphism when either
`A` or `C` is in that set, or `gcd(A,C)` is 1 or 2. Theorem 1.1 gives the
total-degree criterion used below: `gcd(deg(p),deg(q))` in
`{1,8} union Primes union 2*Primes` implies automorphism.

## The requested quadratic source class is covered

Take the actual source pair `P,Q in C[x,y]` with `J(P,Q)=kappa in C*` and
`deg_y(P)=2`. In Moskowicz’s notation,

```text
A_P = gcd(2, deg_x(leading_y(P))) in {1,2}.
```

This includes a constant leading coefficient, since `gcd(2,0)=2`. Both 1
and 2 belong to `{1,4} union Primes`, so Theorem 2.7 applies for every
positive `deg_y(Q)` (indeed, it imposes no degree restriction on `Q`). The
field is `C`, and the exact nonzero Jacobian is precisely its Keller
hypothesis. Thus `(P,Q)` is a polynomial automorphism before using any chart
equations.

An actually admitted W16 chart is attached to an actual missing prime of
the non-automorphic source map. An automorphism has degree-one function
field extension and no missing boundary prime. Therefore the quadratic
source hypotheses together with actual W16 chart admission are
contradictory. The chart parameters and source-invariant membership rows
are not needed for this application.

## Adapter to the general-n terminal leading profile

For the reviewed q=1 same-field reduction, let the *source-polynomial*
outputs after its legal target shears have

```text
p=deg_t(P)=d*h,  q=deg_t(Q)=d*k,
lt_t(P)=alpha*rho(s)^h,  lt_t(Q)=gamma*rho(s)^k,
d>=1, h,k>=2, gcd(h,k)=1, alpha*gamma!=0.
```

Put `R=deg_s(rho)` (so `R=0` for constant `rho`) and
`g=gcd(d,R)`, with `gcd(d,0)=d`. The leading-coefficient degrees and
Moskowicz indices are exactly

```text
u=h*R, v=k*R,
A_P=gcd(d*h,h*R)=h*g,
A_Q=gcd(d*k,k*R)=k*g,
gcd(A_P,A_Q)=g.
```

For nonconstant `rho`, `R>0`, so Theorem 2.6's nonzero condition holds and
the normalized slopes agree:

```text
deg_y(P)/A_P = deg_y(Q)/A_Q = d/g,
u/A_P = v/A_Q = R/g.
```

It follows that every such profile with `g=1` or `g=2` is already an
automorphism by Theorem 2.6, for every coprime `h,k`. If `g>=3`, then
`A_P=h*g` and `A_Q=k*g` are composite integers at least 6, while
`gcd(A_P,A_Q)=g>=3`; neither Theorem 2.6 nor 2.7 applies. Hence the exact
nonconstant-`rho` residual of these two theorems is `gcd(d,R)>=3`.

If `rho` is constant, then `u=v=0`, so Theorem 2.6's `uv!=0` hypothesis
fails. For `d=1` or `2`, the paper’s large source shear still closes the
case: choose a prime `L` larger than the x-degrees of all
coefficients of `P,Q`, and substitute `t -> t+s^L`. Since the leading
y-coefficients are constant, the resulting total degrees are `L*d*h` and
`L*d*k`; their gcd is `L*d`. For `d=1` this is prime, and for `d=2` it is
twice a prime, so Theorem 1.1 makes the sheared map, and hence the original
map, an automorphism. For constant `rho` and `d>=3`, Theorem 2.6 is
inapplicable and `A_P=d*h`, `A_Q=d*k` are composite and at least 6, so
Theorem 2.7 does not apply. Thus these adapters leave exactly the combined
terminal residual `gcd(d,deg_s(rho))>=3`, including the constant case.

## Fixed profile and limits of this import

For `d=2, h=2, k=3, rho=s^3(s-1)`, `R=4`, `g=2`, so `p=4`, `q=6`,
`A_P=gcd(4,8)=4`, and `A_Q=gcd(6,12)=6`. Theorem 2.7 applies directly
through `A_P=4`; Theorem 2.6 also applies since the normalized slopes are
`(1,2)` on both sides and `gcd(4,6)=2`. This fixed profile is prior-covered.

The terminal adapter requires `P,Q` to be polynomials in the same actual
source ring and the displayed leading profile to hold there. The reviewed
general-n result supplies that exact source-field condition for its q=1
embedding. This import does not identify a q>1 chart field with the source,
does not create literal `C[P,Q]`-integrality, and gives no finite ideal
certificate. It only returns source automorphisms on the covered profiles;
the remaining source profiles with `gcd(d,deg_s(rho))>=3` need another
argument.

## Frozen inputs

The pinned strategy input base is
`c1feaf2b07555dfc8c2b5c1da993b1c67edcf508`. The worktree HEAD while writing
was `e6b175fc4991ac5162f318828eb69411ac3b4646`; the theorem and reviewed
q=1 inputs below were read from the pinned base. The primary PDF is a local
worktree copy absent from that base, frozen here by its content hash.

```text
AGENTS.md
  96c43063ec675c40b8c2f646ded183f8e89a4521fb3614b224ef61138fbf1672
docs/agent/mathematical-contract.md
  9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5
research/jobs/W16/chart-coverage/general-n/result.md
  d5f391e01d363e2a95a539fdc541c50c788aaa486c1f73be1f049e74710cc35e
research/jobs/W16/chart-coverage/general-n/review-independent-luna/review.md
  d18e8502faae4fb9769abdce683eb82c18a923b4b58bb87e08cc5e0ca260ceb1
research/jobs/W16/strategy-astra-max-20260925/children/shared-linear-frame/result.md
  99feb636e0d4e9cea282abcd3630574436b1b9e2fc15885eeb157f866c319b4d
research/jobs/W16/uniform-chart-exact-j/low-beta-20260925/result.md
  2002948d2bcd998300f81b52b6cd98bcfa5f0bdc2d7746be66b753f42fef6f9f
research/jobs/W16/uniform-chart-exact-j/low-beta-20260925/review-independent-luna-low-20260925/review.md
  79b73aab6495451242a029065d8f40820d911ac91d808cac13166f77817f6896
literature/moskowicz-2018-variation-on-magnus-v2.pdf
  4790578517ab09c7b36ce408271489c21fd8b1a6b2a64ee0dd5cb643236227e9
```

Normalized worktree-addition patch SHA-256: `8e0cda0c267442a3036d719342a00e2b522c2094bf061e0da672a0381940a502`

To recompute, hash the binary no-index patch from `/dev/null` to this file
after replacing its Git `index` header by `index <normalized>` and replacing
the digest value above with `<self>`.
