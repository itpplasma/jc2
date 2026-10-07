# OpenAI math methods, source scope, and JC2 adapters

2026-10-07. The user's request is to inspect the collection, retain useful
cross-references and strategy lessons, test the family-049 mechanism, and pursue
JC2. This intake changes no quantifier in `target.md` and imports no unrestricted
JC2 theorem. The completed tests are referenced below.

## Collection and provenance

Local clone: `/home/ert/proj/openai-math`, clean checkout of
`adc7f1241b42e322a6451854ab7e4b4c146bf78a`, about 3.1 GiB including Git.
The [README](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/README.md)
describes 722 manuscripts in 372 families and warns that verification stages
differ. Its production account names an unreleased internal model, about three
hours of Pro thinking per result on average, and approximately 4,000 attempted
problems. It does not identify the model or establish a comparison with our
current model. Published successes are a selected subset of those attempts.

I screened all 722 linked manuscript directories in
[CONTENTS](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/CONTENTS.md),
the 372 family entries, and the local preprint proof sources with focused searches.
Queries included Jacobian conjecture, Jacobian pair, Keller map, constant
Jacobian, etale polynomial, Dixmier conjecture, local nilpotence, auxiliary
grading, interpolation, normalizer derivations and boundary extension.
No manuscript claiming classical JC2 was located. Incidental constant-Jacobian
and formal-etale-chart language concerns other objects. This negative search
is scoped evidence, not a theorem about all possible relevance.

Primary source reading was selective. The family-049 filtration and rigidity
arguments were read, with the bundle charts and lifting statement; the
independent adapter reviewer read all three sections. The family-039 horizontal
row interpolation lemma was reconstructed, while its reductions, elliptic
degeneration and polygon estimates were screened. The family-047 construction
and reduction architecture was screened; the family-048 introduction and proof
overview were read. Other entries below remain statement/abstract screens.
The [formalization catalogue](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/formalization.yaml)
and family scope files were inspected; no Lean build or Comparator run is claimed.

The initial downloaded catalogue/README bytes equal the clone's files.
SHA-256: overview `98533a7bc976f44970153f036320932655d07488382e858c25bb6c9e1e029789`;
CONTENTS `c492802b53fb4c4161e45fc678bb67bd526add72ca2635493a367ff7fb860bf9`;
README `af984f110f6583ba57ec1af907dc989bfce86713161e9c8b0543b052a138ff64`.
PDFs used for the focused reading are in the gitignored `literature/` library;
the manifest records pinned download paths. Original proof prose and formal
code remain in the separate clone. The project exposition and verifiers are
independent work. The upstream root license is Apache-2.0; no code is imported.

## Family 049: compatible gradings after a faithful operation is constructed

OpenAI, [*A stable coordinate that is not a coordinate in four variables*](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/A-stable-coordinate-that-is-not-a-coordinate-in-four-variables-October-5-2026/stable-coordinate-four-variables.pdf),
2026-10-05. Relevant source: `build/source/sections/03-filtration.tex`,
`04-bundle.tex`, `05-rigidity.tex`, especially Proposition `prop:rigidity`.
Its claimed stable-coordinate counterexample is not independently accepted here.

The proof architecture is specific. A hypothetical coordinate provides an
actual locally nilpotent derivation (LND). A separated integer filtration has
a domain as its associated graded ring. A proved lift to a specified line-bundle
complement preserves fiber weights. A second grading isolates a factored
invariant. Factorial closure of an LND kernel puts its factors in the kernel;
two charts then put the residual coefficient in a polynomial subring, where
the required negative fiber weight is impossible. Each transport is a separate
mathematical step. A second degree by itself provides none of them.

The [049 formalization scope](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/docs/049.md)
covers the DIFFERENT September-24 noncoordinate/affine-zero-fiber manuscript
and a commuting-LND construction in dimensions at least four. It does not
claim coverage of the October-5 stable-coordinate statement. The corresponding
solution's `Counterexample.lean` uses a critical point off the zero fiber;
that argument cannot establish the stronger everywhere-smooth stable example.
Comparator challenge files contain statement placeholders by design; the
solution module, exact declarations and permitted axioms are the items to audit.

