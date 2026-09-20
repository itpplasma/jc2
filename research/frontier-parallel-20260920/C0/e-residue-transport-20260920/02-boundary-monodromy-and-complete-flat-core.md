# E continuation: actual boundary monodromy and the complete flat residue core

20 September 2026. **AUTHOR-PROOF; fresh independent Luna review required.**
Authoring route: GPT-6 Astra Pro. Novelty: **NOVELTY-UNRESOLVED**.
No mathematical CAS, repository gate, Lean or independent review was executed.

Dependency: packet 01 in this directory, commit
`58b6e608d153eb26ce40e97f09b818d7546c7a9a`, remotely fetched blob
`384133314175f8365b0b9bccdf6a3165881f4837`.
Subsequent live main: `57aae66600bbdfc89caf97e3cde46a30c2202fd8`.
Pre-write main: `0b29f37d47a931aa0812acb6a8a42151d15ba253`.
The comparisons add B0 and E-GENERIC work/reviews and dashboard entries;
none changes packet 01 or the normalization/projection inputs used here.
E-GENERIC/10 was read at statement level but is NOT an input: the argument
below uses the normalization of each boundary image, not an assertion that
its possibly singular coordinate ring is already C[w].

This is work on lane E within the original C0 write scope. No shared graph,
plan or literature ledger is overwritten. An exact proposed literature
record appears in Section 10.

## 1. Quantified statement and the three different monodromies

Let F be ONE polynomial Keller map from the original source A2. Fix its
finite normalization X, its original open immersion A2->X, and the complete
reduced nonproper image D. Retain every component, including the images of
unramified missing primes. Suppose D is nonempty. Make the recorded initial
irreducible-fiber target reduction, and only then choose a cofinite allowed
linear direction before constructing the generic fiber. No old RNS degree,
old generic curve or old symmetry is carried through that target change.

Write the resulting coordinates as t=P, q=Q. Write

    D=D_1 union ... union D_r,
    D_i^nu=A1_(w_i),
    (t,q)|D_i^nu=(p_i(w_i),q_i(w_i)),
    n_i=deg p_i, d=sum_i n_i,
    Delta=product_i Delta_i in C[t,q],

where each Delta_i is monic and irreducible in q of degree n_i. The
normalization parametrizations are birational onto their images. They are
not arbitrary higher-degree polynomial parametrizations. The existence of
these affine-line normalizations is the reviewed entire-boundary input.
Their different missing-source residue degrees and ramification indices
remain in the source record; n_i is neither of those and is not the field
degree mu of F.

The value algebra, trace and connection are those of packet 01:

    k=C(t), V=k[T]/Delta, tau=Tr_(V/k),
    c=-Delta_t/Delta_T mod Delta,
    nabla=partial_t+c partial_T mod Delta.

**Theorem BM.** The cofinite initial direction can be chosen so that the
SIMULTANEOUS monodromy of the finite maps D_i^nu->A1_t is

    G_value=product_(i=1)^r S_(n_i).                     (BM)

Every factor acts on its own set of n_i projected boundary points. This is
NOT the mu-sheet monodromy of F and NOT the mapping-class monodromy of the
P-fibers. The support budget for F must not be applied to G_value.

For this same direction, define the component centroids

    zeta_i(t)=(1/n_i) Tr_(C(w_i)/C(t))(q_i).

They are affine functions with CONSTANT coefficients:

    zeta_i(t)=a_i t+b_i, a_i,b_i in C.                    (1.1)

Form the following constant matrix with one column per GLOBAL component:

           [ n_1       ... n_r       ]
    M_D =  [ n_1 a_1   ... n_r a_r   ].                 (1.2)
           [ n_1 b_1   ... n_r b_r   ]

Let U_D=ker_C(M_D). Recall that K_flat in packet 01 is the largest
nabla-stable k-subspace of {u:tau(u)=tau(Tu)=0}.

**Theorem FC.** There is the exact identification

    K_flat = {u in V : u on the roots of Delta_i is u_i(t),
                        (u_1,...,u_r) in k tensor_C U_D}.
                                                               (FC)

