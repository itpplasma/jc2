# Simultaneous missing-sheet budget at one multibranch value

20 September 2026. **AUTHOR-PROOF; fresh review required.** This note is a
consequence of the root-chart/boundary classification in note02. That
classification is itself author-level and depends on the boundary normal
form at its stated scope. No consequence below may be promoted merely
because the older Y2 or SG results were reviewed.

## 1. The exact common-source data

Let F:X=A2 -> T=A2 be a hypothetical polynomial Keller map, with the actual
finite normalization X subset Y and pi:Y->T of degree N. Let D_i be the
irreducible components of the actual nonproper divisor D. Let E_j be the
missing prime divisors of Y, with

    pi(E_j)=D_(i(j)),
    e_j=generic transverse ramification index of pi at E_j,
    f_j=[C(E_j):C(D_(i(j)))].

Theorem 3 of note02 says each E_j is a smooth affine line and different
E_j are disjoint in Y. Write nu_i:D_i^nu=A1 -> D_i for the normalization,
using the reviewed nonproper-curve input. The finite map E_j->D_i factors
as a finite map

    a_j:E_j=A1 -> D_i^nu=A1

of degree f_j. No missing divisor is an arbitrarily selected component of
a synthetic cover.

Define the GENERIC MISSING-SHEET WEIGHT of D_i by

    M_i=sum_(j:i(j)=i) e_j f_j.                           (1)

This counts unramified missing primes too. It is NOT just the generic
ramification defect sum_j (e_j-1)f_j used in the discriminant.

## 2. A finite-normalizer local degree inequality

For p in T let d_q be the length of the local factor of the finite flat
fiber at q in pi^-1(p). The finite normal surface is Cohen--Macaulay and
its finite map to the smooth target surface is flat, as in the reviewed
normalization setup. Therefore

    sum_(q over p) d_q=N.                                 (2)

Suppose q is on E_j and a=a_j(q) in D_i^nu. Let ell_(j,q) denote the
ramification index of the curve map a_j at q over a. Then

    d_q >= e_j ell_(j,q).                                (3)

**Proof.** In a sufficiently small analytic neighborhood of p the finite
map decomposes into neighborhoods of the finitely many q, with constant
local total fiber lengths d_q. Take a nearby generic smooth target point
on the analytic branch represented by a. The E_j points specializing to
q are exactly ell_(j,q) distinct points, counted by the curve map. Each
has transverse local degree e_j. Their contributions to the local finite
fiber sum to e_j ell_(j,q); other local points, if present, contribute
nonnegative lengths. This proves (3).

The point p itself may be singular on D_i, the curve map may ramify there,
and the surface Y may have the cyclic quotient germ from note02. None of
these changes the finite-flat length argument or the generic points used
in (3).

## 3. The simultaneous inequality

Let b_(i,p)=#nu_i^(-1)(p), the number of analytic branches of D_i at p.

**Theorem.** For every finite p in D,

    sum_i b_(i,p) M_i <= N.                              (4)

**Proof.** Fix a normalization preimage a of p on D_i. Since each a_j
is finite of degree f_j between smooth affine curves,

    sum_(q in E_j, a_j(q)=a) ell_(j,q)=f_j.

Sum (3) over these q and over all j mapping to D_i. Repeat over every
normalization preimage a, and every i. No q is counted twice: distinct
missing E_j are disjoint, while a given q on E_j has exactly one image
under its normalization map a_j. Thus all these local contributions use
distinct terms of (2). The resulting sum is exactly the left side of (4).
This proves the assertion. QED.

The disjointness input is essential. Without it, a single local finite
factor could be counted for missing components over several target branches,
and summing separate one-branch inequalities would be invalid.

## 4. Concrete consequences, not an unrestricted contradiction

Every D_i has at least one retained generic branch by the quasi-finite
polynomial-plane argument in M1/review153. Hence

    1 <= M_i <= N-1.                                     (5)

A self-collision with b analytic branches on one irreducible D_i forces

    b M_i <= N.                                         (6)

An intersection of distinct components D_i,D_j gives M_i+M_j<=N, even
when they are tangent or have additional singularities at p. At an
ordinary node this is consistent with the previously reviewed disjoint
local inertia supports, but (4) uses ALL missing sheets, not only supports
of ramified permutations, and does not require commuting node monodromy.

For N=3, a component with M_i>=2 cannot self-collide and cannot meet
another component of missing weight >=2. Every finite identification cycle
must therefore involve a component with M_i=1. Such a component has exactly
one missing prime, with

    e_j=f_j=1.

The source-jet results then force g=1, m>=2, and at least one positive
coefficient c_r with 1<=r<=m-1. This is a sharper cubic survivor statement,
NOT an exclusion of N=3. No claim that m is bounded follows.

More generally, the reviewed finite target cycle cannot be supplied
entirely by components with M_i>N/2: those components have neither
self-collisions nor intersections with one another. This is an additive
constraint on the actual normalization graph and missing-sheet labels.
It does not force a positive trace deficit, a surviving H_fill quotient,
or nonzero whole-source cohomology.

## 5. Source boundary purity and a compatible Euler check

There are no isolated zero-dimensional components of Y minus X. Suppose
q were such a component. Remove the other boundary components locally.
Then the rational functions x,y are regular at every height-one point of
a normal neighborhood V of q, so extend across q. They define V->A2=X;
composing with j agrees with V->Y off q and hence everywhere by
separatedness. This puts q in X, a contradiction.

Thus, conditional on note02's classification, the full affine missing
boundary is a disjoint union of r affine lines. Additivity of complex
Euler characteristic gives

    chi(Y)=chi(X)+r=1+r.                                 (7)

This is a consistency check on a supplied finite-normalizer record.
It does not by itself fix N: ramification and singular-value corrections
must be retained in any finite-map Euler formula. The target graph and
source boundary graph are not identified by (7).

## 6. Controls and the remaining mathematical question

The polynomial non-Keller control of note03 has degree four and missing
weights M_(U=0)=2, M_(V=0)=1; at their node the sum is three, at most four.
It therefore does not refute (4), but its nonconstant Jacobian prevents
using it as a Keller realization. The localized Jacobian-one family does
not satisfy the polynomial-source/boundary-disjointness theorem; it cannot
be used to validate the addition of missing weights at its other boundary
intersections. Ordinary cyclic and separate-cyclic local models remain
compatible. Automorphisms have empty D, so (4) is vacuous.

The exact unresolved implication is now whether the positive primitive
jets, the cyclic boundary restrictions, the simultaneous budget (4), the
reviewed retained ideals and filling constraints, and a full polynomial
Jacobian-one pair can all occur on ONE source. This note does not rule out
all such records. In particular the light unramified missing components
identified above remain a genuine survivor.

Review first the root-chart/disjointness theorem in note02; only then review
the finite local degree inequality (3) and the no-double-counting proof of
(4). No CAS or independent review was executed by this author. Do not turn
an instance check or a synthetic weighted graph into universal source
coverage.
