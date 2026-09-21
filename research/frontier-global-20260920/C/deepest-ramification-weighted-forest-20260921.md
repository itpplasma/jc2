# Deepest infinity: a fixed-projection simple-edge obstruction and weighted disk absorption

21 September 2026. Author: Codex deepest-forest worker. **AUTHOR-PROOF**;
independent review required. Research base at authoring:
`09a9dcc0f676ead3d07b7465e78f2243a6c2c343`.

Consumer: PLAN Gate B, actual `N=m'r`-sheet corridor production. This packet
refutes only the assertion that every deepest finite birational member has
a C293 **simple-smooth-tangency** forest in its specified `p`-projection.
It does not refute local-group surjectivity, a change of projection, or
the existence of a forest allowing higher ramification. No Keller source
is constructed, and unrestricted JC2 remains open.

## 1. Exact fixed-projection obstruction

Consider the literal polynomial parametrization

    p(t)=t^6+t^4,
    q(t)=t^9+(3/2)t^7+(3/8)t^5-(19/64)t^3-(3/32)t.       (1)

It is finite and birational, with actual projection degree `N=6` and
`(m',r,s)=(3,2,3)`. It lies at the deepest positive-coefficient infinity
level. Nevertheless:

1. The `p`-projection has **no simple smooth tangency** on the curve.
2. No finite local curve point contains all six nearby generic-fibre
   punctures, counted with local projection degree.

Consequently no one-local-root forest with the literal hypotheses of C293
section 2 exists for this projection. Such a forest must add at least one
puncture, but every allowed attachment would require a simple smooth
tangency and none exists. This argument also excludes repeated transports
to the same simple tangency: there is no such tangency to reuse.

## 2. Deepest level and actual normalization

Take the monic Laurent branch `w=p^(1/2)`, and set

    Q(w)=w^3-(15/64)w.

Writing `z=1/t`, direct binomial expansion gives

    Q(w)=z^-9+(3/2)z^-7+(3/8)z^-5
                   -(19/64)z^-3-(3/32)z^-1
                   +(9/512)z-(1/128)z^3+O(z^5).

Thus `q=Pol_(>=1) Q(p^(1/2))`. The corrected C277 normal form proves
deepest-level membership. Its actual formal root is `p^(1/6)`, and the
retained positive exponents in that root are multiples of three; six
normalization sheets are not replaced by two formal directions.

For independent birationality, put

    A(t,u)=(p(t)-p(u))/(t-u),
    B(t,u)=(q(t)-q(u))/(t-u).

Their exact resultant is

    Res_u(A,B) = (3t^2+2)^2 U(t)V(t) / 2^30,
    U=64t^8+96t^6+24t^4-19t^2-6,
    V=2304t^8+1536t^6-944t^4-576t^2+225.               (2)

It is not the zero polynomial. Hence the common factor over `C(t)` of
`p(u)-p(t)` and `q(u)-q(t)` is exactly `u-t`, so
`C(p,q)=C(t)`. Equivalently, a common factor of the divided differences
would make (2) identically zero. Monicity of `p` makes `t` integral over
`C[p]`; the map to its image is finite and is its actual normalization.
The projective normalization has its sole pole at `t=infinity`.

## 3. Every projection-critical point is accounted for

The exact derivatives are

    p'=2t^3(3t^2+2),
    q'=(3/64)(2t-1)(2t+1)(3t^2+2)(16t^4+12t^2+1).

At `t=0`, `q'=-3/32 !=0`, so the image branch is smooth, while
`p=t^4(1+t^2)` has ramification index four. It is not a simple tangency.
This image is the origin and has no other normalization preimage:
the other roots of `p=0` are `+i,-i`, and their `q`-values are
`5i/64,-5i/64`, both nonzero.

At each root `a` of `3a^2+2=0`, both derivatives vanish. In that quadratic
quotient ring,

    p''=16/3,
    p''q'''-q''p'''=-135.

Each normalization germ is therefore an ordinary cusp branch, not a
smooth tangency. Their image values are distinct:

    p(a)=4/27,        q(a)=31a/1296.

These are all the zeros of `p'`. On a finite normalized curve, a smooth
projection-critical point must have `p'=0`; there are no others hidden
in the image. Thus the first assertion of section 1 holds.

## 4. No entire local six-sheet cluster

Suppose a finite local point contained all six nearby fibre punctures.
The local degrees sum to six, so every root of `p(t)-c`, with its
multiplicity, would map to that one image point. Thus its `q`-value would
be constant on the whole set of roots.

