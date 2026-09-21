# Local capacity and the irreducible immersed-normalization exclusion

21 September 2026. DISCOVER / AUTHOR-PROOF; independent review pending.
Initial inputs: packets 01 and 02 in this directory. Source refresh before
writing: main@9a4c6ef64beed24227f0ed6681edca78d449f5a9. Only parallel
union fingerprints changed since 74ba6edc; the boundary inputs are unchanged.
This is a new consequence of the actual local-branch budget, not an
independent review of that budget.

## 1. A pointwise capacity bound, with arbitrary analytic singularities

Retain packet 01's normal finite cover pi:Y->C^2, actual smooth etale open
X=Y\M, full SNC missing boundary and its rational-homology-sphere condition.
For each complete target component D_i, set

    m_i=mu-d_i,

where d_i is its actual generic retained degree. At a finite singular point
p, let b_{i,p} be the number of ANALYTIC branches of D_i and n_p the number
of actual X-points above p. Packet 01 gives, without ordinary-singularity
or product-group hypotheses,

    mu = n_p + Delta_p + sum_i b_{i,p} m_i.                 (1)

In particular

    sum_i b_{i,p} m_i + Delta_p <= mu.                     (2)

This is a genuine local capacity inequality: the missing sheet sets for
different analytic branches cannot overlap in one normal local cover germ.
The multiplicity b_{i,p} is retained even for self-intersections of one
irreducible component. Intersection multiplicity is NOT substituted for
number of analytic branches.

If the component normalizations are A^1 and chi(X)=1, the global identity is

    sum_i m_i + sum_p Delta_p = mu-1.                     (3)

Equations (1)--(3) are compatible in general. They are not a proof of JC2.

## 2. Irreducible capacity forces defects away from each collision

Suppose the COMPLETE D is irreducible and its normalization is A^1. Write
m=mu-d and b_p=sum_i b_{i,p}. Equations (1)--(3) give exactly

    n_p = 1 + sum_(q!=p) Delta_q - (b_p-1)m.               (4)

Hence every finite point with b_p>=2 forces

    sum_(q!=p) Delta_q >= (b_p-1)m-1.                     (5)

This includes a collision of singular branches, not just ordinary nodes.
The defect AT p cannot pay this inequality; the required defect lies at
OTHER points. If all branches at p are smooth, Delta_p=0 but (5) remains.

Do not sum (5) over p as if the defects on its left were disjoint. The same
Delta_q can occur in several such inequalities. This is a capacity
constraint, not an unjustified additive lower bound.

## 3. All-degree exclusion of immersed irreducible polynomial curves

**Theorem.** Assume the actual source/normalization/boundary interface in
packet 01, with D irreducible, normalization A^1, nonempty retained set,
and every finite analytic branch of D smooth. If pi_1(X)=1 and chi(X)=1,
then mu=1.

The boundary homology premise follows from packet 02's actual connected
completion/collar argument. The conclusion is independent of coprimality
of coordinate degrees, the number of Puiseux pairs at infinity, the Nori
inequality, the Orevkov invariant, and any braid or product presentation.
Finite singularities may have arbitrary numbers of smooth branches and
arbitrary tangency orders. The normalization is an immersion, but is not
assumed injective.

**Proof.** Packet 01's smooth-branch lemma makes every Delta_p zero.
Equation (3) gives m=mu-1 and d=1.

If D has a finite singular point, it must have at least two analytic
branches: an irreducible reduced plane germ with just one smooth branch
is itself smooth. Equation (1) there says

    n_p=b_p-(b_p-1)mu >=0.

For mu>=3 and b_p>=2 this is negative, a contradiction. The only possible
nontrivial arithmetic case is mu=2, b_p=2, n_p=0. In that case d=m=1.
The total generic degree over D is two. The one retained degree is
unramified. The total missing degree one is a sum of positive integers
 e_j f_j, so it consists of one prime with e_j=f_j=1. All divisorial
