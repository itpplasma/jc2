# R6-0: B16 literature calibration

15 September 2026. AUTHOR PROOF: source-applicability audit, not independently
refereed. Hypotheses: K=C; Keller pairs are noninvertible when discussing B;
the ODE comparison uses the repository's corrected five initial conditions,
all complex coefficients, both leading roots, and both mu3 strata.

**Result of the search:** no applicable published or preprint all-degree
exclusion of gcd-16 counterexamples, and no all-degree proof of mu2=0 for
the corrected normalized system, was located. This is a scoped negative
search result, not a proof that no such document exists. The literature
located does not close (Res_j); this audit proves no new exclusion theorem.

Baseline: main e9be8323ed3bb67fe252d08ab8d52ccb5c43e3a8.
Branch: worker/r6-b16-literature-gpt-6-astra-pro-20260915.

## Working packet

TERMINAL CLAIM: determine whether located primary literature supplies either
all-degree gcd-16 exclusion or the stronger rigidity equivalent to (Res_j).
ESTABLISHED: the reviewed dictionary [R] is the comparison contract, not
re-proved here. The source statements and their scope are recorded below.
FIRST GAP: an applicable theorem for every d>=3, not a conjecture, finite
calculation, or theorem with additional unverified hypotheses.
FALSIFIER: a primary-source theorem with the missing hypotheses and quantifiers.
FORBIDDEN INFERENCES: degree bound => gcd bound; normal form => emptiness;
mu0=0 => mu2=0; specialized coefficients => arbitrary coefficients;
printed initial conditions => corrected conditions without checking them.
CHECK: primary texts, version comparisons, and explicit applicability arithmetic.
R6-0 requires no CAS checker. No proof-graph status is promoted.

## 1. Exact comparison contract

Write d for ODE degree, never for the source-chart gcd. From [R]:

    (m,n)=(2j+1,3j+1),       d=j+1,
    chart degrees=(4m,4n),  ordinary pair degrees=(16m,16n).

B is the minimum degree-gcd over counterexamples, not over all Keller maps.
For a hostile control, P=x+y^16, Q=y+P^2 is an automorphism with Jacobian 1,
degrees (16,32), and inverse y=Q-P^2, x=P-(Q-P^2)^16.

The corrected normalized system used in [R] is

    6(A-q^2/4+mu3*q/4-mu2*y/6)^2
      =4y*A*A'+6(mu3*q/4-mu2*y/6)^2
       -mu2*y*q^2+3mu1*y^2*q-6mu0*y^3,
    q(0)=mu3, q'(0)=0, A(0)=-mu3^2/4, A'(0)=mu2,
    mu3*A''(0)=-6mu1.

Here q is monic of degree d and A is polynomial. The reviewed dictionary
identifies (Res_j), at both leading roots, with (C_(j+1)): every such
solution has mu2=0, for j>=2. With b=mu2, c=[y^2]A, M=mu3, [R] gives

    mu1=-M*c/3,              mu0=b*c/3.

Thus excluding mu0!=0 only gives b*c=0; it leaves b!=0,c=0. In particular,
a theorem excluding actual counterexamples is not automatically a theorem
about every solution of the corrected necessary system. This distinction
is maintained for every candidate below, including finite-degree results.

## 2. GGV: the dichotomy is not its resolution

[S1, Corollary 7.12, preprint p.47] states exactly:

> We have B = 16 or B > 20.

The field has characteristic zero and B is defined using counterexamples.
Corollary 7.13 gives the standard minimal-pair corner (4,12) when B=16.
These are the alternative and its normalization, not its elimination.
The companion exclusion of B=2p for prime p does not apply, since 16/2=8.
**Coverage:** upstream of the whole j-family; no remaining (Res_j) proved.

## 3. GGV: the ODE assertion is explicitly a conjecture

[S2, arXiv Theorems 1-2] gives the B=16 reduction to the ODE with mu0!=0;
its degree labels are (m_GGV,n_GGV)=(3j+1,2j+1), reversed from [R].
Section 3.5, preprint p.9, states:

> The only solutions of (3.8) are the solutions with mu_2 = mu_1 = 0.

