# Mining the complete OpenAI math proof corpus against JC2

This intake follows the request to search actual mathematics throughout the
collection, including proofs with unrelated titles. The earlier selective
family screen is supplemented by a full content index and an all-content match
matrix. Five concrete mathematical interfaces received independent proof
reconstruction; further source matches below have their reading depth stated.

## Inputs and coverage

OpenAI math is fixed at `adc7f1241b42e322a6451854ab7e4b4c146bf78a`, in
`/home/ert/proj/openai-math`. JC2 is fixed at
`c2ef1f7b250b85e00a15eba040525307cf1eda06`, together with the two explicit
historical snapshots recorded by the project archive:
`b775757ade3146f55419d91afece47b21883e3cf` and
`c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`.
These are three snapshots, rather than every past Git revision. This new intake
and its ledger edits are later than the JC2 input cutoff.

The inventory covers all 722 manuscript directories, not just the 372 family
headlines: 7,729 TeX and 501 bibliography files, all 122,141 tracked Lean files,
235 formalization Markdown files, and all eleven released reasoning summaries.
Ten summaries required PDF text extraction; the eleventh is TeX. Source paths,
revisions, SHA256 hashes and line ranges are retained. PDF line ranges refer to
the saved `pdftotext -layout` output and preserve the original PDF hash.

JC2 input includes every tracked narrative/mathematical file under `docs/` and
`research/` with suffix md, tex, jsonl, yaml, yml or json, plus PLAN, in those
snapshots. This includes idea banks, failed routes, reviews, proof packets and
ledgers. It is broader than the live idea-search glob list. Identical archived
path/byte pairs preserve their extra provenance without duplicating content.

The resulting index contains 4,011,015 external units and 38,673 JC2 units.
Of 130,617 external file records, 130,513 yield indexed units and 104 have no
informative textual unit. The 18,271 JC2 file-origin records include 12,885
indexed files, 166 without an informative unit and 5,220 duplicate byte records.
Short explicitly delimited mathematical claims remain indexed, even if they
contain only a formula. General text is split into bounded, line-covered chunks.

External TeX blocks include 20,449 proofs, 12,819 lemmas, 4,894 propositions,
2,291 theorems and 1,299 corollaries, plus other environments. The index also
contains 3,464,052 Lean declaration headers. These counts overlap content chunks
and include definitions, axioms, instances and generated certificates. They
are neither counts of distinct mathematical results nor evidence of successful
formalization. Comparator sources and scope documents remain identifiable;
no Lean build or blanket acceptance of the external claims was performed.

## Matching and inspection

[The builder](../scripts/mine_math_corpus.py) extracts immutable Git-blob content
and provenance.
[The matcher](../scripts/math_corpus_match.py) uses sublinear TF-IDF with 26
explicit synonym families for valuations, branches, derivations, jets,
conductors, gluing, analytic defects and other JC2 themes. It does not use
catalogue titles or paths as features. Headings that occur inside the source
remain ordinary text. This is an inspectable lexical/concept search, not a
learned embedding or a mathematical inference engine.

Every JC2 unit is scored against every external feature class, using exact
sparse multiplication. A complete matrix stores the maximum score within each
manuscript, formalization topic, reasoning summary and scope-document group.
The compact retrieval table retains up to eight manuscript, three formalization,
two summary and one scope-document candidate per JC2 unit. The complete matrix
also retains group scores outside that shortlist.

The completed run stores a 38,673 by 1,956 matrix and 541,259 candidate links.
It uses 31,282 unique query feature bags and 1,294,611 unique external bags;
no query bag has an empty match list. This last fact measures retrieval
coverage, not relevance. There are 42,709 retained vocabulary features.

Exact feature-equivalent bags share computation, retaining all original units
and group aliases. Numbers and some notation are absent from these features:
two claims with different degree bounds can share a feature vector. Their
original statements, hypotheses and provenance remain separate in SQLite.
No retrieval score substitutes for reading those statements and proofs.

