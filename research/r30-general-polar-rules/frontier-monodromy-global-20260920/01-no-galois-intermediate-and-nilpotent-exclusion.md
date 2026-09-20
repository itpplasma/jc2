# No Galois intermediate field; nilpotent monodromy exclusion

20 September 2026. **AUTHOR-PROOF; independent review required.**
Initial main: `b2bfbfea6438300cee24c7eb3951614a344eaad4`.
Prewrite main: `b425f7d68c80aac316805501f530fb6d8df6a64a`.
This continues the abelian retained-sheet result without assuming any of the
positive-jet, finite-cycle, or one-boundary classifications. No historical
novelty or unrestricted JC2 conclusion is claimed.

## 1. Exact actual-source theorem

Let P,Q in B=C[x,y] satisfy J(P,Q)=1. Put A=C[P,Q], K=Frac(A),
L=C(x,y), N=[L:K]. Let Lhat/K be the finite Galois closure, G its Galois
group acting faithfully on the N K-embeddings of L, and H=Gal(Lhat/L)
the stabilizer of the distinguished original-source sheet.

Then:

1. If K is contained in M contained in L and M/K is Galois, then M=K.
2. No proper normal subgroup of G contains H; equivalently the normal
   closure of H in G is G.
3. If G is nilpotent, or more generally H is subnormal in G, then N=1
   and F=(P,Q) is a polynomial automorphism.

In particular, the old abelian exclusion extends to a nonabelian class:
nontrivial finite p-group monodromy, and all finite nilpotent monodromy,
are impossible for an actual polynomial Keller source.

## 2. Every target divisor has an actual retained index-one prime

For an irreducible nonconstant h in A, h(P,Q) is nonconstant in B, since
P,Q are algebraically independent. It has an irreducible polynomial factor
rho. The affine curve V(rho) maps into V(h). The Keller map is etale and
therefore quasi-finite, so it cannot contract V(rho) to a point. It follows
that V(rho) dominates V(h).

The resulting extension of the h-adic valuation of K to L is a RETAINED
source valuation, namely ord_rho on B. Because the map is etale at its
generic point, its ramification index is one. Equivalently, the actual
pullback of the reduced target divisor has multiplicity one at rho.

This uses the polynomial source, its units, and etaleness. It is not an
assignment of a fixed sheet in an anonymous cover. It applies to every
target height-one prime, not just to the nonproper locus.

## 3. Galois intermediate fields are unramified everywhere

Let K subset M subset L with M/K Galois. For any target h, restrict the
retained valuation just constructed to M. Ramification indices in the
finite valuation tower multiply, and their product is one. Thus the
restricted M/K valuation has index one. All valuations of M above h are
Galois conjugate, so every one has index one. Residue extensions are
separable in characteristic zero.

Let Z be the integral normalization of Spec A=A2 in M. It is finite,
integral, normal and of the same dimension as A2. The preceding argument
makes Z -> A2 unramified at every height-one point. Purity of the branch
locus, with normal source and regular target, makes it etale everywhere.
The required version is Stacks Project, Lemma 58.21.4, tag 0BMB:
https://stacks.math.columbia.edu/tag/0BMB
The hypotheses (finite/quasi-finite, equal local dimensions, normal source,
regular target, and height-one unramifiedness) are exactly those supplied
here. This citation was opened and checked in this run.

A connected finite etale cover of complex affine space is trivial: its
analytification is a finite covering of the simply connected space C2.
Thus [M:K]=1, proving assertion 1. This also takes care of possible
codimension-two branch points; they are not silently omitted.

## 4. Group consequences and an independent topological proof

A normal subgroup J of G containing H corresponds to a Galois intermediate
field Lhat^J/K contained in Lhat^H=L. Assertion 1 forces J=G. This proves
assertion 2.

The same conclusion can be derived without purity. Work over the complement
of the ENTIRE nonproper locus, with the actual connected finite etale
normalizer cover. A generic meridian about each target component fixes a
retained sheet by section 2, hence its permutation is conjugate into H.
If H is contained in J normal in G, every such meridian image is in J.
Plane-curve meridians normally generate the complement group: contract a
loop in C2 and make its bounding disk transverse to the smooth divisor,
avoiding its finitely many singular points. Removing little disks at the
intersections expresses the loop as a product of conjugate meridians.
Therefore G=J. This retains every source sheet and every target component;
no commutativity of separate local node meridians is assumed.

If H is properly subnormal in G, a subnormal chain from H to G has a last
proper term J normal in G and containing H, contradicting assertion 2.
So a subnormal H must equal G, which means N=1.

If G is finite nilpotent and H is proper, put H inside a maximal subgroup
J. Maximal subgroups of a finite nilpotent group are normal: write the
group as the product of its Sylow groups, use the coprime-order product
decomposition of subgroups, and the normality of maximal subgroups in a
finite p-group. Thus assertion 2 again gives a contradiction. This proves
assertion 3 for nilpotent G, without assuming G is abelian.

## 5. Degree one is the actual terminal consumer

When N=1, the finite normalization of A in L is A itself. Zariski Main
presents F as an open immersion X=A2 -> Spec A=A2. Its complement has no
divisor: the equation of any omitted irreducible divisor would pull back
to a nowhere-zero polynomial, hence a nonzero constant, contradicting the
injectivity of A -> B. A remaining codimension-two complement does not
change global regular functions on the normal affine plane. Hence A=B,
and the original affine map is an isomorphism with a polynomial inverse.
The four inverse identities then follow from equality of coordinate rings.

## 6. Controls and limits

* Polynomial automorphisms have N=1 and satisfy all conclusions.
* The non-Keller finite map (x^d,y), d>1, has cyclic Galois group. It fails
  the retained index-one premise over the target divisor U=0: the actual
  affine pullback has multiplicity d.
* For the actual quadratic non-Keller control (x,y+xy^2), the discriminant
  1+4UV pulls back as (1+2xy)^2. Its sole generic affine branch over that
  divisor is ramified, so section 2 fails there. A retained index-one sheet
  over the DIFFERENT divisor U=0 does not rescue the proof.
* The finite nodal nonmonic control has genuine retained critical values.
  Its cover over the complement of the nonproper cubic alone is not etale;
  it is not an input to the topological alternative in section 4.
* Localized maps may invert the relevant pullback equation and have no
  retained divisor at all. The polynomial/nonconstant-unit step is not
  available for them.

This does NOT exclude solvable monodromy in general. In the natural action
of S3, a point stabilizer C2 normally generates S3 and is not subnormal.
S3 is solvable but not nilpotent. A radical solution in a larger splitting
field is not a tower of Galois intermediate fields INSIDE L. These are
precisely the distinctions that prevent a false solvable-group conclusion.

Cusps, nodes, unibranch points, normalizer singularities, and infinity do not
supply extra premises in this theorem: the divisor argument is at every
finite height-one prime, purity handles finite special points, and the
finite etale cover of the ENTIRE A2 is then used. No projective infinity
unramifiedness is asserted or needed.

## 7. Execution and review

The argument is all-degree and source-uniform. No finite group enumeration
or degree-box computation is used. The container's attempt to read GitHub
by git failed with DNS resolution, so there is no full repository checkout
or gate receipt. This author proof is committed through the connector;
no independent review or canonical graph promotion is claimed.

Independent review should check the retained valuation for EVERY h, index
multiplication and Galois transitivity, the exact purity hypotheses, and
the difference between nilpotent and merely solvable monodromy. The next
substantive target is nonnilpotent monodromy coupled to the complete
same-source boundary/Euler record, not repetition of the abelian proof.
