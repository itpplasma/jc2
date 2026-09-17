# Full provenance and technique-overlap audit

**Audit date:** 15 September 2026.  **Research snapshot:** `jc2/main`
`4a7add6104d021c2f2f3b0e903f66d15096b56c9` at the start of this audit,
plus live worker branches explicitly named below.  **Formal snapshot:**
`jc2-formal/main` `7d8b06100b393e86e69b888b97faecf7e865c843`.

This file is the current provenance companion to
`LITERATURE-FULL-AUDIT-20260915.md`.  It maps the actual mathematics and formal
infrastructure to prior art.  It does **not** promote any worker theorem, does
not certify historical novelty, and does not replace independent review.

The older `PROVENANCE.md` is retained as a dated claim-history record.  Where
this file and that file differ about *current* technique boundaries, this file
is the later audit.

## 1. Evidence labels used here

- **EXTERNAL / QUOTED-CHECKED** — a published/preprint theorem is an explicit
  mathematical premise of the project.
- **STANDARD TOOL / NOT NOVEL** — routine or classical mathematics used in a
  project-specific setting.
- **CLOSE PRIOR MECHANISM** — no identical theorem is being imported, but the
  external work is close enough in method or statement that publication must
  cite and compare it.
- **PROJECT-SPECIFIC CONSEQUENCE** — the input tools are standard/inherited,
  while the exact theorem concerns the project's marked residual/chart object.
- **CANDIDATE NEW COMBINATION; NEGATIVE SEARCH ONLY** — this audit found no
  exact published/public match for the combined statement.  This is not a
  priority or novelty certificate.
- **OPEN** — the required theorem is still missing.

## 2. Global target and scope

The target is **JC2, the plane/two-dimensional Jacobian conjecture**.  The
all-dimensional conjecture is no longer an appropriate unqualified label after
the 2026 dimension-three counterexample; dimension two remains open.  Every
public document should use `plane Jacobian conjecture`, `JC2`, or
`two-dimensional Jacobian conjecture` where ambiguity could arise.

The proof machine should be described as a new/reassembled attempt on the
**plane** problem, not as a proof of the historically all-dimensional
conjecture.

## 3. R1 — unrestricted front end and signed-strip source chart

### Project ingredients

- minimal/source-normalized polynomial Keller pair;
- primitive monomial top factors and rectangles;
- signed-strip endpoint and depressed source normalization;
- source and target coordinate maps carrying the literal polynomial descent
  ideals;
- active-gcd and finite-target/source attachments used later.

### Prior-art boundary

**INHERITED / CLOSE PRIOR MECHANISM:** Abhyankar–Moh approximate roots and
Tschirnhausen transforms; Moh/Biggers–Moh–Fried root configurations; Heitmann's
plane reformulation and degree-gcd bound; Lang's Newton polygons of Jacobian pairs, JPAA 72 (1991) (attributed to
Cheng–Wang before the 17 September 2026 citation audit; see `docs/literature.md`);
Abhyankar et al. 1994; GGV standard-pair and polygon theory.

**PROJECT-SPECIFIC:** the exact current `unrestricted-minimal-source-front-end`
package, especially its simultaneously marked source ideals, arbitrary-gcd
alignment and signed-strip bookkeeping.  No exact external theorem matching
that entire package was located.  Do not claim novelty for the underlying
Newton polygon or approximate-root ideas.

## 4. R2 — GGV standard pair / starting corner

The load-bearing GGV starting-corner statements are **EXTERNAL /
QUOTED-CHECKED**, principally from Guccione–Guccione–Valqui 2017
(`arXiv:1401.1784v3` / J. Algebra 471), plus the later lower-side work where
applicable.

The R8 assembly branch independently re-proves several exact implications
actually consumed by the project (native common powers, eigenform arithmetic,
ramified obstruction and the small-corner continuation).  These are best
labelled **INDEPENDENT REPROOFS / PROJECT-SCOPED REPLACEMENTS**, not historical
novelty.  The GGV sources remain the appropriate prior-art citations even if
the final paper uses the internal proof for self-containment.

