# Independent Luna review: D0 two-layer critical algebra

20 September 2026. **PASS WITH SCOPE.** This is an independent audit of
`01-two-layer-critical-algebra.md` and its directly named source-free decoder
dependency. It does not edit `PLAN.md`, the proof graph, or the route ledger,
and it does not promote a Poisson or JC2 conclusion.

## Frozen inputs

```text
HEAD = origin/main = 1cf68a48dfe6f7d2c3a504630993811192ee238e
```

| input | SHA-256 |
|---|---|
| `01-two-layer-critical-algebra.md` | `d41beb8a191f20aded136b50f5756bfc48ee2e1e728e5371c7fc36a1976dc5af` |
| `r14/c0-terminal-contract/review-late-constructors.md` | `35a7f5bef0df8a9331be682414a506d59e535a3b58ef27480d5a6b4c27e5df83` |

No checker is supplied in the D0 directory. I independently replayed the
finite identities in an exact SymPy calculation:

```text
decoder identities/Jacobians for n=2..6: PASS
sample Lambda degree/coprimality: PASS
endpoint primitive (15): PASS
source lift for n=2: PASS
```

The replay is an oracle for the displayed polynomial identities only; the
general critical-algebra proof below is the mathematical review, not a claim
that a finite script proves the quantified theorem.

## Reviewed theorem

Let

```text
B_n = C[q,w,r]/(q^n r-w(w-1)),       n>=2,
{q,w}=q^n, {q,r}=2w-1, {w,r}=n*r*q^(n-1).
```

For `a,b>=1`, nonzero `H,K in C[w]`, and
`T=w(w-1)` with `T^ceil(a/n) | H`, the element

```text
F = gamma + q^(-a) H(w) + q^b K(w)
```

is polynomial in `B_n`. If `s` is the number of distinct roots of `HK`, then
`s>=2` because `T` divides `H`, and `F` has a nonempty critical scheme on
`qHK != 0` of length `(a+b)(s-1)`. Consequently no `G in B_n` can satisfy
`{F,G}=kappa` for `kappa != 0`.

## Algebra audit

The membership statement is exact. With `m=ceil(a/n)` and `H=T^m h`,

```text
q^(-a)H = q^(nm-a) r^m h(w),
```

so no localization or denominator-clearing hypothesis is hidden. On
`qHK != 0`, direct differentiation gives

```text
q^(a+1) F_q = -aH + b q^(a+b) K,
q^a F_w       = H' + q^(a+b) K'.
```

Writing `H=h0 prod_i (w-z_i)^h_i` and
`K=k0 prod_i (w-z_i)^k_i`, with all common/repeated roots retained, define

```text
Lambda = A*(b H'/H + a K'/K),
A = prod_i (w-z_i).
```

Then

```text
Lambda = sum_i (b*h_i+a*k_i) prod_(j!=i)(w-z_j).
```

Every coefficient `b*h_i+a*k_i` is positive, so `Lambda` has degree `s-1`,
is nonconstant, and
`Lambda(z_i) != 0`. Thus `gcd(Lambda,HK)=1`, without a simple-root or
genericity assumption. Eliminating `q^(a+b)` from the two critical equations
gives precisely `Lambda=0`; conversely the two displayed equations recover
the critical ideal. Since `HK` is a unit modulo `Lambda` and the constant term
of the monic `q`-polynomial is a unit, `q` is also a unit. Therefore

```text
Ccrit = (C[w]/(Lambda))[q]/(q^(a+b)-aH/(bK))
```

is free of rank `a+b` over a length `s-1` algebra. The claimed length and the
existence of a geometric critical point follow in characteristic zero. The
argument correctly allows repeated roots of `H`, `K`, and `Lambda`; the
`q`-polynomial is separable because `q` is a unit.

At such a point, `q` and `w` are local coordinates on the surface and
`dF=0`. Hence `{F,G}=0` there for every `G`, which rules out a nonzero
constant bracket. This is stronger than a mate-support restriction.

## Original-plane adapter

The directly named decoder review supplies

```text
D=1+x^n y,
q=xD,
w=D^n,
r=sum_(j=1)^n binom(n,j)x^(n(j-1))y^j.
```

The identities `x^n r=D^n-1` and `q^n r=w(w-1)` are polynomial identities,
including at `x=0`. Its Jacobian identities

```text
J(q,w)=n q^n,
J(q,r)=n(2w-1),
J(w,r)=n^2 r q^(n-1)
```

were independently checked for `n=2..6`. For `G in B_n` the source chain rule
gives `J_xy(F(phi_n)/n,G(phi_n))={F,G}(phi_n)`. At a lifted critical point,
however, `dP=0` directly, so `J_xy(P,Q)=0` for every polynomial source `Q`,
whether or not `Q` descends from `B_n`; no bracket with a non-`B_n` element is
being invoked.

For a critical point `(q0,z,T(z)/q0^n)`, choose `D0^n=z` and set

```text
x0=q0/D0,
y0=(D0-1)D0^n/q0^n.
```

Because `z` is neither `0` nor `1`, there are `n` distinct finite lifts and
`J_xy(q,w)=nq^n != 0` at each. Thus `dP=0` for the native polynomial
`P=F(phi_n)/n`, and `J_xy(P,Q)` vanishes at every lift for every polynomial
`Q`. The extension from a surface critical point to the original source is
therefore valid and does not assume a descended mate.

The explicit sample `n=2,a=4,b=3`,
`H=w^2(w-1)^6`, `K=w^5+2` also passes: `s=7`,
`Lambda=44w^6-26w^5+48w-12`, `gcd(Lambda,HK)=1`, and the critical length is
`7*6=42` on the surface and `84` after the two-sheet source lift. The exact
primitive in (15) is correct, but it is irrelevant to the exclusion: critical
points, not failure of endpoint exactness, supply the obstruction.

## Verdict and first unsupported bridge

```text
VERDICT: PASS WITH SCOPE
REVIEWED SCOPE: quantified two-layer theorem on B_n; repeated/common-root
  critical algebra; arbitrary gcd(a,b); native polynomial decoder; source
  critical-point lift; and the displayed endpoint control.
FIRST UNSUPPORTED BRIDGE: an arbitrary minimal RNS or arbitrary polynomial
  Keller coordinate can be represented, after allowed transformations, by
  this B_n decoder with exactly one negative and one positive nonzero-weight
  layer satisfying T^ceil(a/n)|H.
CONDITIONAL SUFFIX: every actual source polynomial produced by this adapter
  is rigorously excluded from having any nonzero constant Jacobian mate,
  including a mate outside B_n. The same conclusion is invariant under a
  Poisson automorphism of B_n.
NON-CLAIMS: no coverage of arbitrary RNS/minimal sources; no proof that all
  source coordinates factor through B_n; no three-layer exclusion; no
  rational-mate exclusion; no removal of A0, B0, C0, E, or JC2.
REOPENING CONDITION: prove a legal source-to-B_n/two-layer normal-form
  adapter (including preservation of the original polynomial source and
  Keller hypotheses), or test the explicitly acknowledged three-layer
  boundary F=q^(-a)H+C+q^bK without reusing Lambda from the two-layer case.
```

No PLAN, graph, or route-ledger file was edited.
