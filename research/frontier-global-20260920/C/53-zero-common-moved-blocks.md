# Empty common support forces the standard four-block quotient

21 September 2026. DISCOVER / AUTHOR PROOF; independent review pending.
Companion to `/tmp/astra-one-common-moved.md`. No repository edits,
classification input, geometric label assumptions, or promotion.

## Exact finite permutation theorem

Let a,b,c be permutations of a finite set Omega, with |Omega|>1, satisfying

    aba=bab,          bcb=cbc,          ac=ca.

Assume <a,b,c> is transitive and

    Supp(a) intersect Supp(b) intersect Supp(c) = empty.   (1)

Then Omega has a partition into four nonempty equal blocks X,Y,W,V such
that the induced permutations of those blocks are

    a=(X Y),             b=(Y W),             c=(W V).    (2)

Consequently the pure braid image preserves each of these four blocks and
is not transitive on Omega. This conclusion does not require the individual
meridians to be involutions.

### Elementary support observation

For any braid-related pair u,v, write S_u=Supp(u), S_v=Supp(v). Then

    u(S_u\S_v) is contained in S_u intersect S_v.         (3)

Indeed, take x in S_u\S_v. The point u(x) remains in S_u. If u(x) were
also outside S_v, then v would fix both x and u(x). The braid relation
uvu=vuv evaluated at x would give u^2(x)=u(x), forcing u(x)=x, a
contradiction. This proves (3), without a cardinality assumption.

### The distant supports are disjoint

Write S=Supp(a), T=Supp(b), U=Supp(c). Suppose x belongs to S intersect U.
Commutation ac=ca makes S intersect U invariant under a. By (1), b fixes
both x and a(x). Evaluating aba=bab at x again forces a^2(x)=a(x),
contradicting x in S. Therefore

    S intersect U = empty.                               (4)

### Four equal blocks

Adjacent braid-related generators are conjugate: (ab)a(ab)^-1=b, and
(bc)b(bc)^-1=c. Hence |S|=|T|=|U|=:s. Since the action is nontrivial
and transitive, s>0. By (3) and injectivity,

    s-|S intersect T| <= |S intersect T|,
    s-|U intersect T| <= |U intersect T|.

Thus each of |S intersect T| and |U intersect T| is at least s/2.
By (4), these are disjoint subsets of the s-element set T. Equality must
hold throughout:

    |S intersect T|=|U intersect T|=s/2,
    T=(S intersect T) disjoint_union (U intersect T).      (5)

No point of Omega can lie outside S union T union U: it would be fixed
by every generator, contradicting nontrivial transitivity. Equations
(4)--(5) therefore give Omega=S disjoint_union U. Define

    X=S\T,       Y=S intersect T,
    W=U intersect T,       V=U\T.

These partition Omega and each has size s/2>0. In particular |Omega|=2s
is divisible by four.

Observation (3), equality of cardinalities, and preservation of S give

    a(X)=Y,       a(Y)=X.

The generator a fixes W and V pointwise. Similarly

    c(V)=W,       c(W)=V,

and c fixes X and Y pointwise. Applying (3) with (u,v)=(b,a), and using
T\S=W, gives b(W)=Y and b(Y)=W; b fixes X and V pointwise. These are
exactly (2). QED.

## Pure-braid consequence and combined small-support theorem

The block action (2) is the standard strand map B4 -> S4, with generators
the adjacent transpositions. Its kernel is P4. Thus every element of P4
preserves each block. Four nonempty blocks rule out transitivity of its
image, regardless of any motion inside individual blocks.

Combined with the singleton theorem in `/tmp/astra-one-common-moved.md`:

> In every nontrivial finite transitive B4 action with transitive pure-braid
> image, at least two sheets are moved by all three standard meridians.

For one common moved sheet, that theorem forces the three-point S3 action,
whose pure-braid image is trivial. For zero common moved sheets, the four
blocks above obstruct transitivity. This is a purely permutation-theoretic
statement; it does not assert that an actual source has at most one such
sheet.

## Controls and the limit of stronger classifications

The natural S4 action a=(1 2), b=(2 3), c=(3 4) has empty common support
and four singleton blocks. It is a sharp example of the block conclusion.

Individual involutivity is false in general. On twelve sheets put

    a=(1 4 2 5 3 6),
    b=(4 7 5 8 6 9),
    c=(7 10 8 11 9 12).

These satisfy the braid relations and commute at distance. The action is
transitive, all three meridians have order six, their common support is
empty, and the four blocks are

    {1,2,3}, {4,5,6}, {7,8,9}, {10,11,12}.

The pure-braid group preserves these four blocks. Thus an attempted repair
which replaces the block conclusion by a^2=b^2=c^2=1 would discard a valid
example. The four-block theorem is sufficient for the intended C/22
obstruction and requires no such stronger assertion.

Executed `gap -q /tmp/astra-zero-common-moved-control.g` with exit 0.
Core GAP confirmed the relations, transitivity, empty common supports,
the displayed block actions, group orders 24 and 1944, and pure-braid
orbit sizes (1,1,1,1) and (3,3,3,3). Both controls have transitive fold
images, so the pure-braid requirement is the necessary obstruction here;
fold transitivity alone would not exclude the zero-common-support case.
The optional `packagemanager` package was absent, without affecting these
computations. Control script SHA-256:
`641f490b4cde297d7ad10803f9fa5f44d6c4d54a813e2b1f0180aa4e7bc236c7`.

## Source boundary

No retained-label transport is assumed or established here. In particular,
the group theorem cannot be applied to an arbitrary partially retained
quartic source until its actual marked data imply that at most one sheet
is moved by all three generators. This is a separate geometric counting
bridge, owned by the coordinator.

MODE / RESULT: DISCOVER / four-block obstruction for empty common support.
FIRST GAP: none in the finite group theorem; independent review and the
separate source-to-small-common-support bridge remain required.
NON-CLAIMS: no proof of that geometric bridge, full retention, universal
quartic incompatibility, or JC2; no computation replaces the proof.

