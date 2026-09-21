# Luna proof audit: E6 local-cluster Euler adapter

VERDICT: PASS (conditional scope)

REVIEWED SCOPE: `/tmp/codex-e6-local-cluster-euler.md`, SHA256
`21c554eb30fcbb02274f373b2791a8536522d3a7db2d2ba694c3f583407390b3`,
with C/31, C/67, and C/97 read at frozen research commit `c2436404`.
The stated global root isomorphism, full peripheral-centralizer equality,
the actual Keller-source/finite-normalization interface, and C4's
pure-braid transitivity are treated as hypotheses or imported reviewed
interfaces, not reproved here.

FIRST BAD BRIDGE: none in the displayed conditional composition.  The local
root-surjectivity paragraph should be expanded into an explicit connected
polynomial-cover lemma before formal publication, but its asserted lemma is
correct and has the replacement justification below.  No unconditional E6
or JC2 conclusion follows.

## Local root image

At the E6 point, after the stated translations and removal of the linear
part, the local polynomial is
`p_(alpha,beta)(z)=f(z)+alpha*z+beta` with
`f(z)=c*z^4+O(z^5)`, `c!=0`.  For small generic nonzero `alpha`, the three
critical points near zero satisfy, after `z=alpha^(1/3)w`,

    4*c*w^3+1+O(alpha^(1/3))=0.

They are simple and distinct.  At leading order their critical values are
the values of `c*w^4+w`; using `4*c*w^3+1=0` gives `3*w/4`, so the three
values are distinct and remain separated.  The same calculation with degree
three gives the ordinary cusp case.

Choose a small beta-disc containing precisely these local critical values,
and a z-disc containing precisely the four cluster roots.  The needed
connectedness is not an assumption about a numerical fingerprint: at the
unperturbed scale the map is the degree-four polynomial `c*w^4+w` (with the
higher terms tending to zero), and a disc containing all its finite critical
values has a connected degree-four preimage.  Equivalently, its boundary
monodromy is a four-cycle.  This connected branched cover and its three
simple branch points persist for sufficiently small generic alpha.  A
distinguished system of nonintersecting branch paths lifts to a tree of
three vanishing arcs joining the four roots.  Positive half twists on the
edges of a spanning tree generate the full `B_4` of that root disc.  The
corresponding beta-meridians lie in the chosen local complement.  Other
roots are simple over the parameter ball and can be kept in disjoint
analytic disks, so they add no braid factor.  Thus the local literal root
image is the standard cluster `B_4`, up to conjugacy.  The node similarly
gives two independent disjoint `B_2` factors.

This proves the required surjectivity, not a local isomorphism: the local
torus-knot group may have kernel.  Under the packet's external global root
isomorphism, the action on source sheets nevertheless depends only on this
local `B_k` image.

## Same-branch retention without a global path list

Let `H` be the local image (`B_4` at E6, `B_3` at a cusp), let `m_0` be
one actual positive smooth-branch meridian in the local group, and let `S`
be the branch-retained set.  C/31's finite-normalization argument, together
with C/67's connected-branch repair, gives on `Fix(rho(H))`:

    S = R_(m_0).

The equality is only asserted on the local fixed set, which is exactly what
the local formula requires.  For any standard local half twist `h_i`, choose
`q_i` in `B_k` with `h_i=q_i h_0 q_i^{-1}`.  Local root surjectivity supplies
a local lift `g_i` of `q_i`.  The full-centralizer hypothesis makes the
global family `R_h` well-defined and equivariant, hence

    R_(h_i)=rho(g_i)R_(m_0).

If `x` is fixed by the whole local group, then
`x in R_(h_i)` iff `x in R_(m_0)`.  Conversely, a point in the intersection
of the two (cusp) or three (E6) standard-chain retained sets is fixed by
the local generators and hence by `H`.  Therefore the exact C/31 local
formula gives

    cusp count = |R_1 intersect R_2|,
    E6 count   = |R_1 intersect R_2 intersect R_3|.

This is the key repair: the conjugator need not be a member of one globally
pre-listed path system.  It only needs a local lift, and fixedness removes
the conjugation ambiguity.  At a node the two branch meridians have separate
actual retained sets; their intersection is already fixed by the local
`B_2 x B_2` image, so the two-branch C/31 formula applies directly.

