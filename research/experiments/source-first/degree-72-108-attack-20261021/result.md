# Degree-(72,108): existing exact exclusion located

**VERIFIED verdict: ALREADY-KNOWN (primary-source statement checked;
degree-pair exclusion conditional on the stated GGHV interface).**

Read base: 6e8a7e5ecdbdf45956d9a2a689fa23077ff9eff3.
Only this owned directory was written. No commit, push, ref modification,
delegation, cluster work or shared-file edit was performed.

## BEFORE / AFTER and stopping gate

**VERIFIED — BEFORE:** the supplied census retains hypothetical noninvertible
Keller sources S=C[x,y], P,Q in S, J(P,Q)=kappa in C*, sorted degree pair
(72,108), and full normalization A of C[P,Q] in C(x,y), with 4<=mu<=50
and all its reviewed source/prime constraints.

**VERIFIED — AFTER for internally accepted mathematics: unchanged.** This
worker neither replays the external large certificates nor promotes a theorem.
**VERIFIED conditional consequence of the external statements:** if the
GGHV22 reduction is exhaustive and Helali's normalization/transcription is
faithful, the class above is empty, independently of mu and the prime profile.
Those are precisely the external corollary's hypotheses; they are not new
assumptions silently added to the Keller source.

**VERIFIED:** step 1 found an earlier primary exclusion with exact certificates,
an external independent audit, and an older repository audit. The assignment
explicitly says to stop upon such a finding. Steps 2–4's new proof attempt,
mixed-row coupling and further subclass search were therefore not undertaken.
This is a literature recovery, not a new JC2 win or a fresh independent review.

## Primary source, version, statement and hypotheses

