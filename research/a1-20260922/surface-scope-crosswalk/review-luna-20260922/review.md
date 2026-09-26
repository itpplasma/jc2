# Independent Luna proof audit: B2 surface scope and Cassou-Noguès adapter

22 September 2026. This is a fresh audit of the frozen v2 source-scope
packet. It does not promote Lane F, edit `PLAN.md`, the proof graph, the route
ledger, or either frozen input.

## Freeze and verdict

The reviewed base is

```text
5fb673206e91347fda3b56266829a8f804c22e86
```

The exact frozen input identities are:

```text
surface-scope-crosswalk/README.md
c04e97d6afd8762d3f151658519037c10d22b8e6902afb4817fff9384ae5d9a1

cassou-ring-scope/01-primary-adapter-audit.md
5a2efded9d81e1895cccf0cbeccc8e2f133db80cc47dc7207b97e6a960cc46f2

ordered /dev/null addition patch
ecb1d3bce090a3239b83db6d6640b4b44fb9f9e03f1d3580cbd284d141989826
```

The independent exact oracle is
`independent_oracle.py`, SHA-256
`c8b27e7323d75b6ba8e6f68b2fb9956fdd731853a495ebc4f4abcc54cb62e772`.
It runs with Python 3.14.7 and SymPy 1.14.0 and exits 0.

```text
VERDICT: PASS WITH SCOPE
REVIEWED SCOPE: the B2-to-B surface isomorphism and bracket direction;
  transfer of the already reviewed B2 exclusions and the constant-pencil
  corollary; direct n=2 coframe, primitive, two-chart and closed-complement
  calculations; Cassou-Noguès Theorems 1--2 as a restricted chart-ring
  adapter, including signs, k=0, zero coefficients, and the q=2,e=1 control;
  and the stated bounded literature guards.
FIRST BAD BRIDGE: none
EVIDENCE: primary Cassou-Noguès pp. 22--23 and direct exact calculations in
  the independent oracle; exact source-scoped reviews cited below; the
  two-page Basel program and the accessible Peretz publisher preview.
REPLACEMENT ARGUMENT: none
CONDITIONAL SUFFIX THAT SURVIVES: all displayed B2 exclusions retain their
  old hypotheses after transport; Cassou-Noguès supplies the finite source
  intersection generators for every q=1 chart after the lawful source shear,
  and for the g=q shear subclass at general q. This still needs a separate
  target-ring integrality argument.
UNNECESSARY DEPENDENCIES: no universal source adapter, no equality
  C[A,B]=C[x,y] intersection, no old decoder beyond its stated sufficient
  endpoint, and no literature theorem beyond the bounded reading recorded
  here.
NON-CLAIMS: no arbitrary mixed B2 no-pair theorem, no adapter for every
  Keller source, no new Keller counterexample, no universal retained-pole
  contradiction, and no JC2 result.
REOPENING CONDITION: broaden only after supplying an adapter for the
  remaining q>1,g<q charts or a new all-degree mixed-pair argument; preserve
  the literal divisibility and source-ring hypotheses of each old exclusion.
```

## 1. Surface identification and bracket direction

With `a=-4/27`, the proposed map has inverse

```text
P=q,       v=a*w,       W=a^2*r.
```

The defining equation is transported exactly:

```text
P^2 W-v(v-a) = a^2(q^2 r-w(w-1)).
```

For the current surface, direct source differentiation gives

```text
{P,v}_B=P^2,       {P,W}_B=2v-a,       {v,W}_B=2PW.
```

Substituting `q=P`, `w=v/a`, `r=W/a^2` gives, generator by generator,

```text
{q,w}_old=a{q,w}_B=q^2,
{q,r}_old=a{q,r}_B=2w-1,
{w,r}_old=a{w,r}_B=2qr.
```

The scalar and direction in (1) are therefore correct. Since `a` is a unit,
target rescaling converts any nonzero bracket constant to one. In particular,
if `{F,G}_B=1`, then `{F,G/a}_old=1`; conversely an old pair transports by
the inverse rescaling. The ring isomorphism preserves polynomial supports,
critical loci, and the regular Poisson shears after this harmless constant
scaling. It does not identify the two different plane decoders.

## 2. Transfer of the reviewed exclusions

The exact prior reviews read for this transfer are
`research/general-pq-carry-20260911/r15/c0-terminal-duel/01-review-x1-fixed-q.md`,
`.../03-review-x1-halfspaces-and-jets.md`, and the D0 reviews
`research/frontier-parallel-20260920/D0/02-two-layer-critical-algebra-luna-review.md`
and `.../02-balanced-three-layer-no-mate-luna-review.md`. Their recorded
scopes, rather than their file names or summary labels, control the transfer.

