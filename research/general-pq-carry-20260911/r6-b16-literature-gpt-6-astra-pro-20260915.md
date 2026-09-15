# R6-0: B16 literature calibration

15 September 2026. AUTHOR PROOF: applicability audit, not independently
refereed. The universal mathematical claim (Res_j) remains OPEN. Hypotheses:
K = C, polynomial Keller pairs are noninvertible when discussing B; the
ODE comparison uses the repository's corrected five initial conditions,
all complex coefficients, both leading roots, and both mu3 strata.
Checkpoint 1: the core sources below are audited; the later-source sweep
will be added in the next checkpoint.

Baseline: main e9be8323ed3bb67fe252d08ab8d52ccb5c43e3a8.
Branch: worker/r6-b16-literature-gpt-6-astra-pro-20260915.

## Working packet

TERMINAL CLAIM: determine whether located primary literature proves either
all-degree exclusion of noninvertible gcd-16 Keller pairs, or the stronger
all-degree mu2-rigidity equivalent to (Res_j); do not infer absence of a
paper merely from the repository's OPEN status.
ESTABLISHED: the dictionary in [R], sections 0, 1.1, 3 and 4, is the
comparison contract. Its mathematical correctness is not re-proved here.
FIRST GAP: find an applicable theorem quantified over all d >= 3, retaining
all modes and strata, rather than a conjecture or a bounded-degree result.
FALSIFIER: a primary-source theorem with those hypotheses and quantifiers.
FORBIDDEN INFERENCES: degree bound => gcd bound; necessary normal form =>
nonexistence; mu0 = 0 => mu2 = 0; a specialized system => its unspecialized
version; the printed initial conditions => the corrected conditions without
checking the correction.
CHECK: source statements and applicability arithmetic; no CAS or checker
is required by packet R6-0. No proof-graph status is promoted.

## 1. Exact comparison contract

Write d for ODE degree, never for the source-chart gcd. From [R]:

    (m,n) = (2j+1,3j+1),       d = j+1,
    chart degrees = (4m,4n),  ordinary pair degrees = (16m,16n).

The minimum B is taken over counterexamples, not over all Keller maps.
For example, P=x+y^16 and Q=y+P^2 give a polynomial automorphism with
Jacobian 1 and degrees (16,32). Its inverse is y=Q-P^2,
x=P-(Q-P^2)^16. This independently verifies the required noninvertibility
qualification.

The corrected normalized system used in [R] is

    6(A-q^2/4+mu3*q/4-mu2*y/6)^2
      = 4y A A' + 6(mu3*q/4-mu2*y/6)^2
        - mu2*y*q^2 + 3mu1*y^2*q - 6mu0*y^3,
    q(0)=mu3, q'(0)=0, A(0)=-mu3^2/4, A'(0)=mu2,
    mu3*A''(0)=-6mu1.

Here q is monic of degree d and A is polynomial. By the reviewed dictionary,
(Res_j) at both leading roots is equivalent to (C_(j+1)): every such
solution has mu2=0, for j>=2. This is a universal coefficient assertion,
not merely absence of the locus mu0!=0.

Indeed [R, section 3] gives, with b=mu2, c=[y^2]A and M=mu3,

    mu1=-Mc/3,                  mu0=bc/3.

Consequently a proof that all solutions have mu0=0 would only give bc=0.
It would not eliminate b!=0,c=0. An exclusion of actual counterexamples
must therefore not be silently upgraded to the full (C_d) statement.

## 2. GGV: the dichotomy is not its resolution

[S1, Corollary 7.12, printed p.47] states exactly:

> We have B = 16 or B > 20.

The ambient hypotheses are a characteristic-zero field and B defined as
the minimum degree-gcd of a counterexample; Corollary 7.13 then describes
a standard minimal pair when B=16, with initial corner (4,12). This
supplies the alternative and its normal-form input. It does not eliminate
that alternative. The companion exclusion of B=2p for prime p also does
not apply: 16/2=8 is not prime. The journal publication is 2017, although
the preprint identifier begins 2014.

Mapping: this is upstream of the entire j-family, not a proof of any
remaining (Res_j). In particular, the word "or" cannot be removed.

## 3. GGV: the ODE assertion is explicitly conjectural

[S2, Theorems 1 and 2] reduces B=16 to a polynomial normal form and an ODE
solution with mu0!=0. Its m,n naming is reversed relative to [R]:
(m_GGV,n_GGV)=(3j+1,2j+1). Section 3.5, printed p.9, states:

> The only solutions of (3.8) are the solutions with mu_2 = mu_1 = 0.

This is explicitly labelled CONJECTURE. It is not a theorem proved in
that section. The same section reports computations for monic q1 of
degrees 2,3,4, and an unfinished degree-5 calculation. Its all-degree
mu0=0 result assumes mu1=mu2=0 already.

Applicability warning: the printed third A-initial condition in (3.9)
contains an additional -2mu3*q1''(0) term, absent from the corrected
repository system. The finite computations reported there cannot be
imported as certificates for the corrected system without an audit of
that discrepancy. No official correction is being asserted here.

