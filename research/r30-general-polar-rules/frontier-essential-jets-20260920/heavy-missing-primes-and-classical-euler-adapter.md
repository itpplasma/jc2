# A global Euler-defect budget and exclusion of near-maximal missing ramification

20 September 2026. **AUTHOR-PROOF of the stated refinements; fresh independent
review required.** Preserve the concurrent prior-art note05 and review163.
Originally derived against `bce2bf64` and resynchronized through `ab0a22d5`; before integration it was reconciled again against current `main@96256c37`. Current main now carries review 165 for `06-global-euler-missing-sheet-identity.md`; that reviewed identity is preserved and not claimed as a second new result here. This continuation adds the explicit classical antecedent,
local-rigidity interface, and the heavy-prime exclusion in section 5.

The starting Euler identity is CLASSICAL, not a new result of this project:
Orevkov, *On three-sheeted polynomial mappings of C^2*, Math. USSR-Izv.
29(3) (1987), 587--596, Lemma 4.2, formula (4), p.593. The English PDF,
including the formula image, its proof, and Lemma 5.2, was inspected.
The present note translates it to the actual finite normalizer, refines its
summands using the curve degrees, and couples it to the reviewed target-cycle
and no-affine-line restrictions. No claim of historical novelty is made for
these refinements without a further literature comparison.

## 1. One actual source and explicit inputs

Let F=(P,Q):X=A2_C -> T=A2_C be a hypothetical polynomial Keller map,
J(P,Q)=1, with generic function-field degree N>1. Use its actual finite
normalization X subset Y, pi:Y->T. Write the missing boundary as a disjoint
union of smooth affine lines E_1,...,E_r, with no isolated boundary points.

The boundary statement is the explicit structural input. In the repository,
Essential-jets/02 proposes it at AUTHOR scope; note04 supplies the isolated-
point argument. This note does not promote those proofs. Orevkov's resolved
boundary/Stein-factor setup in Lemma 2.1 and section 4 is the classical
alternative provenance, not a license to drop its geometric hypotheses.
For using the results below, either audit that source-to-normalizer adapter
or retain the stated boundary structure as a hypothesis.

Let D_i be the distinct components of the actual nonproper target divisor.
Their normalizations are A1. For each E_j mapping to D_i, write

    e_j = generic transverse local degree of pi along E_j,
    f_j = degree of a_j:E_j=A1 -> D_i^nu=A1,
    ell_(j,q) = local ramification index of a_j at q,
    d_q = length of the finite fiber's local factor at q in Y.

All these refer to the same polynomial source. The map pi is finite flat:
Y is a normal surface, hence Cohen--Macaulay, and T is smooth. Therefore

    sum_(q over p) d_q=N                                           (1)

for every target p. On X, d_q=1 by etaleness. At a generic point of E_j,
d_q=e_j. At its finitely many special points d_q>=e_j; no divisor-specific
pointwise degree is silently replaced by the generic field degree.

## 2. Recover the classical identity with the complete affine boundary

