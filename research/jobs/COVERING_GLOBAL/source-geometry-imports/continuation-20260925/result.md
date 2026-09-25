# Degree-eleven R4 carrier forces full monodromy

25 September 2026. **CONDITIONAL SOURCE-SIDE RESTRICTION.** The reviewed R4
prime data force the degree-eleven normalizer extension to have geometric
monodromy group `S_11`, if a Keller source realizes this carrier. No such
source is constructed here, and no covering consumer is closed.

## Exact carrier and hypotheses

Use the same R4 contract as the reviewed two-output ledger: a finite
normalizer map of degree `mu=11` over `A^2_C`, complete nonproper support
`D union D'`, and exactly the ramified primes `E` over `D` and `E'` over
`D'`, with `(e_E,f_E)=(3,2)` and `(e_E',f_E')=(2,1)`. The source map is
etale on the original plane, so any other prime over either divisor has
ramification index one. The independent uncovered-source audit supplies no
actual Keller pair realizing this contract; every conclusion below is
therefore conditional on source admission.

Let `K=C(u,v)` be the target function field, `L=C(x,y)` the source function
field, and `G` the Galois group of the normal closure of `L/K`, acting on
the eleven `K`-embeddings of `L`. Since `L/K` is a degree-eleven field
extension in characteristic zero, this action is transitive and separable.

## Divisor inertia and group calculation

At the generic point of `D'`, finite-normalizer degree conservation gives
`sum_{q|D'} e_q f_q = 11`. The one ramified prime contributes
`e_E' f_E' = 2`; all other primes have `e_q=1` and together contribute
nine sheets. In tame residue characteristic zero, a generator of the
divisorial inertia acts on the eleven embeddings with one cycle of length
`e_q` for each of the `f_q` residue embeddings of a prime `q`. Thus the
inertia at `D'` has cycle type

```text
(2,1,1,1,1,1,1,1,1,1) .
```

It is a transposition. The transitive degree-eleven action is primitive,
because eleven is prime. A primitive permutation group containing a
transposition is the full symmetric group: take the graph whose edges are
the conjugates of that transposition. Its connected components form
invariant blocks, so primitivity makes the graph connected; the edge
transpositions of a connected graph generate the full symmetric group.
Therefore `G=S_11`.

As a same-source consistency check, the `D` prime data give two 3-cycles
and five fixed sheets: `E` contributes `3*2=6` of the eleven sheets, and
the remaining five are unramified. Hence its divisorial inertia type is
`(3,3,1,1,1,1,1)`. This second type is not needed for the `S_11` deduction.

## Falsifier and limit

This gives a concrete test for any future same-carrier complement action or
covering adapter: it must admit the actual `D'` meridian as one transposition
and its degree-eleven monodromy image must be `S_11`. A proposed proper
transitive subgroup, a different `D'` cycle type, or deletion of the nine
index-one sheets falsifies that adapter against the R4 contract. The result
does not produce the based meridian in an actual source complement and does
not show that an existing R6/R7 action has this degree or these same divisor
labels.

**First failed bridge to a contradiction:** no actual Keller source is
admitted with the stated complete carrier, and no current same-carrier R6/R7
consumer supplies a competing degree-eleven action to test. The monodromy
restriction is a useful source-side discriminator, not a source exclusion.

## Provenance

- The exact R4 degree and prime data, with independent PASS WITH SCOPE review,
  are in `research/jobs/COVERING_GLOBAL/source-geometry-imports/two-output-geometry/result.md`
  and `research/lane-depth/COVERING_GLOBAL/source-geometry-imports/two-output-geometry/review-luna-direct/review.md`.
- The divisor degree equality is `B7` in `docs/normalization-boundary-budget.md`.
- The actual-source admission limit is independently audited in
  `research/jobs/COVERING_GLOBAL/exhaustive-cover/uncovered-witness/result.md`.
- This conditional group deduction has no fresh independent review yet.
