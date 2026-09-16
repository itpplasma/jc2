# R9-08 repair of repair: reinstate checkpoint 05's finite Hurwitz falsifier

Status: CORRECTION OF `11a-retract-hurwitz-falsifier...`. This file preserves the complete audit trail. No universal theorem depends on either finite probe.

Checkpoint 11a was itself wrong. The explicit Laguerre formula quoted there was correct,

`L_s^(theta-s)(x)=sum_{j=0}^s (-1)^j binom(theta,s-j) x^j/j!`,       (1)

because `s+(theta-s)=theta`.

However the numerical helper used for 11a was called with the Laguerre parameter `alpha=theta-s` while internally treating its argument as the TOTAL top binomial parameter `s+alpha`. It therefore evaluated

`sum (-1)^j binom(theta-s,s-j)x^j/j!`

instead of (1). The listed negative real parts in 11a belong to the wrong polynomial and are retracted.

A second repaired probe was written directly from (1), with no parameter-conversion helper. For the negative embedding `theta=-sqrt(k-1/3)`, the maximal real part of the actual roots of

`B=L_s^(theta-s)`, `s=2k-2`,

is approximately

- `k=2`: `-1.2910`;
- `k=3`: `-0.8775`;
- `k=4`: `-0.03593`;
- `k=5`: `+1.0162`;
- `k=6`: `+2.1990`;
- `k=7`: `+3.4726`;
- `k=8`: `+4.8137`.

Thus the original finite conclusion of checkpoint 05 was correct: **B is not uniformly Hurwitz stable**; the crossing occurs by k=5. The exact numerical values in 05 are therefore reinstated as finite falsification evidence.

For an independent sanity check at `k=2`, `theta=+sqrt(5/3)`, `s=2`, formula (1) gives

`B(x)=x^2/2-theta*x+theta(theta-1)/2`,

whose roots are approximately `0.1548` and `2.4272`, matching direct evaluation of `L_2^(theta-2)`. This catches precisely the argument/parameter confusion that invalidated 11a.

Checkpoint 11a's proposed Hurwitz conjecture for B and C0 is withdrawn. The algebraic observation that B and A have positive coefficients under the negative embedding is still correct, but does not imply left-half-plane roots.

No exact R9 structural result is affected: checkpoints 06-11 use only symbolic identities from the full GGV equation and the reviewed C1/C2 reconstruction.

## Persistence decision

**PIVOT BACK TO THE EXACT RECURRENCE/RESULTANT ROUTE.** Root-half-plane stability is not available uniformly. Next executable step: derive algebraic subresultant or norm identities for the exact v=0 compatibility pair using the Laguerre recurrence; numerical roots will no longer be used to choose between proof routes unless the defining coefficient formula is independently cross-checked at a hand-computable small degree.
