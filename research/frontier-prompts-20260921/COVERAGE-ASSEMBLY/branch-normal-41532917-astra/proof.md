# Coverage repair by branch-normal losses and external source defects

21 September 2026. Author: GPT-6 Astra Pro.
**AUTHOR-PROOF; fresh independent review pending. Unrestricted JC2 remains OPEN.**
Initial source pin: `41532917e118acf92b36458a76da0586e16f6b2e`.
Dependency refresh through `5ad7e93fce4d78d54475b6d4a4238b33ecad3dd4`.
Owned lane: `COVERAGE-ASSEMBLY/branch-normal-41532917-astra`.

The main unconditional-at-stated-source conclusions are Theorems 3 and 4.
Theorem 3 replaces a finite-singularity consumer; it does not supply its
based generation producer. Theorem 4 excludes an explicit previously
uncovered multibranch source class WITHOUT a generation hypothesis. The
exact rigid (4,5) calibration is proved in `controls.md`. The source and
terminal inverse adapters are in `assembly.md`. None is independently reviewed
merely because it uses reviewed inputs.

## 1. The same actual source throughout

Let F=(P,Q):X=A2_C -> A2_C have J(P,Q)=kappa != 0. Write
R=C[P,Q], S=C[x,y], K=Frac(R), L=Frac(S), and mu=[L:K]. Let pi:Y->A2 be the
finite normalization in L and identify X with its actual open subset in Y.
Let M=Y\X and D=pi(M), with reduced structure. Thus D is the COMPLETE
nonproper divisor, not a selected component or a discriminant of an
intermediate parametrization. When D is nonempty write D=union_i C_i.

We use the following reviewed inputs, with their actual proofs and scope:

* C201/C202: the finite normalization and open source, no isolated missing
  points, and a completion by point blowups over source infinity whose FULL
  SNC boundary has connected rational-homology-sphere plumbing boundary.
* C126, reviewing T123/higher-singularities/01 sections 1--3 ONLY: distinct
  finite missing primes are disjoint and every missing germ is analytically
  unibranch; each missing local monodromy orbit has one distinguished
  analytic target branch, with all other branch meridians acting trivially.
* C31/C62, GENERAL ADAPTER ONLY: actual retained sheets, the exact local
  source-fibre formula and original-source Euler stratification. C62's
  REPAIR verdict concerns a quartic suffix, which is not used here. C287 sections 2--4.1/C288 also
  reviews the resulting ledger for arbitrary finite singularities.
* The pathwise transport argument in C284/C285: continuation through the
  normal circle tube over a component's smooth locus preserves its retained
  SET. Its node-plus-unibranch full-local-group conclusion is NOT imported
  for multibranch points.

`assembly.md` derives D=pi(M), the A1 normalization of each C_i, and the
applicability of these hypotheses from arbitrary polynomial Keller input.
It does not assume the conclusion being proved. In particular the component
normalizations are the actual finite birational maps nu_i:A1->C_i.

Fix b in V=A2\D and the actual sheet carrier Omega over b, |Omega|=mu.
Its action rho:pi1(V,b)->Sym(Omega) is transitive: X\F^{-1}(D) is connected.
For a component C_i let d_i be its generic retained degree and e_i=mu-d_i.
Completeness and finiteness give e_i>0: a missing prime dominates C_i and
contributes a positive ramification-index times residue-degree summand.
Missing sheets of inertia order one are still missing.

Choose finite S_D subset D containing Sing(D), and any extra smooth points
used below. At y let b_(i,y) be the number of ANALYTIC branches of C_i,
b_y=sum_i b_(i,y), and n_y=#F^{-1}(y). All sums over finite singularities
are finite. No degree bound, ADE restriction, or infinity genericity is used.

## 2. Local branch losses, including missing singleton orbits

