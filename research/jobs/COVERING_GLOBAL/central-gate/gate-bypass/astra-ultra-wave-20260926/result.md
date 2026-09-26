# Central-gate bypass: complete-stratum divisibility

26 September 2026. Worker 4, `COVERING_ROW8C_GATE`.
**AUTHOR-PROOF / SCOPED NO-GO; independent Luna review required.**
No graph, consumer, or ancestor is promoted.

## Frontier and scope

Base read: `ae342cd1c6d02eea13f75dfa98ca61000ad1a6f3`.
Historical sources are pinned at
`c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`.
The actual source is always
`R=C[P,Q] subset S=C[x,y]`, `X=Spec(S)`, with finite normalization
`pi:Y=Spec(A)->Spec(R)` and the complete missing divisor `M=Y\X`.
The target support is the complete reduced `D=pi(M)`.

The task is a condition sufficient for both historical gate consumers,
R6 depth and sole-active R7, without proving all local central fibre
orders equal one. The frozen FA/12 record calls the gate necessary but
not sufficient for its R7 route; the R6 depth consumer has an additional
open subtree inequality. Thus merely proving the historical gate would
not prove either full residual exclusion.

The first tested bridge is local free prime-order symmetry -> a common
global marked symmetry. The second is common-prime divisibility of the
generic sheet counts -> divisibility of the complete source Euler sum.
Both fail exactly. A repaired full-stratum criterion directly excludes
an actual source, bypassing both routes if established there.

## 1. The first attempted bypass: synchronize local prime symmetries

Suppose local piece actions have a common prime divisor `p` in their
fibre orders. Extracting order-`p` powers does not make those actions
agree in the unchanged connector frame. Nor does an acyclic adjacency
graph make their restrictions agree.

The smallest connected permutation control is degree three:

```
Omega={1,2,3}; G1=<a>, a=(12); G2=<b>, b=(23).
```

Each displayed fibre is central in its own cyclic piece image; each has
order two and a two-sheet active orbit. Their union generates transitive
`S3`, whose centralizer on these three sheets is trivial. In particular,
no nontrivial global deck permutation restricts to both. This is a
two-vertex/one-edge group diagram, so a tree alone gives no remedy.
This is an abstract falsifier, not a JSJ realization or Keller source.
Degree two cannot give this failure: there is only one nonidentity
permutation, and every transitive group on two letters has that element
in its centralizer. The degree-three falsifier is minimal in this precise
permutation model.

**Repair.** On an actual open cover of the complete target complement,
take actual deck maps of the restricted cover. Require their restrictions
to agree on every overlap in the supplied source connector frame, and
require the glued map to preserve every actual retained prime marking.
The maps then glue to a global deck map, extend to the finite normalizer,
and preserve `X`. A nonidentity order-`p` map acts freely on `X`, since
`F` is locally invertible. Hence `p` divides `chi(X)=1`, impossible.
This is the global marked-symmetry suffix also proved in the sibling
`one-orbit` packet; no independent novelty is claimed for that suffix.
No group generation is inferred from normal generation or from a tree.

The repaired hypothesis still needs one actual compatible map. Merely
conjugating each local action to a preferred cycle type would replace
the supplied connector and is not a repair.

## 2. A weaker replacement: independent actions on complete strata

Fix one common sheet set and its actual connector frame. Write
`D_i^o=D_i\Sing(D)`, `d_i=|R_i|`, and for every `q in Sing(D)` put

```
T_q = Fix(rho(G_q)) intersect intersection_b g_b(R_i(b)),
n_q = |T_q|.
```

Here `b` runs over **all** analytic branches at `q`; the transports
`g_b` and the retained subsets are the actual ones. Fixed meridian
sheets which belong to missing index-one primes are not retained.
The complete source Euler identity is

```
1 = mu*chi(A2\D) + sum_i d_i*chi(D_i^o) + sum_q n_q.       (E)
```

**Complete-stratum divisibility criterion.** An actual plane Keller
source cannot satisfy, for any prime `p`,

