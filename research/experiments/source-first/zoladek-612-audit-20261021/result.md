# Żołądek Theorem 6.12: source and dependency audit

Read base: 2eab580601743944471ea9bc620d87e8c191556b.

Verdict: **UNREADABLE** — Theorem 6.12's body and proof could not be obtained;
the published assertion and a separate published criticism were verified.
This is an access/read-depth verdict, not a refutation of μ=5 exclusion.

## Working question and evidence boundaries

**HYPOTHESIS (the first implication under audit).** The published geometric-degree
≤5 conclusion has a proof whose μ=5 dependencies avoid the criticized
Lemma 4.10 / Theorem 4.12 chain, or that chain has an adequate repair.
The earlier mu4-exclusion-20261021/result.md explicitly left this unread.
The cheapest discriminating check is the primary proof's actual dependency list,
not another low-degree permutation search.

**VERIFIED (ownership and scope).** All writes for this worker are inside this
directory. Third-party PDFs are fetched in memory without saving PDF files,
because writing to literature/ would exceed the assigned ownership. No other
model, delegation, cluster, commit or push is used.

**VERIFIED (retrieval failures located).** The archived prior-art file cited by
the previous packet is actually
c63b7036:research/general-pq-carry-20260911/prior-art-chart-endgame-20260914.md,
lines 89–106, not research/literature/prior-art-chart-endgame-20260914.md.
The latter path is absent in both the working tree and that revision.
research/literature/bgv-2026-endomorphisms-dossier.md is present in that revision
but absent in the working tree. Initial rg/git-show missing-path errors are
file-location errors; they say nothing about the mathematical claims.
Helpy web_search reports connection refused at its configured 127.0.0.1:8888
endpoint; web_fetch of the guessed author root returns HTTP 403. Those are
retrieval failures, not evidence about Theorem 6.12.

## Archive equivalence search

**VERIFIED (read/search scope).** Searched the live docs/proof-graph.yaml,
git show c63b7036:docs/proof-graph.yaml, docs/literature-statements.yaml and
docs/literature.md for the author, theorem numbers, and related low-degree
sources before claiming a new result. The live literature table already has
Żołądek 2008 at docs/literature.md:86. AUDIT-DOM00-T1 and
AUDIT-OREV87-L42 already record the degree-four exclusion and local-degree
budget. The old chart-endgame packet already reports GGV's objection to
Lemma 4.10 / Theorem 4.12 and explicitly does not audit Theorem 6.12.
These are prior equivalents of the question, not a proof-dependency verdict.

## 1. What was actually obtained

