# Independent review: R7 odd-orbit census consumer

## Frozen inputs

- Review base: `c4152216a63778118a588b4ec638b712a1c07040`.
  The shared branch advanced from `34bcc9b8` during this audit; that delta
  changed `PLAN.md` and `docs/results-registry.md`, not the reviewed packet,
  theorem sources, or item-2 census files.
- Candidate worktree patch SHA-256:
  `76403893a3a1ef930c297214f3de7dd697866aa3830f003d5c728e00f9e121ee`
  (the 14 packet files present at freeze, excluding this review).
- Candidate SHA-256: `result.md`
  `c63a5107abf371f3ddd324021324a41eb83113b9bfa713fb77ff15e8cce44d95`;
  `consume.py`
  `fcfd03feaa312c2f92df8d9b045cd0415ac7af24acdc807826e10ca960c737a6`;
  `witness.c`
  `325ef94c766113329f78c31792d9ddbe8efadb3392c738e60b2263665adced62`.
- Census inputs: `h_10_3_5.txt.flt`
  `66db1d7cdec47c0fb2865bb0b4d2defd4c8e1c2f81b754fa7564972fe164fff8`;
  `h_10_3_3-2.txt.flt`
  `3aabe35489e741335d3d626b61fa1ff7c286f79c063783f855ec80c95c22d39a`;
  `h_11_3_5.txt.flt`
  `86aca4d2a77bb6d00b4f5f8ed8a9f370aa0f8c3a9f68276b0c7de0ddf57a8b02`.
- Engine/collector: `hurwitz.c`
  `42a1ab4f38c75a1a4824797e1e95476ee64f768bd8993214840ef7e910106ef8`;
  `collect_h.py`
  `72c8c46cb5b375fbbd5eb6195300422be78c86fce7146dbe00dab51ea8c0688c`.
- Reviewed theorem inputs: odd-orbit proof/review SHA-256
  `38ea50b4a369ef68769867c83921ea6144810b2505cea8ffd7f6b38909407bd3` /
  `5790fa969393355c72cc73389041d9ed8b056100eb6556e54720340304ff7c8f`;
  seven-sheet LAT proof/review
  `9d2a4ced988c97a6996a39d8de968ba98b8b7d055dfe3835bd5c66697737cadd` /
  `f3de168a13e543728948cc6c00560702a8ff85239580035ff9906928d2cbbb80`.

## Verdict

**VERDICT: REPAIR.** The current-file consumer and parity calculations pass
within their stated conditional scope. The historical row-count explanation
contains one false bridge; the exact correction is below.

**REVIEWED SCOPE:** The three named frozen `.flt` files, the reconstructed
`U=7,o=7,n_min=7` pair actions in roots 7978, 8073, 1806, and 1805, the odd
central-block parity calculation, and the claimed relation to the reviewed
seven-sheet LAT result. Census completeness and actual-source admission are
not independently proved here.

**FIRST BAD BRIDGE:** The packet treats orbit 1806 as an extra current row
relative to the historical README's “25 PRE-LAT” count, and infers that a
literal historical 25-row carrier omits 1806. The README gives only a total,
not such a row list.

## Evidence

The `.flt` checksums above match the packet. Their headers are `DONE` with
`missing_moves=0`; the relevant profiles report 10,800 classes/18 orbits for
`mu=10,[5]`, 2,160 classes/1 orbit for `mu=10,[3,2]`, and 2,264 classes/13
orbits for `mu=11,[5]`. Their PRE-LAT rows are exactly 7978, 8073, 1806, and
1805, respectively, each with the stated budget-admissible pair code.
Re-running the current `collect_h.py` gives 26 PRE-LAT rows across item 2.

The historical discrepancy is sharper than the candidate states. Git blame
places README line 117's count of 25 in commit `079ed549`; that same committed
item-2 snapshot has 23 `.flt` files and **26** PRE-LAT lines, including orbit
1806. The item-2 files are unchanged from that snapshot to the review base.
Thus 25 is a contemporaneous summary miscount, not evidence that a later
26th row was added or that the historical carrier omitted 1806. The proposed
subtraction of 1806 from a hypothetical 25-row carrier is unsupported.

The extractor rebuilds the census with the included, unmodified `hurwitz.c`,
uses its canonical class/orbit roots, and recovers the adjacent permutations.
The default frozen witnesses include the advertised roots; all-mode replay
reconstructed 2,888 pair occurrences across the three requested profiles.
For the `U=7,o=7,n_min=7` occurrences, an independent scan of every replayed
pair found product order 7 and relation exponent `k=(n-1)/2` only at
`k=3 mod 7`; hence all admissible odd exponents are `n=7 mod 14`. Using
`n_min=7` therefore gives the same `c^n` and half-twist on every such local
action, rather than silently selecting one of several parity outcomes.

