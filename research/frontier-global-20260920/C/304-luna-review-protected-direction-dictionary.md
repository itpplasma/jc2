# Independent review: protected-direction dictionary

21 September 2026. Candidate SHA-256
`22b666d90cc58f6720b57826d8e7793cd2ed13caacfc27865323c75e0f78314e`;
checker SHA-256
`8761d2fffa6394bbab21bab9ded7b1f5d840ada43d7745a00ed25f3e56124229`.

**VERDICT: PASS, scoped; no repair required.** The new checker passed 10/10,
the underlying conductor checker 15/15, and both deliberate mutations were
detected. Independent series tests and exhaustive fixed-slope arithmetic
confirmed the formulas.

The infinity-protected shear intersection has dimension two: only `1,p` meet
the dictionary degree bound. The complete candidate dictionary is

    H_j=Pol(p^j/q^(j-1)),  j(s-n)<s,

with distinct degrees `s-j(s-n)`. Under the certified conductor/local-algebra
hypotheses, the explicit matrix `B` gives
`dim W=2+dim ker B`. For a fixed reduced Chau slope its column count is
independent of the multiplier `m'`.

If `s>=2n`, then `K=1` and `W=span(1,p)`. At the boundary `s=2n`,
`X^2-Z=O(w^(s+1))`, so no extra `X^2` direction appears. The infinite family
`p=t^2, q=t^(2k+1)+t` is finite birational with exactly `k` ordinary nodes,
showing protected rigidity alone does not imply heavy finite singularities.

This reviews the dictionary and controls only. C/301 remains conditional, and
the actual source exclusion throughout the protected-silent cone stays open.