## 5. R3/H6 — adapted birational and cyclic Newton–Puiseux charts

### Closest prior work

Oka 1983, Abhyankar/Moh, and especially Żołądek 2008 use boundary or
Newton–Puiseux charts to convert the Jacobian equation near infinity into
weighted/simple local equations.  This is a **CLOSE PRIOR MECHANISM**.

### Project-specific part

The exact chart

    x = z w^(rho-1),   y = w^(-h)

with the repository's marks, deck congruences, polynomial-descent subring,
opposite-endpoint data and common support constraints is a
**PROJECT-SPECIFIC CONSEQUENCE/ASSEMBLY**.  No exact published theorem matching
the whole marked H6 atlas was located.

Publication wording should therefore be “we use a marked cyclic
Newton–Puiseux-type chart, in the tradition of ...” rather than implying that
Newton–Puiseux charting at infinity is new.

## 6. R4 — fractional-power/root-projection normal form

This is the area with the most important newly identified prior-art overlap.

### Mandatory external comparison

- Magnus 1954/1955;
- Nakai–Baba 1977;
- Hurst–Lee–Li–Nasr, *Magnus' formula revisited I*;
- Glidewell–Hurst–Lee–Li, Parts II and III;
- Lee–Li, *Magnus' formula revisited IV* (2024).

These papers study representations/approximations of one polynomial in terms
of fractional powers of the other and are therefore **VERY CLOSE PRIOR
MECHANISM** for expressions of the form

    G = sum c_k [F^(k/m)]_+ + residual.

### What remains project-specific

The present finite marked Laurent projection additionally carries:

- exact polynomial-descent marks;
- both endpoint faces from the same global pair;
- negative Laurent blocks and kernel constants;
- affine Laurent regrading between radial and infinity windows;
- finite-prefix power comparison and triangular root-prefix uniqueness;
- explicit top-form/top-row restoration.

No exact published/public theorem matching this **combined marked package** was
located in the audit.  Classify it only as **CANDIDATE NEW COMBINATION;
NEGATIVE SEARCH ONLY** until an expert Magnus-literature review is complete.

## 7. Finite moments, residues and triple-root machinery

The identities “residue of an exact derivative is zero,” residue at infinity,
and coefficientwise differentiation are **STANDARD / CLASSICAL**.  The
Adler–Manin residue philosophy is also classical.

The repository's finite moment equivalence and its coupling to the chosen
fractional roots are **PROJECT-SPECIFIC APPLICATIONS**.  They sit directly on
top of the Magnus/root-projection layer and should cite both the classical
residue formalism and the Magnus series where fractional powers enter.

`jc2-formal` module 2 now kernel-checks the finite moment equivalence under its
explicit chosen-power hypotheses.  This formalization is verification of the
project theorem, **not mathematical novelty of residue pairing**.

## 8. ODE / Wronskian rigidity and r-collapse

### Close prior work

- Żołądek 2008 has closely related Newton–Puiseux chart ODE restrictions;
- Alcázar–Hermoso, *Nonzero Constant Wronskians of Polynomials and Laurent
  Polynomials* (2026) is a mandatory modern comparison;
- the public Palomar `dcposch` formal Theorem A proves
  `A C' - nu A' C = nonzero constant => deg A <= 1` in characteristic zero
  and explicitly discusses those sources.

Thus generic “ODE rigidity” and “constant Wronskian forces affine/binomial
shape” wording must be treated as **CLOSE PRIOR MECHANISM / POSSIBLY KNOWN
THEOREM**, not as project novelty without a statement-level comparison.

### Project-specific burden

The project's collapse arguments retain source marks, fractional lower modes,
resonant constants and descent constraints.  The load-bearing novelty question
is the exact **marked JC implication**, not the bare one-variable ODE lemma.

## 9. B16 scalar residual system `(Res_j)`

### Inherited problem class

The GGV differential equation and GGV polynomial-system papers are the direct
origin.  Valqui–Solórzano 2014 and Ramírez–Valqui 2025 show that Gröbner/Catalan
analysis of related canonical systems is prior art.

