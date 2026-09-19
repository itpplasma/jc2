# A ramified-only cycle: global monodromy versus the source Euler budget

20 September 2026. **AUTHOR-PROOF; fresh independent review required.**
This continues d351a10d, 7aaf433b and 37e833f4. Before writing, the changes
since 37e833f4 were fetched, including the concurrent heavy-prime/Euler
adapter, nonmonic valuation algebra and semigroup-gap work. The SG04 note
was reread to distinguish its theorem about the NONPROPER divisor from the
new theorem here about the BRANCH divisor of the actual finite normalizer.

This is a source-global obstruction, not another local cancellation test.
It rules out the index-six distribution left by the preceding note and
strengthens the heavy-component budget in arbitrary degree. Historical
novelty is not claimed. The classical imports are stated and sourced below.
No unrestricted positive-jet exclusion or JC2 proof is asserted.

## 1. The two target curves must not be confused

Fix one hypothetical polynomial Keller map

    F:X=A2 -> T=A2,  J(P,Q)=1,
    X subset Y --pi--> T,
    N=[C(x,y):C(P,Q)]>1,

where Y is the ACTUAL finite normalization. Let D be the nonproper-value
curve, and let B be the reduced branch-value curve of pi. These are not
assumed equal. If E_j are the missing primes, with transverse indices e_j,
then

    B=union of pi(E_j) for those j with e_j>1,
    B subset D.                                        (1)

A target component represented only by unramified missing primes belongs
to D but not B. It must not be used to manufacture a cycle in B.

Retain the actual boundary package at its recorded scope:

- Y minus X is a disjoint union of smooth affine lines E_j;
- pi is finite flat of degree N, with local fiber lengths d_q;
- E_j -> D_i factors through a finite map of affine-line normalizations,
  of degree f_j and local curve degree k_q;
- epsilon_q=d_q-e_j k_q>=0, and

      N-1=sum_j e_j f_j+sum_q epsilon_q;                (2)

- each D_i has normalization A1, and no D_i is isomorphic to A1.

The root/boundary and Euler proofs are the upstream inputs, not results
proved again here. Review165 is recorded on current main for the adapter
and repaired Euler identity. The no-A1 statement is the classical Chau
input already checked in SG04/review134.

For (1), use purity of the branch locus: a finite generically separable
map from a normal surface to the smooth plane has no extra isolated
non-etale value outside its divisorial branch locus. All ramified primes
are outside the Keller open X, and their characteristic-zero generic
ramification is exactly e_j>1. If B were empty, the connected finite etale
cover of C2 would have degree one, contrary to N>1.

## 2. Exact curve-classification import

Arzhantsev--Zaidenberg, *Acyclic curves and group actions on affine toric
surfaces*, arXiv:1110.3028v2, section 1.1, Corollary 1.2 and Theorem 1.3,
records the following classical classification:

A disconnected reduced plane curve with simply connected components is
polynomially equivalent to parallel lines. A connected simply connected
reduced curve is equivalent either to a comb y^epsilon p(x)=0 or to
x^epsilon_x y^epsilon_y product_i(y^a-kappa_i x^b)=0, with coprime positive
a,b and distinct nonzero kappa_i.

Consequently a nonempty curve with NO A1 component whose components are
simply connected as topological spaces must be connected and have the
form

    product_i(y^a-kappa_i x^b)=0,   a,b>1, gcd(a,b)=1,   (3)

after a polynomial target automorphism. It admits the positive-weight
contraction (x,y)->(t^a x,t^b y), and all its irreducible components meet
at the origin. This consequence is the only classification input used.

READ DEPTH: the primary coauthored article's section 1.1 and its theorem
statements were read in full HTML. Its citation [55] identifies the original
Lin--Zaidenberg theorem; that original 1983 proof was not reconstructed in
this run. The classification is an explicit imported theorem, not a new
result of this project. SG04 already imports part of this same literature.

Primary sources:
https://arxiv.org/html/1110.3028v2
M.G. Zaidenberg, V.Y. Lin, Soviet Math. Dokl. 28 (1983), 200--204.
Purity, with the normal-source/regular-target hypotheses:
https://stacks.math.columbia.edu/tag/0BMB

## 3. A local-to-global monodromy lemma with an actual fiber partition

**Lemma 1.** Let pi:Y->C2 be finite, with Y normal and irreducible, etale
off its branch curve B. If, for a sufficiently small ball W about p,

    pi_1(W minus B) -> pi_1(C2 minus B)                 (4)

