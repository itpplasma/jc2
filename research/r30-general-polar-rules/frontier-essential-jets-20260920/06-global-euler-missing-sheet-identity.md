# Global Euler identity for the actual missing-sheet data

20 September 2026. **AUTHOR-PROOF; fresh independent review required.**
This continues note04 using the SAME finite normalizer. It depends on
note02's new author proof that the missing divisors are disjoint smooth
affine lines. That input is not supplied merely by review163's generic
normal form. The result below is not a universal JC2 contradiction.

## 1. Fixed data and the new identity

Let F:X=A2 -> T=A2 be a polynomial Keller map. Let X subset Y and
pi:Y->T be its actual finite normalization of degree N. Write

    Delta=Y minus X = disjoint union_(j=1)^r E_j,

where each E_j is A1 as in notes02/04. Boundary purity in note04 rules
out additional isolated boundary components. Let D_i be the irreducible
components of the actual nonproper curve. Their normalizations are A1 at
the reviewed SG04 scope. Each E_j maps finitely to D_(i(j)) and factors
through a polynomial map of smooth affine lines

    a_j:E_j -> D_(i(j))^nu

of degree f_j. Let e_j be its transverse surface ramification index,
not the curve degree f_j. Set

    M_i=sum_(j:i(j)=i) e_j f_j.                            (1)

For q in E_j, let ell_q be the local ramification index of a_j and let
d_q be the local length of the fiber of pi at q. Define

    epsilon_q=d_q-e_j ell_q.                              (2)

**Theorem.** Only finitely many epsilon_q are nonzero, all are nonnegative,
and the exact GLOBAL identity is

    N-1 = sum_j e_j f_j + sum_(q in Delta) epsilon_q
        = sum_i M_i + sum_q epsilon_q.                    (3)

In particular

    sum_i M_i <= N-1.                                    (4)

Together with note04, the same record must satisfy BOTH

    sum_i M_i <= N-1,
    sum_i b_(i,p) M_i <= N for every finite p,             (5)

where b_(i,p) is the number of analytic branches of D_i at p.
The first is global source topology; the second is local no-double-counting.
Neither should be replaced by the other.

## 2. Nonnegative local excess

The local finite-degree inequality in note04 gives

    d_q >= e_j ell_q.

For completeness, take a nearby smooth point of the target branch which
corresponds to a_j(q) on D_i^nu. Exactly ell_q points of E_j near q map
to it, and each has transverse local degree e_j. Their contributions fit
inside the fixed local fiber length d_q. All additional local sheets have
nonnegative lengths. This proves epsilon_q>=0.

At a generic point of E_j the curve map is unramified and the finite map
has the transverse cyclic form, so ell_q=1 and d_q=e_j. All exceptional
points on the finite collection of algebraic curves are finite in number.
Thus the sum in (3) is finite. Singularities and ramification at special
points are INCLUDED in epsilon_q, not discarded.

## 3. Euler characteristic of the source and boundary

Use compactly supported complex Euler characteristic, which is additive
on algebraic constructible decompositions. It is 1 on each affine line
and on the source affine plane. Therefore

    chi_c(Y)=chi_c(X)+sum_j chi_c(E_j)=1+r.               (6)

The disjointness and purity inputs are crucial here. If boundary curves
intersected, intersection corrections would be required; if the source
were localized rather than A2, its Euler characteristic would change.

The finite map pi is finite flat of rank N in this actual-normalizer
setting: Y is a normal surface, hence Cohen--Macaulay, and finite
miracle flatness over the regular two-dimensional target T makes the
finite dominant map locally free of constant rank N. We use this below
for every fiber-length identity; finite dominance and equal dimension
are part of the stated normalization hypotheses.

## 4. Stratify the finite map

Choose S0 explicitly as the union of the following finite subsets of D:
the singular points of the D_i together with the images in D_i of the
corresponding normalization preimages, the
images of singular points of Y, the images of every intersection with a
second boundary/retained component, the critical values of each curve
map a_j, and the images of the branch/discriminant locus of the finite
map along E_j. The generic transverse cyclic model is valid away from
this union. Consequently every q with d_q != e_j ell_q lies over S0;
equivalently, S0 contains the finite support of the epsilon_q without
defining that support circularly. Enlarge S0 by finitely many target
points if a chosen finite-flat stratification requires it.
For p in S0 write b_(i,p)=#(D_i^nu over p). Then

    chi_c(D_i minus S0)=1-sum_(p in S0) b_(i,p).          (7)

