# Independent source-scope review

Review date: 2026-09-23. The reviewed proof packet is frozen at base
`9fbd1c8909319be24c07cba410bffe8d12d918a2` with worktree patch SHA-256
`9a6ad79bb80a96bcc88eae6739b4312b51daa1953a150a54de706c1a6e6b59d7`.
The proof, three source PDFs, and the cited Claude review match the hashes in
`freeze.json`. No authority file was changed.

**VERDICT: FAIL WITH SCOPE** for the compound ratio-2:3 floor and the claimed
`d >= 18` numerical floor. The nonminimal normalization lemma and the `G=16`
ratio exclusion pass. The table-to-standard-pair transfer passes. One raw
standard-pair row at `G0=25` is not closed by a proof in the frozen packet or
the cited literature route as currently available.

**REVIEWED SCOPE:** the nonminimal normalization formula; applicability of
GGHV17 §§5–6 to arbitrary standard pairs; the `G=16`, ratio `(2,s)` exclusion;
the raw ratio-2:3 table rows through `G0=41`; and the conditional arithmetic
from the ratio-2:3 filter to the common-chart `d` floor. The source tables are
read as published and were not re-enumerated algorithmically.

**FIRST BAD BRIDGE:** after the GGV17 Table 6 standard-pair filter, discarding
the F2 row `(m,n)=(2,3)`, with degrees `(50,75)` and `G0=25`, as though the
case-75 elimination were a checked per-pair premise. GGHV22 p.3 cites GGHV14
§5 for this row. GGHV14v3 §5 says that it does not prove the preliminary
reduction of a hypothetical `(50,75)` counterexample to the displayed
Laurent-series cases, including the asserted `gamma=2` or `3` dichotomy. The
following algebra therefore does not close the row from the source route I
could verify. This is an OPEN case in this audit, not a counterexample.

**EVIDENCE:**

1. **Nonminimal normalization: PASS.** GGV17 Proposition 4.7 is stated for a
   minimal pair, and its degree-preservation step (4.10) uses minimality after
   the weaker estimate (4.11). The earlier rectangle construction through
   (4.9), however, supplies a common ordered ratio and support rectangles for
   a nonminimal pair. If the normalized corners are `m(a,b)` and `n(a,b)` and
   `psi` is the inverse of the full source normalization, put
   `M=deg psi(x)` and `N=deg psi(y)`. Every noncorner support monomial has
   strictly smaller `(M,N)` weight than the corner. The corner substitution
   has a nonzero top homogeneous product, so it cannot cancel. Hence

       deg P = m(Ma+Nb),   deg Q = n(Ma+Nb),
       G = Ma+Nb,          G0 = a+b <= G.

   If `psi` is nonlinear, at least one of `M,N` is at least two, giving
   `G >= G0 + min(a,b)`; if `G=G0`, then `M=N=1` and `psi` is affine. This
   preserves the original reduced ratio and its order. Proposition 5.20
   standardizes every `(m,n)`-pair by a source translation and preserves the
   relevant degree and corner data. No minimality is used in this reconstructed
   formula.

2. **Arbitrary standard-pair table scope: PASS, with the table imported.**
   GGHV17 Theorem 2.20 is expressly for each standard `(m,n)`-pair; it has no
   global-minimum hypothesis. Its §§5–6 tables are necessary filters at that
   scope. For an arbitrary original pair, the lemma above sends it to a
   standard pair with the same ordered reduced ratio and `G0 <= G`, so the
   table is applied to `G0`, not incorrectly to the original pair. This audit
   accepts the printed table contents; it does not rerun the algorithms.

3. **`G=16`, ratio `(2,s)`: PASS.** The imported per-pair lower bound gives
   `G0 >= 16`, while normalization gives `G0 <= 16`; therefore `G0=16`.
   GGHV17 §5 has just the F1 corner `(4,12)` at this sum, with ordered ratios
   `(2j+3,3j+4)` or their swaps. Neither orientation has a component equal to
   `2`, contradicting reduced ratio `(2,s)` for odd `s>1`. The full unbounded
   F1 family is used, not the section-6 cutoff. This independently excludes
   the `G=16, (32,48)` common-chart branch. A separate Opus-reviewed packet
   now supplies an overlapping `G=16` theorem; it is not used here.