**Executed JC2 transfer:**
`research/experiments/source-first/polar-second-grading-screen-20261007/`.
The first natural Hamiltonian-to-polar-quotient adapter fails. For nonsingular G,
`delta_G` preserves `(G_Y)` exactly when `G_Y` divides `G_YY`; positive Y-degree
makes this impossible. Both Hamiltonians fail on the arbitrary two-shear
automorphisms. Ordinary degree also changes `C[U,V]/(UV+1)` into
`C[U,V]/(UV)`, losing the domain and unit relation. Compatibility must be proved
on the ACTUAL ring; local nilpotence or a justified replacement must be produced.
This rejects specific adapters and leaves other two-filtration arguments open.

## Family 039: constructive row interpolation

OpenAI, [*Nagata's conjecture for plane curves*](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Nagatas-Conjecture-for-Plane-Curves-September-23-2026/main.pdf),
2026-09-23. Relevant source: `build/sections/04-interpolation.tex`,
Lemma `lem:interpolation`. The mechanism is the reusable item; the whole
Nagata proof has not been reconstructed here.

For a finite point set with coordinates (j,K), let N_K be each horizontal row's
size. If `N_K<=m` and `#{K:N_K>=t}<=q(m-t+1)` for 1<=t<=m, evaluations of
`K^ell j^b`, with `0<=b<m, 0<=ell<q(m-b)`, span all functions on the set.
Order rows by decreasing size. At row i, multiply an interpolating polynomial
of j-degree at most N_i-1 by the product of the i-1 earlier height differences.
The row-size tail bound places every correction inside the prescribed exponent
triangle. This directly reconstructs the abstract lemma without any geometric
genericity assumption.

The [039 formalization scope](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/docs/039.md)
claims the strict very-general-point inequality with unequal multiplicities,
reducible curves and repeated components. That geometric conclusion has no
JC2 adapter: our infinity branches are prescribed, correlated, and often share
centers. A useful application must produce distinct sampling data or a confluent
jet replacement AND prove the row-size tail bounds for the same source. A rank
calculation after assuming those facts is only a consumer. Keep this lemma in
the literature library; no new finite-jet campaign is authorized by its intake.

## Families 048 and 047: retain the extra structure and the actual carrier

OpenAI, [*A singular normal affine surface with free tangent sheaf*](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/A-singular-normal-affine-surface-with-free-tangent-sheaf-September-23-2026/paper.pdf),
2026-09-23, introduction and overview. This claims a singular normal affine
surface with free rank-two derivation module. The construction is not audited
or imported here. Its introduction distinguishes a locally commuting tangent
frame, citing Jorder's positive result. The precise JC2 gap is unchanged:
our commuting pair preserves the literal source S and the field L; preservation
of the full normalization A is unproved. Freeness on S supplies no extension.

OpenAI, [*An explicit failure of complex affine-space cancellation*](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-explicit-failure-of-complex-affine-space-cancellation-September-23-2026/paper.pdf),
2026-09-23. Its filtration/bundle architecture is the cited predecessor of 049.
The [047 formalization scope](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/docs/047.md)
claims the affine-fourfold cancellation counterexample; it explicitly excludes
separate stable-coordinate and general line-bundle-lifting consequences.
For JC2 this is methodological evidence about stabilization, not a theorem
on the plane. A lifted or stabilized source must still recover the same
polynomial pair and every inverse identity on the original two-variable ring.

## Other material retained at its screened scope

All paths below are relative to the pinned clone; the catalogue supplies their
primary PDF links. These are potential interfaces, not imported conclusions.

| Family | Candidate mechanism or control | Exact missing JC2 adapter |
|---|---|---|
| 009, function-field reconstruction | Recover valuations from full Milnor-K products and retain incidence | We already know L=C(x,y); an abstract field isomorphism does not recover the named inclusion R subset S or force finiteness |
| 019, prescribed exterior sheet | One cover satisfies simultaneous conditions on all deleted disks | The paper's Theorem `thm:exterior` is p-adic/Berkovich with p-divisible disk components; it is not a complex-plane covering theorem |
| 033, logarithmic Iitaka/whole-fiber variation | Keep the entire generic fiber and boundary strata in a global inequality | Nonnegative log-Kodaira base and stratum-smooth hypotheses are not supplied for the Keller compactification |
| 056, termination of fourfold flips | Fixed data and a genuine decreasing measure underpin termination | No legal Keller source reduction or decreasing invariant is produced by analogy |
| 057, special varieties/root orbifolds | Preserve the full group, rather than its abelian quotient | Specialness, a compatible compactification and the stated orbifold hypotheses are absent |
| 058, semialgebraic universal covers | Global projective quotient controls a universal-cover classification | A nonproper plane source is not a projective variety with the paper's specified universal cover |
| 193, Serre intersection positivity | A genuine finite-length intersection has positive Euler characteristic | Positivity in the equicharacteristic plane is existing background; it supplies no missing boundary budget or sign |
| 194, Lech multiplicity | Compare Hilbert-Samuel multiplicities under an actual flat local map | Normalizer flatness or source smoothness alone supplies no new degree/ramification bound |
| 197, direct finiteness | Separate an exact identity from a nonzero defect and faithful realization | Characteristic-two group-ring conclusions have no Keller adapter; only the search method was used |
| 087, Mahler and symplectic width | Normalize the full object, calibrate equality cases, track uniform scalar inequalities | No new fixed-map estimate or unrestricted-degree compactness input for the parked analytic route |
| 305/340, disk embedding/nearby Lagrangian | Marked compatibility and stabilization can preserve or erase different data | No actual source trace, filling, polynomial realization or holomorphic adapter is constructed |
| 365, joint boundary recovery | A reconstruction argument must retain both coupled objects and their common gauge | Boundary data for metrics/connections do not construct the missing algebraic extension or estimate |

The catalogue-wide screen found no further directly applicable plane-Keller
statement. This is a retrieval result, not a guarantee that future rereading
cannot find another useful idea.

## Strategy development in the released reasoning summaries

All ten [reasoning summaries](https://github.com/openai/math/tree/adc7f1241b42e322a6451854ab7e4b4c146bf78a/reasoning_traces)
were screened at their stage headings and opening/closing stages. Kaplansky
pages 1--6 and the Mezard-Parisi three-stage discussion received closer reading;
Chowla's scale-preservation discussion was also read. These are abridged
retrospective summaries, not complete proof logs or independently verified proofs.
The following are methodological inferences from them.

- **Keep the obstruction numerical or algebraic.** Kaplansky tracks a nonzero
  defect; pi tracks height and nonvanishing; progression arguments track loss
  hierarchies. For JC2, name the exact divisor, pole, coefficient or missing
  producer that survives the current identity.
- **Change the object only when it repairs a named failure.** Mezard-Parisi shifts
  branching depths to match normalization losses. Chowla changes divisor ranges
  while retaining the target scale. A new JC2 grading earns use by preserving
  the necessary source information and fixing an explicit loss.
- **Audit simultaneous compatibility.** Several summaries distinguish a local
  constraint from globally realizable conditional data. Our analogue is one
  polynomial source, both outputs, their same constant Jacobian and full normalizer.
- **Turn existence into a witnessed construction.** Kaplansky's automaton suffix
  writes the actual local rule and non-surjective output. A JC2 suffix must write
  polynomial inverses and all four compositions; a formal provider is insufficient.
- **Test the hard estimate and its edge cases.** The summaries report failures of
  entropy conservation, denominator control, rare-event normalization and uniform
  inequalities. Tests constrain a proposed lemma; repeated scrutiny alone does
  not prove it. The ending Mahler summary still describes a dependence on scalar
  inequalities, which cannot be accepted merely because the catalogue is confident.
- **Separate the complete statement from a verified scope.** Family pages and
  Comparator declarations specify what is encoded. A neighboring manuscript,
  stronger version, changed carrier or omitted provider needs a fresh adapter.

These observations do not define a mandatory workflow or explain every success
in the collection. We retain concrete methods and rejected arrows, rather than
infer that a model label, more compute or a fixed number of attempts proves JC2.

The user's more detailed proposed pattern is retained as a hypothesis about
proof design: exact loss, compensating construction, defect identity, then
closure or rigidity. The habits are encoded in `docs/agent/rules.md`, including
explicit parameter dependence and equality-profile tests. The mixed-weight
monomial Z must acquire positive secondary cost, but the operation and the
relations must survive that filtration. This is the first requirement to check,
rather than an assumed benefit of ordinary degree.

Two primary summaries make the inference precise. The
[Mezard-Parisi source](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/reasoning_traces/mezard-parisi-formula.tex),
section "Shifting branching depths", attributes the new normalization to fresh
divergence factors and keeps fixed-depth errors before hierarchy refinement.
The [Vlasov-Maxwell summary](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/reasoning_traces/relativistic-vlasov-maxwell.pdf),
section 5, locates a square-root energy loss and proposes signed integration
before absolute estimates. Its final paragraph explicitly retains dependence
on the occupation bound, angular count and cutoff cancellations. We therefore
record the proposed repair and those obligations, rather than state that this
summary independently proves the claimed global continuation. The same rule
applies to detailed Mahler, pi, Heisenberg and free-group-factor claims not
reconstructed here: their strategies can motivate a question without accepting
their complete theorems or imposing a universal exact-defect proof shape.

## Project handoff

The reviewed `polar-unit-realizability-20261007` packet constructs a non-Keller
degree-eight pair with the full polar unit identity, polynomial derivative
compatibility and a mixed-sign missing unramified prime on its actual full
normalization. The reviewed `polar-second-grading-screen-20261007` packet tests
the first family-049 adapter on genuine automorphisms and locates the missing
operation/LND/compatible-domain inputs. Neither packet is a JC2 completion.

Cross-references are registered in the literature manifest and statement ledger,
the provenance crosswalk, structural-methods note, proof graph, current queue and
PLAN. Historical archived ledgers are preserved. The live source question is
still a new whole-source restriction that distinguishes the surviving Keller
class from these controls; no unproduced coefficient contradiction is promoted.

## Verification of this checkpoint

Both frozen verifiers were replayed: 35 and 51 exact checks passed. A fresh
reviewer independently reconstructed the universal and arbitrary-parameter
arguments; finite checks do not supply those proofs. Frozen candidate patch
digests and all primary PDF byte hashes were rechecked. JSON and unique-key
YAML parsing, evidence consistency and graph structure checks passed. The graph
audit retains one pre-existing missing historical source warning at
`B0_GLOBAL_SIGN`; the evidence audit has no errors or warnings.

Project author and integrator: the controlling Codex session. Independent
reviewer: `/root/polar_realizability_audit`, configured as `gpt-6.1-sol` with
high reasoning effort and a separate initial context. The reviewer received
each frozen packet and reconstructed it without writing its candidate files;
the controller alone records scoped acceptance. These are project execution
identifiers. They do not identify the unreleased model that produced the
external collection or establish comparative mathematical ability.

The current query suite passed 29 tests. The standalone integrity runner was
found importing removed APIs; it now uses the current query suite and nine
malformed/shared-graph fixtures, with all 38 tests passing. This is a local tool
repair, separate from mathematical acceptance. The prose checker passed the
new report and both frozen packets; four findings in previously existing prose
remain outside this change.

## Complete content mining and mathematical extraction

The earlier reading-depth table is a selective audit, not the full search. The
[corpus report](openai-math-corpus-mining-20261007.md) records an all-content
index and matrix against live and declared archived JC2 material. The
[ingredient note](openai-math-ingredients-20261007.md) now supplies five actual
mathematical tools with independent reconstruction at frozen input. Further
proof-context matches and raw retrieval candidates have separate status.
Catalogue completeness, automated matching and mathematical acceptance remain
distinct.

## Source-forced second cost after the earlier polar screen

The independently reviewed [mixed cofactor calculation](../research/experiments/source-first/mixed-cofactor-polynomial-cost-20261007/result.md)
uses a faithful operation on the literal C[X,Y] and an exact scalar polynomial
identity. In positive-sum mixed weights it forces the zero-weight tower's
coefficient degree instead of postulating a useful second filtration. Some
weighted-top profiles are excluded; exact surviving rows remain. The argument
uses the project's Euler/cofactor mathematics and a new source adapter. Family
049 informed the compatibility question; its LND and headline theorem are not
premises. The earlier polar quotient and degeneration failures remain valid.