Choose a sufficiently small local ball at y and actual local paths to
transverse normal circles on its analytic branches beta_1,...,beta_b.
Write L_y for its local complement group acting on the local sheet fibre.
Let R_j be the retained set tested along beta_j. For each j define

    N_j = normal closure IN L_y of a positive meridian of beta_j.       (2.1)

Meridians at different smooth points of the same analytic branch are locally
conjugate. Thus using all these meridians gives the same subgroup. This is
NOT normal closure in the global complement group. Distinct slice meridians
of one intrinsically singular branch are not different beta_j's.

Local monodromy orbits O_z correspond to points z of the normal finite fibre
pi^{-1}(y). If z is retained, etaleness makes O_z a singleton retained along
every branch. If z is missing, C126 assigns it exactly one target branch
j(z), and for l != j(z),

    R_l intersect O_z = O_z,       rho(N_l)|O_z = identity.             (2.2)

Normality of N_l in L_y is relevant: the orbit is L_y-invariant, so every
conjugate of a meridian which is trivial there is trivial there too.

The local meridians normally generate L_y. To see this directly, contract a
loop in the ball and perturb its contraction disk to be transverse to the
smooth divisor and disjoint from the isolated singular point. Puncturing
at the finitely many intersections expresses the original loop as a product
of conjugates of meridians. Consequently <N_1,...,N_b>=L_y. On a missing
orbit owned by j, (2.2) implies that N_j itself acts transitively.

Put r_z=|R_(j(z)) intersect O_z| for missing z. If |O_z|=1 then r_z=0:
the one-sheet normal extension is the ball itself, and its distinguished
branch is omitted. Its singleton being fixed does not make it retained.
If |O_z|>1, transitivity of N_j gives no N_j-fixed sheet in O_z.

**Lemma 1 (branch-normal loss).** Define

    a_(y,j) = |R_j \ Fix(rho(N_j))|.

Then, in any actual local frame,

    a_(y,j) = sum_(missing z with j(z)=j) r_z,
    sum_j a_(y,j) = Delta_y,
    Delta_y := mu - sum_i b_(i,y)e_i - n_y >= 0.                       (2.3)

Proof. On retained singleton orbits there is no loss. On missing orbits
owned by another branch, N_j is trivial and there is no loss. On an orbit
owned by j all its r_z retained sheets fail the N_j fixed test, by the
preceding paragraph, including the r_z=0 singleton case. This proves the
first equality. The missing complements Omega\R_j are disjoint, by (2.2).
Hence |intersection_j R_j|=mu-sum_i b_(i,y)e_i. Retained normal-fibre points
contribute n_y to this intersection and missing points contribute sum_z r_z.
Subtracting gives the other equalities. QED.

This proves the needed later T123 defect formula anew from the reviewed
orbitwise sections; it does not pretend that C126 reviewed all of T123.
Delta is a SOURCE SHEET DEFECT, not the analytic delta invariant of a curve.

**Lemma 2 (smooth branches have zero loss).** If beta_j is intrinsically
smooth, a_(y,j)=0, even when it has arbitrary finite contact with the other
branches, which may themselves be singular.

Proof. On an orbit owned by j all other branch meridians are trivial.
Filling those other branches identifies the quotient by their normal
closures with pi1(B\beta_j). Surjectivity and the kernel statement follow
by perturbing paths and contraction disks as above, now within B\beta_j.
Since beta_j is smooth this group is Z. A connected finite Z-cover acts by
one cycle. A cycle of length >1 has no meridian-fixed sheets, whereas every
retained sheet is meridian-fixed. Thus r_z=0. For length one it is zero by
the missing-singleton argument. Lemma 1 finishes the proof. QED.

In particular Delta_y=0 if ALL branches at y are smooth. This includes
ordinary nodes, tacnodes, arbitrary multiple smooth branches and arbitrary
contacts between distinct components. Their contact multiplicity is not an
additional positive source defect.

## 3. Original-source Euler ledger

Since nu_i:A1->C_i is its finite birational normalization,

    chi(C_i\S_D)=1-sum_(y in S_D)b_(i,y),
    chi(V)=1-h+sum_(y in S_D)(b_y-1).

