# Degree four is already excluded; degree-five literature and exact screen

Read base: 3d36234b3e951ed398cc4c7fac2bf6577b51497f.
Verdict: **MU4 ALREADY KNOWN** (Domrina 1999, Theorem, p.386;
Domrina 2000, opening Theorem, p.1).

## 1. Primary theorem and the actual-source adapter

**VERIFIED (primary theorem statement read; imported theorem, not a new proof).**
A. V. Domrina, *On Four-Sheeted Polynomial Mappings of C². The General Case*,
Mathematical Notes **65** (1999), 386–389,
[DOI 10.1007/BF02675082](https://doi.org/10.1007/BF02675082),
opening unnumbered Theorem on printed p.386:
a polynomial map C²→C² of topological degree four cannot have nonzero constant
Jacobian. The preceding paragraph defines topological degree as the number of
preimages of a generic point. The following paragraph explicitly says that the
one-dicritical case was handled in Part I and this paper treats the remaining
cases. There is no one-dicritical, irreducible-image, polynomial-degree,
coefficient-genericity or properness hypothesis in the theorem.
The introduction and first proposition were read, not the entire proof outline.
The four-page publisher PDF was extracted in memory; no PDF was saved.
Its SHA256 is fd73196e85aefd93764fb3994c78bd8d763da03820e3beff623e698e90cfd43a.

**VERIFIED (companion identified; fresh primary abstract and existing theorem
receipt).** The full companion is A. V. Domrina, *On four-sheeted polynomial
mappings of C². II. The general case*, Izvestiya: Mathematics **64:1** (2000),
1–33, [DOI 10.1070/IM2000v064n01ABEH000273](https://doi.org/10.1070/IM2000v064n01ABEH000273),
[Math-Net im273](https://www.mathnet.ru/eng/im273).
The Russian original is Izv. RAN. Ser. Mat. **64:1** (2000), 3–36,
DOI 10.4213/im273. The opening theorem is on English printed p.1, already read
and recorded as AUDIT-DOM00-T1, docs/literature-statements.yaml:1028.
In this run the companion's primary abstract was read; its PDF requests timed
out or returned the notice page. The fresh theorem-level verification instead
uses the 1999 primary announcement above. The 33-page proof is not claimed as
freshly read or independently reconstructed.

**VERIFIED (complete applicability argument).** Fix the actual source
S=C[x,y], both P,Q∈S and their same determinant J(P,Q)=κ∈C*.
The nonzero differential determinant implies that P,Q are algebraically
independent. Thus F=(P,Q) is dominant and generically finite in characteristic
zero. On a nonempty target open set it is finite étale, so the generic number
of distinct preimages is [C(x,y):C(P,Q)]=μ. Therefore μ=4 is exactly Domrina's
hypothesis and contradicts the same determinant being κ. The full normalization
A of C[P,Q] in C(x,y) remains the actual one; no alteration, localization or
substitute surface occurs in this application. No assumption e_E>1 at each
missing prime is used. Consequently there are **zero surviving actual Keller
configurations with μ=4**, at the imported-literature scope.

## 2. Prior equivalence and BEFORE / AFTER

**VERIFIED (archive audit).** Both the live docs/proof-graph.yaml and
`git show c63b7036:docs/proof-graph.yaml` were searched, together with archived
packets. The graphs have no relevant Domrina/Zoladek theorem hit; the old graph's
five matching lines concern other four/five-sheet constructions. Absence from
those graph matches does not mean absence from the repository. Equivalent
sources already present at c63b7036 are:

- docs/literature-statements.yaml, AUDIT-DOM00-T1 (archived entry at line 994).
- research/coord-20260922/r3-r6-lit-domrina-oka/review-opus/review.md:6–7:
  the alleged discovery was already known, and applicability to Keller pairs
  passes without a boundary adapter.
- research/coord-20260922/w3r1-l1-lit-oka-domrina/notes.md:81–106:
  the opening theorem, sheet-count definition and general scope were recorded.
- research/literature/bgv-2026-endomorphisms-dossier.md:329–347:
  the exclusion of μ=2,3,4,5 is already attributed, secondarily, to Zoladek 6.12.

Hashes and exact search hits are in archive-audit.json. Historical statements
about PDF page counts are not used: this run's 1999 file really has four pages,
and its theorem is on printed p.386.

**VERIFIED (BEFORE / AFTER).** Relative to the full repository's accepted
literature input, the surviving hypothetical Keller counterexample class is
**unchanged**: μ=4 was already excluded. Relative to PLAN.md:38, its recorded
μ≥4 lower bound omits that existing exclusion; using AUDIT-DOM00-T1 gives μ≥5.
This is reconciliation of evidence, not a new mathematical restriction.
No shared file was changed. Requested Steps 1–2 are bypassed because Step 0
already settles μ=4.

## 3. Degree five: published result, exact read depth and remaining check

**VERIFIED (primary publisher assertion).** Henryk Żołądek,
*An application of Newton–Puiseux charts to the Jacobian problem*,
Topology **47:6** (2008), 431–469,
[DOI 10.1016/j.top.2008.04.001](https://doi.org/10.1016/j.top.2008.04.001),
[official publisher page](https://www.sciencedirect.com/science/article/pii/S0040938308000207),
explicitly states in its abstract that the Jacobian conjecture holds for plane
maps of topological degree at most five. The primary abstract with its actual
≤5 inequality was retrieved through helpy web_fetch; the web search extraction
sometimes drops the mathematical inequality. Thus there is a published general
μ=5 exclusion, and it must be checked before launching a new μ=5 proof effort.

**VERIFIED (later work and provenance).** Borisov–Gabber–Vasiu's
[IHÉS-hosted BGV160 draft](https://www.ihes.fr/~/gabber/BGV160.pdf), PDF p.15,
explicitly attributes the characteristic-zero geometric-degree 2,3,4,5 exclusion
to Żołądek, Theorem 6.12. This 123-page version was read in memory at that
paragraph; SHA256 fadbe8149ce9ed9c746042cb9944ab2553ade857f264b8bf95587ac090341d04.
It is a different version from the repository's arXiv:2609.05746 dossier,
which records the same attribution at p.18 and p.121. These are secondary
receipts for the content of 6.12, not independent reconstructions of its proof.

**HYPOTHESIS (unresolved source check, not a claim that μ=5 is open).** The
published μ≤5 assertion can be imported at full theorem scope after reading
6.12 and its hypotheses/dependencies. The theorem body was inaccessible here:
ScienceDirect/official CDN PDF requests returned 403 or a download error page;
Elsevier API FULL returned 401 via helpy and 429 locally. The API metadata and
abstract alone do not certify which earlier lemmas its proof consumes.
The archived prior-art-chart-endgame-20260914.md:89–106 records GGV's specific
objection to Żołądek's Lemma 4.10 / Theorem 4.12 on gcd bounds. This does not
refute 6.12; it also prevents assuming, without reading, that 6.12 is independent
of the affected argument. No blanket rejection of the paper follows.

**VERIFIED (consequence at the stated literature scope).** Accepting the
published ≤5 theorem, the actual μ=5 option list is empty, and every hypothetical
noninvertible plane Keller map has μ≥6. No strengthening of a new degree-four
argument is needed to reach five in the published literature. This worker does
not promote a new μ≥6 theorem or claim a full-proof audit of 6.12.

## 4. Exact degree-five coarse option list

**VERIFIED (proof of a necessary projection).** At a generic smooth point of
each irreducible nonproper-value curve B, at least one sheet is retained.
Indeed, F is étale and hence open. If its image omitted all of B=V(h), then
h(P,Q) would have no zero in C² and be a constant unit, contradicting algebraic
independence. The image contains a dense open subset of B, and a local inverse
at an affine preimage gives a fixed retained sheet. A missing unramified sheet
also gives a fixed point and must remain separately marked.
Meridians normally generate the complement group; a single preselected
meridian per irreducible component need not ordinarily generate it. If every
meridian has identity monodromy, its normal closure has trivial image, so a
connected cover of degree >1 must have a nontrivial meridian somewhere.

**VERIFIED (finite exact enumeration).** For μ=5, the nontrivial generic
meridian signature has missing-cycle multiset λ, with sum(λ)≤4 and at least one
part >1. The seven possible marked signatures are:

| Missing cycles λ | Retained fixed sheets | Unmarked cycle type |
|---|---:|---|
| (2) | 3 | (2,1,1,1) |
| (1,2) | 2 | (2,1,1,1) |
| (3) | 2 | (3,1,1) |
| (1,1,2) | 1 | (2,1,1,1) |
| (1,3) | 1 | (3,1,1) |
| (2,2) | 1 | (2,2,1) |
| (4) | 1 | (4,1) |

**VERIFIED (scope of this list).** This is a list for one nontrivial meridian,
not seven full boundary configurations of a map. Other components may have
identity monodromy and missing e=1 sheets. Repeated equal cycles can arise from
several points on the same missing prime, so cycles are not automatically
individual global missing primes. Orevkov's local-degree sum≤4 separately gives
seven possible multisets of generic local indices of all dicriticals containing
a ramified one: (2), (3), (4), (1,2), (1,3), (2,2), (1,1,2).
The coincident numerical lists are different objects; no identification of
Orevkov's local degree with e*f has been made. Using the latter list as an
actual normalization-prime list still requires the compactification dictionary
specified in AUDIT-OREV87-L42.

**VERIFIED (finite group calculation).** Exhausting all subgroups of S5 gives
156 actual subgroups and five transitive conjugacy classes, of orders
5,10,20,60,120 (C5,D5,AGL(1,5),A5,S5). The subgroups generated by their
fixed-point elements have orders 1,10,20,60,120. Hence fixed-sheet normal
generation alone leaves four group classes, with four nonidentity unmarked
cycle types above. For comparison, S4 has 30 subgroups, five transitive classes
and three marked signatures. check.py computes the complete subgroup lattices
without an imported group table. None of these groups constructs a Keller map.

**VERIFIED (first remaining implication for a direct enumeration attack).**
The numerical and permutation data do not supply the common labelled
compactification, target singularities, residue maps or source polynomial
membership. The first unsupported bridge would be: every coarse surviving
profile is incompatible with one actual pair P,Q in the same C[x,y] with the
same constant Jacobian and full normalization. The reviewed local restrictions
and d≥2μ+5 are necessary filters, not such a source producer; in degree five
that inequality merely gives d≥15. The separate conditional d≥125 input does
not bound d above. Thus those filters do not make the entire boundary data
finite. A direct proof needs their global coupling, or a checked application of
the existing degree-five theorem. No new full passport finiteness is claimed.

## 5. Controls, verification and limits

**VERIFIED (exact controls).** check.py passes 36 exact checks. Positive
controls (x+y^m, y+(x+y^m)^k), with (m,k)=(2,3),(3,2),(5,4), have J=1 and
all four inverse compositions are checked. Their generic degree is one despite
polynomial degrees 6,6,20. The inverse x=r-(s-r^k)^m, y=s-r^k proves this for
arbitrary m,k≥2. Negative controls (x^n,y), n=4,5, have generic degree n by
Eisenstein applied to T^n-r over C(s)[r], and nonconstant determinant nx^(n-1).
They are finite with full normalization C[x,y], so they cannot be used as
Keller counterexamples or missing-prime controls. Mutating the shear's second
output by +x produces determinant 1-m y^(m-1); this failure is detected exactly.
A regular V4 action checks rejection when fixed-sheet generators are absent.
No 3D map is used; Steps 1–2, where it was suggested as a control, are skipped.

**VERIFIED (limitations).** The computations establish only the finite
combinatorics and control identities. They do not prove a universal Keller
exclusion, audit all of Domrina's proof or certify Żołądek's proof dependencies.
The original unrestricted JC2 target remains unresolved. No commits, pushes,
shared-state edits, external messages, clusters or other models were used.