The broad raw matches are deliberately labelled
`AUTOMATED-CANDIDATE-NOT-REVIEWED`. For example, Hamiltonian spin systems can
match Hamiltonian derivations, and arithmetic conductors can match branch
conductors. A high score often identifies a common word rather than a usable
lemma. Querying longer contexts and inspecting neighboring proof text reduces
these errors. Remote analogies expressed in different notation can still be
missed. Coverage is exhaustive for the declared source files; mathematical
recognition and proof-level reading are not exhaustive.
Raw formula and receipt chunks sometimes dominate a word-similarity ranking.
They stay available in the index, with their original scope, and do not become
curated mathematical transfers merely because of their scores.

## Concrete mathematics retained

The [ingredient note](openai-math-ingredients-20261007.md) states five exact
interfaces, their proofs and the missing JC2 adapters. Its
[independent review](../research/experiments/cross-library/openai-math-ingredients-20261007/review.md)
passed after two scope repairs: characteristic zero for derivative jets, and
a coordinate section with nonzero restriction before taking formal ratios.
The [freeze](../research/experiments/cross-library/openai-math-ingredients-20261007/freeze.json)
records the exact base, candidate bytes and patch digest. The frozen note is
unchanged after that review.

| JC2 mathematical question | Extracted ingredient | Source and exact remaining input |
|---|---|---|
| Can a branch-coefficient test stop after finitely many jets? | Rational-system bound `ord(uGv) <= (n-1) binom(m,2)+m-1` | Noncommutative hitting-point manuscript, `thm:multiplicity`; needs a regular rational connection and invertible lattice at the tested point. |
| Can polynomial degree control persistent derivative vanishing? | Weighted transverse multiplicity versus Bezout | Pi manuscript, `geom:multiplicity`; needs an actual vanishing ideal and a transverse commuting frame, especially across a missing prime. |
| Can coupled branch rows create an exact rank defect? | Shared coefficient packets force determinant order at least `sum binom(n_a,2)` | Algebraic core reconstructed from pi `det:collision`; needs genuine shared packets and a competing nonzero determinant budget. |
| Can the actual special jet locations support interpolation? | Confluent row interpolation with `sum_{N_i>=t} r_i <= q(m-t+1)` | Project Hermite extension of Nagata `lem:interpolation`; needs actual compatible ambient jets and the row-tail bounds. |
| Can a globally glued formal object become rational? | Whole-diagonal section count `m^2+O(m)` versus `2(m+1)^2` | Split-tangent-bundle manuscript, `lem:rational`; needs complete global support and its positive normal bundle. Polynomiality remains separate. |

These are actual estimates, interpolation and algebraization mechanisms,
rather than lessons about research style. The first and fourth are the most
immediately usable interfaces. They may replace infinite coefficient searches
or generic-point assumptions once their stated input is constructed. None
automatically supplies that input from the Keller conjunction.

## Further matches inspected in proof context

The following sources were read at the named lemma and neighboring proof level.
Their headline theorems and JC2 transfers have not received independent review.
They enlarge the mathematical retrieval library without accepting new premises.
All links below use the same pinned external revision.