**Proposition 1 (Orevkov's identity in finite-normalizer notation).**

    sum_j e_j + sum_j sum_(q in E_j)(d_q-e_j) = N-1.                 (2)

**Proof in this setting.** Use compactly supported complex Euler
characteristic and constructible integration. Since the missing lines are
disjoint and exhaustive, chi_c(Y)=chi_c(X)+r=1+r. Equation (1) gives

    N=integral_Y d_q dchi_c.

On X the integrand is 1. On E_j its generic value is e_j and its exceptional
values differ at finitely many points. Hence

    N=1+sum_j[e_j chi_c(A1)+sum_(q in E_j)(d_q-e_j)],

which is (2). This directly reproduces the classical formula. QED.

The constant on the right is N-1, not an independently tunable budget.
Both the finiteness of the normalization and the whole original source X
enter the calculation. Neither a target-only graph nor a localized source
with arbitrary Euler characteristic provides this identity.

## 3. Separate generic missing sheets from special-point defects

Define

    M_i=sum_(j:E_j maps to D_i) e_j f_j,
    epsilon_(j,q)=d_q-e_j ell_(j,q).

The local finite-map argument in existing note04 gives epsilon_(j,q)>=0.
For clarity: over a nearby generic point of the target analytic branch
represented by a_j(q), exactly ell_(j,q) nearby E_j-points specialize to q;
each contributes e_j to the local degree. These are contributions to d_q,
not all of it, proving the inequality even at singular target values.

**Theorem 2 (global missing-sheet/point-defect decomposition).**

    sum_i M_i + sum_j sum_(q in E_j) epsilon_(j,q) = N-1.            (3)

All summands in the second sum are nonnegative integers.

**Proof.** The finite polynomial curve map a_j:A1->A1 of degree f_j
satisfies sum_q(ell_(j,q)-1)=f_j-1: its derivative has degree f_j-1 and
records exactly these finite ramification multiplicities in characteristic
zero. Insert

    d_q-e_j=e_j(ell_(j,q)-1)+epsilon_(j,q)

into (2). The contribution of E_j becomes e_j f_j+sum epsilon, proving
(3). QED.

In particular

    sum_i M_i <= N-1,                                             (4)

SIMULTANEOUSLY across ALL nonproper target components. This strengthens the
use of the already written one-point budget without confusing missing-sheet
weights with discriminant weights (e_j-1)f_j.

The same-source record must now satisfy both

    sum_i M_i <= N-1,
    sum_i b_(i,p) M_i <= N  at each finite target point p,          (5)

with the exact slack in the first line identified by (3). The second line
is the existing disjoint-boundary local budget, not a new result here.
A target singularity need not automatically spend positive epsilon; that
requires an actual local-degree argument and is not assumed.

## 4. The precise local rigidity input from Orevkov

We use the following published interface, separately from any new root-chart
proof: if q lies on a dicritical boundary component in the Stein finite
model and its local total degree equals the generic degree of that component,
then the image of that component at q is a smooth branch, with a locally
embedding parametrization.

This is Orevkov Lemma 5.2, pp.594--595. The proof treats both smooth points
and points obtained by contracting the prescribed boundary chains. Its
hypothesis is d_q=e_j, NOT merely ell_(j,q)=1. The finite model over the
affine target is identified with the normalization in C(x,y): the proper
resolution's Stein factor is finite normal with that function field, so
uniqueness of finite normalization supplies the comparison.

Keep this import and that comparison explicit when reviewing the next
result. They must not be replaced by the false claim that retained-side
etaleness extends automatically through a missing endpoint.

## 5. A heavy missing divisor must consume both another component and a defect

**Theorem 3.** Under the actual-source setup and the recorded boundary and
local-rigidity inputs, suppose a missing E_j has

    e_j > N/2.

Then:

(a) f_j=1 and E_j->D_i is globally injective on points;
(b) the full nonproper locus has at least two distinct components, and r>=2;
(c) some point q in E_j has d_q>e_j, hence epsilon_(j,q)>0;
(d) e_j <= N-r-1 and sum_i M_i<=N-2.

**Proof.** The Euler decomposition in Theorem 2 gives
e_j f_j<=N-1; M1 supplies the retained-branch existence and mixed local
record used elsewhere in this source setup. Since e_j>N/2, this forces
f_j=1. If distinct q,q' on E_j mapped to the same target point, (1) and
d_q,d_q'>=e_j would give N>=2e_j, impossible.
Thus the finite normalization parametrization E_j=A1 -> D_i is injective.
In particular D_i is topologically an affine line: a finite bijective
normalization is a proper continuous bijection and hence a homeomorphism.

If D_i were the whole nonproper locus, it would be simply connected,
contradicting the reviewed nonempty-target finite-cycle restriction. Thus
at least one different nonproper component, and therefore another missing
prime, exists. This proves (a)--(b).

Suppose now d_q=e_j at every point of E_j. By the precise Lemma 5.2
interface above, D_i has only smooth branches and its injective
parametrization is locally an embedding everywhere. Thus D_i is a smooth
affine curve isomorphic to A1. The reviewed no-A1-component theorem for
the actual nonproper curve excludes this. Consequently d_q>e_j at some q.
Because f_j=1, the map a_j is an affine isomorphism and ell_(j,q)=1,
so this defect is also a positive epsilon. This proves (c).

Finally (2) spends at least e_j on this prime, at least r-1 on the other
primes, and at least 1 on its special-point jump. Hence

    N-1 >= e_j+(r-1)+1 = e_j+r.

This proves the first inequality in (d). The positive epsilon in (3)
proves the second. QED.

**Corollary 4.** For N>=5, every actual missing prime obeys

    e_j <= N-3.                                                (6)

Indeed (2) first gives e_j<=N-1. Either forbidden possibility e_j=N-1
or e_j=N-2 is greater than N/2, so Theorem 3 and r>=2 give a contradiction.
For N=2,3,4 there are already published exclusions; this corollary is not
being used to invent another proof of those cases.

**Consequence for the nonmonic survivor.** The m=2,e=4 chart analyzed in
`nonmonic-survivor-valuation-algebra.md` cannot occur as an actual missing prime at field degree N<=6.
Its first not-excluded degree by this argument is N>=7. This is a real
restriction on that subclass, NOT an exclusion of the chart for all N.
Current main also contains a stronger N>=8 conclusion for e=4 under the
additional maximal-cyclic quotient hypotheses; the present theorem applies
more broadly to any heavy prime satisfying the classical local-rigidity
interface. In particular, its full six-generator algebra remains a meaningful target.

The heavy-prime argument used the entire nonproper curve, its topology,
an individual branch's pointwise local degrees, and the source Euler
characteristic. It did not add independent local inequalities attached
to unrelated models.

## 6. Zero-jump records are also sharply restricted

If equality sum_j e_j=N-1 holds in the classical bound, then every
special-point jump in (2) is zero. Thus every f_j=1, every epsilon=0,
and Lemma 5.2 makes each normalization map locally immersive. Since no
D_i can itself be A1, each D_i must have a finite self-identification of
at least two normalization points. The local budget in (5) then gives

    M_i <= floor(N/2) for every i.                              (7)

This does not rule out immersed nodal components. It explicitly identifies
what survives a fully saturated zero-jump record: every target component
must spend at least a two-branch collision, but those collisions can still
fit the local degree budget. No universal contradiction is asserted.

## 7. Verified classical low-sheet statements and scope correction

The primary PDFs confirm:

- Orevkov, Theorem 1.1, excludes geometric degrees two and three for a
  polynomial C2 Keller map. Multiplicity is defined there by the number of
  preimages of a generic target point.
- Domrina, *On four-sheeted polynomial mappings of C2. II. The general case*,
  Izvestiya: Mathematics 64(1) (2000), 1--33, opening Theorem, excludes
  geometric degree four WITHOUT the one-dicritical assumption of Part I.

Hence N=3 and N=4 are not live minimal targets. The concurrent note05
already records Orevkov's statement and Makar-Limanov's stronger report
N>=6; preserve that distinction. The present run read Orevkov's complete
article and Domrina's theorem/introduction, but did not reconstruct the
33-page Domrina proof or the underlying degree-five exclusion. It must
NOT lower the existing research allocation to 'N=5 is the live minimum'.
The new contribution of this section is verified primary theorem scope
and the exact Euler/local-rigidity interfaces, not a new low-sheet theorem.

References and exact reading anchors:

1. S. Yu. Orevkov, Math. USSR-Izv. 29(3) (1987), 587--596,
   DOI 10.1070/IM1987v029n03ABEH000984.
   Theorem 1.1; Lemmas 2.1, 4.2, 5.2; Corollary 4.3; concluding remark.
   https://www.mathnet.ru/eng/im1571
   https://www.mathnet.ru/php/getFT.phtml?jrnid=im&option_lang=eng&paperid=1571&what=fullteng
2. A. V. Domrina, Izv. Math. 64(1) (2000), 1--33,
   DOI 10.1070/IM2000v064n01ABEH000273.
   Opening Theorem, p.1, and the distinction from Part I.
   https://www.mathnet.ru/eng/im273
   https://www.mathnet.ru/php/getFT.phtml?jrnid=im&option_lang=eng&paperid=273&what=fullteng
3. Existing SG04/review134 and its exact Chau no-A1/non-simply-connected
   interfaces supply the two target-curve restrictions used in Theorem 3.

## 8. Controls and review boundary

The localized Jacobian-one endpoint family has a different source and
missing-boundary topology, so chi_c(X)=1 and the disjoint-line decomposition
cannot be silently imposed on it. Non-Keller polynomial controls have
ramification in X; the Euler integral then has extra source terms. Dropping
these terms would incorrectly apply (2) and is forbidden. For a polynomial
automorphism N=1 and the missing boundary is empty, so (2)--(3) reduce to 0=0.
Ordinary nodes with d_q=e_j remain compatible and are not excluded locally.

The refinement (3), heavy-prime argument, and corollaries are author
mathematics requiring a fresh review of the exact input adapters. No new
independent-review label, full gate PASS, or universal JC2 conclusion is
claimed. No remote push was available during this local patch generation.
The next real target remains positive jets at the degrees and boundary
weights left by (3), (6), and the explicit nonmonic algebra in the nonmonic note07.
