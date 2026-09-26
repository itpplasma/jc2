# Independent Luna review: W16 uniform retained-reciprocal consumer

25 September 2026. Fresh review of the frozen author derivation. No author,
graph, queue, plan, or promotion files were changed.

## Frozen inputs and provenance

- Exact base: `638e6689db33b17fec5a14e9947e5e32feec6b5d` (matches current
  `HEAD`).
- Author result: `research/jobs/W16/chart-coverage/selected-cell-selector/result.md`;
  SHA-256 `1fec12a11a56c90b68d63b7f782ac088d6677f388d34e7d41e3f96b458600091`
  (matches `freeze.json`).
- The candidate patch digest and all eight listed input digests match the
  refreshed author freeze. Inputs include both the q>1 candidate and its
  independent review, alongside the coverage partition and review, two-chart
  pilot, exact-J key-form result, and singular-chart proof and review. The
  shared worktree has many unrelated edits; none were touched.

## Verdict

**PASS WITH SCOPE.** The retained-reciprocal consumer is valid for every
actual admitted chart covered by the frozen source adapter. In particular,
the q>1 argument correctly passes from integrality in `K_cover` to
integrality of `u^q=1/x` in `K_source`; it does not claim that `u` itself
descends. The ring in the hypothesis must be the literal pullback
`C[A,B]`, identified with the actual source output ring `R=C[P,Q]`.

## Independent reconstruction

Fix one actual missing prime and one admitted chart. The adapter gives a
polynomial coordinate frame `(x_i,y_i)` of the original source, so
`S=C[x_i,y_i]` is integrally closed in `K_source`. Its chart equations give
`u_i^q_i=1/x_i` and embed the source field in the cover field. Since
`(x_i,y_i)` is a polynomial coordinate frame, `x_i` is a nonconstant
irreducible coordinate, hence `1/x_i` is in `K_source` but not in `S`.

The actual functions `P,Q` pull back to `A_i,B_i`. Algebraic independence
of `P,Q` follows from the nonzero Keller Jacobian. The admitted chart is
dominant onto the partial normalization containing the source open, so its
pullback is injective on `C[P,Q]`; consequently the literal output ring
`C[A_i,B_i]` is isomorphic to `R=C[P,Q]`. This is the needed ring
identification, not an assertion that the chart cover is the original
source.

If `u_i` is integral over this ring, then it is integral over `R`, and
integral elements in a fixed overfield form a ring. Therefore `u_i^q_i` is
integral over `R`. The chart relation identifies that element with
`1/x_i`. Although the initial monic equation for `u_i` lives in `K_cover`,
the equation certifying integrality of its power has coefficients in `R`
and its value is zero for `1/x_i`; because `1/x_i` lies in the subfield
`K_source`, this is an equation in `K_source`. Since `R subset S`, it also
certifies integrality over `S`. Normality of `S` forces `1/x_i in S`,
contradicting coordinate nonmembership. If the hypothesis directly says
`1/x_i` is integral over `R`, the same final argument applies without the
integrality-of-powers step.

This covers `q_i=1` and `q_i>1` uniformly. For `q_i>1`, it uses only the
power in the source field and makes no false descent of `u_i`. The chart
stabilizer/tangential degree `g_i` and finite target boundary residue degree
`f_i` are distinct invariants and neither enters this proof. The proof is
per actual prime and does not require selecting a common frame or combining
primes.

## Scope and remaining gap

No bridge is invalid within the stated conditional consumer. The author
correctly disclaims a proof that any chart coordinate is integral over the
literal output ring. Thus this is not a W16 exclusion and does not close the
selected-cell selector, q=1 terminal key-form, or q>1 Kummer integrality
gaps. Its application remains conditional on the reviewed source adapter
supplying an actual chart and original-source coordinate frame. A chart-only
example, or integrality over a different abstract ring/field without the
literal pullback identification, would not be covered.

**First invalid bridge:** none within scope.

**Required hypothesis:** integrality of `u_i` or `u_i^q_i=1/x_i` over the
literal ring `C[A_i,B_i]` for a chart arising from an actual admitted source.

**Non-claims:** selected-cell existence; universal chart integrality; source
or cover identification; W16 exclusion; Jacobian conjecture conclusion.

## Comparison with frozen predecessors

The exact consumer implication is **already present in substance** in
`coverage-alternatives/result.md`: lines 40–44 say that the source map sends
`1/x_i` to `u_i^q_i` and that proving `u_i` integral over literal
`C[A_i,B_i]` contradicts normality of the source image. Lines 74–80 make the
q>1 field distinction explicit and say the valid argument uses the power
`u_i^q_i` without descending `u_i` or identifying the fields. The per-prime
admission and whole-chart equations appear at lines 27–43. Thus the current
packet is a **consolidation and explicit proof write-up** of that consumer,
not a new mathematical implication or a new chart-coverage result.

The q>1 candidate itself makes the same conditional implication explicit at
lines 191–197: if a separate argument proves literal `C[A,B]`-integrality of
`u`, then `u^q` is integral over the normal source image and forces the
impossible `1/x in S`. Its frozen independent audit, lines 19–25 and 42–45,
checks the field/intersection algebra and explicitly treats literal
integrality as a separate obligation; it does not claim that the chart
identities produce integrality. The current packet supplies a standalone
reconstruction and also spells out q=1, but is a **consolidation** of the
consumer already recorded in both predecessor results. No gap in the
source-wide integrality or selector problem is thereby closed.