The only critical values of `p` are `0` and `4/27`. If `c` is neither,
the polynomial `p-c` has six distinct roots, and exact division gives

    q mod (p-c)=-(1/8)t^5+(c-19/64)t^3+(c/2-3/32)t.     (3)

If `q` took a constant value on all six roots, the degree-at-most-five
remainder minus that constant would have six distinct zeros and vanish
identically. Its `t^5` coefficient `-1/8` forbids this.

For `c=0`, the values at `t=0` and `t=i` differ, as computed above.
For `c=4/27`, the values at the two roots of `3t^2+2` are nonzero and
opposite. These also forbid a collapsed fibre. This exhausts every finite
value and proves the second assertion of section 1 without assuming a
generic fibre or guessing the other singularities.

## 5. Repair: actual ramification blocks can be absorbed

The following extends the reviewed C293 ordered-disk lemma without
perturbing either the curve or the projection.

**Weighted disk lemma.** Let a reduced curve be finite under a fixed
projection with a monic reduced equation of degree `n`. In a fixed regular
fibre, let `D_0` be a disk whose punctured group maps into a specified
based subgroup `K` of the affine complement group. Suppose successive
disks `E_j` have these actual geometric properties:

* `E_j` contains `e_j` punctures and is transported from the `e_j` local
  sheets of a **smooth** point with projection ramification index `e_j`.
  The transporting path avoids the exceptional values before its endpoint.
* `D_(j-1) intersect E_j` is a disk containing `a_j>=1` of those punctures;
  all other punctures of `E_j` are new. Their union `D_j` is a disk.
* The local disk, its transport, and the overlap use the same based stems.
  Changes of overlap basepoint follow paths in the already acquired
  punctured disk.

Then the punctured group of every `D_j` still maps into `K`. In particular,
if

    #punctures(D_0) + sum_j(e_j-a_j) = n,

then `K` is the entire affine complement group.

**Proof.** The local curve at the indicated point is smooth. In local
holomorphic coordinates it is a coordinate disk; its local complement has
fundamental group `Z`, generated by a positive normal meridian. Every
positive meridian of its `e_j` nearby projection sheets has linking number
one and maps to that generator. The stipulated transport carries these
equalities to the based global complement. At least one of these meridians
comes from the overlap, whose image is already in `K`. Hence the image of
the whole punctured group of `E_j` is in `K`.

Van Kampen applied to the two punctured disks now puts the image of their
union in `K`. Moving the overlap basepoint conjugates only by an already
acquired element of `K`, which preserves this conclusion. Iterate. When
all fibre punctures have been acquired, the direct monic affine fibre
surjection used in C267/C293 gives the entire complement group. QED.

For `e_j=2,a_j=1` this is C293. A smooth ramification point of index four
may instead absorb three new punctures in one compatible attachment. The
proof uses its actual local cyclic group; it does not invent three distinct
simple critical values or deform the source.

The subgroup `K` may be one local image or a subgroup generated by several
specified local images. In the first case C267 is the reviewed source
consumer. In the second case a separate source-Euler theorem with the SAME
connectors is required. Mere transitivity of an abstract ramification tree,
or normal generation of meridians, supplies neither set of disk hypotheses.

## 6. Scope, checks, and the remaining producer

The companion checker verifies the Laurent identity, derivatives, cusp
determinant, normalization resultant, and complete-fibre remainder over
the exact rational polynomial ring. Its mutation changes `q` to `q+t`:
the two simple `p`-critical parameters then become smooth points, so the
claimed zero-simple-tangency control is correctly rejected. The written
local-topology argument is not certified by the algebra checker.

Executed `python3 research/frontier-global-20260920/C/check_deepest_weighted_forest_20260921.py`:
exit `0`, all displayed algebraic assertions and the mutation passed.

The stronger universal producer is still open: supply actual weighted
attachments, or a compatible multi-root core with its source consumer, for
every remaining deepest member. We have not supplied such attachments for
(1), proved its local-group surjectivity, or computed its complement group.
The control is not an obstruction to a different affine projection.

Frozen unchanged imports: C277 SHA256
`22a55af48d091c11a2feaf1347527dba383a11953d198d51b73b0e0ab7dcbefa`;
C293 SHA256
`3eb992a3c0e5ce0ae5b98afa2e7d93273ac36ce46ac0559a7c7e68d2b2d4bd9d`;
C294 review SHA256
`cd97728324b6b37aaf194bff4f94efd4a1624b96f0d26c3a042161255755d0a4`.