The generic fiber-cardinality deficit along D_i is

    delta_i=sum_(j:i(j)=i) (e_j-1)f_j,                   (8)

because all retained points lie in the Keller open and are unramified.
For an exceptional p put delta_p=N-#pi^-1(p). Finite flatness gives
sum_(q over p)d_q=N. Points outside Delta lie in X and have d_q=1, hence

    delta_p=sum_(q in Delta over p)(d_q-1).              (9)

Euler additivity over T minus D, the smooth curve strata, and the finite
exceptional points gives

    chi_c(Y)=N-sum_i delta_i
                 -sum_(p in S0)[delta_p-sum_i b_(i,p)delta_i].  (10)

This follows by multiplying Euler characteristic by the generic number
of points on each covering stratum. It does not require pi to be etale
at the branch divisor itself. One may further refine the finite algebraic
stratification without changing the calculation.

## 5. Exact cancellation of the curve-map ramification terms

Every q in Delta lies on a unique E_j. For a fixed a in D_i^nu, the
finite curve map a_j has total local degree f_j over a. Therefore

    sum_i b_(i,p)delta_i
       =sum_(q in Delta over p)(e_j-1)ell_q.             (11)

Using (2), (9), and (11),

    delta_p-sum_i b_(i,p)delta_i
       =sum_(q in Delta over p)[epsilon_q+(ell_q-1)].    (12)

For the polynomial map a_j:A1->A1 of degree f_j,

    sum_(q in E_j)(ell_q-1)=f_j-1.                       (13)

Indeed its derivative has degree f_j-1 and at a point of local degree
ell_q vanishes to order ell_q-1. This is the elementary affine
Riemann--Hurwitz count, with the contribution at infinity kept out of the
affine sum rather than accidentally counted twice.

Substitute (12)--(13) into (10), then use (6):

    1+r=N-sum_j(e_j-1)f_j-sum_j(f_j-1)-sum_q epsilon_q
       =N-sum_j e_j f_j+r-sum_q epsilon_q.

Cancel r and rearrange to obtain (3). QED.

## 6. Consequences and exact limits

At fixed N, the generic missing weights have a global finite integer
budget, and the total special-point excess is exactly

    sum_q epsilon_q=N-1-sum_i M_i.

In particular r<=sum_i M_i<=N-1. Each e_j f_j is bounded by N-1, and
the sum of positive local excesses is bounded too. This does NOT bound
source pole orders m, Laurent support depths, or the number of target
collisions with zero excess. It is not an exhaustive finite search theorem.

At ordinary target nodes, the reviewed cyclic local form has ell_q=1 and
d_q=e_j for its missing axis, so epsilon_q=0. Smooth generic branch points
also have zero excess. Cuspidal/higher-branch and cyclic-quotient special
points must be evaluated rather than presumed to have zero excess.

The identity therefore identifies precisely where a remaining degree
budget can be stored: generic missing sheets and finite special-point
excess. It still permits nontrivial distributions. A contradiction requires
an additional source restriction forcing an incompatible excess or weight
pattern on the actual finite identification cycle.

Read note05 before specializing to small N. N=3 is already excluded by
Orevkov's theorem, and the stronger N>=6 bound is reported in the checked
Makar-Limanov text; cubic examples in note04 are consistency checks only.
No independent low-sheet exclusion is being claimed here.

## 7. Controls and review

For an automorphism Delta is empty, N=1, and (3) reads 0=0.
The localized Jacobian-one controls do not have chi_c(X)=1 and need not
have a disjoint affine-line boundary. They therefore do not satisfy the
premises of (6), even though their local differential identities agree.
For polynomial non-Keller controls, critical points can remain inside X;
then (8)--(9) acquire retained ramification contributions. Suppressing those
terms would produce a false contradiction. The Kulikov source likewise
has different whole-source Euler data and is not covered by (6).

These distinctions explain why (3) uses actual polynomial-plane geometry
and not only generic Laurent identities. However no contradiction with
all surviving Keller records has been proved. The present theorem should
be reviewed together with note02's disjointness theorem and note04's local
fiber-degree argument. This author did not execute a CAS replay or the
repository-wide gate and does not claim independent review.