This is labelled **CONJECTURE**. Computations there concern monic q1 of
degrees 2,3,4; degree 5 was unfinished. The arbitrary-degree mu0=0 result
already assumes mu1=mu2=0. **Coverage:** no all-j proof.

Version warning: preprint (3.8)/(3.9) are journal (3.5)/(3.6), pp.93-97;
journal (3.8) is the transformed Abel equation. Both printed initial-condition
lists include an extra -2mu3*q1''(0), absent from [R]. Their finite results
must not be imported as certificates for the corrected system without an
audit of this difference. No official erratum was located in this search.

## 4. GGHV 2022: bounded ordinary degrees, not bounded gcd

[S3, Theorem 2.1, p.2]: for a plane-JC counterexample, the exact conclusion is

    max(deg P,deg Q)>=125
      OR (deg P,deg Q) in {(72,108),(108,72)}.

Its title says "from 100 to 108", not an unconditional bound of 125.
It includes the exclusions (48,64) and (80,112), credited to [S2].
Applying [R] gives the following arithmetic, not a new literature claim:

| j | d=j+1 | (m,n) | ordinary degrees | Covered by this bound? |
|---|---|---|---|---|
| 1 | 2 | (3,4) | (48,64) | yes, actual counterexamples |
| 2 | 3 | (5,7) | (80,112) | yes, actual counterexamples |
| 3 | 4 | (7,10) | (112,160) | no |
| 4 | 5 | (9,13) | (144,208) | no |
| 5 | 6 | (11,16) | (176,256) | no |

Since the maximum is 48j+16, max<125 means j<=2. The exceptional pair has
gcd 36, not 16. "Up to degree 112" must refer to the maximum ordinary degree:
112 occurs again as the smaller degree at j=3. **Coverage:** actual pairs
at j=1,2 only; the theorem alone does not prove corrected (Res_2) on b!=0,c=0,
and certainly not (Res_j) uniformly. The repository's own proofs are separate.

## 5. Complete-chain enumeration retains the B16 family

[S4, section 5, F1 table row, p.25] records the exact data

    A0=(4,12), A0'=(1,0), A1=(7/4,3), k=1,
    (m,n)=(2t+3,3t+4),                       t in N0.

The setting is characteristic zero and standard pairs; the table enumerates
necessary complete-chain possibilities with initial weight at most 35.
It neither constructs counterexamples nor excludes every listed chain.
Putting t=j-1 gives exactly our family, with initial weight 16.
**Coverage:** no (Res_j); enumeration of all families is not their exclusion.

## 6. Intersection numbers: an apparent all-family exclusion was weakened

### 6.1 GGHV's published calculation

[S5, Theorem 7.3, p.82] works with a normalized Jacobian pair in characteristic
zero, P monic in y after the indicated coordinate changes/generic shift.
For the final minor pi-roots P_m and I(P,Q)=deg_x Res_y(P,Q), its first
conclusion is exactly

    I_m := 1 - sum_(tau in P_m)(delta_tau+1) <= I(P,Q).

Example 6.7 (continuation), p.84, calculates for F1, in the authors' parameter t,
I_m=3 and I_M=3(2t+3), and says this

> doesn’t allow us to disregard this family

With t=j-1 these become 3 and
3(2j+1). Thus 3<=3(2j+1) is compatible for all j>=1. **Coverage:** no
exclusion of the j-family, hence no uniform (Res_j).

### 6.2 Xu: read the revised theorem, not the superseded equality

[S6, v2 Theorem 4.7(ii), p.5] asserted, for a Jacobian pair f,g monic in y,
a generic xi and final minor roots in the t=x^-1 convention,

    I(f_xi,g)=1+sum_(sigma in P_m)(delta_sigma-1).

The same numbered theorem in **v4 (2022)** instead states

    I(f_xi,g)>=1+sum_(sigma in P_m)(delta_sigma-1).

Corollary 5.3 of v4 is I_M>=I_m. The author acknowledges errors in the
previous version. The sign convention is opposite to [S5]'s x-exponents.
Mapping to F1 gives precisely the compatible inequality above, not an
intersection-number contradiction. **Coverage:** the old equality is not
an available proof of all-j exclusion; the revised theorem does not close it.

