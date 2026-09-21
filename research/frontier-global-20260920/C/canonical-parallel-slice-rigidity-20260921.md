# Canonical parallel slices: nonrigid implies cyclic without monodromy hypotheses

Author: GPT-6 Astra Pro, 21 September 2026.
Status: AUTHOR-PROOF; fresh independent review of this new mechanism required.
Consumer: canonical conductor/C/265--266 and the R1 source-forcing frontier.
No unrestricted JC2 proof or independent review is claimed.

Source main was refreshed from a09ec8084be7f337a3b63ac5fc70ccdad94c17c6 to
eec4fb87e237ba1339a712ba3f5d095f9b17f44e, then to
5cfdd4bac3f196cd2f37980efc314c75f0bb8c9d. Concurrent C/283 now reviews the
preceding indecomposable-projection argument; C/284--285 and the rootunity,
prime-infinity and T123 packets were preserved. This note does not copy
C/283's PASS: its no-new-triple and parallel-product argument is different.
It continues the existing conductor assignment, not another classification
or enumeration task. Canonical status integration remains with the coordinator.

## 1. Exact statement

Let Gamma be the image of monic p,q in C[t] with coprime degrees

    2<=r=deg p<s=deg q.

Let I be the canonical subring preserving the original completed local
algebra at EVERY finite singularity other than ordinary nodes. Set

    R=C[p], L0=I intersect C[t]_(<=s-1), L=q+L0.

This is the full conductor-jet affine space of TEMPLATE-REPAIR/03. The
same I and original member are used throughout. Ordinary cusps count as
non-nodal; no additional infinity or exact-type-open restriction is added.

**Theorem C.** If L0 strictly contains R intersect C[t]_(<=s-1), then

    pi1(Y_L)=Z,       pi1(A2 minus Gamma)=Z.

Consequently, with NO indecomposability, primitivity, triple-homogeneity,
reality or polynomial-monodromy classification assumption,

    pi1(A2 minus Gamma) nonabelian
       => L0=R intersect C[t]_(<=s-1)
       => delta_bad >= s-1-floor((s-1)/r).                  (C)

The first implication reduces every nonabelian curve in this coprime class
to canonical R1. It does NOT exclude R1, and its converse is not asserted:
a rigid canonical family can still have cyclic complement.

Unlike C/193--194, this theorem allows PARALLEL classes in a slice. It does
not claim that a distinct-slope certificate exists for every nonrigid
family. The decomposable quartic countercontrol to that claim stays valid.

## 2. The exact reviewed profile input

For any m in L0 consider q_tau=q+tau*m. Every tau member has the same
monic coprime degrees, hence is birational with actual normalization A1.
The reviewed conductor local-profile theorem C/265 supplies a neighborhood
of tau=0 in which:

- each original non-nodal point persists at its fixed normalization
  preimages, hence at a fixed p-coordinate;
- every original ordinary node persists as an ordinary node;
- these points exhaust the fixed total finite delta (r-1)(s-1)/2.

Thus there are NO new non-nodal finite points anywhere for sufficiently
small tau. This is global in the finite target plane, not merely inside
chosen balls: the retained points and nodes already use all the delta.
Let B be the finite set of p-coordinates of the original non-nodal points.
Every nearby non-nodal point must have u in B. Moving residual nodes are
allowed and will not be counted as fixed-parameter constraints.

This is the only family-persistence input used in the next lemma. It is
the unchanged local-algebra plus global-delta result of C/265, not a
fresh unproved assertion that an arbitrary jet family is equisingular.

## 3. No persistent finite triple concurrence

Take any m in L0. Over a sufficiently small Zariski-open U in the u-line,
p(t)=u has r distinct roots, and the q-values on them are distinct. The
latter follows from C(p,q)=C(t). Exclude B as well. Consider any irreducible
component T of the finite ordered-distinct-triple root cover over U.
Write m_i=m(t_i), q_i=q(t_i) as regular functions on T.

We claim that either all three m_i agree identically (three parallel
lines), or

    det[(1,m_i,q_i)]_(i=1,2,3)

is NOT identically zero on T. If exactly two m_i agree generically, the
claim follows immediately by expanding the determinant and using distinct
q-values. Suppose all three slopes are distinct generically but the
determinant vanishes identically. Then the rational function

    tau(T)=-(q_1-q_2)/(m_1-m_2)

makes q_i+tau*m_i equal for all three roots.

