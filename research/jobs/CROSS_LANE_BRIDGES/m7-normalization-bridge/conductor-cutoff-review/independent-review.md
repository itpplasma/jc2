# Independent review: conductor cutoff and source-family adapter

**Disposition: exact finite cutoff is valid for a fixed local ring and ideal; source-family use remains conditional.** Including every normalization branch, the generic generator order `m_b`, and conductor exponent `c_b`, the cutoff `T=⊕_b t_b^(m_b+c_b)B_b=h𝔠` lies in the ideal. Recovering the image ring modulo the conductor as the full inverse image of `A/𝔠` in `B/T`, and multiplying each generator by a complete basis of that ring, retains the gluing and multiplication data required for the exact quotient length.

For a parameter family this computation must be repeated on each stratum where the image subring, all conductor exponents, all branch orders, and multiplication ranks are fixed. Cancellation or branch splitting can change those values; a guessed fixed jet depth does not certify the family.

The named m=7 test remains blocked at the same-source local adapter. The supplied record has no frozen concrete chart and marked point with original-coordinate expansions on every normalization branch, hence no source-derived image subring, conductor, or complete multiplication table. The finite computation is therefore a sound recipe but has not yielded an actual-source correction. It supplies no output-divisor allocation or bound on complete `T_iB`.

## Evidence

- `result.md`, lines 4–11 and 29–43, states the fixed-ring cutoff and exact multiplication-table recipe, and names the missing normalization data.
- `research/jobs/ROW8C_GEOMETRY/m7-singular-marked-conductor/actual-normalized-local-ring/result.md`, line 40 and surrounding discussion, records that actual branch expansions and the image ring are not supplied.
- `research/coord-20260926/cross-lane-bridges/lemmas.md`, L1, is the audited local statement.