In particular dim_k K_flat=r-rank_C(M_D).

Combining FC with packet 01 gives the complete persistent trace list:
for f in the FULL source space Fcal of that packet, strict bounded chains
of all finite lengths exist if and only if

    Tr_src(f)=sum_i u_i(t) (partial_q Delta_i)/Delta_i,
    (u_i(t)) in k tensor_C U_D.                         (1.3)

Tr_src is the actual generic SOURCE field trace k(C)/k(q), not tau.
Every right side of (1.3) has an actual generic source representative in
Fcal, by the full residue-duality argument in Section 6. For each supplied
FINITE chain, packet 01 polynomializes its terms in the original C[x,y]
with one parameter multiplier and the stated Leibniz corrections.

If D is irreducible, K_flat=0. Thus every f with nonzero source trace fails
a strict bounded chain within d-2 steps. This is a theorem about failure
of that transport; it is NOT a contradiction to source existence. The
whole-plane theorem forcing the required bounded step remains open.

## 2. A legitimate initial direction with full component monodromy

Start with the fixed target coordinates (u,v) after the initial polynomial
target change. Write the normalization of D_i as

    w -> (A_i(w),B_i(w)).

For t=u+lambda v, q=v, avoid the finitely many cancellations of leading
coefficients. Then

    n_i=max(deg A_i,deg B_i), deg q_i<=n_i.

Projection of the projective closure from the point (-lambda:1:0) has no
basepoint on the curve for all but finitely many lambda. Its degree is n_i,
and its restriction to the normalization is the polynomial p_i. Finiteness
over t follows directly as well: w_i is integral over C[p_i], so the
intermediate curve algebra C[p_i,q_i] is a finite C[p_i]-module. This gives
the monic equation Delta_i. Birationality of the parametrization identifies
C(D_i)=C(w_i), so there are exactly n_i distinct q-values over generic t.

The needed classical projection theorem is stronger than a generic-center
assertion in P2. Pirola--Schlesinger, *Monodromy of Projective Curves*,
arXiv:math/0312375v2, 21 January 2004, Theorem 1.1 and the following
paragraph, state that an irreducible reduced nonlinear complex plane curve
has only FINITELY many nonuniform projection centers, allowing arbitrary
singularities. Therefore the fixed line at infinity is not trapped in an
uncontrolled exceptional locus. After deleting finitely many lambda, the
normalization projection has full S_(n_i) monodromy for every component.
A line component has n_i=1 and trivial S_1, handled separately.

The theorem's primary HTML and PDF pages 1--2 were inspected. Its full proof
is imported, not claimed as reconstructed here. We check the source adapter:
each projective D_i is irreducible and reduced, nonlinear components are
nondegenerate in P2, the field is C, and the chosen center avoids D_i.
No smoothness of D_i, no Galois hypothesis, and no source-plane
identification is inserted into that theorem.

These are additional FINITE exclusions on the final direction. In the
Keller application they can be intersected with the existing cofinite
irreducible-fiber direction adapter. That adapter is inherited at its
reviewed scope; the present proof does not independently reprove Kaliman.

Full monodromy on each component alone is not yet a direct-product theorem.
A subdirect product can be smaller. The next two sections supply the
missing actual geometric independence.

## 3. Each nonlinear component has an isolated simple fold

Fix a nonlinear component and omit its subscript. Put

    g=gcd(A',B'), R=A'/g, S=B'/g.

R and S are coprime and R/S is nonconstant. Otherwise A' and B' would be
proportional and the image would be a line. In characteristic zero the
rational map -R/S on P1 is separable. Hence for cofinite lambda the roots
of R+lambda S are nonempty, simple, finite, and avoid the finite zeros of
g. They also avoid the normalization preimages of every singular point
of D and every intersection with another D_i. Indeed none of these fixed
parameters is a root for all lambda, since R and S are coprime.

