# R6-0: B16 literature calibration — independent audit

15 September 2026. GPT-6 Astra Pro. **LITERATURE AUDIT, not a proof of (Res_j).** The comparison is over characteristic zero, principally C, with the repository's FULL corrected normalized polynomial system, d >= 3, BOTH leading roots and BOTH mu3 strata. The target is b = mu2 = 0, not merely mu0 = 0. No exclusion of an arbitrary complex mixed divisor is asserted here.

Base: main e9be8323ed3bb67fe252d08ab8d52ccb5c43e3a8. Read AGENTS.md, packets/preamble.md, docs/b16-proof/b16-proof.md sections 0–1 and 4, and research/general-pq-carry-20260911/LITERATURE.md. Paths below are relative to that research directory unless otherwise specified. The requested literature branch was already occupied at 5966093fe5707a034dabff2d2dbe5fe8c1ef98d0; this audit uses its own branch worker/r6-b16-literature-audit-gpt-6-astra-pro-20260915 and does not overwrite that worker.

## 1. Finding and the three different statements

**No published or preprint all-degree exclusion of gcd(deg P,deg Q)=16, and no proof of uniform mu2=0 for the corrected normalized system, was located in this scoped search.** This is a negative search result, not a theorem that no such work exists. A 2026 journal version identified below could not be read in full; its abstract and the earlier preprint were checked separately. That access limitation is not silently converted into an exhaustive latest-version audit.

The precise logical distinctions are:

1. B denotes the minimum degree gcd among counterexamples, with B=infinity when JC holds. The dichotomy B=16 or B>20 does not itself discard 16.
2. Ruling out normalized solutions with mu0 != 0 is enough for the repository's B16 necessary-direction argument. It does NOT prove b=0 on c=0, because the corrected system gives mu0=bc/3.
3. The repository statement (Res_j) is equivalent, under its reviewed dictionary, to (C_d): b=0 for EVERY corrected normalized polynomial solution at d=j+1. It includes c=0 as well as bc!=0, and both mu3 strata and leading roots. A theorem only about Keller counterexamples need not give this stronger scheme-theoretic vanishing assertion.

These distinctions use docs/b16-proof/b16-proof.md sections 1, 3.3, 4 and 7, and h2ii-family-resj-astra-20260914.md. No converse mu0=0 => b=0 is introduced.

## 2. Degree dictionary used for every comparison

Write the repository family as (M,N)=(2j+1,3j+1), j>=2. Then

    d = deg_y q1 = j+1,
    (M,N) = (2d-1,3d-2).

GGV's displayed (m,n) in the differential-equation paper is in the opposite order: (3j+1,2j+1). Its reconstructed Keller degree pair is (16M,16N), up to swapping. The literal intermediate chart instead has total degrees (4M,4N). Neither of these is the unary degree d.

| j | d | (M,N) | Keller degree pair, in increasing order |
|---|---|---|---|
| 1, outside (Res_j)'s range | 2 | (3,4) | (48,64) |
| 2 | 3 | (5,7) | (80,112) |
| 3 | 4 | (7,10) | (112,160) |
| 4 | 5 | (9,13) | (144,208) |
| general j>=2 | j+1 | (2j+1,3j+1) | (32j+16,48j+16) |

In particular, an upper degree cutoff of 112 or 125 cannot be extrapolated across this unbounded family. This table is arithmetic under the cited dictionary, not an additional normalization theorem.

## 3. Candidate-by-candidate statement audit

### A. GGV: the dichotomy, not an exclusion

J. A. Guccione, J. J. Guccione, C. Valqui, *On the shape of possible counterexamples to the Jacobian Conjecture*, arXiv:1401.1784v3; J. Algebra 471 (2017), 13–74, DOI 10.1016/j.jalgebra.2016.08.039.

Corollary 7.12 states exactly: **“We have B=16 or B>20.”** Its field hypothesis is characteristic zero; algebraic closure is not required. B is the minimum gcd, not an independently fixed degree of either polynomial. Corollary 7.13 provides a necessary normal form in the B=16 branch. Neither statement asserts that this branch is empty.