The project must therefore not claim novelty for:

- replacing a JC condition by a coefficient polynomial system;
- computing a Gröbner basis of such a system in principle;
- Catalan-number recurrences appearing in a related GGV system.

### Project-specific results

The audited corrected initial conditions, exact descending residual
presentation `I_d`, both-root/no-division dictionaries, the computed Hilbert
fingerprint, primary/socle data, and the all-degree structural targets are
**PROJECT-SPECIFIC CONSEQUENCES** of the corrected system.

The open theorem `b in radical(I_d)` / `(Res_j)` remains **OPEN**.  No
literature item found in this audit proves the needed all-degree B16 rigidity.

## 10. B16 CI route: regular sequence / finite-free Frobenius reduction

### Standard mathematical inputs

Regular sequences, Koszul exactness, complete-intersection Hilbert series,
Artinian/Gorenstein duality, monic Gröbner bases over a coefficient ring,
finite-free modules and Frobenius pairings are **STANDARD COMMUTATIVE
ALGEBRA**; cite Eisenbud, Bruns–Herzog, Scheja–Storch as appropriate.

The present R8 CI branch proves a project-specific monic sub-CI and a finite
free algebra over the low-coordinate base, with a complementary-monomial
pairing of determinant one.  The abstract duality phenomenon is not new; the
specific normal basis and determinant-one calculation are
**PROJECT-SPECIFIC EXPLICIT STRUCTURE**.

Full `CI_d` is still **OPEN**, now reduced to excluding non-origin support of
explicit low-coordinate common-annihilator systems.

## 11. Macaulay inverse systems and apolarity

Macaulay inverse systems, catalecticants and Artinian Gorenstein duality are
**STANDARD**, with Iarrobino–Kanev and Elias–Rossi as modern references.

The current residual quotient is not uniformly claimed Gorenstein; indeed
low-degree data exhibit higher type.  The repository's multi-generator inverse
module and exact low-degree apolar computations are **PROJECT-SPECIFIC
APPLICATIONS**, not invention of apolarity.

## 12. Fitting-support route

Fitting ideals, presentation minors and support under localization are
**STANDARD** (Northcott, Stacks Project).  The ten-generator relative module,
its explicit multiplication matrices, and the two-low-coordinate support
certificates for the actual residual quotient are **PROJECT-SPECIFIC**.

The uniform theorem

    radical Fitt_0(A_d over B_d) = irrelevant low-coordinate ideal

is **OPEN**.  No external source located proves this statement for the GGV
residual algebra.

## 13. Hilbert/Fröberg/maximal-rank route

Fröberg's Hilbert-series inequality/conjectural framework is prior art.  The
project correctly distinguishes the **lexicographic** theorem from a stronger
weighted coefficientwise claim.

Strong/weak Lefschetz theory (Stanley; Harima–Migliore–Nagel–Watanabe) is
**INSPIRATION ONLY** for maximal-rank multiplication: it does not imply maximal
rank for the repository's canonical weighted residual rows.

The occurrence of a rational `q`-Catalan quotient in the *formal CI Hilbert
product* belongs to known rational q-Catalan territory.  It is an observation,
not a new q-Catalan family.

Uniform canonical `MR_d` remains **OPEN** and is not needed to close B16 once
`CI_d` is proved.

## 14. Gröbner degenerations

Buchberger/Gröbner theory is standard; the related GGV-system Gröbner papers
must be cited.  Project results showing that the raw-row leading monomials
cannot give a zero-dimensional uniform initial ideal, and identifying useful
secondary/two-layer degenerations, are **PROJECT-SPECIFIC NEGATIVE/STRUCTURAL
RESULTS**.

No novelty claim should be based on using a term order or Gröbner fan.

## 15. Route-B contact/divisor/global-connection programme

The rational GGV ODE system is inherited.  Global divisor/residue thinking is
classical algebraic-curve technology.  Oka, Żołądek and boundary-at-infinity
literature are close conceptual antecedents.

