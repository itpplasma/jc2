# What is actually ours, and what data already exist

Checked 10 September 2026 against primary arXiv sources and the exact public
repository revisions listed below. This is a route-selection note, not a
historical novelty claim or an endorsement of concurrent proof claims.

## Verdict

Our broad search space and most cheap filters are not beyond the literature.
The `(72,108)` frontier, complete-chain enumeration, Newton-corner pruning,
the critical-point-free condition, line injectivity, approximate-root
recurrences, and polynomial systems for the surviving configuration all have
published antecedents. Repeating them with a different coefficient alphabet
does not advance JC2.

Our strongest distinctive packet is the combination

    full scalar-tail complete intersection
    + exact degree-L Kummer coefficient component
    + coefficient-ring equality C[u_2,...,u_n]=C[z,z^-1]
    + original polynomial descent
    + two proper-power coefficient degenerations
    + coefficient-order identity N=(L-1)+2d+e.

These statements were derived and reviewed in this repository. A targeted
comparison has not found this exact package in the sources read so far. It is
therefore a repository-specific clue, not established historical novelty.
It has also not excluded a published residual configuration or produced a
counterexample, so it is not yet stronger than the literature's terminal
knowledge.

The exact rational degree-four Keller control and its two-valuation obstruction
are useful falsifiers: they prevent confusing coefficient-cover cyclicity with
inverse-sheet monodromy and exclude every monomial pole-clearing chart followed
by a rational target repair. Their role is quality control, not a producer.

## Official published data

### Guccione--Guccione--Horruitiner--Valqui 2017

Primary record and source:
[arXiv:1708.07936v1](https://arxiv.org/abs/1708.07936v1).
The arXiv source download is one gzip-compressed TeX file. It contains the
pseudocode, 14 length-one and two length-two complete chains through the stated
bound, 17 and seven corresponding families, and tables of 34 possible cases
through maximum degree 150.

The paper says its working infrastructure had a C++ generator, PostgreSQL
database, and JavaScript/PHP interface, with a website under development. The
arXiv submission contains none of that code or database and gives no public
download URL. Thus the official reproducible input is pseudocode plus embedded
tables, not a machine-readable case ledger. We should transcribe or independently
regenerate those tables with dual checks before consuming them.

### Guccione--Guccione--Horruitiner--Valqui 2022

Primary record and source:
[arXiv:2204.14178v1](https://arxiv.org/abs/2204.14178v1).
Its arXiv source is likewise one gzip-compressed TeX file. It supplies the
degree-pair table, transformations, exact Laurent/Newton configurations, and
the polynomial systems used in the exclusions. It does not ship a code archive
or database. Crucially, the paper leaves a particular `(72,108)` configuration,
not every polynomial pair of those total degrees.

The correct non-duplication target is therefore the exact transformed
configuration and its unsolved system. Our earlier searches based only on
`x+x^32 y^40` were supersets selected from our two-line chart and were not a
replay of that published configuration.

### Older structural sources

Gwozdziewicz's
[Injectivity on one line](https://arxiv.org/abs/alg-geom/9305008v1)
already eliminates any Keller counterexample injective on one source line.
Oka's 1983 boundary/gradient programme and the Briancon and later polynomial
submersion examples, as recorded with source details in the repository's
`research/counterexample-target-20260910/LITERATURE-VERDICT.md`, show that the
gradient-only producer is old and cannot classify the residual sector.
These results must be gates in every future generator, not rediscoveries after
running it.

## Machine-readable concurrent data

Two MIT-licensed public repositories currently expose exact scripts and data:

- `wstrinz/plane-jacobian-72-108`, revision
  `d5fb30e771ac286cbc63e1f812e70ce83732023d`, includes a corner atlas,
  configuration compiler, valuation/slice searches, exact certificate scripts,
  and its own conditional `(72,108)` closure attempt.
- `Kakarottoooo/jacobian-2d-research`, revision
  `624a34a774276bef72b6093af8dd774713f27314`, includes exact configurations,
  proof ledgers, and reproducible experiments aimed at the same frontier.

These are recent concurrent projects, not the original published datasets and
not peer-reviewed authority. Their licenses permit code inspection and reuse
subject to attribution, but this repository's external-source policy still
requires revision, scope, license, notices, and independent validation before
any import. We should first use them as comparison oracles: hash their case
lists, regenerate the same objects from the primary pseudocode, and diff the
canonical outputs. Do not copy their proof prose.

A third public repository, `royvanrijn/jacobian-research`, has no repository-wide
license at the checked revision. It may be read and cited, but its code, proof
text, tests, and documentation must not be imported or closely adapted.

## Search policy from here

Stop generic coefficient-box searches. A new computation qualifies only if it
does at least one of the following:

1. compiles the exact published residual configuration into our scalar-tail
   variables and proves the translation both ways;
2. imposes every full tail row and original polynomial-descent divisibility,
   rather than only support, gradient, or endpoint conditions;
3. computes the order defect `e` or a two-end relation that the published
   approximate-root systems do not already encode;
4. searches a residual component left by both the primary published system and
   independently regenerated concurrent atlases.

The first task is a crosswalk, not another large solve. Its output should map:

    GGHV transformed Laurent configuration
        <-> original two-line chart
        <-> scalar-tail variables (k,u_j,nu_i)
        <-> signed-strip coefficients U_j(x)
        <-> coefficient order O subset C[x].

Only after that map is exact should the cluster search the residual ideal.
The best new observable to add is the finite-order defect `e`, because raw
resultant degrees, subresultants, gradient conditions, and Newton-face
degeneracy have already failed to separate the hard sector.

## Existing local coverage

`coverage/catalog.json` records finite certificates and whole-family theorems
without double-counting. The closed two-lower and five-term families are useful
regressions for a compiler; they are not candidates. The reviewed six-term
repeated-face family escapes the cheap line, axis, and Bernstein-nondegeneracy
gates, but it is still only a synthetic eligibility control. It should not use
cluster time until the crosswalk shows that it lies in, or meaningfully probes,
the actual residual configuration.

No general published degree bound is improved here. No counterexample was
found. The practical advance is a sharper choice of object: exact residual
configuration plus our tail/order invariants, with public atlases used only to
prevent duplication.