## 7. Canonical systems and their specialized Groebner bases

### 7.1 The general system is an equivalence, not an emptiness theorem

[S7, Theorem 1.9, v3 p.4] states that JC is false iff the following data exist
over a characteristic-zero field (here K=C): P,Q in K[x,y],
C,F in K[y]((x^-1)), positive n,m with neither dividing the other,
and lambda_0,...,lambda_(m+n-2) in K, lambda_0=1, satisfying

    C=x+sum_(i>=1) C_(-i)*x^(-i),  C_(-i) in K[y],
    deg(C)=1, deg(F)=2-n, leading_x(F)=x^(1-n)*y,
    P=C^n, Q=sum_(i=0)^(m+n-2) lambda_i*C^(m-i)+F.

These n,m are ordinary degrees. For our family they are
(n,m)=(16(2j+1),16(3j+1)), not the reduced coprime labels.
**Coverage:** a canonical presentation with arbitrary coefficients, no
universal exclusion of its solutions and no mu2-rigidity theorem.

### 7.2 The 2025 paper freezes n=3 and lower parameters

[S8] restricts to n=3, m=3r+1 or 3r+2, r>0, nu_i=0 for i>0,
D=C[y], and F_(1-n)=y. Proposition 2.1 says exactly:

> The set {E1, ..., E_(m-1)} is a Groebner basis of I_(m-1).

Here E_k=(C^3)_(-k), I_(m-1)=<E1,...,E_(m-1)>; for its specified weighted
monomial order the reduced basis has the form
Etilde_k=C_(-(k+2))+R_k(C_(-1),C_(-2)), with R_k rational and homogeneous
of weight k+3. The later propositions describe solutions in algebraic
extensions of C[y]; they are not a theorem for unrestricted GGV coefficients.
**Coverage:** none of (Res_j) follows. The n=3 here is not ODE degree d=3;
setting all lower nu_i to zero deletes modes the packet requires retained.

## 8. Later and adjacent results: applicability tests

### 8.1 Lower Newton corners, including the 2026 publication record

[S9, arXiv v2 Proposition 3.29, p.15] excludes a possible last lower corner
of the form k(n',n'-1), for integers k>=1,n'>=2, under its characteristic-zero
standard-pair setup. That is not a statement that every corner of weight 16
is impossible. Our initial corner (4,12) is not a last lower corner of that
form; changing corner type requires a theorem, not relabelling coordinates.
[S4] uses these restrictions and still lists F1. **Coverage:** no uniform
(Res_j). The 2026 institutional journal record says some corners/families
are discarded; the final publisher full text was not accessible in this run,
so no uninspected journal theorem is being attributed to it.

### 8.2 Makar-Limanov's 2025 shape restrictions

[S10, Theorem 1, p.311] states:

> For a reduced f there are no counterexamples with deg_y(f)=2deg_x(f) and vertical edge v1.

Here f has a polynomial Jacobian mate over C, and "reduced" and v1 have
the paper's Newton-polygon meaning. **Coverage:** additional shape hypotheses,
not all gcd-16 pairs or all corrected ODE solutions. No reduction of the
whole (2j+1,3j+1) family to this degree-ratio-two hypothesis was supplied
by the sources inspected. Its Theorem 2 bounds admissible edges using
prime multiplicities in a vertex; it does not exclude degree-gcd 16 outright.

### 8.3 Makar-Limanov--Trakhtenberg, 2024 preprint / 2026 journal

[S11, MPIM version, "Algorithm", pp.9-10] obtains, for the shaped Newton
polygon of a hypothetical mate f with J(f,g)=1,

    D=deg(f)=d0*delta*(a0+b0),
    d0>1, delta>1, gcd(a0,b0)=1, b0>a0>=1.

The resulting assertion is that D has at least three prime factors counted
with multiplicity. "Results", p.15, explicitly bounds its enumeration by
deg(f)<=100. **Coverage:** necessary one-polynomial restrictions, not all-degree
pair-gcd exclusion. Even if f=P from [R] has that normalization, its degree
16(2j+1) already has at least four factors of 2; the displayed test gives no
contradiction. The journal's "20, article 16" is an article number, not gcd 16.
The MPIM full text was inspected; journal metadata/abstract were cross-checked.