At each such root p'=g(R+lambda S) vanishes simply, so the normalization
projection has a simple ramification point of index two. Its image is a
smooth point of the COMPLETE curve D. The roots move nonconstantly with
lambda; a constant root for all lambda would be a common zero of R,S.

We must also exclude collisions of its critical VALUE with a critical
value on the same or another component. This is a finite exclusion, with
the following direct proof. Work on a finite algebraic cover of an open
lambda-line that labels all moving roots. Along any critical root w(lambda),

    d/dlambda [A(w)+lambda B(w)] = B(w),                (3.1)

because the coefficient of w' is p'(w)=0. The same identity holds for a
fixed critical parameter in g=0.

If two critical-value functions coincide identically, (3.1) makes their
B-values equal; the value equality then makes their A-values equal. For
two DIFFERENT components this common point lies in their finite intersection,
forcing both image functions to be constant, which is impossible for the
moving smooth parameter. For two distinct parameters on the SAME component,
equal image coordinates can occur only above its finite noninjectivity
locus. A normalization is an isomorphism over the smooth locus. Again a
moving smooth parameter cannot remain in that finite set. Comparison with
a fixed singular critical parameter gives the same contradiction.

There are finitely many algebraic critical-value functions on the chosen
finite cover. Distinct algebraic functions coincide at only finitely many
points, so their bad lambda-values form a finite set. After excluding it,
every chosen smooth simple fold has a critical value not shared by ANY
other ramification point of ANY normalization map.

Persistent ramification at singular branches is NOT removed by this
argument. All such points and their values remain in the complete record;
we only isolate at least one additional simple fold on each nonlinear
component. Ordinary nodes can give a repeated root of the plane equation
Delta at an unramified normalization fiber; their local normalization
monodromy is then identity, not an invented transposition.

## 4. Proof of simultaneous direct-product monodromy, with paths and infinity

Fix an actual complex base value t_* outside all ramification values and
all finite singular-image values. Label every point in every normalization
fiber there. Take one based path to a small disk around the isolated fold
of component i, one positive meridian in that disk, and the reverse path.
Its permutation in G_value is a transposition in block i and the identity
on every other block: their finite normalization maps are unramified over
that disk. This uses one literal base and its transported labels.

The projection of G_value to S_(n_i) is onto by Section 2. Conjugating this
based fold permutation by elements of G_value therefore gives EVERY
transposition in block i, still the identity on all other blocks. These
conjugates generate the embedded factor S_(n_i). Repeating for each i gives

    product_i S_(n_i) subset G_value subset product_i S_(n_i),

which proves BM. No replacement of a conjugated meridian by its unbased
local name is made. The conjugation is an operation inside the genuine
based monodromy image.

The point t=infinity is not deleted from the bookkeeping. Each p_i is a
polynomial of degree n_i, so its projective normalization has one point
above infinity of that index. Its infinity permutation is an n_i-cycle.
With any complete positively oriented based finite-meridian system, the
infinity word is the inverse of their ordered product. The direct-product
proof uses actual finite meridians and therefore automatically respects
this SAME permutation relation. It does not append an inconsistent extra
identity for infinity or transfer this relation to F's mu-sheet group.

## 5. Component centroids and the exact flat-core computation

### 5.1 Why the centroids are affine

Because deg q_i<=deg p_i=n_i, polynomial division gives

    q_i=a_i p_i+R_i,    a_i in C, deg R_i<n_i.

In the monic equation for the roots of p_i(w)-t, only the constant
coefficient depends on t. Newton sums of w^j for 0<=j<n_i therefore lie
in C. It follows that Tr(R_i) is constant, proving (1.1). This is a
complete trace calculation, not an assumption that distinct boundary
components have equal centroids.

### 5.2 Stable subspaces become constant after splitting

Take the actual splitting field K/k of Delta. Its constants under the
extended delta are C: a function in a one-variable algebraic function
field with zero characteristic-zero derivative is constant, and C is
algebraically closed. Over K, V splits as K^d and nabla is coefficientwise
delta in the root-evaluation basis. The split idempotents are horizontal;
differentiating an idempotent relation verifies this directly.

