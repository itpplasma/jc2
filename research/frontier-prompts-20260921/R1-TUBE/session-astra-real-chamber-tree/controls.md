# Exact controls for the retained-tree repair

21 September 2026. AUTHOR-PROOF / exact computations; independent review
pending. The bounded computations below are controls for specified data,
not finite enumeration offered as a universal proof.

## 1. Full-node Artin control: seed-to-seed does not imply subgroup preservation

Let F4=<a,b,c,d> and use the automorphism convention
sigma_i(x_i)=x_i x_(i+1) x_i^-1,
sigma_i(x_(i+1))=x_i. Put W=sigma_2^2 and beta=W sigma_1 W^-1.
The permutation of beta interchanges the two seed strand labels a,b; it
fixes the outside strand label c and the additional seed d. Its vanishing
arc is nevertheless allowed to wind around c.

Consider the actual nodal coinvariant presentation

    Q=F4 / << beta^2(x) x^-1 : x=a,b,c,d >>.

Map its generators to S5, rightmost permutations first, by

    a=(12), b=(34), c=(45), d=(23).

All four displayed relators vanish. One direct proof is to conjugate the
standard full-twist presentation by W: its defining relation is
[W(a),W(b)]=1. Here W(a)=a and W(b)=b c b c^-1 b^-1, with images (12) and
(45), which commute. The checker additionally substitutes all four literal
beta^2 words, so it does not rely only on this presentation simplification.

Let H=<a,b,d>. Its permutation image is S_{1,2,3,4}, of order 24 and fixing
5. Under the open half twist, the images of beta(a),beta(b),beta(d) are
respectively (45),(12),(23). They generate S_{1,2,3} x S_{4,5}, of order
12, and do not fix 5. The full image of a,b,c,d is S5: their transposition
edges form the chain 1--2--3--4--5. Thus imposing the full node relation,
keeping the outside strand label, and using conjugate transposition
meridians do not suffice to preserve the old based seed image.

The locally based node meridians also have disjoint moving supports. Their
fixed sets R_A={3,4,5}, R_B={1,2,3} have size 3, union Omega, and
intersection {3}; they satisfy the local count 1=2*3-5. This does not
supply a global retained tube, a source Euler passport, an algebraic curve,
or a polynomial Keller map.

**Exact scope.** This is a braid-presentation falsifier of the algebraic
substitution 'an internal node preserves the old seed subgroup'. It does
not falsify a polynomial theorem whose additional global premises have not
been realized. The concurrent `session-astra-two-critical` author had already
withdrawn the broad real-frontier proof at b169331c before this finalized
control was written. The full Artin presentation here is a strengthening
of that warning, not a claim to have discovered its earlier correction.

**Repair.** `proof.md` does not use arbitrary seed arcs. All punctures are
real in its corridor, every collision is an adjacent supported pair, and
both actual meridian and retained-subset Hurwitz changes are checked. The
subsequent retained-tree conjugations are restricted to already incorporated
edge groups; Section 1 of that proof proves ordinary generation survives.

## 2. An exact canonical R1 curve in the new all-degree class

Put p=t^4-2t^2 and q=t^5+8t^3-16t^2+3t. Their degrees are 4,5, so the field
degree of C(t)/C(p,q) divides both and is one. The map is finite because p
is monic. Hence A1 is its actual finite birational normalization.

The derivative gcd is t-1. At t=1 use z=t^2-1, an invertible local parameter.
Then p=z^2-1 and

    q(sqrt(1+z))
      =-4+(9/2)z^2+(1/32)z^4-(3/256)z^6+(1/64)z^7+O(z^8).

The odd coefficients of orders 1,3,5 vanish and that of order 7 does not.
Subtracting the entire even part and dividing its odd unit proves that the
full completed branch algebra is C[[z^2,z^7]], with conductor z^6 and
semigroup <2,7>. This is A6, with delta=3. There is no second normalization
preimage there: p+1=(t^2-1)^2 and q(1)=-4 != q(-1)=-28.

For a polynomial m(t) of degree <=4, membership in this completed algebra
is equivalent to vanishing of its z^1,z^3,z^5 coefficients. In the basis
1,t,t^2,t^3,t^4 these three linear tests have matrix

    [0, 1/2,    1,  3/2,    2]
    [0, 1/16,   0, -1/16,   0]
    [0, 7/256,  0, -3/256,  0].

It has rank 3 and kernel span(1,t^4-2t^2). Once the remaining singularities
are proved to be nodes, these are the FULL canonical conditions (nodes are
resolved in the canonical partial normalization). Thus L0=span(1,p),
exactly the shear space in degree <5: this is canonical R1, not merely a
conductor-mass example.

The exact divided-difference resultant is

    (t-1)^6 (t^2+6t+17)(t^4+8t^2+3).

The residual degree-six factor D is squarefree and D(1)=288. Its values at
the other p-critical parameters are D(0)=51 and D(-1)=144. Every residual
root has one distinct partner with intersection multiplicity one by the
finite-free resultant length argument in `realification.md`, Section 3.
Thus these six parameters form exactly three ordinary nodes. The derivative
gcd excludes any further nonimmersion; the resultant excludes every further
multiple image. This exhausts all finite singularities for this curve.

Finally

    p(t)=(T_4(t/sqrt(2))-1)/2,

so this genuine R1 curve is in the produced Chebyshev class. No polynomial
Keller map realizing it is claimed; the source theorem excludes such a
realization, pending independent review of that theorem.

## 3. A smooth projection-critical branch at an ordinary node

For the boundary case in `proof.md`, Section 4.3, use

    p=t^3-3t,  q=t^4+5t.

The parameters 1 and -2 have the same image (-2,6). At t=1 the projection
p is critical but q'=9, so the curve branch is smooth. The determinant of
the two tangent vectors at 1,-2 is -81, proving ordinary transversality.
The entire finite singularity resultant is

    (t-1)(t+2)(t^4-t^3+8t+1),

which is squarefree, and the derivative gcd is 1. It therefore has exactly
three ordinary nodes. The residual resultant has a root at a smooth critical
parameter; an adapter that demands coprimality of D and p' would incorrectly
remove this allowed case. The source theorem uses the cyclic branch subgroup
of the local Z^2, not the whole node group as a new unibranch Euler term.

## 4. Executed checks and controls

The finalized checker uses exact free words, permutation closure, rational
resultants, gcds and jet ranks. It checks the four full-node relators, the
24/12/120 subgroup orders, 300 reproducibly generated exact finite trees,
1,929 exact finite-set Euler-budget configurations, both polynomial curves,
and the Chebyshev derivative/squarefreeness identities for r=2,...,12.
The uniform cosine proof, tree induction and source topology do not depend
on those bounded ranges.

Negative/mutation controls remove the winding, erase the strict Euler
surplus, permit independent rewhiskering, change the resultant, drop the
last conductor row, admit a spurious canonical direction, change the cusp
jet, and wrongly discard a projection-critical node. See `execution.md`
and `checks.json` for actual commands, versions, hashes and the initial
checker assertion correction. No topology, Lean or independent review run
is certified by these computations.