Use compact-support Euler characteristic, additive on these algebraic
strata; the same numerical characteristic is obtained by ordinary complex
algebraic Euler characteristic. C31 gives a finite retained cover over each
C_i\S_D and the exact n_y at the remaining points. Thus

    1 = chi(X)
      = mu*chi(V)+sum_i d_i*chi(C_i\S_D)+sum_y n_y
      = mu-sum_i e_i-sum_y Delta_y.

Therefore

    sum_i e_i + sum_y Delta_y = mu-1.                                (3.1)

Added smooth points have Delta=0. All finite bad points, including intrinsic
multibranch ones, are included. This is the reviewed C287/C288 ledger,
with its substitution recorded to show precisely where completeness enters.

## 4. Arbitrary-branch tube consumer

For each global C_i remove ALL singular points of total D and choose a
normal circle tube P_i over the resulting connected smooth curve C_i^o.
Only tubes over compact neighborhoods of finitely many paths are required;
there is no assertion of a constant radius over a noncompact curve. Choose
v_i in P_i, and a whisker eta_i:b->v_i in V. Let R_i subset Omega be its
actual transported retained set, of size d_i.

Let T be any finite set of selected analytic branch occurrences (y,j), with
y in S_D. Occurrences at one point may belong to one or several components.
For occurrence j on C_i choose v_(y,j) in P_i intersect B_y near its branch
and a path gamma_(y,j):v_i->v_(y,j) lying in P_i. Base L_y and N_j at this
point, and transport N_j to b through eta_i*gamma_(y,j). Call the resulting
global subgroup H_(y,j). Use precisely the same paths for its retained test.

The pathwise C284 transport applies after deleting all total singularities:
F^{-1}(C_i^o)->C_i^o is the finite retained cover of C31. Continuing a
retained source point along it, with a sufficiently small transverse normal
circle, continues to a retained point. The normal meridian fixes retained
labels. Tube paths may permute retained labels but preserve their set.
Consequently every occurrence on C_i pulls back to the SAME R_i and

    |R_i \ Fix(rho(H_(y,j)))|=a_(y,j).                               (4.1)

Multiple branches of the same point receive different tube whiskers. This
is allowed because we are transporting their N_j's separately. We are NOT
asserting that the full local L_y has both those identifications at once.
No incidence-forest or cyclic-holonomy alignment assertion is needed here.

**Theorem 3 (arbitrary finite-branch common-sheet consumer).** For every
choice just described there is a subset W_T of Omega fixed pointwise by
all rho(H_(y,j)), (y,j) in T, with

    |W_T| >= 1 + sum_((y,j) not in T) a_(y,j).                        (4.2)

The omitted occurrences in this sum are all branches at the finite set S_D.
In particular these exact based branch-normal groups do not jointly act
transitively when mu>1.

Proof. Write B_(y,j)=R_i\Fix(rho(H_(y,j))). Set

    W_T = (intersection_i R_i) \ union_((y,j) in T) B_(y,j).

The union bound and (2.3),(3.1) give

    |W_T| >= mu-sum_i e_i-sum_T a_(y,j)
           =1+sum_(not in T) a_(y,j).

By definition each H_(y,j) fixes W_T. A transitive action on more than one
sheet has no common fixed sheet. QED.

One may additionally select one reference smooth meridian per component;
these fix R_i and have loss zero. The conclusion is unchanged. The empty
selection also causes no exception.

**Exact producer interface.** To exclude a source using this theorem, prove
that THESE actual tube-transported H_(y,j), possibly with the reference
meridians, jointly act transitively on its ORIGINAL mu sheets. Equality
with the full permutation image is sufficient but unnecessary. Normal
generation of the global group is insufficient. Generation by full local
groups with unrelated whiskers is insufficient. No universal producer is
proved in this packet.