**VERIFIED (primary abstract and bibliographic version).** Henryk Żołądek,
*An application of Newton–Puiseux charts to the Jacobian problem*,
Topology **47**, no. 6 (November 2008), 431–469,
[doi:10.1016/j.top.2008.04.001](https://doi.org/10.1016/j.top.2008.04.001),
PII S0040938308000207. The publisher's primary abstract states that plane
Jacobian maps of topological degree ≤5 are invertible. Crossref confirms the
publication data; the publisher and Elsevier API mark this as an open-archive
article. The abstract was freshly read through helpy web_fetch. The article
body was not returned. [Publisher page](https://www.sciencedirect.com/science/article/pii/S0040938308000207).

**VERIFIED (requested exact quotation unavailable).** I cannot quote
Theorem 6.12 exactly, give its printed page, or certify all its hypotheses:
neither the theorem body nor its proof was read. No reconstructed quotation
is substituted for the primary statement. The page range 431–469 is the
article's range, not the theorem's location. No arXiv identifier for this
2008 article was located. The distinct arXiv:2004.05003 is not its version.

**VERIFIED (retrieval limits, located in executable evidence).**
retrieve.py:17 is the HTTP request; lines 23–25 handle and record failures.
locations.json and
final-probes.json retain exact URLs and responses. Direct publisher /pdf and
/pdfft requests return 403. Remote helpy requests return an HTML download
error page, not a PDF. The API's ordinary XML response consists only of
coredata; requesting view=FULL returns 401, requesting application/pdf returns
406, and a text/plain attempt returns 429. A status-200 metadata response is
not counted as obtaining the primary text. OpenAlex and Semantic Scholar
return only the same publisher PDF location. The guessed author root and
four explicitly guessed PDF filenames return 403; their existence is not
inferred. The author and exact-publisher-PDF Wayback queries return empty
arrays. The Semantic Scholar PDF guess redirects to an empty 202 HTML
response. None of these failures establishes anything about correctness.
Math-Net searches located citations to the article, not a hosted copy.

## 2. Published criticism and later reception

**VERIFIED (published primary criticism; narrower than μ≤5).**
Christian Valqui, Jorge A. Guccione and Juan J. Guccione,
*On the shape of possible counterexamples to the Jacobian Conjecture*,
Journal of Algebra **471** (2017), 13–74,
[doi:10.1016/j.jalgebra.2016.08.039](https://doi.org/10.1016/j.jalgebra.2016.08.039),
Introduction, printed **p.15**, PDF p.3, criticize Żołądek's Lemma 4.10,
specifically the unproved inclusion `I₂ ⊂ (1/m) Γ(f₂)`. They identify
Theorem 4.12 as relying on it and say the claimed gcd improvements beyond
16 and 33 use the same defective argument. Their variable B is the minimal
gcd of the two polynomial degrees, not geometric degree μ. The published
page was read through web.run's cached primary PDF despite direct and helpy
requests timing out. [Published PDF](https://ri.conicet.gov.ar/bitstream/handle/11336/38635/CONICET_Digital_Nro.5361919d-1a91-4d1e-bf2a-cd79712aa9a2_A.pdf?isAllowed=n&sequence=2).

**VERIFIED (version distinction).** The same criticism appears in
[arXiv:1401.1784v3](https://arxiv.org/abs/1401.1784v3), dated 30 May 2016,
printed/PDF p.2. This is a 71-page preprint; the published paper has 62 pages
and a different author order. The preprint PDF was fetched and read in memory,
SHA256 8b4267512c438c7ceda7e30cb63c225a554cf0d2195dc6325e9d1e42ab520c60.
The existence of a published criticism is therefore not inferred solely from
an old draft. A v4 probe returned 404; it supplies no repair.

**VERIFIED (positive reception, not a dependency audit).**
Alexander Borisov, Ofer Gabber and Adrian Vasiu,
*On endomorphisms of affine spaces and the Jacobian problem*,
author-hosted **BGV160**, 123-page version,
[PDF](https://www.ihes.fr/~/gabber/BGV160.pdf), printed/PDF **p.15**,
explicitly attributes exclusion of characteristic-zero geometric degrees
2,3,4,5 to Żołądek, Theorem 6.12. This page was freshly read.
PDF SHA256 fadbe8149ce9ed9c746042cb9944ab2553ade857f264b8bf95587ac090341d04.
It is a citation to 6.12, not an independent reconstruction of its proof.
This repeats the receipt already in the previous worker's packet and the
archived BGV dossier; it is not a new mathematical exclusion.

**VERIFIED (review receipt).** Tadeusz Krasiński's review of the Żołądek
article, **Zbl 1174.14054**, record 5597577, datestamp 20 August 2009,
describes the claimed ≤5 theorem as a generalization of Domrina–Orevkov and
also reports the gcd claims. It supplies no checked proof-dependency chain.
[zbMATH record](https://zbmath.org/5597577),
[official API](https://api.zbmath.org/v1/document/_search?search_string=doi%3A10.1016%2Fj.top.2008.04.001).
MathSciNet MR2427734 returned only an application shell, not its review.

**VERIFIED (separate withdrawal, not a 2008 erratum).** Z. Jelonek and
H. Zołądek, *A note on the Jacobian Conjecture*,
[arXiv:2004.05003v2](https://arxiv.org/abs/2004.05003v2),
27 April 2020, is withdrawn because its Theorem 2.1 proof has a gap.
The arXiv notice was read. It concerns a different theorem about the
nonproperness set and does not establish a defect in 2008 Theorem 6.12.

**VERIFIED (search scope, not a claim of absence).** Searched the exact title,
DOI, theorem number, author variants, erratum/gap/criticism, and combinations
with Gwoździewicz, Bodnar/Bodnár, Orevkov and Domrina. No dedicated 2008
erratum, repair of 4.10, or paper by those named authors explicitly analyzing
the μ=5 proof was located. Many results were merely bibliography links or
concerned different Jacobian questions. They are not counted as critiques.
The 1998/2000 Domrina and 1986/1987 Orevkov papers precede Żołądek 2008.
No statement that the whole literature contains no such discussion is made.

## 3. Dependency verdict and the same-source adapter

**VERIFIED (what the located text does establish).** The published criticism
establishes this reported dependency: Żołądek 4.12 uses 4.10; its disputed
support inclusion is identified precisely. It does **not** identify a path
from 6.12 to either result. BGV's citation and the abstract establish that a
general μ≤5 theorem is asserted, but do not certify its dependencies.

**HYPOTHESIS (unresolved dependency).** Whether 6.12 uses 4.10, 4.12, another
criticized intermediate, or an independent topological chain remains unknown
in this audit. Whether the μ=5 case avoids the criticized step likewise remains
unknown. Neither ACCEPTABLE nor DEPENDS ON CRITICIZED STEP is justified by
the obtained evidence. The required verdict is **UNREADABLE**.

**VERIFIED (conditional source adapter only).** For the actual
S=C[x,y], P,Q∈S with the same J(P,Q)=κ∈C*, algebraic independence follows
from the nonzero differential wedge. The generic fibre cardinality equals
[C(x,y):C(P,Q)]=μ, by generic finiteness and separability. If necessary,
replace Q by Q/κ through an explicit invertible linear target map to obtain
J=1. The ring R=C[P,Q] and its full normalization A in C(x,y) remain literally
the same. Thus a genuinely general plane J=1 geometric-degree ≤5 theorem
would apply without any artificial boundary adapter. This proves neither
that those are exactly 6.12's hypotheses nor that its proof is valid.
No assumption e>1 at every missing prime is used.

**VERIFIED (publication decision).** No accepted literature-statements.yaml
entry is proposed: the task's “if it stands” condition has not been verified.
The controller should retain the primary-abstract/secondary-citation receipt
and this read-depth limitation until the theorem body and dependency chain
are available. This is not a recommendation to discard the published result.

## 4. Conditional μ=6 finite projection

**VERIFIED (scope).** The following necessary combinatorics are independent
of accepting μ=5 exclusion. They do not establish that μ=6 is the first
surviving degree, give finitely many full Keller configurations, or identify
Orevkov's indices with products e*f. They are included to answer the requested
finite-list part with a reproducible, explicitly limited calculation.

**VERIFIED (retained/missing marking and generation).** At a generic smooth
point of an irreducible nonproper-value curve, at least one affine sheet is
retained. Indeed, if all of the curve V(h) were omitted, h(P,Q) would be a
unit of S, hence constant, contradicting algebraic independence. Étaleness
and openness then give a retained sheet generically. In the actual finite
normalization, each missing local branch of index e contributes an e-cycle;
retained sheets give fixed points. A fixed point can also be a missing e=1
sheet. The connected six-sheet cover off the exceptional-value curve has
transitive monodromy. All geometric meridians, including conjugates, generate
its image; one chosen meridian per component need not ordinarily generate it.
At least one meridian is nontrivial: otherwise normal generation makes the
entire image trivial. This gives some e≥2, not e>1 for each missing prime.

**VERIFIED (complete marked list for one nontrivial meridian).** Write λ
for the multiset of missing cycle lengths over a generic target point, and r
for the number of retained fixed sheets. Then |λ|+r=6, r≥1, max(λ)≥2.
Exact partition enumeration and a separate marking of all 720 permutations
give these thirteen possibilities:

| λ | r | Unmarked cycle type |
|---|---:|---|
| (2) | 4 | (2,1,1,1,1) |
| (1,2) | 3 | (2,1,1,1,1) |
| (3) | 3 | (3,1,1,1) |
| (1,1,2) | 2 | (2,1,1,1,1) |
| (1,3) | 2 | (3,1,1,1) |
| (2,2) | 2 | (2,2,1,1) |
| (4) | 2 | (4,1,1) |
| (1,1,1,2) | 1 | (2,1,1,1,1) |
| (1,1,3) | 1 | (3,1,1,1) |
| (1,2,2) | 1 | (2,2,1,1) |
| (1,4) | 1 | (4,1,1) |
| (2,3) | 1 | (3,2,1) |
| (5) | 1 | (5,1) |

**VERIFIED (remaining numerical distinctions).** An unramified meridian may
instead have λ=(1^k), 1≤k≤5, with 6−k retained sheets. Equal cycles need not
be distinct global missing primes: the residue map can have several points
over the chosen target point. In Orevkov's extension/contraction setting,
Lemma 4.2 and Corollary 4.3, printed p.593, give
5=Σm_i+Σ_x(m_x−1), so Σm_i≤5 for the generic local degrees of its finite
nonconstant boundary components. This is the already imported
AUDIT-OREV87-L42, not a freshly audited proof. If some m_i≥2, their possible
multisets are numerically the same thirteen λ rows. The two lists concern
different objects. A common compactification-to-normalization dictionary,
including residue/tangential degrees, is required before combining them.

**VERIFIED (finite group calculation; catalogue scope).** Using SymPy's
sixteen transitive-subgroup representatives, reconstructing each group by
independent tuple composition and checking against Schreier–Sims, the groups
generated by all their fixed-point elements have the following orders:

| Group (SymPy name) | Order | Fixed-point-generated subgroup order |
|---|---:|---:|
| C6 | 6 | 1 |
| S3 (regular) | 6 | 1 |
| D6 | 12 | 6 |
| A4 | 12 | 4 |
| G18 | 18 | 9 |
| A4×C2 | 24 | 8 |
| S4− | 24 | 24 |
| S4+ | 24 | 24 |
| G36− | 36 | 18 |
| G36+ | 36 | 18 |
| S4×C2 | 48 | 48 |
| PSL2(F5) | 60 | 60 |
| G72 | 72 | 36 |
| PGL2(F5) | 120 | 120 |
| A6 | 360 | 360 |
| S6 | 720 | 720 |

**VERIFIED (interpretation limit).** Seven catalogue actions pass this
fixed-point-generation test. The S4± labels name different six-point actions,
not signs of abstract group elements. Completeness of the sixteen-entry
catalogue is imported from the pinned local SymPy source; I have not
independently classified all subgroups of S6. The exact properties of each
listed representative were checked. No whole-normalization geometric
realization is inferred, nor is a global Orevkov budget imposed by silently
identifying it with a meridian's moved-sheet count.

## 5. What kills four sheets, and what remains unread for five

**VERIFIED (primary proof-outline mechanism, not full reconstruction).**
A. V. Domrina, *On Four-Sheeted Polynomial Mappings of C². The General Case*,
Mathematical Notes **65** (1999), 386–389,
[doi:10.1007/BF02675082](https://doi.org/10.1007/BF02675082),
all four pages freshly read, PDF SHA256
fd73196e85aefd93764fb3994c78bd8d763da03820e3beff623e698e90cfd43a.
After the one-dicritical case handled by Domrina–Orevkov, Proposition 1
reduces to two dicriticals with respective ramification orders one and two.
Propositions 2–5 restrict the target/source splice diagrams. On p.389 each
allowed placement of the first dicritical is tested: the root is forced onto
the path between the dicriticals, and canonical-divisor coefficient equations
at them contradict the diagram data. These finite diagram lists are
degree-four-specific. The outline does not give a uniform contradiction for
arbitrary μ. Its complete companion is Domrina, Izvestiya: Mathematics
**64:1** (2000), 1–33, doi:10.1070/IM2000v064n01ABEH000273; that full proof
was not freshly reconstructed here.

**HYPOTHESIS (μ=5 mechanism remains unread).** No claim is made about what
particular step kills μ=5 in Żołądek's argument, or whether that mechanism is
uniform in μ. The abstract's mention of Newton–Puiseux charts does not answer
either question. The first required next implication is exactly the
6.12-to-its-earlier-lemmas dependency chain, not an additional conditional
topological or Newton-chart construction.

## 6. Exact controls, BEFORE / AFTER, and limits

**VERIFIED (61 exact checks).** check.py uses integer permutation arithmetic
and rational/integer SymPy polynomial arithmetic. It checks the thirteen rows
against all permutations and retained/missing markings; reconstructs each of
the sixteen catalogue groups with a separate closure algorithm; verifies the
genuine automorphisms (x+y^m, y+(x+y^m)^k), (m,k)=(2,3),(3,2),(5,4),
their common J=1 and all four inverse compositions. The displayed inverse
(r−(s−r^k)^m,s−r^k) works for every m,k≥2, so arbitrarily high polynomial
degree does not imply μ>1. The negative six-sheet power map (x^6,y) has
J=6x^5 and generic degree six by Eisenstein for T^6−r over C(s)[r]; it is
finite, has normalization S, and is not a missing-prime or Keller example.
The deliberate mutation Q↦Q+x gives J=1−m y^(m−1) and is rejected. A
six-cycle fails the retained-sheet condition, all-ones cycles cannot witness
ramification, regular C6 fails fixed-point generation, and adjacent
transpositions positively generate S6. No failed mathematical check occurred.

**VERIFIED (BEFORE / AFTER).** The surviving hypothetical Keller counterexample
class is **unchanged** by this packet. The repository already has μ=4 excluded
via AUDIT-DOM00-T1. The published μ=5 exclusion is reported and explicitly
cited by later authors, but this audit does not promote it, refute it, or
establish its independence from the criticized gcd argument. Conditional on
accepting the published general theorem, noninvertible Keller maps have μ≥6;
that conditional conclusion is not a new proof. The finite combinatorics
above supply no global polynomial source or universal exclusion.

**VERIFIED (stopping point).** Exact quotation, theorem page, internal proof
dependencies and μ=5 mechanism remain unavailable. No other model is needed
to state this limitation; the missing input is readable primary text. The
controller's next useful step is to supply or obtain the actual 2008 article
body, then trace 6.12 before changing accepted bounds. No shared files,
Git index, branches, other experiments or external messages were changed.
