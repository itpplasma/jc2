# Inertia support versus the global Euler budget

20 September 2026. **AUTHOR-PROOF; independent review required.**
Initial main `b2bfbfea6438300cee24c7eb3951614a344eaad4`; synchronized
before writing at `5e0b2bde8a9de1ecbf50a239e402e601eb9ff8ae`.
The concurrent saturation and signed-face work is preserved. This note
combines actual monodromy with the complete same-source missing-boundary
budget. Its conclusions retain the explicit upstream hypotheses below.

## 1. Exact source hypotheses and provenance

Fix a hypothetical nonproper polynomial Keller map F:X=A2_C -> A2_C,
with its ACTUAL finite normalization X subset Y --pi--> A2 and degree N>1.
Let D be the entire nonproper curve and B the reduced branch curve of pi.
Do not confuse this curve B with the original source coordinate ring.

Consume the following package only at its recorded scope:

1. The missing boundary is the disjoint union of smooth affine lines E_j.
   Each image D_i has normalization A1. Write e_j for the transverse
   index, f_j for the degree E_j -> D_i^nu, and
   M_i=sum_(j mapping to D_i) e_j f_j.
2. Finite flatness, and the global Euler identity with nonnegative excesses:

       N-1=sum_i M_i+sum_q epsilon_q,   epsilon_q>=0.       (E)

3. For every finite target p, if b_(i,p) is the number of analytic branches
   of D_i at p, the actual local fiber budget is

       sum_i b_(i,p) M_i <= N.                            (L)

4. The normalization identification graph of the ACTUAL BRANCH curve B
   has a finite cycle. In particular, if B is irreducible, there is a
   finite p with b_(B,p)>=2.

These are the source-labelled inputs proved/reviewed in:

- ../frontier-essential-jets-20260920/02-polynomialization-kummer-and-boundary-points.md
- ../frontier-essential-jets-20260920/04-simultaneous-missing-sheet-budget.md
- ../frontier-essential-jets-20260920/06-global-euler-missing-sheet-identity.md
- ../frontier-essential-jets-20260920/ramified-only-cycle-and-global-monodromy-euler-obstruction.md

The last input retains its boundary/no-A1 and curve-classification premises.
Its proof concerns B, not merely D. It was read in full in this run.
No classification, root-chart adapter or Euler identity is promoted by this
new note. Alternatively the statements below are direct conditional
implications from the four displayed inputs.

Let G<=Sym(N) be the faithful monodromy image of the connected finite etale
cover over A2 minus B. Passing instead to A2 minus D gives the same image:
loops can avoid the extra complex divisors, and those extra meridians have
trivial inertia for the finite normalizer. The representation always uses
the same N sheets of the actual finite map.

## 2. Exact inertia-support formula

For every irreducible branch component B_i choose a generic positive
meridian and let sigma_i be its monodromy permutation. Then

    s_i:=|supp(sigma_i)|
       =sum_(E_j mapping to B_i, e_j>1) e_j f_j,
    0<s_i<=M_i.                                         (S)

At a generic smooth value, a missing divisor of index e_j and residue
curve degree f_j contributes f_j disjoint cycles of length e_j. Retained
source primes have index one by the Keller condition; they contribute
fixed points. Unramified missing primes also contribute fixed points,
and are therefore included in M_i but NOT in s_i. Distinct local factors
use disjoint sheets. This proves (S).

In particular every sigma_i has a retained fixed point, as constructed in
note 01, and

    sum_(B_i subset B) s_i <= N-1.                       (S1)

This is a sum of support SIZES, not a claim that supports of globally
chosen meridians for distinct components are disjoint. No such global
disjointness is assumed.

## 3. A source-uniform inertia theorem

**Theorem 1.** Under Section 1, some actual nonidentity branch meridian
moves at most half the sheets:

    min_i s_i <= N/2.                                   (T)

Consequently a permutation group of minimum degree greater than N/2
cannot be the monodromy group of this source package. The minimum degree
of a faithful permutation group is the smallest support size of any
nonidentity permutation in it.

**Proof.** Suppose s_i>N/2 for every branch component. By (S1) there can
be only one branch component. Its curve B is therefore irreducible.
Input 4 supplies a finite value with at least two normalization branches.
At that value (L) gives 2M_B<=N. But M_B>=s_B>N/2. Contradiction.

The branch locus is nonempty: otherwise purity and simple connectedness
of C2 make the connected finite normalizer cover trivial, contrary to
N>1. This proves the theorem. QED.

The stronger assertion is about an ACTUAL inertia permutation, not merely
about an unrelated small-support element somewhere in G.

## 4. All odd affine permutation actions are excluded

Suppose the actual N-sheet set admits an identification with F_p^d such
that G acts faithfully by affine transformations, where p is prime and
N=p^d. The finite field here describes a PERMUTATION ACTION ONLY. The
source and target polynomials remain over C, in characteristic zero.