The fixed-coordinate review proves, for `n>=1`, that no polynomial `G` in
`B_n` has `{q,G}=1`. Its reduction for a nonconstant `f(q)` handles the
linear case by a scalar and the higher-degree case at a root of `f'`; hence
the packet's `f(q)`/fixed-`P` entry is within the reviewed scope.

The halfspace review is an all-degree theorem for the old weight vector
`(1,0,-2)`, with an unrestricted polynomial mate and no equivariance
assumption. It is invariant under the bracket scalar and coordinate
isomorphism. Its shear statement transfers as a statement about images of
the listed class; it does not classify all mixed coordinates.

The affine-r row transfers only with its constant nonzero coefficient `A`.
The two-layer and balanced-three-layer entries retain their literal
hypotheses, including `alpha,beta>=1`, nonzero profiles, and
`[w(w-1)]^ceil(alpha/2) | H`. The arbitrary middle `C(w)` is allowed only
in the balanced theorem with those same negative-layer hypotheses. No
arbitrary two-sign three-layer statement is being imported.

For the constant-pencil consequence, if `{F,G}=1` and `(b,c)!=(0,0)`,
choose `d,e` with `be-cd=1`. Then

```text
{bF+cG,dF+eG}=1.
```

Algebraic independence means `bF+cG` is nonconstant. Applying the reviewed
halfspace theorem to every nonzero pencil member forces both strict weight
signs. Applying the reviewed two-layer theorem to a profile with exactly
two nonzero signed layers, and the reviewed balanced theorem when a
weight-zero layer is present, forces at least three distinct nonzero weights.
This is a necessary condition on every pencil member, not a reduction of an
arbitrary pencil to the balanced family. Zero coefficients in the middle
layer do not evade the cited theorem; dropping the divisibility hypothesis
would broaden the result and is not allowed.

The finite-support searches and the author-level monomial-r and
separated-potential notes remain exactly at their recorded scopes. The
crosswalk correctly does not promote them to an unbounded exclusion.

## 3. Independent n=2 coframe and chart calculation

On `B_2`, set

```text
omega=dq wedge dw/q^2,
eta=(2w-1)dr-4r dw.
```

Using `q^2r=w(w-1)`,

```text
(2w-1)^2-4q^2r=1,
dq wedge eta=omega,
d eta=6 dw wedge dr=12qr omega.
```

For

```text
alpha=q*d(r(2w-1))-6w*d(qr),
```

direct exterior differentiation and the defining relation give
`d alpha=omega`. The oracle computes these identities in the ambient
polynomial ring and reduces only by the displayed hypersurface relation.
Thus `(dq,eta)` is a regular basis of the differential module and `omega` is
exact. This checks the formulas independently of the older coframe note.

The two actual affine charts are also direct. Put `t=q^2`,
`sigma=2e-1`, and

```text
w=e+t*v_e,
r=sigma*v_e+t*v_e^2,       e=0,1.
```

Each satisfies the surface equation, and direct pullback gives

```text
eta=dv_e-2q*(3*sigma*v_e^2+2t*v_e^3)dq.
```

On the overlap, `v_1=v_0-q^(-2)`. If `eta+a*dq` were closed, then on each
chart

```text
a_e=2q*(3*sigma*v_e^2+2t*v_e^3)+h_e(q),   h_e in C[q].
```

Substitution of the transition changes the particular terms by
`2q^(-3)`. No difference of two polynomials in `q` equals this Laurent
monomial. Hence this particular exact row `dq` has no global closed regular
complement. The calculation is a chart gluing statement; it does not imply
that an arbitrary exact row `dF` lacks a polynomial mate. Likewise, a free
module or vanishing class `[omega]` alone cannot exclude a bracket-one pair.

## 4. Cassou-Noguès Theorems 1--2 and the restricted adapter

I read the primary IMPAN PDF, printed pp. 22--23, Theorems 1--2. Its SHA-256
is `646102f0f7b6effa66627000a5f526bbb5f9cb1a71aeb45ec8d15a0b451f43ab`,
matching the frozen note. In the paper's notation the chart is

```text
x=v^(-N),
y=a_1v^N+...+a_(m-1)v^(N(m-1))+v^(Nm-k)w,
```

with `k<N`. Theorem 1 gives the finite generated source intersection using
the successive expressions `y,xy,x^2y-a_1x,...` and `x^h p^r`, with

```text
1<=r<=N, 0<=h<=N-k, (N-k)r-Nh>=0.
```

The exact largest successive expression includes the expected final
`-a_(m-2)x`; the frozen prose uses an ellipsis for this string. Theorem 2
gives the corresponding chart-side generators, including
`v^((N-k)r-Nh)w^r` and the successive affine-linear expressions. No
relations among these generators are asserted.