```
p | mu,     p | d_i for every i,     p | n_q for every q.  (C_p)
```

Proof: every summand of (E) is then divisible by `p`. QED.
An even weaker version only requires divisibility of the weighted terms
`mu*chi(A2\D)` and `d_i*chi(D_i^o)`, together with the `n_q`.
There is no assigned Euler characteristic for either side of a JSJ torus.

It is enough for each of the finite sets `Omega`, `R_i`, and `T_q`
independently to admit a fixed-point-free `C_p` action. These actions
need not be restrictions of one global symmetry, need not agree with
one another, and need not arise from powers of every historical fibre.
This is therefore a genuinely different sufficient exclusion condition
from globally gluing the local fibre maps. It makes no assertion that
the local central orders equal one.

**Conditional application to both consumers.** If every hypothetical
source in the precise R6 depth domain, or in the precise sole-active R7
domain, has a prime `p` satisfying `(C_p)` for its own complete support,
that domain is excluded directly. This bypasses its historical central
gate and the subsequent consumer. This packet proves the criterion,
not that either source domain supplies its hypotheses.

**Forced defect.** If only the generic conditions `p|mu` and `p|d_i`
are known for an actual source, then

```
sum_q n_q = 1 mod p.
```

Consequently at least one actual singular stratum has `p` not dividing
`n_q`. A successful producer must rule out this finite retention defect
on the full source; generic local divisibility cannot suffice.

## 3. Second failed variant: generic parity misses branch intersections

The following control was supplied independently by lead 7 while this
worker was constructing a less sharp fourth-power-map control. All its
data belong to one actual affine etale map with target `A2`:

```
F0:Y0=A2_(x,y) -> A2_(u,v),      (u,v)=(x^2,y^2),
X0=(C\{0,1}) x (C\{0,1}),
M0={x=0} union {y=0} union {x=1} union {y=1},
D={u=0} union {v=0} union {u=1} union {v=1}.
```

`Y0` is the finite normalization. The source `X0` is affine and connected;
`J(F0)=4xy` is a unit there, so `F0|X0` is etale. Its generic degree is
four. Moreover `chi(X0)=(1-2)^2=1`. It is **not** the plane source:
its ring has the nonconstant units `x,y,x-1,y-1`, and its Jacobian is
not a constant polynomial on `Y0`.

The actual generic primes, with `(e,f)` equal to normal ramification
index and residue degree, are:

| Target component | Primes in the finite normalizer | Actual status |
|---|---|---|
| `u=0` | `x=0`, `(2,2)` | missing |
| `v=0` | `y=0`, `(2,2)` | missing |
| `u=1` | `x=1`, `(1,2)`; `x=-1`, `(1,2)` | missing; retained |
| `v=1` | `y=1`, `(1,2)`; `y=-1`, `(1,2)` | missing; retained |

Label the four generic sheets by the two square-root signs, using paths
in the positive real quadrant to the inactive intersection. Thus

```
R_(u=1)={(-,+),(-,-)},   R_(v=1)={(+,-),(-,-)}.
```

The full generic monodromy is `C2 x C2`, generated by the separate sign
flips. The `y` flip acts freely and preserves the first retained set;
the `x` flip acts freely and preserves the second. Each is an actual
global deck map of `Y0`, but neither preserves both markings. The
two empty retained sets on the axes are preserved by either action.
This also gives a same-source realization of the repaired first
variant's remaining marking obstruction; it is not a Keller source.

There are exactly four finite singular target points, each with both
transverse analytic branches retained in the record. At `(1,1)` the
local monodromy is trivial and the two retention tests have intersection
`{(-,-)}`. The actual source fibre is the singleton `{(-1,-1)}`.
The other three crossing fibres are empty because one coordinate must
be zero. Thus

```
mu=4,   (d_i)=(0,0,2,2),   (n_q)=(0,0,0,1).
```

Every smooth stratum is an affine line minus its two crossing points,
so `chi(D_i^o)=-1`; `chi(A2\D)=1`. The complete source count is

```
chi(X0)=4-(0+0+2+2)+(0+0+0+1)=1.
```

