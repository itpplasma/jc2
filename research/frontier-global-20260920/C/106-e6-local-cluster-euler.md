# Local root clusters give the E6 source Euler adapter

21 September 2026. Author proof, independent review required.
Research base c2436404. Consumer: C/92--94,97. This is conditional on
the actual root isomorphism and full peripheral centralizer, not a proof
of those inputs or of unrestricted JC2.

## Hypotheses

Let f be monic of degree n>=4. Its complete graph dual D is irreducible,
normalized by A1 via (-f'(t), t f'(t)-f(t)). Suppose its finite singularities
are exactly one first E6 (one double root of f''), r-3 ordinary cusps and
binom(r-1,2)-1 ordinary nodes, r=n-1. No further branch passes through
these points. Assume the literal polynomial-root map identifies
G=pi1(A2-D) with B_n, and the actual normal peripheral subgroup of D has
image the full centralizer of its positive half twist m.

Let F:A2->A2 be an actual Keller source with nonproper set D and degree
mu>1. Use its finite-normalization retained sheet labels, not freely chosen
labels. C/31,67 supply the exact local fixed-sheet and Euler formulas.

For R subset Fix(rho(m)), peripheral invariance defines, for every conjugate
half twist h=gmg^-1, R_h=rho(g)R independently of the chosen conjugator.
The resulting family is equivariant, with common cardinality d. For a
standard chain s_1,...,s_r put R_i=R_(s_i).

## Local geometric images

The root image of a small local complement at an ordinary cusp is a
conjugate of the standard B3 on its three colliding roots. At a node it is
the product of two B2 groups in disjoint root disks. At the first E6 it is
a conjugate of standard B4 on its four colliding roots. Other roots are
simple and remain in disjoint disks, so their motion contributes nothing.

Here is the local surjectivity argument needed for the E6 assertion.
Translate its parameter and target point to zero and remove the linear
part of f. Then f(z)=c z^4+O(z^5), c!=0. For sufficiently small generic
nonzero a, f'(z)+a has three simple critical points in the root disk, and
their three critical values are distinct. After z=a^(1/3)w their leading
critical values are the distinct values of c w^4+w at its three critical
points; separation persists for small a. Choose a disk in the b-plane
containing those values and no other root collisions. The degree-four
polynomial covering restricted to the cluster has a connected root disk
and three simple branch points. The lifts of a distinguished system of
vanishing paths are embedded tree edges joining the four roots. Their
positive half twists generate the full braid group of the four-root disk.
All these meridians lie in the chosen small local complement. This proves
the image is B4, not just that it has permutation image S4. The cusp case
uses the same argument with degree three and two branch points. The node
case follows from two independent smooth double-root discriminants.

This argument asserts no local isomorphism: the E6 local torus-knot group
can have a kernel in B4. Because the global action factors through the
literal root map, its fixed sheets depend only on the local image B4.

## Retention without a simultaneous global path list

On a sheet fixed by the whole local group, C/31,67 extend the sheet to a
degree-one section over the normal ball. For a unibranch singularity its
punctured branch is entirely retained or entirely missing on this section.
Choose an actual smooth branch meridian m_0 in the local group, with its
actual retained set R_(m_0). This is the globally equivariant set above:
any path along the connected smooth normalization transports the original
normal meridian and its retained label; independence of the conjugator
then removes the path choice.

Every positive half twist in the local root-cluster disk is conjugate to
m_0 inside B_k (k=3 or 4). The local root image is onto B_k, so the
conjugator has a lift in the actual local group. If x is fixed by that
group, equivariance shows x belongs to R_h exactly when it belongs to
R_(m_0), for every such h. Conversely the intersection of the retained
sets for a standard local chain is fixed by all its generators, hence by
the full local group image. The exact local fixed-sheet formula therefore
gives

    cusp count = |R_a intersect R_b|, adjacent half twists a,b;
    E6 count   = |R_a intersect R_b intersect R_c|,
                 a,b,c a standard chain in its four-root disk.

At a node the two actual branch meridians are positive half twists in
disjoint disks, and each carries its own globally equivariant retained
set. Their intersection is already fixed by the local B2 x B2 image;
the two-branch version of C/31 gives the node count as that intersection.
No equality of different retained sets away from a local fixed set is used.

All embedded positive adjacent pairs are simultaneously conjugate in B_n;
likewise all positive disjoint pairs, and all standard three-edge chains.
Thus the corresponding cardinalities are constants A, B, C. This only
uses disk-supported mapping classes. It does not claim that arbitrary
commuting half twists have the required geometry, or that every local
meridian tuple is already the global standard tuple.

## Exact Euler equation

The number of normalization points over the finite singular set is
beta=(r-1)^2-3. Consequently chi(D_reg)=4-(r-1)^2 and
chi(A2-D)=binom(r-1,2)-1. Write nu=binom(r-1,2).
The source Euler formula becomes

    1=mu(nu-1)+d(4-(r-1)^2)+(r-3)A+(nu-1)B+C.       (1)

For the global standard chain, there are r-1 adjacent pairs and nu
disjoint pairs. Set s(x)=#{i:x notin R_i}. No point has s(x)=0:
otherwise every standard generator fixes it, contradicting transitivity
on mu>1 sheets. Thus T=sum_x binom(s(x)-1,2) satisfies

    T=mu nu-r(r-2)d+(r-1)A+nu B.                      (2)

Let C_E count sheets failing all three tests in any consecutive triple.
Equivariance and inclusion-exclusion give

    C_E=mu-3d+2A+B-C.                                (3)

Subtracting (3) from (2) gives exactly (1): 1=T-C_E.
No deformation of the source labels across the E6 discriminant and no
Euler descent to a block action is needed.

Under the stated source/root/peripheral hypotheses, C4 gives transitive
pure-braid image, and the reviewed C/94,97 punctured-support theorem
contradicts (1) for every n>=4. This is a source-label composition theorem;
the root-map and peripheral hypotheses remain independently load-bearing.

## Degree-five stratum normalization

If f is monic of degree five with f''=20(t-a)^2(t-b), a!=b, put
lambda=b-a and F(u)=u^5-(5/3)u^4. Twice integrating gives

    f(a+lambda u)=lambda^5 F(u)+L u+C.

If (A_F,B_F)=(-F',uF'-F), the original dual is the invertible affine
target image

    A=lambda^4 A_F-L/lambda,
    B=lambda^5 B_F-a lambda^4 A_F+a L/lambda-C.

The linear determinant is lambda^9!=0. Thus a source theorem for this
literal seed transfers to all degree-five double-plus-simple f'' pairs,
without an equisingular-propagation argument. Affine transport of a Keller
pair preserves its nonzero constant Jacobian and generic degree.

Remaining inputs: the actual degree-five source/ZVK identification and
root epimorphism; actual peripheral path certification and centralizer
generation. Their algebraic computations alone are not these premises.