is surjective, then pi^-1(p) has exactly one point.

**Proof.** Choose a common basepoint in W minus B and a generic fiber of
N points. The global covering is connected, since pi^-1(C2 minus B) is a
nonempty open subset of an irreducible normal complex variety. Its actual
monodromy action is therefore transitive.

For W small enough, properness of pi decomposes pi^-1(W) into disjoint
neighborhoods of the finitely many points q over p. Each contributes a
nonempty block of d_q nearby sheets. Analytic continuation along a loop in
W minus B preserves EACH such block, regardless of whether a block itself
has further local orbits. If (4) is onto, the full global monodromy group
preserves all of these same blocks individually. Transitivity permits only
one nonempty block. Thus there is only one q, and d_q=N. QED.

The blocks are the actual local factors of ONE finite map. No synthetic
permutation representation or replacement of a stabilizer by a cyclic kernel
is used.

**Lemma 2.** A curve in the global positive-weight form (3) satisfies (4)
at its vertex p=0.

**Proof.** Positive real scaling preserves the complement and moves every
compact loop into an arbitrarily small ball. Start with a basepoint already
in that ball. Its path under scaling stays inside the ball and outside B.
Conjugating the scaled loop by this basepoint path gives a loop in W minus B
representing the original global class. This proves surjectivity. It does
not assume a local Euler vector field extends globally: the actual global
scaling action was obtained by the imported polynomial equivalence. QED.

## 4. The branch curve itself must have a finite identification cycle

**Theorem 3 (ramified-only cycle).** Under the actual-source package of
Section 1, at least one connected component of B is not simply connected.
Equivalently, the finite normalization identification graph of B has a cycle:

    beta_1(G_B)>=1.                                    (5)

This strengthens SG04's corresponding requirement for G_D.

**Proof.** Suppose every connected component of B is simply connected.
Since B is a union of irreducible components of D, it has no A1 component.
Section 2 puts B in form (3). The target polynomial automorphism preserves
N, the same actual normalizer, all transverse and residue-cover degrees,
and Keller etaleness. It is not a source coordinate change or a claim of
preserving a fixed RNS degree sector.

Lemmas 1--2 show that pi^-1(0) consists of one point q and d_q=N.
For EACH irreducible branch component B_i, choose a ramified missing prime
E_j dominating it. The finite map E_j->B_i is surjective, so E_j has a point
over the vertex. If B had two components, two different missing primes would
pass through q, contradicting their disjointness. Thus B is irreducible.
The same argument shows that only one missing prime E lies over B.

The normalization of the monomial cusp B has precisely one point over its
vertex. The finite curve map E=A1 -> B^nu=A1 of degree f therefore has only
one point q over that normalization point. Its local curve degree is k_q=f.
Consequently its contribution to (2), including its excess at q, is

    e f+epsilon_q=e f+(d_q-e k_q)=d_q=N.

Every other summand in (2) is nonnegative. Hence (2) would give N-1>=N,
a contradiction. This proves the topological assertion.

Finally every component of B has normalization A1, being a component of D.
The finite normalization graph argument already proved in SG04 therefore
applies to B as well: its first Betti number counts the finite identifications
and is positive exactly when one component is not simply connected. QED.

The contradiction compares TWO evaluations of the SAME local factor:
global monodromy forces d_q=N, whereas original-source Euler characteristic
leaves at most N-1 available for that factor's boundary contribution.
Unramified missing components elsewhere cannot repair the deficit; they
add nonnegative summands and do not change the branch-complement monodromy.

## 5. Every heavy prime forces another RAMIFIED target component

**Corollary 4.** Suppose an actual missing prime has e>N/2. Then there is
another target component of B, represented by another missing prime of
index at least two. In particular unramified missing components alone
cannot accompany a heavy prime.

**Proof.** The generic budget gives f=1. If two distinct points of E mapped
to the same target point, their local degrees would consume at least 2e>N
sheets. Thus E=A1 maps finitely and injectively to its image D_i, which is
homeomorphic to A1 and therefore simply connected. Since e>1, D_i belongs
to B. If B had no other component, it would violate Theorem 3. Thus some
other branch component has a ramified missing prime over it. QED.

With the additional local-rigidity input explicitly imported in the
concurrent heavy-missing-primes-and-classical-euler-adapter.md (Orevkov's
Lemma 5.2: d_q=e implies a smooth locally embedded boundary image), a heavy
prime also has a point with epsilon_q>=1. Together the two contributions
now spend at least

    N-1 >= e + 2 + 1,