The exact contact/noncontact principal parts, source-square residual,
three-location profile exclusions, square classes and project-specific global
connection candidates are **PROJECT-SPECIFIC APPLICATIONS**.

Large-degree CRT controls demonstrate that local principal parts plus
polynomiality do not by themselves give the full residual equation; this is a
project-specific hostile control, not literature novelty.

## 16. H9 contact termination, valuations and cyclic-cover factorization

### Inherited conceptual framework

Mac Lane key polynomials, Vaquié admissible families, Spivakovsky-school
valuation theory and the valuative tree establish that valuation/key-polynomial
chains are classical.  The project may use its own elementary valuation proof,
but “key polynomial” and “valuation continuation” are not new concepts.

Oka and Żołądek are again close antecedents for boundary-pole obstructions.

### Project-specific results

The R7/R8 source-contact catalogue, fractional-index termination, explicit
source identities, all-rational-factorization exclusion on the original plane
and on cyclic H6 covers are **PROJECT-SPECIFIC MARKED CONSEQUENCES**.

The remaining implication from an *initial-form contact* to a contradiction
for the *whole marked pair* is **OPEN**.  No exact literature theorem located
fills that step.

## 17. H10 composition strata and Jacobian centralizers

The generative-polynomial theorem and the polynomial centralizer
`ker D_f = C[p]` are **EXTERNAL/STANDARD INPUTS** from
Arzhantsev–Petravchuk and related centralizer literature (including Efimov,
Petravchuk, Sydorov 2023).

The following are **PROJECT-SPECIFIC CONSEQUENCES** of those inputs plus the
H5 marked support:

- composition degree divides the marked size;
- the inner generator inherits both marked faces;
- exact post-gauge kernel dimensions;
- composite-locus codimension and pivot-cover lower bounds;
- four-pair obstruction to coefficient-independent linear source tests.

Uniform A/B same-pair source incompatibility remains **OPEN**.

## 18. Source characteristic polynomial / integrality

Characteristic polynomials, integrality of a finite algebra and norm/trace are
standard.  Heitmann and the classical algebraic-curve approach are relevant
background.  The exact repository construction attaching the actual target
characteristic polynomial to the marked source branch is a
**PROJECT-SPECIFIC APPLICATION**, unless/until an exact earlier theorem is
identified.

## 19. Formal repository: module-by-module provenance

### Module 0 / verification gate

Lean 4, mathlib, allowed-axiom reports and Palomar/NanoDa replay are
**FORMAL-METHOD INFRASTRUCTURE**, not mathematics of JC2.

### Module 1 `ChartSystem`

- rational substitutions / chain rule: standard algebra;
- explicit descent subring: project theorem, close to Newton–Puiseux chart
  literature;
- Laurent reversal/regrading: standard formal algebra packaging;
- fractional binomial root / positive-part projection: **must cite Magnus and
  Magnus Revisited I–IV**;
- finite triangular root-prefix uniqueness and affine regrading: project
  formal packaging, no exact publication match located;
- carrier top-form/top-row/degree bounds: project-specific theorem.

A kernel-checked proof strengthens confidence in exact hypotheses but does not
create historical novelty.

### Module 2 `Moments`

As of formal commit `7d8b061`, the finite moment equivalence is formalized
under explicit chosen-power hypotheses.  Laurent residue identities and the
unitriangular finite pairing are standard/reusable; the exact JC moment
statement is project-specific.

### Future B16 modules

Cone cuts/Newton faces must cite Lang/Oka/GGV; ODE/Lemma-P modules must
cite Żołądek and Wronskian literature where statements overlap; GGVCorner is an
external-interface module; residual/bridge modules must preserve GGV and
Makar-Limanov provenance.

### Future atlas modules

The H6/H8 atlas is project-specific but in the Newton–Puiseux chart tradition;
H9 valuation language has Mac Lane/Vaquié ancestry; H10 composition kernels use
Arzhantsev–Petravchuk centralizers.  Open hypotheses remain explicit and must
not be described as formalized theorems before the paper closes them.

