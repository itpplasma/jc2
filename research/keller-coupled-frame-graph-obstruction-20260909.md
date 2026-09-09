# Coupled inverse-frame graphs: two failed rigidity principles

9 September 2026. Author paper proof; independent adversarial agent review passed. Not formally verified.
Input jc2 `0e8ced4d8ca0929c5ee68892d739814980ceef04`, clean;
empty patch SHA-256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
The motivating reviewed argument is HC4
`docs/polynomial-dual-quadratic-repair-exclusion.md`, section 5: its closed
inverse graph produces complete affine rulings only AFTER the rank-one
Hessian/Gauss condition is established. The following calculations test two
possible Keller adapters. Neither gives a JC2 producer.
The HC4 source was read at `0007c6d141983c63070c3bea6d957ba1225ddeb5`, clean;
that file's SHA-256 is
`9f8d19d652e6bf1b2095e4c9933d54db36ada224ce9c077b2e9bce4abe564ea1`.

## 1. The original coupled graph need not have low Gauss rank

For a plane Keller map F, both J=DF and M=J^-1 are polynomial, so their graph
with the original source coordinates is closed and isomorphic to A².
Constant determinant does not force its tangent-plane Gauss map to have
rank at most one, even for polynomial automorphisms.

Take P=x+y² and F=(P,y+P²), a composition of two elementary automorphisms.
Then

    M=[[1+4yP,-2y],[-2P,1]],
    Hess(M11)=[[0,4],[4,24y]],   det Hess(M11)=-16.

For the graph (x,y,M), its Gauss map is represented in the standard affine
Grassmannian chart by DM. A vector in the kernel of its derivative must
annihilate every entry Hessian, in particular the displayed invertible
Hessian. Hence that derivative has rank two EVERYWHERE. Keeping J as well
only adds graph coordinates and cannot enlarge the kernel. This also
survives invertible affine source changes and constant frame changes.

Thus the closed-graph argument from HC4 has no automatic rank-one premise
for the actual coupled Keller frame. Closedness itself does not create the
straight ruling segments to which that argument applies.

## 2. The coupled frame image need not be closed after forgetting the source

The second tested principle was that retaining J and M together could make
their image closed even after the original source coordinates are forgotten.
This is false for a genuine plane automorphism.

Put

    P=x+y², Q=y+P², F=(P-Q²,Q).

This is a conjugate of an elementary automorphism. Its inverse frame is

    M=[[1+4Py, 2P²+8yPQ],[-2P,1-4PQ]].

The equation M21=0 forces P=0, and then M=I. On the actual source arc

    y=t, P=t^-2, x=t^-2-t²,    t tending to infinity,

one instead obtains the finite matrix limit

    M -> [[1,8],[0,1]].

That matrix is omitted by the frame image. Thus M(A²) is not closed.
Since matrix inversion is regular on SL2, the image (J,M) is likewise
nonclosed. No inverse-frame entry has been replaced by an unrelated scalar
rational function: the entire inverse matrix and its coupled Jacobian are
retained here. The lost datum is precisely the original source point.

This example says nothing negative about including the target F as well:
for an automorphism the target-plus-frame graph is closed. The next
calculation tests that stronger repair against the prescribed dimension gate.

## 3. Even the full target-plus-frame graph passes the three-variable control

For the repository's actual three-variable polynomial control, write

    h=1+xy,
    a=h³z+y²h(4+3xy),
    b=y+3xh²z+3xy²(4+3xy),
    c=2x-3x²y-x³z.

Its Jacobian is -2. The three distinct points
`(0,0,-1/4), (1,-3/2,13/2), (-1,3/2,13/2)` all map to `(-1/4,0,0)`.
These are the exact input of jc2 `docs/control-normalization.md`, Theorem C,
at the pinned jc2 revision. Let

    A=C[a,b,c, all first partial derivatives of a,b,c] inside S=C[x,y,z].

In fact A=S. Thus the target together with the complete Jacobian gives a
CLOSED EMBEDDING of the smooth original A³, despite the noninjective target
map. Replacing the Jacobian by its inverse, or retaining both, gives the
same algebra because each matrix is the polynomial adjugate of the other
divided by a nonzero constant.

Here is a direct proof. Set Z=x²z. Since

    x³=-c_z, h³=a_z, Z=(8-6h-c_x)/3,

the elements x,h,Z are integral over A. Work in the finite ring B=A[x,h],
which contains Z, and set

    T=3hZ+9h²-15h+4.

Exact identities from the displayed control are

    2=xb-hT,       hy=bh-3xa,
    2y=b(h-1)-T(bh-3xa).

Therefore y belongs to B and (x,h)=B. It follows that (x²,h³)=B, for
example by expanding the fourth power of a Bezout identity for (x,h).
Both x²z=Z and h³z=a-y²h(4+3xy) belong to B, so z also belongs to B.
Hence S=B is finite over A.

Every complex fiber of Spec S->Spec A has at most one point. Equal A-values
determine x from x²=-c_y/3 and x³=-c_z. If x is nonzero, they determine h
from h³=a_z and xh²=b_z/3. If x=0, h=1. The preceding identities then
determine y and z. Finite lying-over supplies one point over every maximal
ideal of A.

Moreover Omega_(S/A)=0: the differentials da,db,dc already span
Omega_(S/C), since their Jacobian is the unit -2. Each finite fiber over C
is consequently reduced. Explicitly, in its local Artin algebra the
cotangent space m/m² vanishes, so Nakayama gives m=0. Thus each fiber is C,
generated by the image of 1. Applying Nakayama to the finite A-module S/A
at every maximal ideal yields S/A=0. This proves A=S.

## Endpoint

The first proposed principle, low Gauss rank of the original coupled graph,
is refuted by a plane automorphism. The second, closedness of the frame
image without the source, is refuted by another plane automorphism.
Adding the target repairs closedness in those examples, but even smooth
closedness with the complete coupled frame is accepted by the exact
three-variable countercontrol. It is therefore not a dimension-two gate.

No rank restriction sufficient for the HC4 ruling theorem has been derived
from det DF constant. No claim is made that the target-plus-frame image is
always closed for an arbitrary plane Keller map. The first missing input
remains a plane-specific GLOBAL restriction beyond closedness and the
determinant identity. Neither tested principle survived; no inverse theorem
or new equivalent criterion is promoted.

All new calculations above are author derivations. An exact SymPy replay
under Sage verified the frame limit, the three displayed control identities,
the expression for Z, and the control's Jacobian -2. This replay is not
independent review. The only external project premise is the actual control
and the already reviewed HC4 closed-graph theorem; no literature theorem is
imported without a proof here.

Review provenance: exact frozen SHA-256 `09a82b539390a1a253034807e305e65d6f94211bd8b63a9638da20d872691b88` passed an independent proof audit and exact replay of the two plane frames and the three-variable identities. The algebraic finite-fiber/Nakayama argument was separately checked.