Any nabla-stable K-subspace W has a reduced row-echelon basis with a fixed
pivot set. Differentiate the basis rows. Their pivot entries have derivative
zero, and their derivatives lie in W. A vector in W with all pivot entries
zero is zero. Thus every basis row is constant, and W=K tensor_C W_0 for
a constant subspace W_0 of C^d. If W descends from k, W_0 is invariant under
the ACTUAL permutation group G_value. This argument avoids assuming that
a generic rank computation certifies a stable subspace.

### 5.3 The symmetric factors eliminate within-component residue variation

Apply this to K_flat. It is contained in the hyperplanes

    sum_j u_j=0, sum_j alpha_j u_j=0                   (5.1)

over K. Suppose a vector w in W_0 has two unequal entries in the same
block i. The difference between w and its image by that block's
transposition is a nonzero multiple of e_j-e_l. G_value contains the
ENTIRE embedded S_(n_i), so all such difference vectors in block i
belong to W_0. Equation (5.1) would then give alpha_j-alpha_l=0, contrary
to separability of Delta. Consequently every vector of W_0 is constant
on each block.

Let its block values be beta_i in C. Equations (5.1) become

    sum_i n_i beta_i=0,
    sum_i n_i (a_i t+b_i) beta_i=0.

The second equality is a polynomial identity in the transcendental t,
so its coefficient of t and its constant coefficient both vanish. These
are exactly M_D beta=0. Conversely every vector in U_D satisfies these
equalities, and its k-span is nabla-stable because the block idempotents
are horizontal. Maximality from packet 01 proves FC.

The splitting-field argument uses every root and its actual Galois action.
It does not identify two conjugate roots as one point or replace the
entire source boundary with the value set before taking residues.

## 6. The persistent residues really have complete source representatives

For clarity we provide the necessary full-space residue-surjectivity
adapter, rather than infer it from necessary balances alone. Work after
finite separable splitting, with the COMPLETE E,Z,Sigma of packet 01.
Let J_Z be the direct sum of all jets O_b/(z_b^e_b), and let A_const be
the subspace of independently chosen constants at every individual b.
Consider the full evaluation map

    ev:L(E)->J_Z.

If h in L(E) has constant e_b-jets at every finite b, then dh/dq is
regular at each b, at all unmarked finite points, and at every pole of q.
At a pole of order m, both dh and dq have order at least -m-1, with dq
of exactly that order. At b the orders are at least e_b-1 and exactly
e_b-1. Thus dh/dq is a global regular function on C, hence a scalar.
Characteristic zero and geometric integrality give

    ev^(-1)(A_const)=span{1,q}.                         (6.1)

The full divisor sequence and curve residue duality give the perfect pairing

    coker(ev)^dual = H0(omega_C(Z-E))/H0(omega_C(-E)).    (6.2)

Explicitly it pairs a jet with a differential by the sum of residues.
The kernel on differentials consists of those with no finite polar part;
Riemann--Roch gives completeness of its image. Under eta=f dq, the
numerator in (6.2) is exactly the FULL Fcal of packet 01.

Dualizing the injection A_const/(A_const intersect ev L(E))->coker(ev),
and using (6.1), proves that the residue map from Fcal is ONTO

    {(r_b): sum_b r_b=0, sum_b alpha_b r_b=0}.            (6.3)

It is not merely contained there. Equal-value points are separate in this
statement. Any balanced aggregate vector in the value algebra can be
distributed among its individual omitted points, and (6.3) realizes it.
Finite-dimensional linear surjectivity descends from the splitting field.
Hence rho:Fcal->{r in V:tau(r)=tau(Tr)=0} is onto over k.

For a block-constant aggregate residue u_i(t), the unique rational
function with these simple-pole residues and order at least three at
q=infinity is (1.3). The two leading terms vanish by the three constant
matrix equations. The tame source trace calculation in packet 01 then
identifies this rational function with Tr_src(f) of the constructed
source representative f. It is not obtained by pulling (1.3) itself back
to the source; that naive pullback can have poles on retained sheets.

