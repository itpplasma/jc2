# T123: arbitrary singularities and the exact branch-defect budget

21 September 2026. DISCOVER / AUTHOR-PROOF; independent review pending.
User-assigned independent T123 lane. Initial main 62b4856d; refreshed main
0faa01453f6502376867d4449c5cc8a96c669129. The intervening changes were
parallel torsion/30--31 computations, not the source-boundary inputs.
This packet extends the preceding node-incidence argument supplied in chat.
It is self-contained at the stated finite-normalization boundary interface.
No universal incompatibility or completed JC2 proof is asserted.

## 1. Exact source and boundary assumptions

Let pi:Y -> C^2 be a finite dominant map from a normal connected algebraic
surface, of degree mu. Let D be a reduced plane curve, V=C^2\\D, and assume
pi over V is an etale cover. Choose a union M of prime curves of Y above D.
Assume X=Y\\M is smooth and pi|X is etale. No isolated points are omitted.
Use the normalization Ybar of P^2 in C(Y), and resolve (Ybar,B), where
B=(Ybar\\Y) union closure(M), without changing X. Write E for the FULL SNC
inverse image of B on the smooth projective resolution S, and Z for its
plumbing boundary. Assume Z is connected and H_1(Z;Q)=0.

These are actual algebraic objects and actual normal bundles, not a filling
chosen from meridian cycle counts. For a plane Keller source they are the
C/03 interface. T3 implies the boundary hypothesis, but the proof below uses
only this weaker boundary homology condition. No braid-group presentation,
product decomposition, ordinary-singularity condition, or coprime degree
condition is assumed.

## 2. Why each finite missing germ has only one analytic branch

The plumbing boundary surjects onto the free product of the compact base
surface groups and the free group of the full dual multigraph. One obtains
this quotient from van Kampen by killing every crossing-torus group. Thus
H_1(Z;Q)=0 implies that E is a connected tree of rational curves. Multiple
intersection edges count separately.

The target-infinity divisor A=(pi a)^*L_infinity on S is nef and big. Its
support is connected: if A=A_1+A_2 had nonempty disjoint effective supports,
then A_i^2=A.A_i>=0. A_i^2=0 contradicts negative definiteness of A^perp
(Hodge index), since A_i is not numerically zero. Two positive squares on
disjoint supports contradict the same index theorem. All of supp(A) is in
E, so it is a connected subtree E_infinity.

The smooth projective strict transform C_j of each M_j meets E_infinity,
by the projection formula, and a tree permits only one attachment. Hence
M_j has one infinity place and genus-zero normalization. Its affine
normalization is A^1.

If two missing analytic branches met at a finite point of Y, resolve them.
The exceptional fibre of the proper birational map to the normal surface Y
is connected. Every curve in that fibre is missing. Two branches belonging
to the same M_j create a cycle between C_j and that fibre. Branches belonging
to distinct missing primes create a finite path between their strict
transforms, in addition to the path through E_infinity. Both violate the
tree property. If necessary an additional blowup separates coinciding
attachment points; it preserves the boundary.

Therefore distinct missing primes are disjoint at finite points, and each
missing prime is analytically unibranch there. This is NOT smoothness of
M_j and does NOT prescribe a disc cap or a filling slope.

The separation mechanism has classical antecedents: Borisov, On the Stein
factorization of resolutions of Jacobian self-maps of P2, introductory
theorem (2) and the discussion following Proposition 2.5. The source paper
was read at those statements, including visual inspection of PDF pp.3,6:
https://people.math.binghamton.edu/borisov/documents/papers/ampleramification.pdf
The Hodge-index argument above replaces an unjustified generic-to-special
connectedness assertion. Novelty of the consumers below remains unresolved.

## 3. Arbitrary local singularities: one missing target branch per orbit

Fix p in D, with b=b_p ANALYTIC branches beta_1,...,beta_b. These need not
be smooth, transverse, or distinct global components. Choose a sufficiently
small Milnor ball and actual connector paths to its complement. Its local
group L_p acts on the mu sheets Omega. The orbits O_y correspond to the
normal local cover germs (Y,y) for y over p.

Let R_j be the actual retained-sheet set for beta_j, transported to this
local frame; |R_j|=d_{i(j)}, the generic retained degree of its global
component. If y belongs to X, etaleness makes O_y a singleton and every
branch test retains it.

If y is missing, section 2 gives exactly one missing analytic branch in
(Y,y). Its finite image is one analytic target branch, say beta_j(y).
Every prime above another beta_l in this local germ is retained and has
ramification index one. The local meridian about beta_l therefore acts
identically on O_y, and

    R_l intersect O_y = O_y             for every l != j(y).        (L)

Set r_y=|R_j(y) intersect O_y|. This number can be positive: retained and
missing primes over the SAME singular target branch may meet. Excluding
that possibility would incorrectly erase the cusp defect.

Consequently the complements Omega\\R_j are pairwise disjoint, and

    |intersection_j R_j| = sum_j d_i(j) - (b-1) mu.                  (1)

There is also a stronger monodromy statement. Let N_j be the normal
subgroup of L_p generated by meridians belonging to beta_j. On each O_y,
all but at most one of the N_j act trivially. Their moving supports in
Omega are pairwise disjoint. This concerns distinct ANALYTIC target
branches; different transverse-slice meridians of one singular branch must
not be relabelled as different branches.