Mapping: the reported degrees are j=1,2,3, not arbitrary j. The conjecture
would imply the desired rigidity if established for the intended corrected
normalization. This source supplies no such all-degree proof.

## 4. GGHV 2022: the exact degree bound and its meaning

[S3, Theorem 2.1, printed p.2] has the hypothesis that (P,Q) is a plane-JC
counterexample. Its complete mathematical conclusion is

    max(deg P,deg Q) >= 125
      OR (deg P,deg Q) in {(72,108),(108,72)}.

The paper's actual title says "from 100 to 108", not an unconditional
bound of 125. Its theorem collects exclusions of both (48,64) and
(80,112), previously treated in [S2].

Here is the full applicability arithmetic, using [R], not an extrapolation
of [S3]:

| j | d=j+1 | (m,n) | ordinary degrees | Covered by the bound? |
|---|---|---|---|---|
| 1 | 2 | (3,4) | (48,64) | yes, actual counterexamples |
| 2 | 3 | (5,7) | (80,112) | yes, actual counterexamples |
| 3 | 4 | (7,10) | (112,160) | no |
| 4 | 5 | (9,13) | (144,208) | no |
| 5 | 6 | (11,16) | (176,256) | no |

In general max(deg P,deg Q)=48j+16, so max<125 is equivalent to j<=2.
The exceptional pair has gcd(72,108)=36, not 16. The expression "gcd 16
up to degree 112" must refer to the maximum ordinary degree, not the
minimum: 112 occurs again as the smaller degree at j=3.

Coverage verdict: j=1,2 of the actual B16 counterexample family only.
This is not all-j exclusion. Theorem 2.1 alone also does not establish the
stronger corrected (Res_2) on the b!=0,c=0 locus; it is not an ODE
coefficient theorem. Independent repository proofs are a separate matter.

## 5. Complete-chain enumeration retains the whole B16 family

[S4, section 5, table on printed p.25] contains the F1 row

    A0=(4,12), A0'=(1,0), A1=(7/4,3), k=1,
    (m,n)=(2t+3,3t+4),                       t in N0.

This is a family of admissible complete chains, not an existence theorem
for counterexamples. The construction assumes characteristic zero and
standard pairs; the table is part of the enumeration with initial-corner
weight at most 35. It does not assert that all those chains are empty.

Mapping: t=j-1 gives exactly (2j+1,3j+1), with initial weight 16. Thus even
the phrase "all families with gcd<=35" refers to enumerating necessary
possibilities, not excluding gcd 16. This is a particularly direct
primary-source check against that mistaken inference.

## References and repository provenance

[R] docs/b16-proof/b16-proof.md, sections 0-1, 3-4, at baseline above;
blob 67ea7eab7b2e82505e41c2b74b75508f96af5c17. Also read AGENTS.md,
packets/preamble.md, docs/target.md and PLAN.md. The requested literature
map is research/general-pq-carry-20260911/LITERATURE.md, not root
LITERATURE.md; blob ef3575768643f657439adabab53af010249b3020.

[S1] J. A. Guccione, J. J. Guccione, C. Valqui, On the shape of possible
counterexamples to the Jacobian Conjecture, arXiv:1401.1784v3
(30 May 2016); Journal of Algebra 471 (2017), 13-74;
DOI 10.1016/j.jalgebra.2016.08.039. Corollaries 7.12-7.13.

[S2] J. A. Guccione, J. J. Guccione, C. Valqui, A differential equation
for polynomials related to the Jacobian conjecture, Pro Mathematica
27(53-54) (2013), 83-98; arXiv:1310.8249v3 (14 February 2014).
Theorems 1-2, equations (3.8)-(3.9), section 3.5. Journal article ID 10409.

[S3] J. A. Guccione, J. J. Guccione, R. Horruitiner, C. Valqui,
Increasing the degree of a possible counterexample to the Jacobian
Conjecture from 100 to 108, arXiv:2204.14178v1 (29 April 2022),
Theorem 2.1. Cited as a preprint, not an unverified journal publication.

[S4] J. A. Guccione, J. J. Guccione, R. Horruitiner, C. Valqui,
Some algorithms related to the Jacobian Conjecture, arXiv:1708.07936v1
(26 August 2017), section 5, F1 table row, printed p.25.

## First gap

No applicable all-degree theorem has been found in the four core sources.
The later-source search is not yet complete at this checkpoint. The
mathematical gap is an all-d proof for the corrected system, including
b!=0,c=0 as well as bc!=0; no finite list or conjecture closes it.

## Controls

The automorphism control is checked explicitly in section 1. The j=3
row controls confusion between minimum and maximum degree. The bc=0
factorization controls the incorrect implication mu0=0 => mu2=0.
Both leading roots and both mu3 strata remain in the comparison contract;
no source has been imported by dividing by mu3 or deleting lower modes.
The other geometric hostile examples in AGENTS.md are not inputs to a
source-applicability audit: no new leading-form or local-regularity
mechanism is asserted or claimed to have been computationally tested.
