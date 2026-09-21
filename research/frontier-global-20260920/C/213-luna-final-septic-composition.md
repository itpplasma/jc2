# Final composition audit: the affine (3,7), two-finite-A4 stratum

Date: 2026-09-21.  Independent proof audit; scratch only.

## Frozen inputs

Normal-form packet:
`codex-septic-two-a4-normal-form.md`, SHA-256
`5e15f0c0dfdb42eb460fac2d30340f036877292042ce71abaef35f2a2109d432`.
Its independent review is frozen at
`luna-review-septic-two-a4-normal-form.md`, SHA-256
`584eff4c6f335c513672d6cdd5e44aa229b3b383e0f40acf22992ddf64ef5350`.

Explicit source packet:
`sol-two-a4-septic-source.md`, SHA-256
`ea078a2c253d89b2e2b5aef4ce086390ffa927570d7575b2d399c673551dfac9`.
Its independent review is frozen at
`luna-review-two-a4-septic-source.md`, SHA-256
`99572c3b69b3e8cbe0bee38e95057a1394cbb9e56d6f66cdfad7750715c49ebd`.

The actual-source C201/C202 prerequisites are the canonical packets already
audited at SHA-256 `1894446186b2eb2de07599a12f03140c36812f53e221f84ab314a8a125e409be`
and `ae6dd997fc7d5bbb31089c180ebe8ea44fa075c15ccb6de70f799d93dafb7236`.
The C31/C126 blobs remain the reviewed immutable interfaces at research commit
`ea95f6789564ec3080c00603566768da4533685e`, with SHA-256
`426f1de9af3536a9cdb5ea81b90515ef72b4646d1503dcea19cd3b425bc6e5f0` and
`6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065`.

## Verdict

**PASS at the exact claimed family scope:** an actual polynomial Keller map
cannot have as its complete reduced nonproper support an irreducible affine
curve with a polynomial `(3,7)` parametrization and two distinct finite A4
singularities.  The two ordinary nodes used in the source calculation are
derived for the normalized member; they are not an extra hypothesis on the
initial stratum.

The conclusion is not an arbitrary-nodal, projective-infinity, or unrestricted
JC statement.

## Composition and common target object

Assume `C` is the complete reduced nonproper support of a polynomial Keller
map `F:A2 -> A2`, and that its irreducible affine normalization has a
polynomial parametrization `(p,q)` of degrees `(3,7)` with two distinct finite
unibranch A4 points.  The normal-form adapter uses only affine parameter
relabeling and polynomial target automorphisms.  It sends the same target
curve to

    p=t^3/3-t^2/2,
    q=q0=t^7-49*t^6/18+28*t^5/15.

The parameter change only relabels the normalization.  The target shear has a
polynomial inverse and nonzero constant Jacobian, so postcomposition preserves
the Keller condition, generic degree, and properness/nonproperness pointwise.
Thus the complete support is transported by equality to the explicit member;
it is not replaced by an abstract curve or a selected component.

The alternative printed member satisfies

    qF=q0+(57/2)p^2-2p-2,

so its target shear likewise transports the same complete divisor.  Because
all these changes are holomorphic target automorphisms, positive meridians,
the common retained test, and the original source sheet object are transported
in the same object.  No re-identification of retained labels or source
normalization is being smuggled in.

## Normal-form coverage and finite singularities

For an arbitrary `(3,7)` parametrization, birationality follows because

    [C(t):C(p,q)] divides gcd(3,7)=1.

The two finite A4 points have distinct parameter preimages where `p'=q'=0`.
They exhaust the two simple roots of `p'`; affine parameter normalization and
target scaling give `p'=t(t-1)`.  Dividing `q'` by `p'` gives a quartic `B`
with leading coefficient 7.  At a simple critical point, an A4 condition
forces `B'=0`; hence

    B'=t(t-1)(28t+beta).

The actual target shear `q -> q-(beta/2)p^2-cp` removes the remaining free
directions and gives q0.  The explicit model has order-five transverse terms
with coefficient `28/15` at both 0 and 1, so both points are exactly A4.