4. **Raw ratio-2:3 rows and the 37–41 interval.** GGV17 Table 6, together with
   its listed family row, has the following ratio-2:3 possibilities at
   `G0 <= 41`: `G0=25` (`50,75`), `28` (`56,84`), `32` (`64,96`), `33`
   (`66,99`), `36` (`72,108`), and `40` (`80,120`, with output order
   exchanged in the source row). There is no row at 37, 38, 39, or 41.
   The F22 row at 32 is excluded by GGHV17 Proposition 6.1, which says it
   cannot arise from a standard pair as in Theorem 2.20. The composite row
   `G0=33` is independently removed by GGHV22 §§4–5: its p.3 table identifies
   the `(9,24),(2,3)` case of maximum degree 99; Proposition 4.2 reduces that
   case to three polygon configurations, all of which satisfy Theorem 5.1's
   stated edge-endpoint hypotheses and are excluded there. This row-specific
   chain has no global-minimum hypothesis. The F9 `(56,84)` row is removed in
   GGHV22 §3 by the displayed intersection-number contradiction using Moh
   [6, Theorem 7.3]. I do not rely on §6 Theorem 6.1 as a direct exclusion:
   its printed Newton polygons do not match Proposition 4.4 without an
   additional coordinate/source bridge.

   The sole raw row in 37–41 is `G0=40`. The GGHV22 §3 argument swaps output
   order so that the degree-120 component is the `P` whose corner is
   `A0=(8,32)`, then translates `y -> y+lambda` to obtain the lower corner
   `(8,4)`. The citation to GGV16 Definition 3.21 alone is too narrow if read
   as requiring the translated pair to remain standard. There is, however, an
   exact source repair: the shear preserves the base `(m,n)`-pair conditions
   (`v11`, `v10`, and `en1,0`), and GGV16 §3.1 Remark 3.20 constructs an
   admissible chain from **any** `(m,n)`-pair, not just a standard or minimal
   pair. Definition 3.17 makes its endpoint a possible lower corner.
   Proposition 3.29 excludes every endpoint `p(n',n'-1)` for `n' >= 2`, and
   `(8,4)=4(2,1)`. Thus I find a valid arbitrary-pair chain route for the G40
   elimination. This direct primary-text scope is broader than the existing
   repository literature note's minimal-pair summary; no authority edit is
   made here.

   The remaining F2 row at `G0=25` is different. GGHV22 p.3 marks `(50,75)`
   as discarded by GGHV14 §5. In the primary GGHV14v3 text, p.20, the authors
   explicitly leave the preliminary reduction unproved before asserting the
   Laurent cases and the `gamma` dichotomy used by the subsequent calculations.
   Neither the frozen proof nor its frozen dependency list supplies a separate
   complete proof of this degree-pair exclusion. Since 25 is composite, the
   imported prime-gcd restriction does not remove it. This is the first
   unresolved table bridge; consequently the stated `G0=36 or G0>=42` filter
   does not pass at arbitrary-pair scope in this packet. The `G0=33` row is
   not an additional gap: it is composite and is removed by the separate
   GGHV22 §§4–5 route just described, not by the gcd restriction.

**REPLACEMENT ARGUMENT:** the normalization formula above replaces the
minimal-only degree equality in Proposition 4.7. For G40, use GGV16
Definition 3.17 + Remark 3.20 + Proposition 3.29 after the shear, rather than
relying only on Definition 3.21's standard-pair wording. No replacement is
available here for the G0=25 case-75 elimination.

**CONDITIONAL SUFFIX THAT SURVIVES:** if a complete per-pair exclusion of
`(50,75)` is supplied, the remaining rows through 41 are removed except for
`G0=36`; the two G0=36 corners have coordinates `(8,28)` and `(9,27)`, so a
nonlinear inverse raises `G` by at least 8 and gives `G>=44`. The normalization
formula then yields `G=36` or `G>=42`. On the exact common chart, if
`16 <= G <= 2d+1` and `d` is even, this would imply `d>=18`; at `d=18`, only
`G=36`, hence `(72,108)`, remains numerically. That cell is retained as a
possibility here; this review does not realize or exclude it. Without closing
G0=25, the restored `d>=18` floor is not established.

**NON-CLAIMS:** GGHV22 Theorem 2.1 prints a universal degree statement, but
this review does not reconstruct its whole proof for arbitrary pairs and does
not refute the printed mathematical statement. Shearing a hypothetical
`(72,108)` pair to `(108,108)` is a scope alarm, not a known counterexample.
The H108 assertion remains QUOTED-CHECKED only. No source table was
algorithmically recomputed, and no d18 cell-exclusion claim is made.

**REOPENING CONDITION:** close the F2 `(50,75)` row with a complete
characteristic-zero argument whose reductions cover every polynomial pair at
those exact degrees, or supply a different per-pair mechanism that removes
`G0=25`. Then rerun only the finite numerical implication to the common-chart
floor; the ratio-2:3 `G0=36` cell still requires its separate chart-level
analysis.