If tau(T) is constant tau_*, three distinct normalization points over a
generic u have the same (p,q_tau*) image. That contradicts the birationality
of EVERY fixed-degree coprime member, including tau_*.

If tau(T) is nonconstant, its image on any nonempty open of the irreducible
curve T contains a nonempty Zariski-open subset of the tau-line. Delete
the finite exceptional root/slopes loci first. Therefore this image
contains arbitrarily small nonzero tau, with finite u outside B and three
distinct normalization points mapping to one target point. Such an image
point has at least three analytic branches, because the parametrization
is the actual finite birational normalization. It is not an ordinary
node. This contradicts section 2.

Both possibilities are impossible. Since the root covers have finitely
many components and a nonzero function on each curve has finitely many
zeros, one can choose a common u0 for which the arrangement

    v=q(t_i)+tau*m(t_i),  p(t_i)=u0,

has distinct lines, possible parallel classes, and ONLY ordinary finite
double intersections. Fourfold concurrence is excluded because it
contains a triple. No escape-to-infinity assumption was used to hide an
extra singularity: any finite point at any finite parameter consumes the
already exhausted finite delta budget.

## 4. Parallel classes give an ACTUAL marked product

Suppose m is not in R. Since C[t] intersect C(p)=C[p], put

    h=[C(p,m):C(p)]>=2, k=[C(t):C(p,m)], r=h*k.

At a generic u0, the m-values give h distinct slope classes, each of k
roots. All q-values are distinct. Section 3 makes all intersections
between distinct classes ordinary and mutually distinct.

Let A_j be the union of the k parallel lines in class j, and A their
whole union. Each A_j has complement C x (C minus k points), with group
F_k. The union of any subset of classes meets a further class in exactly
the product of their degrees, all distinct finite points. The
Oka--Sakamoto product theorem therefore gives abstractly

    pi1(C^2 minus A) ~= product_(j=1)^h F_k.                 (P)

It is essential to identify the factor markings, not just their abstract
isomorphism type. Consider the NATURAL map to the product of class
complements, induced by forgetting every other class. On the common
vertical fibre tau=0, a meridian about q(t_i) maps only to its own class
factor; in other factors its small circle surrounds no deleted point.
The meridians belonging to a class generate that factor, since forgetting
the other punctures on this vertical line is onto. Hence the natural
product homomorphism is SURJECTIVE.

The target product of finitely generated free groups is Hopfian. Together
with (P), this proves the natural map is an isomorphism. In particular,
the subgroups generated by the actual based meridians of the different
classes are normal, mutually commuting factors in the SAME fibre frame.

Here the arrangement used by the universal fibre-surjection argument is the
whole affine subspace slice `u=u0` in the `(tau,u)` base.  The line
`tau=0` is used only to read the common marked vertical-fibre meridians; it
is not being substituted for that affine subspace slice.

For completeness, no hidden marking theorem is contained in the Hopfian
step. A free group is residually finite: realize a nonempty reduced word
as a path on distinct vertices, extend each generator's partial injective
edge map to a permutation of that finite set, and the word moves its
initial vertex. Finite direct products retain residual finiteness. A
finitely generated residually finite group is Hopfian: a surjective
endomorphism permutes the finite set of index-n normal subgroups by
inverse image. If a nontrivial kernel element were separated by one such
subgroup N, a positive iterate fixing N under inverse image would force
the kernel element into N, a contradiction. Thus the needed surjective
endomorphism has zero kernel.

Primary import, read at theorem and proof level on 21 September 2026:
M. Oka and K. Sakamoto, Product theorem of the fundamental group of a
reducible curve, J. Math. Soc. Japan 30(4) (1978), 599--602,
DOI 10.2969/jmsj/03040599. Section 1 states the maximal distinct finite
intersection hypothesis; section 2 proves the product. The PDF theorem
page 599 and the presentation proof on page 601 were visually inspected.
https://www.jstage.jst.go.jp/article/jmath1948/30/4/30_4_599/_pdf
Only the abstract product is imported; the natural marking is proved
above. This is not a product claim for an arbitrary original nonproper
curve or for its union with another component. Novelty is not assessed.

## 5. Monodromy identifies the normal commuting factor images

Let Y_m be the universal incidence complement for the one-parameter line
q+tau*m, over the affine base C^2_(tau,u). Its resultant is monic in v.
The global root-bound section and generic-fibre surjection from C/125
(or the explicit proof in the two-block note) show that the chosen fibre
pi1 surjects onto G=pi1(Y_m). Since that fibre lies in the arrangement
slice of section 4, its product group also surjects onto G.

