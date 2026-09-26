# Independent Luna Low audit: G11 saturated R4 valuation checkpoint

24 September 2026. Fresh proof audit of the frozen G11 candidate.

## Verdict

**PASS WITH SCOPE** for the stated degree-two, simple-pole-at-infinity
rational cross-ratio stratum, its five-point equations, marked-fibre and
local-order ledger, calibration example, and conditional Euler count. The
calculations are compatible with the reviewed S12/T01 carrier. They provide
neither a realization nor an exclusion of an original-plane source.

**FIRST BAD BRIDGE:** none in the claims made. The first missing bridge for
any source-level conclusion is the explicitly identified original-source
adapter: one birational ruled model for the same polar-normalized coordinate,
with the complete finite, infinitely-near, and infinity valuation/contact
ledger for both actual missing primes, preserving the original open `A2` and
same mate.

## Freeze and reviewed scope

The checkout HEAD is the frozen base `de4c2a107186eeec260021c83740fa3a409a2290`.
G11's candidate SHA-256 is
`d764be751443009ce8d3b7a7c0831e71be6c1ce9351689097117cf6f09852fe9`, and its
specified `/dev/null` patch digest is
`1ee99ffd9366be68847c9a56e1ff415019413293d0a5716a0e28d4b2eb00a1f5`; both
recompute. Every G11 `freeze.json` source hash matches. I also checked all 23
entries in S12's freeze, all six T01 review-freeze entries, and all ten
global-contact-pilot review-freeze entries; there are no mismatches. S12's
and the contact pilot's conclusions below retain their own independently
reviewed scopes; I do not reopen their underlying proofs.

I read the required frontier/plan context, S12 proof, scoped review,
dependencies and freeze, T01 result and review freeze, the global-contact
pilot and review, and `docs/agent/mathematical-contract.md`. The `S12` label
is the named source packet in G11's freeze (it is not a current proof-graph
node ID). G02's separate review is considered only for its generic-coordinate
and missing-adapter scope.

## Audit findings

### 1. Rational ansatz and five-point relation

In the selected T01 degree-two stratum, `lambda(infinity)=infinity` with local
degree one. Its unique partial-fraction form is
`lambda=a*u+b+c/(u-d)`, with `a*c != 0`. If its two zeroes are `r0+,r0-` and
the two one-values are `r1+,r1-`, then

```text
lambda     = a (u-r0+)(u-r0-)/(u-d),
lambda - 1 = a (u-r1+)(u-r1-)/(u-d).
```

Comparing the coefficients of `u` and `1` in the numerators gives
`a(s1-s0)=1` and `d=a(p1-p0)`, where `s_i` and `p_i` are the sum and
product of the corresponding root pair. Therefore the displayed formulas
for `a,d,b,c` in G11 follow. The denominator in `a` and `c` must be nonzero;
these are genuine noncancellation conditions. With the five boundary values
pairwise distinct, the roots are simple and the pole is uncancelled. No
coefficient relation is missing.

T01 supplies the five-occurrence node set `{0,U(xi_1),...,U(xi_4)}` and the
simple finite boundary preimages. The **extra G11 stratum choice** is that
the rational cross-ratio has degree two and local degree one over base
infinity. T01's node budget then leaves exactly five finite balanced fibres;
these must use five distinct node values. Thus the five values are pairwise
distinct, and in particular the four critical values of `U` are distinct
and nonzero. This is a consequence of the stratum plus T01, not a generic
property of every S12 source.

### 2. Incidence types, calibration, and local orders

Among five distinct values, zero is either the simple pole `d`, or one of
the two zeroes of `lambda` or two one-values. Swapping the roots within a
pair changes no type; `lambda -> 1-lambda` exchanges the latter two
possibilities. Hence exactly the two stated incidence types remain up to
the allowed relabelings. These are value-incidence types only; they do not
assign source components or prove a passport.

For `U=z^5-5z`, `U'=5(z^4-1)` has the four simple roots `1,-1,i,-i`, whose
values are `-4,4,-4i,4i`. The displayed lambda has `a=(-1+i)/16`,
`b=1/2`, `c=-1-i`, `d=0`; its zeroes are `4,4i` and its one-values are
`-4,-4i`. It has exactly the five required boundary values. This verifies
the cross-ratio/critical-value incidence, not the same mate, the two residue
embeddings, or a source.