For a unibranch point N_1=L_y, recovering the C284 consumer in its intended
tube frame. For a multibranch point this is a different interface from
Fable's aligned-full-local-group budget; its extra-branch costs must not be
erased when using the full L_y instead of N_j.

## 5. A direct omitted-stratum exclusion, without a producer

**Lemma 4.** If D is COMPLETE and irreducible and mu>1, its deficit e is at
least 2.

Proof. It is positive by completeness. If e=1, a generic positive meridian
fixes the mu-1 retained sheets. A permutation moving at most one point is
identity, so this meridian acts trivially. All meridians of the irreducible
D are conjugate through its connected smooth locus. They normally generate
pi1(A2\D): a generic disk contracting a loop in A2 meets D in finitely
many smooth transverse points and writes the loop as their conjugate
meridians. Hence the entire actual action is trivial, contradicting its
connected transitive degree mu>1. QED.

**Theorem 4 (external-defect forcing).** For a COMPLETE irreducible D and a
finite point y with b=b_y>=2,

    sum_(z != y) Delta_z >= (b-1)e-1 >= 2b-3.                        (5.1)

In particular, no degree-greater-than-one polynomial Keller map has a
complete irreducible nonproper divisor with a multibranch point y such that
EVERY intrinsically singular finite branch is centered at y.

Proof. Equations (2.3),(3.1) give the exact identity

    n_y = 1-(b-1)e+sum_(z != y)Delta_z.

Its left side is nonnegative. Lemma 4 gives (5.1). Under the last hypothesis,
all branches at z != y are smooth; Lemma 2 makes the sum zero. This
contradicts 2b-3>=1. QED.

The branches at y may be cusps of any Puiseux type, smooth branches, or
mixtures with arbitrary contact. The other points may have arbitrary
contacts between smooth branches, including nonordinary multibranch
contacts. There is no degree, real-form, generic-infinity, normalization-
projection ramification, R1 rank, or based-generation hypothesis.

**Corollary 5 (complete reducible single-center exclusion).** For arbitrary
complete D the exact identity is

    n_y=1+sum_(z != y)Delta_z-sum_i(b_(i,y)-1)e_i.                    (5.2)

Suppose every component passes through y, there are at least h+2 analytic
branches there, and every intrinsically singular finite branch is centered
there. Then such D is not a nonproper divisor of a Keller map with mu>1.

Proof. Lemma 2 kills the external defect. Since every b_(i,y)>=1 and every
e_i>=1, the last sum is at least sum_i(b_(i,y)-1)=b_y-h>=2. Equation (5.2)
would give n_y<=-1. QED.

Neither e_i>=2 nor the irreducible formula is asserted separately for a
component of a union. Nonincident components in (5.2) contribute positive
slack and must not be discarded. The more precise source-weighted criterion
is sum_i(b_(i,y)-1)e_i>=2 with zero external defect.

## 6. Mathematical gain and remaining boundary

Theorem 4 closes an actual omitted multibranch source class. In particular,
`controls.md` proves that (p,q)=(t^2(t-1)(t-2),t^3(t-1)(t-3)) is an actual
finite birational normalization with one cusp-plus-smooth-branch point,
three other ordinary nodes, and canonical L0=span(1,p). Thus the newly
excluded class contains genuine canonical rigid-R1 TARGET curves, not only
already unibranch C284 inputs. It is not a constructed Keller source.

Theorem 3 gives a uniform finite-singularity consumer for all branches,
including arbitrary reducible mixtures. It does not replace the original
source by a model, change its degree, forget its infinity germs, or descend
Euler characteristic to a block action. It supplies no automatic group
presentation, global transitivity producer, or infinity-level exhaustion.

The still-open mathematical application is actual based generation, or a
stronger same-source contradiction, for sources not excluded by Theorem 4
or the separately reviewed lane producers. `assembly.md` records the
conditional suffix and the four inverse identities only AFTER degree one.
No red parent is promoted by this author packet.