For q0, the complete collision calculation has only two non-diagonal pairs,
with sums `1 +/- i sqrt(5)/10`; their tangent slopes differ.  They are exactly
two ordinary nodes.  The only common zeros of `p'` and `q0'` are 0 and 1,
so there are no other finite singularities.  Thus the adapter supplies the
source packet's exact list: two A4 points and two nodes, with normalization A1.

No A4 at infinity is included in this statement; the projective one-place
branch is outside the hypothesis.

## Actual-source hypotheses

The canonical C201/C202 source-boundary adapter applies to this actual
polynomial Keller map.  It supplies the finite normal normalization and the
open immersion `X=A2 -> Y`, excludes isolated omissions, and explicitly gives

    Y|_(A2 minus C) = X|_(A2 minus C).

It also supplies a smooth completion with the full reduced SNC boundary,
connected plumbing boundary `S3`, and rational `H1=0`.  Hence C31's connected
finite complement cover, retained labels, local fixed-sheet formula, and
original-source Euler identity apply; C126's branch separation and disjoint
complements apply at the two ordinary nodes.  The target curve is reduced,
and the complete-divisor equality is retained throughout the target shear.

If the generic degree were one, the same actual-source factorization would
make `Y=A2` and `X` an open immersion into it.  With no isolated omissions,
any nonempty complement is `V(g)` for a nonconstant polynomial.  Then `g` is
a unit on `A2\V(g) ~= A2`, hence constant, a contradiction.  Therefore a
nonempty complete nonproper curve forces generic degree `mu>1`, the degree
condition used by the explicit source packet.

## Source path and common retained test

For the normalized member, use the proper cubic projection `u=p(t)`.  The
two node projection values are nonreal, so the real interval
`(-1/6,0)` contains no node value.  Its three real roots have fixed vertical
order `D,B,C`; the straight paths to `u=0` and `u=-1/6` give actual positive
local subgroups

    K0=<D,B>,       K1=<B,C>.

The exact discriminant and monicness of `p` rule out finite escape and any
unlisted finite vanishing value.  Van Kampen therefore gives

    <K0,K1>=<D,B,C>=G,

as a geometric generation statement for the actual complement group.

The normalization interval `0<t<1` is in the smooth locus and joins the
B-side of the two A4 points.  Transport along its positive normal tube gives
one and the same actual retained test `R_B`, with `|R_B|=d` by C31.  Thus

    n0=|Fix(K0) intersect R_B|,
    n1=|Fix(K1) intersect R_B|.

This is the same source object at both singularities, not reuse of an abstract
letter in two unrelated fibre markings.

## Original-source Euler contradiction

The normalization has one preimage over each A4 point and two over each node.
Therefore

    chi(C_reg)=-5,  chi(C)=-1,
    chi(A2 minus C)=2.

For a connected degree-`mu` complement cover, C31's original-source identity
is

    1=2*mu-5*d+n0+n1+n_node,+ + n_node,-.

C126 at each ordinary node gives the exact branch-intersection count
`n_node, +/-=2*d-mu`.  Substitution yields

    1=n0+n1-d.                                          (E)

Since `K0` and `K1` generate `G`, a transitive nontrivial degree-`mu` action
has

    Fix(K0) intersect Fix(K1)=Fix(G)=empty.

The two retained subsets of `R_B` are therefore disjoint, so `n0+n1<=d`,
contradicting (E).  This is an original-source count; no quotient cover,
finite-action classification, or A4 Artin presentation is used.

## First bad bridge, suffix, and non-claims

**FIRST BAD BRIDGE:** none within the frozen family statement.  The normal
form derives the exact two-node member, the target automorphism preserves the
same complete nonproper divisor and retained source object, and C201/C202
discharge the formerly conditional C31/C126 applicability.

The result excludes only the complete irreducible affine `(3,7)` curve with
two distinct finite A4 points and polynomial normalization parametrization.
It does not address additional nonproper components, reducible divisors, A4
at infinity, other degree pairs, arbitrary singularities, or unrestricted JC2.

Reopen if the divisor is only contained in the nonproper set, if the two A4
points are not finite/distinct, if the target transformation is not a
polynomial automorphism, if the B-side path is not the actual retained-label
transport, or if C31/C126 are consumed without the complete-source boundary
interface.
