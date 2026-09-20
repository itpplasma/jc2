# Luna review: translated coprime nodal family

20 September 2026. Independent proof audit of the all-degree translated-family
mechanism. This is a scoped control, not a universal JC2 review.

## Frozen packet

The checkout was frozen at
`HEAD=7cf23e639dedb5273adde41c59afaa6227d23604`.
The review target was the untracked file
`C/16-general-translated-nori.md`, whose SHA-256 at freeze was
`4e19dd9c8d7432cf896538fbf252e201d38e915126f623723761000a381c83c5` (Git
object ID `e3f2b3197755c9435c76f083d1bf662d80be6627`). The note was unchanged
through the pre-write recheck. C/15 was read as context, not treated as a
frozen authority; the independent oracle below replays the load-bearing finite
intersection controls.

## Verdict and reviewed scope

**VERDICT: PASS (scoped).**

The proof is sound for a proper birational polynomial parametrization over
`C` with `2 <= r < s`, `gcd(r,s)=1`, only ordinary affine self-nodes, and a
finite tuple of distinct vertical translates. The conclusion is conditional
on the imported Nori proposition and reviewed abelian-complement/Keller
consumer. It does not address arbitrary nonproper divisors.

**REVIEWED SCOPE:** the finite pair-equation Bezout count; the branch-pair
interpretation at affine nodes; the shared-infinity Noether argument; the
`s` additional common smooth centers; the self-intersection/genus margin;
generic pair transversality and no-triple conditions; and the full-boundary
Nori application.

**FIRST BAD BRIDGE:** none within that stated scope. The first implication
outside the evidence is the source-to-translated-family adapter for an actual
Keller nonproper divisor, which C/16 explicitly does not claim.

## Independent reconstruction

### Finite intersections and branch multiplicities

For a nonzero shift `a`, put

```text
A(t,u) = (p(t)-p(u))/(t-u)
B_a(t,u) = q(t)-q(u)-a.
```

`A` has total degree `r-1`, `B_a` has total degree `s`, and the diagonal is
excluded by `B_a(t,t)=-a`. Their leading forms at `[T:U:0]` are proportional
to

```text
(T^r-U^r)/(T-U),       T^s-U^s.
```

If `U=0` there is no projective zero; otherwise `T/U` would be a nontrivial
`r`-th root and an `s`-th root of unity. Coprimality rules this out. Thus the
two homogenized equations have no common point at infinity and no common
positive-dimensional component. Bezout gives affine parameter-pair length
`(r-1)s`.

Because the parametrization is proper birational, each normalization branch
is a local analytic parameter at a nodal branch. At an intersection point the
parameter-pair scheme therefore sums local branch-pair intersection lengths.
This is important: a node contributes its two normalization preimages
separately; counting only image points would be wrong. The argument remains
valid for nontransverse shifts with multiplicities. For generic shifts, the
finite lengths are distinct smooth transverse pair nodes.

Projective Bezout gives total intersection `s^2`, so the common infinity
contribution is exactly

```text
I_infty = s^2-(r-1)s = s(s-r+1).
```

### Simultaneous infinity centers

The one-branch resolution against the line at infinity has order pair
`(s-r,s)` and multiplicity sequence `m_j` satisfying

```text
sum(m_j^2) = s(s-r),       sum(m_j) = 2s-r-1.
```

Vertical translations are projective automorphisms fixing the line at
infinity and its common image point, so all branches have this same sequence.
Noether's local formula writes the pair intersection as the sum of products
at common infinitely-near centers. Before separation the two translated
branches have identical multiplicity at every shared center. If they
separated by the end of the individual sequence, their common contribution
would be at most `s(s-r)`, contradicting `I_infty=s(s-r+1)`. Hence every pair
shares the complete individual list, including its terminal boundary
separation center.

After that list, all branches are smooth and transverse to one smooth
boundary component. In local coordinates they are `y=f_i(x)` with
`ord_x(f_i-f_j)=s`. This gives a precise count for the phrase “exactly `s`
additional common smooth centers”: `s-1` blowups reduce pair contact to a
transverse pair, and the final, `s`-th blowup separates that pair node from
the newest boundary exceptional. At the last exceptional the branch points
are distinct because the degree-`s` coefficients are pairwise distinct for
distinct shifts. The center list is therefore one simultaneous list for all
finite `k`, not a pairwise patchwork.