## 4. The exact higher-singularity correction

Write n_p=number of actual X-points above p. Equivalently these are the
singleton L_p-orbits on which all incident branch tests retain the sheet.
Define

    Delta_p = sum_(j=1)^b d_i(j) - (b-1)mu - n_p.                    (2)

Evaluating (2) orbit by orbit using (L) gives the exact formula

    Delta_p = sum_(y in M over p) r_y >= 0.                         (3)

A retained singleton contributes b-(b-1)-1=0. A missing orbit contributes
(b-1)|O_y|+r_y-(b-1)|O_y|=r_y. This proves (3), with no classification of
local plane-curve singularities. The local normal-cover correspondence and
the actual retained tests, not a coarse ramification passport, are essential.

More explicitly, if e_y is the generic normal ramification index of its
unique missing branch and f_y is its local normalization degree over
beta_j(y), then the sheets over a nearby smooth point of that branch split
into the missing e_y*f_y sheets and r_y retained sheets. Thus

    |O_y|=e_y*f_y+r_y,
    Delta_p=sum_(missing y)(|O_y|-e_y*f_y).                         (4)

All residue multiplicities remain in this expression. It is not a bound
obtained by dropping f_y.

## 5. Smooth branches, arbitrary contact orders

Suppose the distinguished beta_j(y) is smooth, even if other branches are
singular or tangent to it. All other target branch meridians act trivially
on O_y by (L). Filling those branches makes the action factor through the
complement of the one smooth branch, whose local group is Z. This filling
quotient follows from van Kampen; its kernel is the normal closure of the
filled branch meridians.

A transitive finite Z-action is one cycle. If |O_y|>1 its generator has no
fixed sheet, so r_y=0. If |O_y|=1, the unique branch over beta_j(y) is
missing, again r_y=0. Therefore only INTRINSICALLY SINGULAR target branches
can contribute to (3).

In particular Delta_p=0 at every point all of whose analytic branches are
smooth: ordinary nodes, tacnodes of any order, ordinary multiple points,
and arbitrary contacts among smooth branches. At such a point

    n_p=sum_j d_i(j)-(b_p-1)mu.                                    (5)

At a cusp plus another component, only the cusp-owned missing orbits may
contribute. Formulas (2)--(4) apply unchanged to E6, E8, singular branches
with several Puiseux pairs, and any mixtures. They do not say that these
singularities are excluded.

## 6. Global Euler identity for ALL finite singularity types

Let D_1,...,D_k be the irreducible components and C_i their affine
normalizations. Let S be the finite singular set, and let b_{i,p} count
the analytic branches of D_i at p. Put d_i=generic retained degree and
m_i=mu-d_i. The normalization map gives

    chi(D)=sum_i chi(C_i)-sum_(p in S)(b_p-1),
    chi(D_i^o)=chi(C_i)-sum_(p in S)b_{i,p}.

Use compactly supported Euler characteristic; the finite stratifications
here have the same numerical characteristic as ordinary complex-algebraic
Euler characteristic. Etale local triviality and the finite-normalization
source interface give

    chi(X)=mu*chi(C^2\\D)+sum_i d_i*chi(D_i^o)+sum_p n_p.

Substituting (2) yields

    chi(X)=mu-sum_i m_i*chi(C_i)-sum_p Delta_p.                     (E)

For the polynomial-component setting C_i=A^1 this becomes

    chi(X)=mu-sum_i m_i-sum_p Delta_p,
    T2 => sum_i m_i+sum_p Delta_p=mu-1.                            (B)

Thus ALL finite higher-singularity terms have a uniform nonnegative
interpretation. Tangencies and smooth-branch multiple points cancel;
only retained sheets attached at a missing point over an intrinsically
singular target branch consume Delta. No product group, equality of
retained sets at different points, or source Euler descent to a quotient
was used. Nonprimitive coordinate degrees do not invalidate (E).

## 7. Remaining universal implication and integration scope

For C_i=A^1 define Lambda=sum_i m_i+sum_p Delta_p. A sufficient closing
statement would be that T1 plus these actual-source hypotheses and mu>1
forces Lambda>=mu. Equation (B) would then be impossible. That global
statement is NOT proved here. Normal generation by meridians cannot be
replaced by generation by one meridian per component.

Likewise nonnegative Delta does not by itself contradict Lambda=mu-1.
The general local formula removes the need for a separate Euler correction
for each ADE or Puiseux type; it does not remove the need for a global T1
or end-topology obstruction. A candidate passing (B) is not a source
realization or a verified S3 filling.

Proposed graph evidence: T123_ARBITRARY_LOCAL_BRANCH_BUDGET, AUTHOR-PROOF,
review pending; consumers are the universal T123 root and the mixed
singularity/reducible source filters. Dependencies: actual C/03 boundary,
normal finite local covers, Hodge index, connected resolution fibres, and
source-Euler stratification. Keep universal JC2 and the new global Lambda
inequality OPEN. The central PLAN/graph promotion remains with the main
coordinator; this packet supplies the exact scope for integration.

No repository-wide gate, Lean proof, or independent review is claimed.