An unambiguous indexed spelling of that first generator block is

```text
g_j=x^j*y-sum_(i=1)^(j-1) a_i*x^(j-i),   0<=j<m,
```

with empty sums zero. Thus `g_0=y`, `g_1=xy`, and
`g_(m-1)=x^(m-1)y-a_1x^(m-2)-...-a_(m-2)x`; the paper's
`p` is `g_(m-1)-a_(m-1)`. This is exactly the printed Theorem 1 block,
including the `m=2` case.

The constants `a_i` are arbitrary constants. Reading them as possibly zero
is faithful to the primary statement and is needed for the adapter; no
nonvanishing condition appears in either theorem. The paper itself later
uses a `k=0` case, and the displayed theorem/proof has no division by `k`.
Thus the packet's `0<=k<N` reading is valid, including the generator
inequalities at `k=0`.

For the A1 chart, identify `N=q`, `v=u`, and the paper's `w` with `c`:

```text
x=u^(-q),
y=u^(q+e)*(c-beta(u^(-1))),
n=q+e.
```

Matching the tail gives

```text
q*m-k=q+e,
beta(t)=sum_(j=1)^(m-1) b_j*t^(q+e-jq),
a_j=-b_j.
```

Writing `s=ceil(e/q)` yields `m=s+1`, `k=sq-e`, and the allowed positive
beta exponents `{e,e-q,...,e-(s-1)q}`. The sign is forced by the minus sign
in `c-beta`; the oracle checks this substitution and the `k=0` examples.
The support condition is independent of the chart's nonzero interior
coefficient and is not supplied by the general cover construction.

The closest hostile chart has `q=2,e=1,n=3` and
`beta=t+t^4`. Its forced paper parameters are `(N,m,k)=(2,2,1)`, which
admit only the `t` term. A source shear changes beta by
`w^n h(w^q)`, so for this example it changes only odd degrees
`3+2d`; the `t^4` term remains. The existing control and its scoped review
verify this exact limitation. It is a chart control, not a Keller pair or a
full actual-source counterexample.

There is a lawful positive adapter for the stated subclass. Under
`y_new=y+h(x)`,

```text
beta_new(w)=beta(w)-w^n h(w^q).
```

This is a polynomial source automorphism, preserves the literal source ring,
the functions `P,Q`, the target subring `R`, and the same chart variables
`u,c`; the displayed chart pullbacks `A,B` are unchanged after re-expressing
the source functions. For `q=1`, choose `h` to remove every beta term of
degree at least `n`; the remaining support is exactly `1,...,e`, which is
the Cassou support with `m=e+1,k=0`. At general `q`, the same shear removes
only degrees congruent to `n mod q`; it gives the Cassou support precisely
when

```text
gcd(q,{n-j:b_j!=0})=q.
```

This is the deck-action gcd, not `gcd(q,{j})`. The adapter therefore covers
all q=1 charts and the stated `g=q` subclass, but not the remaining separated
charts. It supplies a finite description of
`theta(C[x,y]) intersect C[c,u]`; it does not identify this ring with
`C[A,B]`, produce a monic eliminant over literal `C[A,B]`, or itself trigger
the retained-reciprocal contradiction. The reviewed smooth q=1,e=2 control
with `beta=w` lies in this Cassou support, yet its displayed pair has a
nonconstant Jacobian. Thus the finite source generators alone carry no exact
Keller or target-ring-integrality conclusion.

## 5. Literature depth and scope guards

The downloaded two-page Basel workshop program has SHA-256
`b97a28d832703e66ce874b83de2cf07254ecc28078ffc45b128e05b6f36c47f7`.
The full abstract on its second page says that differential/cohomological
methods do not immediately decide whether
`x^2z=y^2-1` admits an etale morphism to the plane. Under
`x=q,y=2w-1,z=4r`, this is exactly the old B2 equation. The item is a
workshop abstract and schedule, not a theorem or a proof of nonexistence.

The accessible ScienceDirect preview for Peretz, *Etale exoticity of the
Pinchuk surface*, Appl. Math. Lett. 24 (2011), 850--853, displays the
`XZ=Y(Y+1)` surface in Theorem 2.11 and the qualification in Remark 2.10.
That is an exponent-one Pinchuk/Danielewski surface. Several formulas are
omitted in the preview; no statement from it is imported into this packet.
The bounded reading supports only the stated historical overlap and the
warning against treating a title or a surface name as an adapter.

The exact-intersection theorem for the separate rational Keller model is a
useful F consumer, but it remains a model-specific input. It does not make
the transferred support exclusions exhaustive. The remaining F endpoint is
an arbitrary mixed bracket-one pair outside the listed classes.