**Map:** the repository consumes the necessary B16 normal form and the implication B!=16 => B>20. There is no restriction d<=D and no theorem eliminating all j. **Covers (Res_j): no.**

Primary text: https://arxiv.org/html/1401.1784v3 (Corollaries 7.12–7.13).

### B. GGV: the differential system and an explicitly stated conjecture

J. A. Guccione, J. J. Guccione, C. Valqui, *A differential equation for polynomials related to the Jacobian conjecture*, arXiv:1310.8249v3, 14 February 2014; Pro Mathematica 27 (2013), 83–98.

Theorem 2 equates B=16 with existence of polynomial A,q1 satisfying the displayed square equation and initial conditions, with mu0!=0. Section 3.5 computes degrees d=2,3,4; it does not give an induction. The source explicitly says: **“CONJECTURE: The only solutions of (3.8) are the solutions with mu2=mu1=0.”**

**Version warning:** its printed third initial condition is

    mu3 A''(0) = -6mu1 - 2mu3 q1''(0).

The repository's corrected necessary system uses mu3 A''(0)=-6mu1. Thus the printed equivalence is not an unqualified citation for the corrected system. Its conjecture is not a proof of either version.

**Map:** d=2,3,4 corresponds to j=1,2,3. The repository's independent corrected-system certificates must supply their own scope. **Covers all (Res_j): no.**

Primary text: https://arxiv.org/html/1310.8249v3 (Theorems 1–2, equation (3.8), section 3.5).

### C. GGHV 2022: a finite total-degree theorem

J. A. Guccione, J. J. Guccione, R. Horruitiner, C. Valqui, *Increasing the degree of a possible counterexample to the Jacobian Conjecture from 100 to 108*, arXiv:2204.14178v1.

Theorem 2.1, for a characteristic-zero Keller counterexample (P,Q), has the exact conclusion

    max{deg(P),deg(Q)} >= 125
    OR (deg(P),deg(Q)) in {(72,108),(108,72)}.

The gcd-16 rows of Table 2 are the (3,4) and (5,7) ratios, with larger degree 64 and 112; the paper points to the earlier low-degree treatment.

**Map:** these are j=1 and j=2. Already j=3 gives larger degree 160. The exceptional pair (72,108) has gcd 36, not 16. Even complete exclusion of that exception would still be a finite-degree theorem, not uniform b=0 on c=0. **Covers all (Res_j): no.**

Primary text: https://arxiv.org/html/2204.14178v1 (Theorem 2.1 and Table 2). The displayed mathematical conclusion is transcribed exactly; the surrounding hypotheses are paraphrased.

### D. GGHV algorithms: the infinite family remains in the output

J. A. Guccione, J. J. Guccione, R. Horruitiner, C. Valqui, *Some algorithms related to the Jacobian Conjecture*, arXiv:1708.07936v1.

This is a necessary-corner/chain enumeration, not a nonexistence theorem for every enumerated case. The section-5 family row F1 is

    A0=(4,12), A0'=(1,0), A1=(7/4,3), k=1,
    m=2r+3, n=3r+4, r>=0.

These data are subject to the paper's standard-pair and chain conditions; an output row is only a possible counterexample type.

**Map:** r=j-1 gives precisely (m,n)=(2j+1,3j+1). The row explicitly retains an unbounded version of the family rather than eliminating it. **Covers (Res_j): no.**

Primary text: https://arxiv.org/html/1708.07936v1 (section 5, F1).

### E. Lower-side restrictions, including the 2026 journal record

J. A. Guccione, J. J. Guccione, C. Valqui, *The two-dimensional Jacobian conjecture and the lower side of the Newton polygon*, arXiv:1605.09430v2 (29 August 2017).

For possible lower corners of a characteristic-zero standard pair, Proposition 3.26 gives b' <= (a'-b'-1)^2. Proposition 3.29 excludes the form wp(n'+1,n') with positive integers wp,n'. These are corner restrictions, not an ODE solution classification.

**Map:** the surviving B16 lower corner (1,0) satisfies the first inequality and is not in the second excluded set. The cited propositions do not eliminate every j in F1. **Covers (Res_j): no.**