All these representatives are regular on the ORIGINAL generic affine
source. They therefore lie in (C[P] minus {0})^(-1)C[x,y], and packet 01
supplies the polynomialization of each finite chain, with its explicit
parameter multiplicities. No equality with an unrestricted integral trace
lattice is assumed.

## 7. Exact consequences and the optimal finite cutoff

For irreducible D, M_D has one nonzero column, so U_D=0. Packet 01's
H_(d-2) is then the whole value algebra. Because each step adds at most
one generator and a plateau would persist forever,

    dim H_j=j+2 for 0<=j<=d-2.                          (7.1)

For every 0<=N<=d-3, the residues admitting N strict steps form a space
of dimension d-N-2. In particular there are nonzero residues admitting
exactly d-3 steps and failing the next. Surjectivity (6.3) realizes them
on the same generic source, and finite polynomialization gives actual
original-polynomial finite chains after one scalar. Thus d-2 is an
OPTIMAL uniform stopping bound for this complete residue problem; a
shorter arbitrary cap would miss a genuine last-step obstruction.
The d=2 case has zero balanced-residue space and is vacuous here.

For two components, the flat core is nonzero exactly when their affine
centroids agree. In that case it is one-dimensional. For three components,
its dimension depends on the rank of M_D, not just on their count. For
r>=4, dim K_flat>=r-3, so nonzero persistent value residues necessarily
exist under the source hypotheses. None of these counts is the Picard
rank identity's boundary-component variable or F's field degree.

Even in the irreducible case, a source f may have rho(f)=0 while its
individual residues at different omitted points cancel at each value.
Such f admits bounded chains of every finite length by packet 01. We have
classified the scalar trace-visible part, not disproved this source kernel
or silently turned trace into an injection on de Rham cohomology.

## 8. One literal source with a nonzero indefinitely transportable trace

The multi-component exception is real, not just an abstract group shadow.
Let

    D1=q^3-2q^2+q-t^2,
    D2=D1-4/27,
    Delta=D1 D2,
    X'=Spec C[t,q,y,y^(-1)]/(y^2-Delta).                (8.1)

D1,D2 are affine-disjoint irreducible rational nodal cubics. Their actual
normalizations are

    D1: q=w^2,     t=w(w^2-1);
    D2: q=w^2+4/3, t=w(w^2+1).                         (8.2)

Substitution gives respectively D1=0 and D1=4/27. Birationality follows
from the displayed t/q expressions off finitely many points. Each
projection has degree three and centroid 2/3. Its simple fold values are
respectively +/-2/(3 sqrt(3)) and +/-2i/(3 sqrt(3)), disjoint sets.
Their transpositions generate S3 on each connected cover, and Section 4's
literal private-fold argument gives S3 x S3. At t=0 there are node
collisions of q-values, but the normalization parameters at the nodes are
unramified and give identity monodromy there. They are not extra folds.

The surface X' is smooth because 2y is a unit. Its map to (t,q) is etale,
but it is localized and has the nonconstant unit y. It is NOT the original
polynomial plane, and no Keller counterexample or rational-total-field
claim is made. Over generic t the complete curve y^2=D1D2 has genus two.
There are six finite omitted ramification points of index two and TWO
infinity points, each a simple q-pole. Both infinity points are retained
in every bound below. This control deletes all ramified points, not a
claim of generic retained companions over D.

Define on this ONE source

    f=(D1_q D2-D2_q D1)/(2y^2)
      =-2(3q^2-4q+1)/(27y^2),
    a=4t/(27y^2).                                     (8.3)

At finite omitted points f and a have order at least -2, allowed by the
bound -3. At BOTH infinity points f has order four and a has order six,
so f is in Fcal and a in Acal. Their actual source trace is

    Tr_src(f)=D1_q/D1-D2_q/D2 !=0.                     (8.4)

It has aggregate residues +1 on each root of D1 and -1 on each root of
D2. This vector spans the one-dimensional kernel of M_D.