## Euler arithmetic and edge cases

Replacing two ordinary cusps and one ordinary node by one unibranch E6
changes the normalization-point count by three.  Thus

    beta=(r-1)^2-3,
    chi(D_reg)=4-(r-1)^2,
    chi(A2-D)=nu-1,   nu=binom(r-1,2).

With `A`, `B`, and `C` denoting the ordinary cusp, ordinary node, and E6
local counts, C/31's source formula is exactly

    1=mu*(nu-1)+d*(4-(r-1)^2)+(r-3)*A+(nu-1)*B+C.       (1)

For a standard chain of `r` generators, put
`m(x)=#{i:x in R_i}` and `s(x)=r-m(x)`.  No point has `s(x)=0`: it would be
fixed by all standard generators, contradicting transitivity with `mu>1`.
The elementary identity

    binom(s-1,2)=nu-(r-2)*m+binom(m,2)

gives

    T=sum_x binom(s(x)-1,2)
     =mu*nu-r*(r-2)*d+(r-1)*A+nu*B.                   (2)

Here the pair intersections are uniform by global equivariance and the
conjugacy of adjacent and disjoint half-twist pairs; no simultaneous list of
which singularity realizes which chain pair is used.

For the E6 triple let `C_E` be the complement of the union of its three
retained sets.  Inclusion-exclusion gives

    C_E=mu-3*d+2*A+B-C.

Subtracting this from (2) is exactly (1): `1=T-C_E`.  Pointwise this is

    1=sum_x [binom(s(x)-1,2)
             -1_{x fails all three E6 tests}].

For `n=4`, `r=3`; the no-`s=0` fact makes the triple intersection (the E6
count `C`) empty, while the two terms in the pointwise bracket cancel for
every sheet.  Thus the source equation says `1=0`, so this edge is indeed
closed.  For `n=5` the packet correctly leaves the finite B5 support
theorem (C/94, reviewed within C/97's conditional boundary) as the final
permutation step.  For `n>=6`, C/97's consecutive-window argument applies.
All of these exclusions remain conditional on the explicitly imported
marked action, retained transport, source Euler interface, and pure-braid
transitivity.

## Degree-five affine normalization

For `f''(t)=20(t-a)^2(t-b)`, `lambda=b-a!=0`, and
`F(u)=u^5-(5/3)u^4`, direct integration gives

    f(a+lambda*u)=lambda^5*F(u)+L*u+C.

Writing `(A_F,B_F)=(-F',uF'-F)` and
`(A,B)=(-f',tf'-f)`, direct substitution yields

    A=lambda^4*A_F-L/lambda,
    B=lambda^5*B_F-a*lambda^4*A_F+a*L/lambda-C.

The linear determinant in `(A_F,B_F)` is `lambda^9`, so this is an
invertible affine target transport.  It preserves the nonzero constant
Jacobian and generic degree of any source map, and transports the seed
nonproper set to the target dual.  An affine root-coordinate change also
gives the expected braid marking transport if the seed root theorem is
available.  The packet is correct to leave the seed Zariski--van Kampen
identification, actual root epimorphism, and peripheral path/centralizer
certification as independent premises.

## CONDITIONAL SUFFIX THAT SURVIVES

Under the stated actual root-isomorphism, full-centralizer, finite-
normalization/source-Euler, local-root-surjectivity, and pure-braid inputs,
the E6 retained count is the triple intersection and the exact equation
`1=T-C_E` follows without a global path list.  The n=4, n>=6, and conditional
n=5 finite-action exclusions then compose as claimed.  The degree-five seed
transport is algebraically valid.

## NON-CLAIMS / REOPENING CONDITION

This review does not prove the global root isomorphism, degenerate
peripheral saturation, C4, the source/ZVK seed identification, or the
existence of a Keller source.  Reopen if the local connected-cover/tree
lemma fails for the chosen parameter neighborhood, if a purported local
half twist has no local lift, or if C/31's affine-open finite-normalization
hypotheses are absent.  No unconditional E6 or JC2 conclusion is certified.
