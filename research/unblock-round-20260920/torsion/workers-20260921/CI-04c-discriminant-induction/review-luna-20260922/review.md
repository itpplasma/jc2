# Fresh Luna audit of CI-04c

22 September 2026. This is an independent review only. It edits no author
file, `PLAN.md`, graph, ledger, or existing review; it makes no promotion,
commit, push, full-gate claim, or Lean claim.

## Frozen candidate

The handoff requested the four author additions at base
`84f723efcc328809461cc15d68ddd2a7e3c7a6a7` and gave the following exact
addition-patch SHA256 (the four `git diff --no-index --binary /dev/null PATH`
outputs concatenated in the stated order):

```text
388911efb0cac896643841ece02ec1d3ffcb9fd4a1ef036d876180b721c932d8
```

The author packet was concurrently integrated while this review was in
progress, at commit
`92613dd3348570447f754c31dd2de2d402e4a108`. The four-file patch digest was
recomputed after integration and is unchanged. The four file SHA256 values
are:

```text
6791711644a0edd0ba2520e95a328b438a4e89770587b759c7b6342db62fbdea  01-frontier.md
e7a1860af8ee98e975739ed83e4e9344801dad4e33bcb165180d4ef94e869c35  02-result.md
ce04783d2d95b6a22a648c2f695f8bbe7d59a1a4e424230c7ceca47722ee390e  build_counterconfiguration.py
53aa439399c78bef2f135d5c05ff554b602dab2d12a35b54871a062c406c404d  verify_counterconfiguration.py
```

The corrected CI-04b packet and its two existing reviews were read at their
handoff pins: `02-result.md` blob
`4e57d1091d8a1a109d75d3c829b1e68423697d82`, independent review blob
`c16ae4ed68124936985acd4ad23651c97b1a718d`, and repair follow-up blob
`9616a840c8f8d2310f3576bd5557f13157bc5d4a`. The corrected Chau input is
therefore `max(b_p,b_q)>=2`; this fixture has `b_p=b_q=8` and is in the
stronger both-large subcase.

## Verdict

**VERDICT: PASS at the claimed numerical scope.** The closed 140-vertex
certificate is an exact counterconfiguration to the CI-04b implication

```text
reduced CI-04b skeleton + all displayed numerical conditions
    => |disc(<A,B_Q)^perp| != mu^2.
```

It does not construct a Keller pair, a simultaneous polynomial pencil, or
even a pair of functions on the open plane. Thus no unrestricted JC2
conclusion follows.

### Reviewed scope

The review covers the complete integer table and its edge tree in
`02-result.md`, all corrected CI-04b numerical conditions, the claimed
boundary blowup/blowdown construction, the orthogonal discriminant, and the
author's distinction between that numerical object and an actual source.
The independent checker is
`review-luna-20260922/independent_oracle.py`; it imports neither author
script nor CI-04b's search.

### First bad bridge

None occurs inside the stated numerical counterconfiguration: the main
certificate passes every requested condition. The first *failed universal
bridge* is exactly the old CI-04b implication from those conditions to
nonunimodularity. The fixture has `mu=16`, `det(L)=-1`, and therefore
`disc(<A,B_Q>^perp)=mu^2`.

The next bridge, from a numerical weighted boundary to simultaneous
polynomial functions with constant nonzero Jacobian, is absent. The author
packet correctly makes no such claim; it remains an open source-faithful
adapter rather than a defect in this certificate.

## Independent exact reconstruction

I entered the displayed central paths and repeated branch tables directly in
a fresh standard-library Python checker. With `M` the intersection matrix,
`A=(m_E)`, `B_Q=(n_E)`, and `K=(lambda_E-1)`, the checker multiplies every
row over the integers and performs symmetric congruence elimination over
`Q` for inertia and discriminants. It also constructs the integral basis

```text
corners and VF;
P-section differences E_i-E_1;
Q-section differences E'_k-E'_1;
D-vector E_j-m_c E_1-n_c E'_1.
```

The command was:

```text
python3 research/unblock-round-20260920/torsion/workers-20260921/CI-04c-discriminant-induction/review-luna-20260922/independent_oracle.py
```

It exited zero (`25.1 s` on this checkout), with `FAILS 0 []`.

### Roles, tree, fibre and section rows

The exact counts are

```text
r=140, edges=139;
C=122, Ps=8, Qs=8, Dd=1, VF=1;
mu=16.
```

The graph is connected with `r-1` edges. Every corner has `m,n>0`; each
P-section has `(m,n)=(0,2)`, each Q-section `(2,0)`, and the D/VF vertices
have `(0,0)`. All sections are disjoint leaves attached to corners. The D
vertex has one corner attachment and one VF neighbour; the VF subgraph has
only D/VF adjacencies.

Direct row multiplication gives, for every vertex,

```text
M A = 1 on Ps, 9 on v14, and 0 otherwise;
M B_Q = 1 on Qs, 9 on v14, and 0 otherwise.
```

Consequently

```text
A^2=B_Q^2=0,  A.B_Q=16,
sum_P n_i = 8*2 = 16,  sum_Q n'_k = 8*2 = 16.
```

The section reduction is exact: every P attachment corner has `m=1` and
section weight `-1=-n_c/n_i`; every Q attachment corner has `n=1` and
section weight `-1=-m_c/n'_k`. The corrected max pole-count condition and
the stronger both-large condition both pass (`8,8`).

### Adjunction, ramification, resonance and budget

