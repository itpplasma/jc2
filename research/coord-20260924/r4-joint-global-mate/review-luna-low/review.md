VERDICT: FAIL WITH SCOPE

REVIEWED SCOPE: Frozen `r4-joint-global-mate/proof.md`, all files listed in `freeze.json`, base `356f339f`, C3/ADM transfer, three-polar finite-v adapter, Cartier-fibre argument, six-passport incidence theorem, and Veronese control.

FIRST BAD BRIDGE: Section 2’s assertion

> “The reviewed three-polar residue adapter … describes exactly
> `Z minus Y = D0 disjoint-union D1 disjoint-union Dinf`.”

The adapter proves three disjoint degree-one sections, smoothness near them, and local maps in the `1/v` chart. It does not prove that the entire boundary over `v=∞` consists only of those sections, nor that no isolated points or vertical components occur there. The five-horizontal review establishes generic-fibre horizontal data and explicitly leaves vertical phenomena/isolated points outside that localization. Therefore smoothness of finite-v `Y` plus smoothness near the three sections does not yet imply smoothness of all of `Z`.

EVIDENCE:

- Every listed dependency hash matches `freeze.json`; `HEAD` equals the frozen base.
- The listed proof/dependency files are untracked in the current worktree, so the recorded `patch_sha256` cannot be reproduced by ordinary `git diff` alone; the raw diff hash differs.
- C3 is supported at its claimed scope: the independent audit accepts `f∈{1,2}`, and for `f=2` smoothness along the entire index-three prime.
- ADM’s index-two contract excludes singular points on the `e=2` prime because no quotient order satisfies `2≤g≤e−1`; together with the “all singularities lie on missing primes” contract, this gives finite-v smoothness.
- The Cartier argument is valid once `Z` is known smooth: locally `u−c` is a nonzero nonzerodivisor in a regular surface ring.
- The seminormal triple ring `C[[r,s,t]]/(rs,rt,st)` has embedding dimension `3`, so it cannot be a Cartier fibre in a smooth surface (embedding dimension at most `2`). The six-passport reduction therefore correctly yields `s=0` conditionally on global smoothness of `Z`.
- The Veronese control correctly shows that family geometry alone does not force smoothness; it is not defeated by the proof’s finite-v argument.

CONDITIONAL SUFFIX THAT SURVIVES: If an additional lemma proves that `Z\Y` is exactly the three smooth sections, with no further points/components over `v=∞`, then the smoothness and embedding-dimension argument removes precisely the three `s>0` passports. It does not exclude the three node-only passports or prove JC2/R4.

NON-CLAIMS: No conclusion about unrestricted JC2, the surviving passports, or the global mate follows.

REOPENING CONDITION: Supply and independently review an exhaustivity theorem for the `v=∞` boundary of the same normal surface `Z` (including special fibres, isolated points, and possible vertical components), or an equivalent argument locating every singular point and every missing point there.
