# R7(v) degree-nine infinity obstruction

23 September 2026. AUTHOR-PROOF / REVIEW-READY, not independently reviewed and not promoted in the authoritative proof graph.

Read `proof.md` for the actual-source SA9 composition, and `infinity-obstruction.md` for the new general coprime-support infinity theorem and the type-6a cycle-splicing argument. SA9 excludes the remaining sole-active, projection-degree-three, field-degree-nine cell, using the already reviewed all-order (6b,6b) lattice exclusion. It also completes the 4-cycle sector when combined with SA8. It does not settle JC2 or arbitrary R7.

No Row-8c chart/admission result is used. The proof works for arbitrary cusp orders and polynomial degrees, not merely the checked finite examples.

Replay from this directory:

```sh
python3 check.py
g++ -std=c++17 -O2 -Wall -Wextra -pedantic oracle.cpp -o /tmp/jc2-r7-sa9-oracle
/tmp/jc2-r7-sa9-oracle
```

The two code paths were executed in the author session. They are supplementary behavioral checks, not independent mathematical reviews. Exact code SHA-256 values:

- check.py: `0b1cbdf46f18c464133825d73055119c8c04e9040cbb40908f3fadc8d95e0fab`
- oracle.cpp: `f97ac655b0749078916705add216766583423babf528792542186a5f6d8c689a`

Review contract: check the monic affine complement presentation, the same-curve infinity identity beta_infinity^3=z^d, actual cusp-to-geometric-basis transport, the elementary support-splicing lemma, and the exact SA8 consumer scope. The author has not rerun or re-reviewed the inherited source-budget and link-lattice proofs.

Coordinator handoff: if a fresh review passes, register the new source exclusion and replace the R7(v) r=3, mu=9 residual by the existing mu>=10/r>=4 frontier. Do not mark general covering generation, Row 8c, R6 or JC2 closed. Preserve the new general INF lemma separately, since it can filter other polynomial-curve monodromies whenever gcd(field degree, meridian support)=1.