so

    e<=N-4 for a heavy prime.                           (6)

For N>=7 this gives e_j<=N-4 for EVERY missing prime: a nonheavy prime has
e_j<=floor(N/2)<=N-4, while a heavy one satisfies (6).
This last corollary retains the Orevkov local-rigidity adapter as an explicit
additional dependency. It is not a new claim to have audited the original
paper. It strengthens the concurrent N-3 bound by requiring a ramified,
not merely missing, second component.

## 6. The smooth index-six survivor is excluded

Theorem 6 of low-cost-quadratic-germs-and-smooth-index-five-seven.md showed
that an actual missing component smooth in Y with e=6 and N<12 would force

    N=11,
    heavy E: e=6,f=1, one cusp with d_q=9,epsilon_q=3,
    exactly one other missing E': e'=f'=1,
    all remaining excesses zero.                        (7)

The heavy component's image is injectively normalized by A1. The only
ramified component in (7) is E, so B is precisely that simply connected
image. Theorem 3, or Corollary 4, excludes (7). Therefore

    Y smooth along E, e=6 => N>=12.                     (8)

Combined with the preceding author result for indices five and seven:

    Y smooth along E and e in {5,6,7} => N>=2e.         (9)

No index in (9) denotes the global field degree. No assertion that all
normalizer points are smooth is made when only one E is under examination.
The new exclusion uses the actual ramified-only cycle, not a false local
bound d>=2e-2; the local control with e=6,d=9 remains valid.

More generally, in the classified transverse quadratic type

    e=s(j+1), d=2e-s, epsilon=e-s,

a hypothetical heavy E has f=1 and requires another ramified component of
weight at least two. Hence

    N-1 >= d+2,   N>=2e-s+3.                            (10)

For s=3, (10) is N>=2e and contradicts heaviness. Thus the ENTIRE s=3 family
is excluded as a heavy missing component in arbitrary index, although its
finite local germs exist for every j>=1. This is a polynomial-source global
restriction, not an attempted local impossibility theorem.

## 7. Mandatory controls and the still-open class

The polynomial control with U=u^2+v^3, V=-2u^3/9-u v^3/3 has branch cusp B
and a unique vertex fiber of local and global degree nine. It therefore
satisfies Lemma 1 perfectly. Removing its critical axis gives A1 x G_m,
not A2: its source Euler characteristic is zero. Its weight six plus excess
three totals nine, with no erroneous N-1 deficit. This explains exactly
why it does not contradict Theorem 3.

Localized Jacobian-one controls likewise cannot supply the original-source
Euler term. A target-only graph cannot supply the actual transitive monodromy
and local fiber partition. The theorem allows genuine cycles in B, including
nodal components and cycles among several ramified images; it neither claims
those cycles are inconsistent nor treats a cusp as a finite identification.

The same-source nonmonic g=n=1 realization problem remains open. The next
object is a shortest cycle in G_B, carrying the full actual missing weights,
retained primes, local degrees and source equations. A cycle supported only
on unramified missing images is now insufficient. Non-Morse types with s>=4,
higher-order local germs, cyclic quotient points, and unbounded source jets
are not eliminated by (5)--(10).

## 8. Review contract and execution

Fresh review must check:

- B in (1) is the FULL actual finite-map branch curve, not the nonproper
  curve or an arbitrary selected discriminant; purity excludes isolated
  non-etale values outside it.
- The Lin--Zaidenberg classification consequence, including disconnected
  B and exclusion of all comb/line alternatives using the actual no-A1 input.
- Basepoints in the scaling proof of (4), the disjoint local fiber blocks,
  transitivity of the global cover, and the use of boundary disjointness.
- k_q=f follows from the singleton fiber over the unique cusp normalization
  point; it is not inferred from an arbitrary local degree equality.
- The distinction between the theorem's boundary/Euler inputs and the extra
  Orevkov local-rigidity input used only for (6).
- The index-six application uses all cases proved in the preceding author
  note, not an assumption that every quadratic germ is Morse.

All new assertions remain AUTHOR-PROOF pending that review. The classical
curve classification and purity are imported theorems with primary sources
read; no historical priority is claimed. No CAS or full repository gate was
executed in this connector-only run. The already recorded DNS failure prevented
a full checkout. Existing independent reviews and the canonical graph are
not edited or promoted by this file.