Direct rational differentiation gives the all-order closure certificate

    D0 f=Dq a.                                         (8.5)

Indeed f is one half the q-derivative of log(D1/D2), while a is one half
the t-derivative of the same logarithm, since D1_t=D2_t=-2t. This sentence
is shorthand for an identity of rational derivatives; no logarithm is
adjoined to the coordinate ring. Thus take g=0 in the first strict step
and all subsequent terms zero. There is a nonzero source trace and a
strict bounded chain of every length on this literal nonplane source.

This refutes a proposed extension of the irreducible conclusion to all
reducible boundaries, EVEN when every component projection has full
symmetric monodromy and their simultaneous monodromy is the full direct
product. It does not refute any theorem that genuinely uses whole-plane
Keller polynomiality. The missing source hypothesis is explicit.

## 9. What has been removed, and what is still open

This packet supplies an ACTUAL complete boundary-projection monodromy
producer and computes the maximal flat residue core. It does not call an
anonymous symmetric-group passport a realized source. Each normalization,
base projection, finite meridian, conjugation, and infinity permutation
comes from the complete same D.

Together with packet 01, the results remove three precise interface gaps:

* infinite bounded-correction testing is replaced by the exact cutoff d-2;
* finite generic chains have an explicit original-polynomial adapter;
* the persistent scalar residue sector is exactly (1.3), with its rank
  computed by the constant centroid matrix, rather than guessed from a
  local cover or branchwise maximum.

The whole E parent is STILL OPEN. No theorem above forces an actual
polynomial Keller source to provide a strict bounded step for the known
obstructed witness, to annihilate its compulsory infinity residue, or to
split the remaining residue-free source cohomology. In particular the
source can satisfy a nonzero obstruction because the theorem providing
the contradictory bounded primitive has not been proved.

The generic ramification-preserving/projective-motion result in
E-GENERIC/07 concerns another sufficient lift problem. Its reviewed
at-most-three-branch-value exclusion does not make the value group (BM)
act on F's sheets, and it does not make every residue vector belong to
K_flat. We consume no open Path-E lift or special-value extension.

## 10. Primary references and finite independent-review obligations

Proposed canonical literature entry, confined here by the write scope:

    id: PS04-FINITE-NONUNIFORM-PLANE-CENTERS
    authors: Gian Pietro Pirola; Enrico Schlesinger
    title: Monodromy of Projective Curves
    version: arXiv:math/0312375v2, 21 January 2004
    location: Theorem 1.1 and following paragraph, printed pp.1--2;
              normalization/projection setup in Section 2
    status: QUOTED-CHECKED; classical import, not a JC theorem
    scope: irreducible reduced nonlinear projective plane curve over C,
           arbitrary singularities; only finitely many nonuniform centers
    adapter: centers restricted to the fixed line at infinity, additionally
             avoiding the curve and finite leading-degree cancellations
    does_not_give: simultaneous product independence, retained-source labels,
                   bounded-primitive existence or Keller invertibility

Primary text read:
https://arxiv.org/html/math/0312375v2
The matching PDF pages 1--2 were visually inspected. Classical
Riemann--Roch/duality and differential orders were freshly checked in
Stacks tags 0B5B and 0C1B. The Kaliman cofinite-direction adapter is
inherited from the repository's primary-text-checked source record; a
fresh request for the AMS PDF in this session returned HTTP 403, so no
fresh manuscript read of that import is asserted.

Fresh Luna should (i) check the exact projection-center theorem and its
fixed-line application; (ii) reconstruct the moving-fold and critical-value
collision exclusions; (iii) verify the based private-transposition/product
argument, including infinity and unramified node collisions; (iv) rebuild
the constant-subspace descent and centroid matrix; (v) independently
rederive full residue surjectivity rather than assuming necessary balances
suffice; (vi) verify both infinity points and the rational identity (8.5);
(vii) preserve all three distinct monodromies and both traces; and (viii)
check that finite polynomialization is not an infinite-chain or source
closure theorem. No review acceptance is claimed.