Omitting the simultaneous branch test would falsely force even Euler
characteristic. The `u=1` and `v=1` missing primes are unramified;
their fixed sheets have not been reclassified as retained.

All four target components have one infinity place. The two vertical
lines meet at `[0:1:0]`, and the two horizontal lines at `[1:0:0]`.
These are two distinct component branches at each infinity point;
including the line at infinity gives three distinct tangents there.
The source missing lines have the corresponding complete pattern.
Each of the six prime divisors above `D` has one infinity place: the
vertical primes `x=0,1,-1` share `[0:1:0]`, and the horizontal primes
`y=0,1,-1` share `[1:0:0]`. Thus the retained prime places are included
as well as all missing ones.
No component, analytic branch, or infinity place has been discarded.

Degree four is smallest for this precise parity failure: when `mu=2`,
each even retained subset is empty or the full sheet set, so their
intersection is even (and with trivial local group there is no further
loss). At degree four two two-element subsets can intersect in one
element. This minimality is for the retained-intersection mechanism
with trivial local monodromy; no minimal Keller counterexample is claimed.

**Substantive repair.** Keep the exact `T_q`, including every branch,
in the divisibility hypothesis. Independent free actions on these
complete retained fibres suffice for `(C_p)`. Independent actions on
the separate branch-retained sets do not. The control has no free
order-two action on its one-point retained fibre, so the repaired
criterion detects its exact failure without demanding a global action.

## 4. Verdict, surviving suffix, and next distinct test

**Result:** two exact scoped no-go results, a complete-stratum exclusion
criterion, and a forced singular-retention defect congruence. The
first no-go rejects matching local orders/cycle types without actual
gluing; the second rejects generic divisibility without complete branch
intersections, even for one connected affine etale source with Euler one.

**First remaining gap:** neither archived consumer supplies a common
prime whose divisibility reaches every complete singular retained set.
R6 has only piece-central fibre actions. Sole-active R7 has a global
central action under its recorded hypotheses, but inactive missing
primes can be exchanged with retained primes. The control realizes that
exchange obstruction on a nonplane source; it does not refute a missing
Keller-specific theorem.

**Surviving conditional suffix:** a synchronized full marked source
action contradicts `chi(X)=1`; more weakly, `(C_p)` does so without
synchronizing actions. For actual sources satisfying the generic
divisibility assumptions, the singular defect sum is `1 mod p`.

**Nonclaims:** no unconditional R6 or R7 exclusion, no Row8c gate proof,
no local `o=1` theorem, no global symmetry produced from JSJ topology,
no per-side plane Euler budget, no chart admission, no ordinary
generation from normal generation, no reduced support substitution,
and no use of the already reviewed separated-two-active or CAP routes.
The control is not admitted to either historical consumer; it refutes
the proposed abstract gluing and generic-Euler implications only.

**Next distinct test:** on one unchanged R6 or R7 source record, identify
one prime `p` from its actual fibre data and compute each `T_q` in the
supplied full connector frame. If generic counts are divisible by `p`,
the calculation must locate a finite defect with total `1 mod p`.
Determine whether the actual local normalizer/retention geometry rules
out that defect; do not enlarge a degree census or substitute a split
chart requiring two ramified primes for a one-cycle source.

## 5. Exact evidence

`certificate.py` independently enumerates the small permutation
centralizers, exact square-map fibres, retained intersections, and the
minimal parity examples. Its source Euler oracle is the product formula
for `X0`, separately compared with the full target stratification.
Positive, negative, and deliberately omitted-branch controls are included.
No finite computation supplies an all-degree source theorem.

`freeze.json` freezes this packet's base, exact source-file hashes, and
the uncommitted candidate patch hash. The archive reads are FA/12's
consumer clauses, the R6 source-torus proof (all sections), the R7
sole-active proof (all sections), and C/31's local retention/Euler proof.
The sibling global-marked-centralizer theorem is an author proof pending
independent review; section 1 restates its short needed suffix rather
than treating it as a promoted source-admission theorem.