| Root | Profile | `U=7` occurrences | Cycle types `(a,c,x)` on the 7-sheet orbit | Defect / F2 `b1` |
|---:|---|---:|---|---:|
| 7978 | `mu=10,[5]` | 56 | `(5,1,1); (7); (2,2,1,1,1)` | `2 / 2` |
| 8073 | `mu=10,[5]` | 56 | `(5,1,1); (7); (2,2,1,1,1)` | `2 / 2` |
| 1806 | `mu=10,[3,2]` | 252 | `(3,2,1,1); (7); (2,2,2,1)` | `0 / 0` |
| 1805 | `mu=11,[5]` | 28 | `(5,1,1); (7); (2,2,1,1,1)` | `2 / 2` |

These are single 7-sheet connected components; other sheets in the ambient
degree are fixed by that pair. For a representative `[5]` witness (root 7978,
class 266, slot 0), the ambient permutations are
`A=(0,1,2,3,4,7,8,9,5,6)` and
`B=(0,1,2,5,6,7,3,4,8,9)`; the component labels are `[3,4,5,6,7,8,9]`.
For `[3,2]` (root 1806, class 7, slot 1), they are
`A=(0,2,3,1,4,7,6,5,8,9)` and
`B=(1,0,4,3,5,2,6,7,8,9)`; the component labels are `[0,1,2,3,4,5,7]`.
In both cases `h=c^7` is the identity on the local seven sheets, so the
central blocks are singletons and the displayed cycle counts are the block
cycle counts.

I independently checked one positive and one zero case by a different
presentation calculation, not by reusing `consume.py`'s cellular columns.
For each 7-sheet action I built a Schreier transversal for the one-sheet
stabilizer of the abstract `T(2,7)` action, rewrote its seven lifted knot
relators, and added the actual `a^L` meridian filling for each `a`-cycle.
The stabilizer has free rank 8. Row reduction of the rewritten exponent-sum
relations over `F_2` gives rank 6 and `b1=8-6=2` for `[5]`, and rank 8 and
`b1=8-8=0` for `[3,2]`. The candidate's own cellular rank agrees in both
cases. Detailed independent-oracle output is at
`/tmp/r7_odd_review_oracle.log`.

The parity arithmetic is correct: `z(x0)+1-z(a0)-z(c0)` is 2 for each
`[5]` representative and 0 for `[3,2]`. The reviewed seven-sheet LAT already
excludes the three `[5]` rows under its two-5-cycle source contract. It does
not cover the `[3,2]` row. The broader odd-orbit theorem's zero value is only
survival of this mod-two test; it gives no exclusion for orbit 1806.

## Replacement argument

Replace the historical-carrier sentences with:

> The README's 25-row summary is inconsistent with its committed `.flt`
> snapshot: the 23 files in commit `079ed549` contain 26 PRE-LAT rows,
> including orbit 1806. The current item-2 files are unchanged from that
> snapshot. This packet uses the three hashed profiles listed above and makes
> no inference that a hypothetical 25-row subset omitted orbit 1806.

This preserves the valid current census consumer without changing its
hypotheses.

## Conditional suffix that survives

- The current `.flt` inputs and reconstructed permutations support the
  four-row parity table above, conditionally on the recorded item-2 census.
- Positive `[5]` cases duplicate the already reviewed seven-sheet LAT
  exclusion; the `[3,2]` case has zero defect and remains open to other
  source-specific or odd-primary obstructions.
- Neither the `.flt` census nor this consumer places the pair as the complete
  isolated one-cusp divisor on an actual connected local orbit in a Keller
  normalizer. That adapter remains a separate condition. No R7 or JC2 closure
  follows.

**UNNECESSARY DEPENDENCIES:** The prior seven-sheet LAT is needed to assess
novelty and overlap, not to establish the cycle-count calculation. The
candidate's own binary cellular rank is corroboration; the independent
Schreier calculation supplies the separate behavioral oracle.

**NON-CLAIMS:** No independent proof of the full HPC census; no source
admission or source-placement theorem; no conclusion from zero mod-two defect
about odd-primary torsion; no universal R7 or JC2 result.

**REOPENING CONDITION:** Revisit the historical row inference only if a
frozen 25-row manifest is produced that specifies its rows. Revisit the
zero-defect source only with an actual-source placement adapter or a separate
link obstruction.

## Addendum: corrected candidate

The corrected `result.md` SHA-256 is
`10df9d070b313a01d843610b2d4fcaa6cd9b5e9b1e0ca6162eb04151d6759d33`.
Compared with the frozen candidate (`c63a5107…`), its exact diff changes
only the two historical-count passages. It now calls 25 a contemporaneous
miscount and records that the same snapshot already contained 26 rows,
including orbit 1806. The census data, reconstructed permutations, exponent
checks, central-block calculation, and homology arithmetic are unchanged.
The `consume.py` and `witness.c` hashes also remain unchanged.

**FINAL VERDICT: PASS / INDEPENDENT-PASS-WITH-SCOPE** for the corrected
packet. The repair condition above is satisfied. Scope remains the three
hashed `.flt` profiles and their four named rows, conditional on the recorded
census; the packet proves neither census completeness nor actual-source
placement. The `[5]` exclusions overlap the reviewed seven-sheet LAT, while
`[3,2]` orbit 1806 has zero mod-two defect and remains open. No universal R7
or JC2 conclusion follows.