Primary text: https://arxiv.org/html/1605.09430v2.

The authors' institution also lists *The lower side of the Newton polygon of hypothetical counterexamples to the plane Jacobian conjecture*, Quaestiones Mathematicae, accepted/in press (2026), DOI 10.2989/16073606.2026.2701437. Its abstract describes restrictions on standard-pair polygons and removal of some corners and infinite families. The revised journal full text was not accessible in this run; the earlier preprint must NOT be presented as a verified identical version. Accordingly this 2026 record is **not a checked source of an all-degree exclusion**, and is a precise remaining full-text audit item.

Institutional record: https://cris.pucp.edu.pe/en/publications/the-lower-side-of-the-newton-polygon-of-hypothetical-counterexamp/.

### F. Ramirez–Valqui 2025: a special canonical system

V. Ramirez, C. Valqui, *The Groebner basis and solution set of a polynomial system related to the Jacobian Conjecture*, arXiv:2506.05697v1; DOI 10.18800/promathematica.202401.003.

Section 2 fixes n=3, 3 not dividing m>3, nu_i=0 for i>0, D=C[y], and F_(1-n)=y. Its defining rows are

    E_i=(C^3)_(-i)=0, 1<=i<=m-1,
    E_m=(C^m)_(-1)=0,
    E_(m+1)=(C^m)_(-2)+y=0.

The Groebner-basis and solution-set statements concern this specialization. They do not assert vanishing of all lower modes in the unrestricted system.

**Map:** the smaller family exponent 2j+1 is at least 5 for j>=2, not 3. Substituting the names of exponents does not remove the additional nu_i=0 hypotheses. No implication to all corrected (C_d) is provided. **Covers (Res_j): no.**

Primary text: https://arxiv.org/html/2506.05697v1 (section 2 and subsequent special-case theorems).

### G. Makar-Limanov 2025: admissible-edge bounds

L. Makar-Limanov, *On the shape of a counterexample to the two-dimensional Jacobian conjecture*, Serdica Math. J. 51 (3–4) (2025), 299–314, DOI 10.55630/serdica.2025.51.299-314.

Theorem 1 rules out the specified reduced-f configuration with deg_y(f)=2deg_x(f) and vertical edge v1. Theorem 2 bounds admissible edges for reduced f whose corner is v0=(product p_i^delta_i)(a,b), with gcd(a,b)=1: the bound is sum delta_i-1. The theorem statement on printed page 311 was checked in the PDF, including its rendered page.

**Map:** an edge-count bound is not emptiness of every permitted edge configuration. Its corner prime factorization must not be replaced by the number 16 merely because the original degree gcd is 16. No bridge from its aspect-ratio hypothesis to all F1 family members is supplied by this result. It gives no uniform mu2 theorem. **Covers (Res_j): no.**

Primary journal entry and PDF: https://serdica.math.bas.bg/index.php/serdica/article/view/300.

## 4. Search scope, limitations, and what should enter the proof graph

Searches combined the authors' names with gcd 16, B=16, B>20, mu2/mu_2, normalized system (3.8), exclusion, and 2025/2026. The principal candidates above were checked in primary arXiv HTML or journal text, not accepted from search snippets. The 2026 publisher-version limitation is stated separately in E. No claimed online solution of JC was treated as an accepted theorem without a matching statement and proof.

The 2026 fixed-(72,108) material already listed in LITERATURE.md is not imported here: even a valid complete exclusion of that degree pair, whose gcd is 36, would not prove the requested all-j assertion. Likewise a new lower bound on max(deg P,deg Q) is not the same as a bound on the minimum gcd B.

The appropriate graph update from this audit is bibliographic calibration only. Do not mark (Res_j), mixed c=0, bc!=0, B!=16, or B>20 as proved on its basis. No checker is required for R6-0 and none is represented as having verified external theorems.

**Delivery boundary:** the scoped search found no external theorem that closes the requested all-degree target. It did find an explicitly conjectural statement, finite-degree exclusions, structural restrictions, and one 2026 journal-version full-text access gap. This is not a novelty certificate and not an exhaustive nonexistence claim about the literature.