For all 140 vertices,

```text
M K = (-2-w_E)_E.
```

With `r_E=lambda_E-1+2m_E+2n_E`, the fresh checker finds effective
ramification and the required role labels:

```text
Ps: r_E=n_i-1=1;       Qs: r_E=n'_k-1=1;
v14 (Dd): lambda=5, r_E=lambda-1=4, hence e=5;
v12 (VF): w=-3, lambda=2, r_E=1.
```

All corners satisfy `rho=lambda+m+n>=0`, and every section attachment has
the forced `rho=0`. The strict missing-sheet budget is exact:
`1 <= e=5 <= mu-1=15`. There is one D attachment, at `v13` with
`(m,n)=(9,9)`, so the common D slope condition is satisfied (`9:9`).
The checker multiplies the per-corner star identity at all 122 corners and
the summed identity; both pass.

The VF contract also passes: there is one negative-definite one-vertex
cluster `[-3]`, attached to the D vertex, with determinant `-3`, so it is
not a smooth-point blowup fibre that could simply be contracted away.

### Genus and global lattice data

The exact global metrics are

```text
K.A = K.B_Q = 12,       g=g'=7;
K^2 = -130 = 10-140;
signature(M) = (1,139,0),
det(M) = -1.
```

The corner form is negative definite (determinant `67108864`) and the VF
form is negative definite. The 138 displayed complement vectors are
integral, orthogonal to both `A` and `B_Q`, and have

```text
signature(<A,B_Q>^perp) = (0,138,0),
disc(<A,B_Q>^perp) = 256 = 16^2.
```

The determinant identity is independently recovered as

```text
det(M) = -disc(<A,B_Q>^perp)/mu^2 = -256/256 = -1.
```

### Boundary operation audit

The fresh checker separately replays the operation ledger, starting with the
line at infinity of `P^2` (`w=1`, `lambda=-2`). Its rules are the standard
boundary blowup rules: a smooth-point blowup creates a `(-1)` vertex and
raises its lambda by one; a node blowup creates a `(-1)` vertex with lambda
the sum of the two parent lambdas and lowers both parent weights. The two
blowdowns are checked explicitly:

```text
v1: (-1), neighbours (v2,v9);
v9: (-1), neighbours (v10,v2) after the first contraction.
```

Each has valency two and its neighbours were not already adjacent, so each
is the inverse of an SNC node blowup. The replay has 141 legal boundary
blowups and 2 legal boundary blowdowns, and its final vertex names, edges,
self-intersections, and lambda labels agree exactly with the closed 140-row
certificate. Since every modification is supported on the boundary, the
open complement remains `A^2`; this establishes smooth-SNC compactification
realizability of the weighted graph.

This is only a surface construction. The integer vectors `A` and `B_Q` are
effective numerical divisors with the displayed intersection rows, but the
packet supplies no linearly equivalent fibres, base-point-free pencils,
regular functions on `A^2`, simultaneous morphism to `P^1 x P^1`, or
constant-Jacobian map. In particular, a smooth boundary tree and two
isotropic lattice vectors do not imply the existence of polynomial `P,Q`.

## Controls

The same checker includes independent controls:

* The automorphism M1 (`mu=1`, five vertices) passes all generic checks,
  including the determinant formula; its determinant is `+1`, so the
  sign-specific `det=-1` assertion is intentionally restricted to the
  140-vertex fixture.
* The prior `mu=3` local survivor fails exactly the two expected global
  conditions: unimodularity and `K^2=10-r`; its complement formula still
  passes with discriminant `27=-det(M)*3^2`.
* Four deliberate mutations are rejected by named checks: changing the D
  lambda rejects adjunction; changing `p0_2.n` rejects the fibre/section
  rows; changing the VF weight rejects adjunction and the VF contract; and
  changing `v14.w` rejects unimodularity.

The author verifier was also run as a non-independent consistency check and
exited zero with its recorded metrics (`det=-1`, `K^2=-130`,
`K.A=K.B_Q=12`, complement discriminant `256`). The independent checker was
compiled with `python3 -m py_compile` and then executed from the repository
root.

## Earlier oracle failure and correction

The first run of this fresh checker did not indicate a mathematical failure.
It had two implementation mistakes: (i) the complement Gram routine treated
name-keyed sparse dictionaries as integer-indexed vectors, so it raised a
`KeyError` before testing the complement; and (ii) generic controls were
incorrectly required to have the fixture's sign `det=-1` and positive
discriminant `+mu^2`, which M1 cannot satisfy (`det=+1`, discriminant `-1`).
After converting the basis to dense vectors and separating the generic
identities `|det|=1` and `disc=-det*mu^2` from the fixture-specific signs,
the main complement checks pass, M1 is all-pass, and the `mu=3` negative
control has exactly its expected two failures. No author data or condition
was changed to obtain this result.

## Conditional suffix and non-claims

The CI-04b skeleton, identities, VF reduction, and finite enumeration remain
valid at their reviewed scopes. CI-04c refutes only their proposed universal
*numerical* discriminant obstruction. It does not provide an actual source
adapter, and it neither proves nor disproves existence of a Keller pair with
this boundary data. The unrestricted JC2 target remains open.

```text
REOPENING CONDITION: supply a source-faithful obstruction to simultaneous
polynomial pencils/Keller data, or an independent geometric realization of
the labelled A,B_Q classes with constant Jacobian; a larger abstract search
alone cannot restore the refuted implication.
```
