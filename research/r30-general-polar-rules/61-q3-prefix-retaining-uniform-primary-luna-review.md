# Luna Max review — q=3 retained-prefix uniform primary order

19 September 2026. **PASS WITH SCOPE.** This independent review audits the
local primary polar-order candidate 60 and its checker. It certifies the
displayed coefficient-family calculation only; it does not promote
`PLAN.md`/`docs/proof-graph.yaml`, prove a source bridge, or make a Keller or
JC2 claim.

## Frozen inputs and hash reconciliation

The frozen base/current main is

```text
0dad57d359e3080a4d06d35262433559f5298ae5
```

The supplied candidate digest was
`c5dadecd9ad59d8eeaca2027a36b8445e4080b82eb60b39e03e21489e21e4cb0`, but the
candidate bytes currently present in the shared worktree hash to

```text
cac7bfceed54785d8ea55622d0e26be26ec0276e8aad9b031bc54735e6d98484
```

The checker matches the supplied freeze exactly:

```text
8a27e6fe825206ca4354fb0ac0e1d7b3102cc16e8743cb041dae5488ce3af2ef
```

For reproducibility, the current candidate and checker `/dev/null` binary
patch digests are respectively

```text
90517c8a1b70f2f6c90836105dcca55a23270cdb9aa325e2e6a372acee0596eb
8cb33e64d32755ca9c52d44b056992299ddaf4ea02293b2d76b5463a519ddd32
```

The candidate/checker are untracked and self-contained; current main equals
the declared base, so there is no base-to-main drift. I found no mathematical
or checker change associated with the stale candidate digest and used the
current candidate bytes for this review. This is a metadata reconciliation,
not a substantive repair.

## Exact family and weighted chart

The checker independently reconstructs the five coefficient bands `A` through
`E` displayed in note 60, then forms
`P=x^4 A+x^3 B+x^2 C+x D+E`. It verifies exactly:

```text
deg_x(P)=4, deg_y(P)=6, total degree(P)=10,
[x^4 y^6]P=1.
```

Thus lower-parameter specializations cannot drop the degree in the chosen
homogeneous chart. With

```text
Phi(sigma,X)=sigma^10 P(X/sigma,1/sigma),
F=Phi_X,
G=10*Phi-sigma*Phi_sigma-X*Phi_X,
```

the checker obtains `deg_X F=3` and `deg_X G=4`. Their leading coefficients
at `sigma=0` are the fixed nonzero values `4` and `6`; no lower-band degree
split is needed. Under `sigma=t^2`, `X=t^3 U`, exact division gives

```text
F=t^9 f(t,U),  G=t^12 g(t,U),
f(0,U)=4*U*(U-1)*(U+1),
g(0,U)=2*(U-1)*(U+1)*(3*U^2-2).
```

The three roots `U=0,+1,-1` are simple. An independent symbolic extraction
of every coefficient through `t^9` agrees with note 60: the `t^1` rows vanish,
the displayed `a5,beta,gamma,delta,a4,a3,c2,b2,a2,c1,b1,d0` rows match, and
`a0,a1,b0,c0` do not enter before the claimed residual. The divisions by
`t^9` and `t^12` therefore produce the intended polynomial weighted rows,
not a Laurent artifact.

## Three Hensel branches

Using the candidate's exact `N6,N7,N8,N9`, the two lifted branches are

```text
U_+ =  1 + beta*t^3/2 + gamma*t^4/2 + delta*t^5/2
          -N6*t^6/8 -N7*t^7/4 -N8*t^8/8 -N9*t^9/8 + O(t^10),
U_- = -1 + beta*t^3/2 - gamma*t^4/2 + delta*t^5/2
          +N6*t^6/8 -N7*t^7/4 +N8*t^8/8 -N9*t^9/8 + O(t^10).
```

Exact substitution gives `f=0` through `t^9`, and gives all zero `g`
coefficients through `t^8`, followed by

```text
g(t,U_+(t)) = -lambda*t^9/2 + O(t^10),
g(t,U_-(t)) = +lambda*t^9/2 + O(t^10),
lambda=d0+b1+beta*c2+2*beta*a3-beta^3-2*gamma*delta.
```

The third lift exists at `U=0` because `f_U(0,0)=-4` is a unit, and
`g(t,U_0(t))=4+O(t)` is a unit. Hence no earlier branch term is being
silently omitted, and the two signs of the first nonzero `lambda` term are
correct.

## Resultant and scaling audit

With the unit leading coefficient of `f` and the three formal roots,

```text
Res_U(f,g)=-256*lambda^2*t^18+O(t^19).
```

For degrees `(3,4)`, the variable scaling and the row factors give

```text
Res_U(F(t^2,t^3 U),G(t^2,t^3 U)) = t^36 Res_X(F(t^2,X),G(t^2,X)),
Res_U(F(t^2,t^3 U),G(t^2,t^3 U)) = t^72 Res_U(f,g).
```

Therefore

```text
Res_X(F,G)|_(sigma=t^2)
  = t^36 Res_U(f,g)
  = -256*lambda^2*t^54 + higher terms.
```

Since `Res_X(F,G)` is a polynomial in `sigma`, its substitution contains
only even powers of `t`; the leading term is consequently
`-256*lambda^2*sigma^27`. Thus every displayed-family specialization with
`lambda!=0` has local primary order exactly 27 and no common component through
the primary point. The order is local at `[0:1:0]` in the `Y=1` chart; it is
not a global proper-intersection statement.

## Boundary controls

The checker verifies the load-bearing boundaries exactly:

* At `lambda=0`, the specified member has
  `Res=4096*sigma^30*(2*sigma^6-1)^2`, so its primary order is 30, not 27.
  The nonzero-lambda hypothesis is essential.
* A `lambda=1` member has `gcd(P_x,P_y)=y^2` and a nonzero primary resultant
  of order 27, while the opposite chart detects the global common component.
  This demonstrates why the result must remain local and why global polar
  properness is a separate hypothesis.

The checker replay itself returned:

```text
PASS q=3 uniform primary-order candidate
symbolic +/- branch residuals: -lambda/2, +lambda/2 at t^9
sample primary resultant coefficient: -256*lambda^2
lambda=0 control order: 30
common-component control: opposite chart only; primary order 27
fresh independent Luna review: REQUIRED
```

## Verdict and first unsupported implication

```text
VERDICT: PASS WITH SCOPE
REVIEWED SCOPE: characteristic-zero exact family reconstruction, support and
  degree controls, weighted divisibility, all three formal Hensel branches,
  the +/- lambda residuals, resultant scaling, and the local order-27 claim
  for every displayed-family specialization with lambda!=0.
FIRST UNSUPPORTED BRIDGE: identifying this retained-prefix coefficient family
  and chart with every q=3 RNS/Keller source, including omitted passports,
  collisions, and source/normalization transport. This is not proved here.
SECONDARY OPEN BOUNDARY: extending local order 27 to a global polar budget
  requires excluding common components away from the primary point and other
  global degree/properness failures.
SCOPED REPAIR: metadata only—the supplied candidate hash was stale; current
  bytes are frozen above. No checker or mathematical repair was needed.
CONDITIONAL SUFFIX: a future source bridge may consume the local 27 order
  after separately proving family coverage, lambda!=0, and global properness.
NON-CLAIMS: no uniform result outside this family, no global order-27 budget,
  no source-to-chart theorem, no Keller mate, no q=3 theorem, and no JC2
  conclusion.
```

No `PLAN.md` or `docs/proof-graph.yaml` edit was made.