A nonidentity affine transformation with a fixed point is conjugate by a
translation to a nonidentity linear transformation. Its fixed points are
a proper affine subspace, of size at most p^(d-1)=N/p. A transformation
without fixed points moves all N points. Hence every nonidentity affine
permutation moves at least

    N-N/p=N(1-1/p).                                     (A)

**Corollary 2.** If p is odd, no such affine monodromy action can occur
under the actual-source package of Section 1.

Indeed (A)>N/2, contradicting Theorem 1. No classification of finite
groups is needed, and the affine group need not be solvable or primitive.
Any subgroup in its natural affine action is covered. An arbitrary group
with an abstract affine presentation in some DIFFERENT action is not.

This excludes a nonabelian class in all degrees p^d at once. It is not
an assertion that every monodromy group has an affine action.

## 5. The exact characteristic-two permutation residual

For p=2, (A) is N/2. Inequality (S1) again allows exactly ONE branch
component B. The finite cycle gives b_(B,p0)>=2 for some finite p0.
Thus

    N/2 <= s_B <= M_B <= N/2,

and all inequalities are equalities:

    s_B=M_B=N/2.                                       (A2)

There is no unramified missing prime over B. Every finite multibranch
value of B has exactly two analytic branches, uses the full length N in
its missing factors, and has NO actual affine source point above it:

    F^-1(p)=empty whenever b_(B,p)>=2.                   (O)

Proof of the last statement: (L) with b=2 is already equality, so the
missing factors account for all N local lengths. Any retained point of
X would add length one. At such a value there are also no additional
missing points over another target component and no positive local
excess. No assertion that the two branches are transverse is needed.

The generic inertia fixes exactly N/2 points. Translate a fixed point to
zero. Its linear part has rank(L-I)=1, so over F2 it has the form

    L=I+v ell,   ell!=0, v!=0, ell(v)=0.

Invertibility forces ell(v)=0: otherwise L(v)=0. Hence L^2=I. Returning
to affine coordinates, sigma_B is an affine transvection, an involution
with fixed hyperplane and N/4 transposed pairs. Consequently

    e_j=2 for every ramified missing prime,
    sum_(e_j=2) f_j=N/4.                                (A3)

The case N=2 is impossible already at (A2): a nontrivial permutation
cannot move just one point. Thus this residual requires N>=4.

The complete nonproper curve D can still have OTHER components whose
missing primes all have e=1. They must not be deleted from the source
Euler record merely because B is irreducible. No surjectivity theorem
for an arbitrary Keller map is assumed in using (O).

## 6. Additional honest consumers

If the map is independently known to be surjective, (O) excludes the
characteristic-two affine residual too. Thus under the package, a
surjective polynomial Keller map has no nontrivial affine monodromy in
any finite characteristic. Surjectivity is an EXTRA premise, not a
consequence claimed here.

Every finite solvable primitive permutation group is affine in its
natural action. Here is the elementary justification needed for the
odd-degree consumer. Choose a minimal nontrivial normal subgroup A of
the solvable group. It is elementary abelian of p-power order: it is
abelian by minimal normality and solvability, then characteristic primary
and exponent subgroups force one prime and exponent p. Its orbits form
a block system. Primitivity and faithfulness imply transitivity. An
abelian transitive faithful group acts regularly, so identify the sheet
set with A. Conjugation by a point stabilizer is linear on A, giving the
affine action. Therefore all odd-degree solvable primitive actions are
excluded by Corollary 2. Even-degree ones retain the explicit (A2)--(A3)
case; no blanket solvable-group exclusion follows.

## 7. Tests, scope, and next mathematical step

Automorphisms have N=1 and no branch locus, outside the N>1 antecedent.
The finite nodal nonmonic source control fails (E) in the Keller form
because retained critical divisors remain; it is not excluded by source
polynomiality alone. Localized J=1 controls have different source Euler
characteristic. Abstract permutation controls need not satisfy (E), (L)
and the actual branch-only finite-cycle input simultaneously.

As a sharp GROUP-only control at the threshold, S4=AGL(2,2) acts on four
points. The disjoint transpositions (12),(34) are conjugate, each moves
N/2 points, and they fit a local two-branch length-four allocation. This
shows why the strict inequality in Theorem 1 cannot be replaced by >=
using only that argument. It is not a polynomial Keller source.

The local singularity and root-quotient data can now be applied to the
much smaller e=2 residual, without classifying arbitrary positive jets.
The general nonaffine action, and the possible omitted values and e=1
additional boundary in (O), remain mathematical gaps. No finite
computation is substituted for those gaps.

No independent review or full repository gate is claimed. This is a
written all-degree argument; the existing connector-only execution
limitation remains. Review must especially check the distinction B vs D,
the missing UNRAMIFIED terms in M_i, support-size vs support-union, and
that every factor and local length belongs to the same finite map.