**VERIFIED (source reading):** Billel Helali, *Exact Computer-Assisted Exclusion
of the (72,108) Frontier in the Two-Dimensional Jacobian Problem*, 21 July
2026, archived release v1.0.1, DOI
[10.5281/zenodo.21479814](https://doi.org/10.5281/zenodo.21479814).
The frozen primary [PDF](https://github.com/bilLkarkariy/jc2-72-108-exact-certificates/blob/c530fe44e5f53b17840110931803e7c7c5a24cde/paper/jc2_72_108_exact_exclusion.pdf)
and LaTeX were read at commit c530fe44e5f53b17840110931803e7c7c5a24cde.
The PDF has six pages. Relevant read depth: status box p.1; transformed source
and supports pp.2–3; certificate architecture pp.3–5; main result p.5.

**VERIFIED quotation:** Theorem 8.1, printed/PDF p.5:

> The two characteristic-zero coefficient systems transcribed from Cases 1 and 2 of the (72,108) Laurent/Newton reduction have no solutions.

**VERIFIED (paraphrase of Corollary 8.2, p.5):** assuming GGHV22 Proposition
4.3 exhausts the (72,108) configuration and the local normalization and
transcription preserve it, that degree pair cannot occur for a plane Jacobian
counterexample. Together with GGHV22 Theorem 2.1, the maximum degree is then
at least 125. No assertion about degrees >=125 or unrestricted JC2 follows.

**VERIFIED scope distinction:** the unconditional statement claimed by Helali
is emptiness of the transcribed characteristic-zero coefficient systems.
The source-level degree bound is explicitly conditional. This report verifies
the existence and exact scope of those statements, not the 89 MB identity.
The manuscript itself requests external review; it is not presented here as a
peer-reviewed unconditional degree-bound theorem.

## Original-source interface checked at statement level

**VERIFIED (primary reading):** GGHV, arXiv:2204.14178v1, 29 April 2022,
[Theorem 2.1 p.2 and Proposition 4.3 p.10](https://arxiv.org/pdf/2204.14178v1).
The former gives the sub-125 exception (72,108), up to swap. The latter, for
the remaining corner case (8,28), produces P0,Q0 in K[x,x^-1,y] with
J(P0,Q0)=x^2 and one of these exact polygon pairs (vertices listed):

| Case | P0 polygon | Q0 polygon |
|---|---|---|
| 1 | (0,0),(1,0),(8,14),(8,16),(0,8) | (0,0),(2,1),(12,21),(12,24),(0,12) |
| 2 | (0,0),(1,0),(8,14),(8,16) | (0,0),(2,1),(12,21),(12,24) |

**VERIFIED:** these are the same four lists in Helali section 3, p.2.
The primary proposition and its proof begin at extracted GGHV text lines
492–501. Its proof uses Laurent coordinate transformations; they are not
asserted to be polynomial automorphisms of the original S. The x^2-Jacobian
pair is denoted P0,Q0 here deliberately to preserve the original P,Q and
their SAME constant Jacobian. Its displayed nonnegative polygon supports
do make P0,Q0 polynomials, but with a different, nonconstant Jacobian.

**VERIFIED:** the actual full normalization A and all affine E/infinity W
constraints remain attached to the original constant-Jacobian pair. No
missing-prime e>1 assumption, assignment of a common E/W frame, or transfer
of the census's mixed row h=X(Z-1)^2 to P0,Q0 is used. The literature route
excludes a necessary transformed system instead of identifying these primes.

## Why this is a credible existing exclusion, with its limits

**VERIFIED (reported external proof architecture):** Case 2 has an exact unit
certificate. Case 1 splits exhaustively into two signs, has an exact identity
forcing h=0, and has pre-division unit certificates excluding h=0 on both
branches. A checked involution transports the hard identity between signs.
The source describes characteristic-zero polynomial identities over explicit
number fields, not finite-search exhaustion or numerical residuals.

**VERIFIED (external audit read, not replayed here):**
[Strinz's adjudication](https://github.com/wstrinz/plane-jacobian-72-108/blob/main/d2/HELALI_ADJUDICATION.md),
25 July 2026, blob 3b586183be872059551b7ae57b6aed5fcd0829e4, lines 1–165,
reports independent replay, rederivation of the initial generators, an exact
degree-35 first-block computation, direct multiplication of the hard identity,
three unit identities, and matching of the four original polygon lists.
Its I1 explicitly leaves correctness/exhaustiveness of GGHV Proposition 4.3
as an imported theorem. Its section 0 also flags display errors in the paper;
the present report does not derive equations from those displays.

**VERIFIED (repository retrieval):** rescue ref refs/rescue/c63b7036 contains
research/r26-degree125-frontier/00-72-108-external-audit-and-reset.md, dated
18 September 2026. Sections 2–3 had already located Helali and the independent
audit, with the same conditionality. A frozen copy is included under sources/.
It is historical evidence, not authority to revise the current controller map.

**VERIFIED (corroborating primary report, statement only):**
[Ziwei Guo's repository](https://github.com/Kakarottoooo/jacobian-2d-research),
public preprint release public-preprint-v1-2026-08-10, also states exclusion of
both exact polygon systems and a degree bound conditional on the external
reduction chain. Its proof code was not inspected or run; it is not an extra
proved premise here.

## Exact controls and reproducibility

**VERIFIED:** check.py passes 282 exact checks using SymPy and integer
arithmetic. Most are individual lattice-point transport checks. It reconstructs
polygon lattice counts (61,125) and (25,47); checks the inverse exponent map
(i,j)->(i,2i-j); checks [xy^2,1/y]=-1 and x^2=t^2 z^4; and checks determinant
14 for the nonzero-vertex torus normalization. Positive, negative and mutated
controls include a changed polygon vertex, a wrong Laurent exponent, and
rejection of the Laurent chart as a polynomial source automorphism.
Three genuine two-shear automorphisms have constant Jacobian and all four
inverse identities checked. A non-Keller polynomial control is marked by
its nonconstant Jacobian. No new necessary source condition is claimed.

**VERIFIED limitation:** these elementary interface checks do not reproduce
Helali's elimination or large exact certificates. Their passing is not proof
of Theorem 8.1. The mathematical exclusion is a cited external result.

**VERIFIED acquisition details:** literature/ was checked first and had no
matching PDF. The GGHV PDF was recovered read-only from the rescue object;
Helali's PDF was fetched at its pinned commit because the connector cannot
download binaries. The DOI/Zenodo web fetch failed at its requested URL;
the pinned GitHub primary PDF resolved it. No inference is based on that
access failure. No decisive computation failed. Files remain in this owned
directory as required; acquire.py reproduces acquisition/extraction.
An initial replacement patch was rejected because its delete and add operations
both targeted result.md (patch operations 1–2); a direct complete rewrite
resolved that tooling error without a mathematical inference.

## First remaining implication and recommendation

**HYPOTHESIS / first unaudited implication here:** every actual degree-(72,108)
constant-Jacobian source maps, through the full GGHV Proposition 4.3 reduction
and faithful coefficient normalization/transcription, into one of Helali's
empty implemented systems. Statement-level polygon matching is checked;
the entire reduction and elimination are not reconstructed by this worker.

**VERIFIED recommendation:** controller should consume or commission a bounded
audit of that existing interface and exact replay before promoting a degree-125
bound. Do not launch another (72,108) row-coupling search merely because this
literature result was absent from the current census. No new active successor,
new normalized profile or shared-state change is proposed by this worker.