Each component loses `s(s-r)+s` squares, hence

```text
C_i^2 = s^2-[s(s-r)+s] = s(r-1).
```

The affine nodal genus calculation gives
`2 n_i=(r-1)(s-1)`, so the exact Nori margin is

```text
C_i^2-2 n_i = s(r-1)-(r-1)(s-1) = r-1 > 0.
```

The `k=1` case uses the extra `s` centers as permitted smooth boundary
refinements; it has the same valid margin.

### Genericity and no triples

The finite pair bad shifts are algebraic and finite: pair tangencies are
critical values of `q(t)-q(u)` on `A=0`, while node incidences are finite
because the node parameter set and every `p`-fiber are finite. A constant
nonzero value on a component of `A=0` would contradict the no-common-infinity
Bezout count; a constant zero value would contradict birationality.

Pair exclusions alone do not rule out triples. C/16's inductive construction
also excludes a new component through an old pair intersection and an old
component through a new self-node. For any fixed finite `k`, these are finite
conditions at each step. Equivalently, the triple-difference locus in shift
space is a proper algebraic subset: after choosing `t`, the other parameters
lie in finite `p`-fibers. The complement of the finite union of pair and
triple conditions is therefore a nonempty Zariski-open set. For every tuple
whose affine union is already nodal, the same infinity construction applies;
genericity is only needed to establish existence of such tuples.

## Independent exact control

`check_translated_nori_independent.py` is deliberately separate from the
author scripts. It checks monomial pair counts for `(2,3),(2,5),(3,4),(3,5),
(4,5)`, the subtractive infinity identities, and a non-cubic affine-node
branch test using

```text
p(t)=t^3-3t,       q(t)=t^4.
```

Here `t=+sqrt(3),-sqrt(3)` are two branches of the node `(0,9)`, while
`u=0` maps to `(0,0)`. For shift `a=9`, both parameter pairs
`(t,u)=(+sqrt(3),0),(-sqrt(3),0)` lie in the pair scheme and map to the node
`(0,9)` of the translated intersection. Their pair Jacobians are
`+36sqrt(3)` and `-36sqrt(3)`, so each branch-pair length is one; the local
image intersection length is their sum, two. The resultant has degree eight,
matching `(r-1)s`, and the leading forms have no common projective zero.

Replay:

```text
python3 -m py_compile research/frontier-global-20260920/C/check_translated_nori_independent.py
python3 research/frontier-global-20260920/C/check_translated_nori_independent.py
PASS: independent coprime pair counts, no-infinity certificates, quartic node branch-pair multiplicity, and infinity ledgers.
Controls: (2,3), (2,5), (3,4), (3,5), (4,5); quartic shift d=9.
Scope: exact algebra/arithmetic only; no embedded resolution, Nori theorem, finite-cover enumeration, or JC2 conclusion.
```

## Nori interface and limits

After the one global infinity resolution, the full reduced total transform
`E` satisfies `X minus E = A2`; all retained affine pair nodes are transverse
and isolated, all self-singularities are ordinary nodes, and the final branch
points meet smooth boundary components transversely. Nori's componentwise
strict inequalities therefore make the kernel—and, because the base is
simply connected—the full affine complement group abelian. Its standard
abelianization is free on the `k` irreducible-component meridians, giving
`pi_1(A2 minus D)=Z^k`. The reviewed Keller consumer can use this only when
`D` is the complete source nonproper divisor with its required monodromy and
retained-sheet hypotheses.

**CONDITIONAL SUFFIX THAT SURVIVES:** every finite translated tuple in this
coprime nodal class that is affine-nodal has the stated abelian complement;
the generic tuples exist, and the Nori margin is uniform in `k`.

**UNNECESSARY DEPENDENCIES:** no finite cover enumeration is used. The
all-degree arithmetic needs only proper birationality, coprime degrees, the
nodal finite-singularity hypothesis, and the one global center list.

**NON-CLAIMS:** no arbitrary multi-component nonproper set is a translated
family; no assertion covers noncoprime or nonnodal degrees; no source adapter,
Keller completeness, universal C incompatibility, or unrestricted JC2 closure
is proved.

**REOPENING CONDITION:** audit an actual source-labelled divisor separately:
verify that it is a complete translated family, that all affine singularities
and triples satisfy the nodal hypotheses, and that the reviewed abelian
complement/Keller consumer's cover assumptions hold before promotion.