### 8.4 Graded Keller maps (2026)

[S12, v2 Theorem 3.4, p.8]: let G:A^2->A^2 be a complex Keller map, with
algebraic G_m-actions theta,eta on source and target, theta nontrivial, and
G o theta_t=eta_t o G for every t. Its conclusion is:

> Then G is a polynomial automorphism.

**Coverage:** only after an additional equivariance hypothesis. A weighted
leading form of P,Q or of the marked chart is not an action making the
entire map equivariant. No such theorem for our entire family was located;
this does not prove any unrestricted corrected (Res_j).

### 8.5 The 2026 (72,108) computer-assisted frontier

[S13, README, D2 Corollary B] states:

> Conditional on the two inputs below, any counterexample to the plane Jacobian conjecture has max{deg P, deg Q} >= 125.

The inputs are exhaustiveness of GGHV22 Proposition 4.3 and validity of the
cited alpha-strip WLOG at the boundary where it is used. Theorem A excludes two fixed
Laurent Newton-support systems; this run does not independently certify it.
The README also credits Helali's earlier fixed-case work, identifier below.
**Coverage even granting the claim:** gcd(72,108)=36; replacing the alternative
in [S3] by max>=125 still leaves every j>=3 in our family. No additional
B16-family value of j is eliminated, and no (Res_j) coefficient theorem follows.

## 9. Search scope and conclusion

The search followed the primary references of [S2]-[S5], the requested
literature map, author/institutional records, arXiv revisions and journal
pages through 15 September 2026. Queries combined author names and the
three seed arXiv IDs with "B=16", "B>20", "gcd 16", "mu_2=0", the ODE title,
2025/2026, and erratum/correction terms. The 2013 seed was included despite
the requested 2014-2026 emphasis. The revised Xu paper was checked explicitly.
This is not an exhaustive search of unindexed manuscripts or private notes.

The strongest apparent shortcut was the old intersection-number equality;
its later version is an inequality. The nearest modern algebraic paper
specializes coefficients and n. None of the inspected statements supplies
the missing all-d theorem. Accordingly, the literature verdict is
**NO APPLICABLE THEOREM LOCATED**, not a novelty certificate and not an
independent mathematical proof of the repository's OPEN status.

Access limits: [S9]'s final 2026 journal text and [S11]'s final journal text
were not read beyond accessible records; the named author preprints were.
Some PUCP/arXiv PDF screenshot requests failed although their text was
retrievable; claims here use the identified statement text, not unread figures.
[S13] was read as a conditional author claim, not peer-reviewed certification.
No all-degree theorem is inferred from an abstract, title, or search snippet.

## References and repository provenance

[R] docs/b16-proof/b16-proof.md, sections 0-1, 3-4, baseline above;
blob 67ea7eab7b2e82505e41c2b74b75508f96af5c17. Also read AGENTS.md,
research/general-pq-carry-20260911/packets/preamble.md, docs/target.md, PLAN.md,
and research/general-pq-carry-20260911/LITERATURE.md (not root LITERATURE.md),
literature blob ef3575768643f657439adabab53af010249b3020.

[S1] J. A. Guccione, J. J. Guccione, C. Valqui, On the shape of possible
counterexamples to the Jacobian Conjecture, arXiv:1401.1784v3 (30 May 2016);
Journal of Algebra 471 (2017), 13-74; DOI 10.1016/j.jalgebra.2016.08.039.

[S2] Same authors, A differential equation for polynomials related to the
Jacobian conjecture, arXiv:1310.8249v3 (14 February 2014); Pro Mathematica
27(53-54) (2013), 83-98, article 10409. Preprint Theorems 1-2 correspond to
journal Theorems 1.1-1.2; equation numbering differs as recorded above.

[S3] J. A. Guccione, J. J. Guccione, R. Horruitiner, C. Valqui, Increasing the
degree of a possible counterexample to the Jacobian Conjecture from 100 to 108,
arXiv:2204.14178v1 (29 April 2022), Theorem 2.1; cited as a preprint.