ramification is therefore absent: pi is etale off D by hypothesis and
unramified at every height-one point over D. The target is regular and Y
normal, so purity of the branch locus makes the FINITE map pi etale
everywhere. A connected finite etale cover of C^2 has degree one. This
contradicts mu=2.

If D has no finite singular point, its finite normalization map from A^1
is an isomorphism, so D is a smooth embedded A^1. Abhyankar--Moh--Suzuki
straightens it to a coordinate line by a polynomial target automorphism.
Consequently pi_1(C^2\D)=Z with a component meridian as generator. In a
transitive finite cyclic action a generator having a retained fixed sheet
forces degree one. This completes the proof.

An equivalent way to dispatch the singular case is that, for an irreducible
complete branch divisor in degree mu>1, purity forces some ramification
index e>=2 and thus m>=2. Equation (5) with zero defects would force m<=1.
The detailed degree-two argument above leaves the exceptional arithmetic
case visible.

The theorem does not apply to just one component of a reducible D. Other
components can alter both the Euler budget and the local monodromy; the
complete-divisor hypothesis must remain literal.

## 4. Exact classical imports and provenance

The only smooth-curve straightening theorem used in section 3 is
Abhyankar--Moh--Suzuki. A primary research reproof was read at the exact
statement in Karol Palka, A new proof of the theorems of Lin-Zaidenberg and
Abhyankar-Moh-Suzuki, arXiv:1405.5391v2 (9 February 2015), Theorem B,
printed p.1. It says an algebraic curve in C^2 isomorphic to C^1 is x=0
in algebraic coordinates. The theorem page was read in parsed text and
visually inspected. https://arxiv.org/pdf/1405.5391v2
No claim is made that this classical theorem has been reproved in this lane
or formalized in Lean.

Purity was checked directly in the Stacks Project, Lemma 58.21.4,
tag 0BMB: normal source local ring, regular target local ring, quasi-finite
map, equal positive local dimensions, and unramifiedness at height-one
specializations imply etaleness. Finite dominant maps of these surfaces
meet the dimension hypothesis; residue extensions over C are separable.
https://stacks.math.columbia.edu/tag/0BMB
The connected finite-etale cover of C^2 is trivial by its analytic covering
space and simple connectivity. No birationality or Galois hypothesis is used.

The boundary-separation mechanism has Borisov antecedents as recorded in
packet 01. This consequence may also have prior literature formulations;
its novelty is UNRESOLVED, not claimed from the absence of a search hit.

## 5. What a surviving irreducible case must still do

The theorem forces an intrinsically singular finite analytic branch in any
remaining irreducible polynomial case. Such a branch can coexist with
multi-branch points; its Delta need not vanish, and (5) describes the
cross-point constraint. Those mixed cases are NOT excluded here.

For comparison, an irreducible curve with A^1 normalization and a single
analytic branch at every point is topologically contractible: normalization
is finite and bijective, hence a proper homeomorphism on complex points.
Palka's Theorem A, same page, identifies it in polynomial target coordinates
with x^n=y^m, gcd(n,m)=1. This is a classical route into the repository's
separately reviewed complete meridional-link sector. Any application must
transport the actual source map and retained labels, and must not retain an
old fixed-frame degree passport after a polynomial target change. The
link-source exclusion itself is not re-proved in this packet.

Thus, after that separately supplied classical link consumer, the surviving
irreducible geometry must have BOTH intrinsic branch singularities and
finite multiple-branch points. Reducible unions remain governed by (1)--(3),
not by a claim that all their componentwise exclusions descend.

Proposed evidence node: T123_IMMERSED_IRREDUCIBLE_EXCLUSION,
AUTHOR-PROOF / pending review. Parents: actual missing-boundary tree and
arbitrary local branch budget; T1/T2 compact core; AMS; purity. Consumer:
irreducible nonprimitive/higher-contact geometry. This node does not promote
the universal T123 root or JC2 and is not a replacement for its independent
source-applicability review.