Let N_j be the image of the marked j-th factor. Then the N_j are normal,
mutually commute, and generate G. Over tau=0, choose actual u-loops
avoiding the finite discriminant values of p and the q- and m-values.
Their root monodromy is transitive on the h intermediate-field blocks: a
block system invariant under the regular cyclic r-cycle is the coset system
of a subgroup of that cyclic group, and the r-cycle acts transitively on
those cosets.
The full r-cycle at infinity alone acts transitively on these blocks.

Transport sends each based fibre meridian to a conjugate of a meridian
in the transported block. The lifted base loop is nullhomotopic in Y_m:
it is lifted by the section which extends over the entire contractible
base. Thus those meridians are equal to their transported conjugates in
G. Normality of every N_j absorbs the conjugators. A block-moving loop
and its inverse therefore give N_i=N_j, and block transitivity gives

    N_1=...=N_h=G.

As h>=2 and different factors already commute, G is abelian. The root
incidence image is a closed irreducible hypersurface (finiteness follows
from the monic equation p(t)-u). Its positive-meridian H1 is Z. Hence

    pi1(Y_m)=Z.

This uses actual loops and the marked product map; neither an unbased
incidence graph nor a finite permutation fingerprint replaces them.

## 6. Same-family transfer and quantitative consequence

The line family sits inside the full affine canonical L and contains a
whole generic fibre of Y_L. The monic fibre-surjection lemma therefore
makes pi1(Y_L) a quotient of pi1(Y_m)=Z. The irreducible-incidence meridian
again rules out a finite cyclic quotient. Thus pi1(Y_L)=Z.

The unchanged C/265--266 canonical member adapter identifies this with
pi1(A2 minus Gamma). Its member-isomorphism argument does not require
the old small-conductor cutoff; only that old certificate producer did.
This proves Theorem C.

CRT on the fixed conductor jets gives dim_C(C[t]/I)=delta_bad. Restricting
to degree below s yields dim_C L0>=s-delta_bad. Canonical rigidity gives
its dimension 1+floor((s-1)/r). This proves the inequality in (C).

For an actual plane Keller map with COMPLETE irreducible reduced nonproper
divisor Gamma, the reviewed cyclic-complement source theorem excludes the
nonrigid case in source degree >1. No plane source is pulled back under a
noninvertible target map; no new family member is declared a Keller
nonproper divisor. The result is an original-source necessary restriction.

## 7. Decisive controls and limits

The canonical decomposable quartic p=t^4-2t^2, q=t^5, m=t^2 has two parallel
classes at u=8 and gives the explicit product slice of the two-block note.
It still has NO distinct-slope certificate from its canonical directions.
It is therefore a control separating this new consumer from C/193--194.

The local-algebra hypothesis matters. For p=t^9, q=t^10, m=t^4, a triple
(t,omega*t,omega^2*t), omega^3=1, is concurrent when tau=-t^6, u=t^9.
Thus tau^3+u^2=0 produces new triple points for arbitrarily small nonzero
tau. Here m is NOT in the original local algebra C[[t^9,t^10]]. The
original delta 36 can drop at the origin to 12, freeing budget; section 2
is unavailable. This is not a counterexample to the canonical theorem.

The all-member birationality hypothesis matters independently. Take
p=t^3, q=t^6+t^4, m=t^4. The original is birational and m belongs to its
local algebra. The line slice has triple concurrence at the CONSTANT
parameter tau=-1, where q_tau=p^2 and the degree-(3,6) parametrization
becomes nonbirational. Coprime fixed degrees exclude exactly this failure.
This blocks a silent extension to special/noncoprime infinity.

Without the exchanging-loop relations, a product of nonabelian free
groups need not be abelian. Without cross-factor commutation, conjugate
or identical subgroup generators need not force abelianity. The exact
finite controls in check_parallel_profile_20260921.py test both mutations.

This removes the monodromy/decomposability split ONLY for the canonical
coprime reduction. Heavy R1 source forcing, noncoprime/special infinity,
and reducible/intersecting complete supports remain unresolved. No
converse from rigidity to nonabelianity or finite all-degree classification
is claimed. C/283 reviews the earlier independent mechanism, not this one.

Review separately: the nonconstant concurrence-parameter contradiction;
the actual marked product/normal-factor argument; and the unchanged
canonical member-to-source composition. All new status remains AUTHOR.

END OF CANONICAL PARALLEL-SLICE RIGIDITY NOTE.