At finite `d`, `1/lambda` has order one; at each `r0`, `lambda` has order
one; at each `r1`, `lambda-1` has order one. At base infinity, writing
`s=1/u` gives `lambda=a/s+b+c*s+O(s^2)`, so `1/lambda` has order one.
The two ordinary ramification points of the degree-two map are
`d +/- sqrt(c/a)` and are not boundary preimages; they are smooth fibres,
not additional nodes. The five node occurrences instead lie on the actual
primes: `E` at `w=0`, with `ord_w(u)=4`, and `E'` at the four simple critical
points `xi_j`, with `ord_(z-xi_j)(u-U(xi_j))=2`. The reviewed immersion gives
order one for `v-V(xi_j)` there. At infinity, polynomial degrees give
`ord(1/u)=4` on `E` and `5` on `E'`, hence orders four and five for
`1/lambda`. These are valuations of the stated functions on the prime
normalizations, not a valuation table for the ruled surface coordinate `t`.

### 3. Stable marked fibres and what is not supplied

T01's stable four-mark model gives the three pairings: over `lambda=0`,
`{P1,P4}/{P2,P3}`; over `lambda=1`, `{P2,P4}/{P1,P3}`; over
`lambda=infinity`, `{P3,P4}/{P1,P2}`. Allocating the unchanged mate pole
orders gives exactly the component sums in G11, each pair positive and the
two sums totaling eleven. The five distinct boundary values use all five
node occurrences in distinct fibres, so there are exactly five finite
balanced nodal fibres in this selected stratum. This does **not** specify
which component contains each point of `E` or `E'`, and T01 explicitly leaves
that allocation open. It also does not give a common birational contact
model or its blow-up centers.

The simple orders above follow from T01's balanced-node smoothing calculation
and the specified base-infinity behavior. They should not be promoted to
orders of `alpha,beta,N,A,B` at those points: S12/T01 do not bound those
orders or the coefficient degrees over infinity. G11 correctly leaves this
as the gap.

### 4. Euler characteristic

The generic completed fibre is `P1`; removing four polar points and the
degree-four and degree-five actual missing divisors removes 13 geometric
points, so its open-fibre compactly-supported Euler characteristic is
`2-13=-11`. In each of the five distinct node fibres, the completed nodal
two-component curve has Euler characteristic three. At `u=0`, the removed
sets are four poles, one point of `E`, and five simple points of `E'`, hence
the open fibre has `3-10=-7`. At each of the four distinct critical values,
there are four poles, four points of `E`, and four distinct underlying
points of `E'` (one double intersection point and three simple points), so
its open Euler characteristic is `3-12=-9`. Disjointness of the actual
primes and separation from the polar sections make these point counts
additive. Therefore

```text
e_c(A1 minus five values)*(-11) + (-7) + 4*(-9)
= (1-5)*(-11) - 7 - 36 = 1 = e_c(A2).
```

This is a consistency check conditional on the actual-source carrier and the
selected distinct-value stratum. It does not prove that the complement is
`A2` and creates no contradiction.

### 5. Source adapter and relation to G02

The reviewed T01 equations do put both actual residue maps into the **same**
generic `C(u)(t)` and state their field-generation conditions. G02's
independently reviewed result correctly extracts generic birationality on
both prime normalizations from those conditions, while showing that generic
birationality does not automatically preserve the marked open source. Its
review is an adapter diagnosis/control, not a proof that an adapter cannot
exist and not an unreviewed source construction to import here.

The reviewed global-contact formula requires one source-admissible common
ruled model and a complete finite and infinitely-near center ledger, with
infinity contacts and no unrecorded finite intersections. S12/T01 do not
provide these data. In particular, target-branch polynomial maps, generic
resultant nonvanishing, or separate parameterizations cannot replace them.
No step in G11 claims source realization, same-mate completion, a common
birational contact model, or exclusion. The first missing input is exactly
the stated original-source incidence/infinity adapter retaining the original
`A2`, both disjoint actual primes, the four polar sections, and the same mate.

## Conditional suffix and non-claims

The ansatz, five-point coefficient identities, two incidence types, local
projection orders, balanced-fibre pole-pair table, component-degree sums,
five-fibre count, and Euler value one survive at the scope above. The
calibration is a compatibility example only. No pole tuple is excluded; no
same-mate source is completed; no R4-wide or JC2 result follows.

**Reopening condition:** supply and independently review the common
source-derived model with its full finite, infinitely-near, and infinity
incidence/valuation table and proof that its retained open is the original
`A2`. Then use the resulting ledger in an exact same-mate argument.