## 20. Public formal-JC overlap

The prior bibliography's statement that `dcposch/jc2-lean` was “not yet read”
is obsolete.  The Palomar archive has now been inspected.  It contains:

- a formal ODE rigidity theorem `TheoremA` and positive-characteristic
  strengthening;
- a separate vertex-gap formalization.

The ODE theorem is directly close to any polynomial Wronskian lemma in this
project.  If an identical or stronger statement is needed in Lean, either
reuse/cite the public theorem where technically possible or clearly state an
independent reproof and its provenance.

## 21. Computational provenance

`msolve`, SINGULAR, Macaulay2 and FLINT are external software.  The project's
64-bit `msolve` fork is an implementation modification for larger inputs, not
a new Gröbner algorithm.  Exact computer certificates prove only the stated
finite systems unless a separate uniform theorem lifts them.

## 22. Negative-search register — claims that remain defensible only in this form

This audit found **no exact match** for the following combined statements:

1. the full marked H6 finite-Laurent atlas with both endpoint marks and exact
   polynomial descent;
2. the finite marked root-projection package combining Magnus-type positive
   fractional powers with negative blocks, two endpoints, affine Laurent
   regrading and finite-prefix root uniqueness;
3. the all-d structural theorem sought for the actual corrected B16 residual
   prefix `J_d`;
4. the ten-generator relative/Fitting description together with a hypothetical
   all-d origin-support theorem;
5. the H9 theorem that an actual marked whole pair reaching a source-contact
   initial form must be impossible;
6. the H10 uniform non-composite same-global-pair incompatibility on families A
   and B;
7. the exact joint H9/H10 global dichotomy proposed by the project.

Permitted wording: **“No exact match was located in the primary/public sources
searched through 15 September 2026.”**  Prohibited wording without further
expert audit: “first”, “novel”, “new to the literature”, or “previously
unknown”.

## 23. Retraction / anti-overclaim checklist

Before paper submission verify that no current text:

- calls the use of approximate roots, Newton polygons, Tschirnhausen changes,
  key polynomials, Fitting ideals, inverse systems, Frobenius pairings,
  Gröbner bases, residues or Laurent series itself novel;
- calls the fixed `(72,108)` exclusion new;
- attributes the whole fractional-power method solely to this project without
  Magnus/Revisited citations;
- treats a formal Lean proof as evidence of historical novelty;
- treats a modular/fixed-degree computation as an all-degree theorem;
- presents GGV external corner results as repository discoveries;
- treats the rational-q-Catalan algebraic expression as a new combinatorial
  object;
- treats generic Lefschetz intuition as proof of canonical `MR_d`;
- suppresses the corrected GGV initial-condition issue;
- describes all-dimensional JC as open without specifying the plane target.

## 24. Publication-ready provenance sentence templates

Safe examples:

> We work in the approximate-root/Newton-polygon tradition of
> Abhyankar–Moh, Moh and Guccione–Guccione–Valqui, but retain additional
> polynomial-descent and endpoint marks required by our finite Laurent chart.

> Our root-projection normal form should be compared with Magnus' fractional
> power formula and the recent “Magnus' formula revisited” series; the new
> ingredient in the present argument is the simultaneous marked two-endpoint
> finite projection used below.

> The complete-intersection, Fitting and inverse-system tools used in Section
> ... are standard commutative algebra.  The problem-specific assertion is
> that the explicitly defined residual rows have the stated support/regularity
> property.

> We found no exact published statement matching the marked all-corner theorem
> below in the sources searched through 15 September 2026; this negative search
> is not a historical priority claim.

## 25. Audit maintenance rule

Before freezing a paper theorem or Palomar record:

1. identify every external theorem actually consumed;
2. identify the closest prior mechanism even if not consumed;
3. mark the repository-specific delta explicitly;
4. search recent arXiv/journal/public formal repositories again;
5. update this audit with publication metadata and theorem numbers;
6. obtain independent mathematical review separately from the provenance
   audit.