- [Ordinary-double-point manuscript, `cone:edim`](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-ordinary-double-point-gap-in-every-dimension-September-24-2026/build/sections/02-cone-reduction.tex#L120):
  positive finitely generated value semigroups and an Izumi bound end initial-form
  cancellation modulo the square of the maximal ideal. This is a finite lifting
  mechanism, relevant to our filtration attempts. Mixed boundary valuations on
  the whole polynomial ring lack its centered, positive setup.
- [Bounded-complements manuscript, `a:adapted-presentation`](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Bounded-klt-complements-for-Fano-contractions-September-25-2026/build/sections/compatible-filtrations.tex#L91):
  graded generators, subduction, and high maximal-ideal powers give actual
  polynomial representatives with prescribed initials. This addresses a real
  formal-versus-polynomial gap; finite generation and positive centered weights
  are hypotheses. The stronger canonical specialization is not imported.
- [Log-concave sampling manuscript, `lem:divergence-l2`](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Subpolynomial-query-complexity-for-well-conditioned-log-concave-sampling-September-26-2026/build/sections/divergence.tex#L419):
  twice integrating by parts bounds weighted adjoint divergence by the Frobenius
  norms of a tensor and its derivative, without a dimension or tensor-slot cost.
  Its bounded-Hessian potential and L2 domain are essential. It does not give
  the missing Keller coercivity, density or boundary-domain theorem.
- [Fourfold termination manuscript, `lem:conductor`](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Termination-for-projective-log-canonical-fourfolds-with-rational-boundary-September-24-2026/build/sections/03-branch-topology.tex#L72):
  normalization excision turns excess branches into a kernel of the weighted
  pushforward on component classes; divisor-class ranks bound relations that
  can disappear. This suggests keeping branch degrees and incidence maps
  together. Its projective threefold homology and mixed-Hodge weights cannot
  simply be replaced by the JC2 boundary curve.
- [Elliptic-square manuscript, `int:multiplicity`](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Elliptic-Squares-and-Zilber-Pink-for-Curves-in-A2-September-24-2026/build/sections/09-interpolation-proof.tex#L141):
  transverse slicing preserves a first nonzero branch coefficient; pullbacks,
  tensor products and duals encode fixed analytic data in a bounded-rank rational
  connection. This gives a geometric adapter for differential zero estimates.
  The ordinary centers and fixed function data in its hypotheses must be read;
  a singular JC2 infinity branch does not supply them.
- [Elliptic two-converse manuscript, `cy:fourier`](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/A-pointwise-2-converse-for-elliptic-curves-with-rational-two-torsion-September-24-2026/build/sections/cyclotomic.tex#L102):
  characterwise rational membership and a separate integral denominator bound
  combine through an intersection ring without increasing that denominator.
  This is relevant to lattice/norm attempts as an algebraic template, but its
  2-adic coefficient ring and Fourier inversion are additional input.
- [Entropy/simplex manuscript, `tr:energy`](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/A-sharp-entropy-bound-and-the-simplex-inequality-for-isotropic-constants-October-5-2026/build/manuscript/transport.tex#L297):
  the Hessian cofactor-divergence identity and the differentiated transport
  density equation supply a finite energy estimate. Positivity and uniform
  spectral bounds of the transport Hessian carry the proof. Constant determinant
  of a polynomial Keller matrix supplies neither condition.

The earlier [family audit](openai-math-methods-20261007.md) remains the source for
LND factorization and chart intersections, the free-tangent and cancellation
controls, p-adic exterior sheets, and public strategy summaries. The independently
reviewed polar and second-grading falsifiers remain valid at their exact scopes.
They do not forbid a new filtration with genuinely new faithful source input.

## Local artifacts and reproducibility

Bulk artifacts live outside Git at
`/home/ert/proj/jc2-mining/openai-math-20261007/`:
`corpus.sqlite`, `matches.csv`, `idea-by-source-group.npy`, `matrix-axes.json`,
the feature cache, and extracted reasoning text. Small coverage, summary,
integrity and artifact-hash records are retained with the
[intake evidence](../research/experiments/cross-library/openai-math-ingredients-20261007/).
Large matrices, the database and third-party manuscripts are not added to JC2.

```sh
python3 scripts/mine_math_corpus.py build --output /path/to/new/intake \
  --archive b775757ade3146f55419d91afece47b21883e3cf \
  --archive c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7
OPENBLAS_NUM_THREADS=1 python3 scripts/mine_math_corpus.py match \
  --output /path/to/new/intake
OPENBLAS_NUM_THREADS=1 python3 scripts/mine_math_corpus.py query \
  --output /home/ert/proj/jc2-mining/openai-math-20261007 \
  --source-prefix preprints/ --min-chars 500 \
  --text 'rational connection Wronskian multiplicity finite jets'
```

Build uses the two checkout HEADs. Reproduce the declared input on checkouts at
the revisions above, rather than rebuilding against later HEADs. Existing
inventories reject changed bytes at a recorded source revision. Software checks
use source-coverage, alias-provenance and matrix-score oracles; mathematical
acceptance comes from the separately frozen independent reconstruction.

The [retrieval audit](../scripts/audit_math_corpus.py) passed: all 148,888
file-origin hashes matched immutable Git bytes, all 541,259 candidate provenance
records matched the database, all 722 manuscript groups were present, and 40
independently reconstructed group scores agreed within float16 storage error
(maximum 0.000056). The miner's eleven behavioral tests and the existing 29/38
query/integrity suites passed. Graph integrity has no errors and retains its
previous missing historical-source warning at `B0_GLOBAL_SIGN`; evidence
consistency reports no errors or warnings. These are software/inventory checks,
separate from the frozen mathematical review.