[S4] Same four authors, Some algorithms related to the Jacobian Conjecture,
arXiv:1708.07936v1 (26 August 2017), section 5, F1 row, p.25.

[S5] Same four authors, The Jacobian conjecture: Approximate roots and
intersection numbers, Pro Mathematica 30(60) (2019), 51-89, article 21094;
arXiv:1708.09367v2 (14 August 2018). Theorem numbers above are journal numbers.

[S6] Yansong Xu, Intersection Numbers and the Jacobian Conjecture,
arXiv:1604.07683v2 (19 June 2016); revised title Intersection Numbers and
Split of Minor Roots, arXiv:1604.07683v4 (15 February 2022), Theorem 4.7.

[S7] J. A. Guccione, J. J. Guccione, C. Valqui, A system of polynomial equations
related to the Jacobian Conjecture, arXiv:1406.0886v3 (7 April 2024), Theorem 1.9.

[S8] C. Valqui, V. Ramirez, The Groebner basis and solution set of a polynomial
system related to the Jacobian conjecture, arXiv:2506.05697v1 (6 June 2025);
Pro Mathematica 33(65), 50-66; DOI 10.18800/promathematica.202401.003.
The issue label is 2024; the journal page records publication on 5 November 2025.

[S9] J. A. Guccione, J. J. Guccione, C. Valqui, The two-dimensional Jacobian
conjecture and the lower side of the Newton polygon, arXiv:1605.09430v2
(29 August 2017), Proposition 3.29. The institutional 2026 record is titled
The lower side of the Newton polygon of hypothetical counterexamples to the
plane Jacobian conjecture, Quaestiones Mathematicae, accepted/in press;
DOI 10.2989/16073606.2026.2701437. Final-text identity was not assumed.

[S10] L. Makar-Limanov, On the shape of a counterexample to the two-dimensional
Jacobian conjecture, Serdica Mathematical Journal 51(3-4) (2025), 299-314;
DOI 10.55630/serdica.2025.51.299-314, Theorems 1-2.

[S11] L. Makar-Limanov, L. Trakhtenberg, Properties of a Jacobian mate,
MPIM Preprint 2024(33), archive item 5148, submitted 6 December 2024;
Sao Paulo Journal of Mathematical Sciences 20, article 16 (30 April 2026);
DOI 10.1007/s40863-025-00520-4. Preprint pp.9-10, 15-16.

[S12] T. Shaska, Graded Keller maps and the Jacobian Conjecture,
arXiv:2607.20210v2 (25 July 2026), Theorem 3.4.

[S13] W. Strinz, plane-jacobian-72-108, README.md, D2 Theorem A/Corollary B,
read via GitHub connector; blob 8277cc0d19b6f7235f28bab56c9effd4c515aaf4;
DOI 10.5281/zenodo.21534895. Related author-credited fixed-case record:
Billel Helali, Exact Computer-Assisted Exclusion of the (72,108) Frontier
in the Two-Dimensional Jacobian Problem, DOI 10.5281/zenodo.21479814;
bilLkarkariy/jc2-72-108-exact-certificates, cited commit c530fe4.
The Helali full proof/priority claim was not independently audited here.

## First gap

The completed source audit found no theorem replacing the all-d corrected
mu2=0 assertion. Its two b!=0 sectors, c=0 and c!=0, must both be eliminated;
mu0=0 alone does not suffice. B16 and the stronger (Res_j) statement must
remain distinguished. No conclusion about subsequent repository progress
is being inferred from these historical sources.

## Controls

The automorphism, j=3 degree, and b*c=0 controls are explicit in sections 1/4.
Both leading roots and both mu3 strata remain in the comparison contract;
no source is imported by division by mu3 or by deletion of lower modes.
Xu's version change and the journal/preprint equation numbering were checked.
The other geometric hostile examples in AGENTS.md are not exercised here:
this is a source-applicability audit, not a new local-regularity mechanism.
No CAS was run; no source proof text, code, or certificate corpus was copied.
