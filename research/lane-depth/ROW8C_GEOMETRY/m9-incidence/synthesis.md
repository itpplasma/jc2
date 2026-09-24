# m=9 incidence package synthesis

**Disposition: NARROWED; exact split-marked incidence profile has an independently reviewed source-local no-go with scope.** Base commit: `570518ba1380042ca20d526f0702443abc0bb823`.

## Package claim and result

The reviewed split ledger is consistent as a pair of degree-three curve slots, including its full root fibers, double-root multiplicity, per-slot contact terms, and Riemann–Hurwitz budgets. It is not yet an actual finite-normalizer realization. Independent Luna review confirms that either marked simple-root incidence, if realized as actual components on one smooth source completion under the frozen hypotheses, contradicts the complete effective pullback divisor: the restriction of a reduced `Gamma_3` equation to `M_r` has order one, while the actual marked `B` component contributes at least `epsilon_B >= 4` with intersection one. All other divisor terms are nonnegative. This excludes the exact marked incidence profile, not the `m=9` carrier or every alternative ledger.

The reviewed source-boundary adapter independently gives the conditional generic-DVR cost `mu >= 24` if two distinct actual degree-three primes with those marks existed. The local divisor restriction is stronger for this exact profile; it does not exclude the `m=9` carrier or every alternative incidence ledger.

## Job dispositions

| Job | Result |
|---|---|
| [local-rings](local-rings/result.md) | INDEPENDENT-PASS-WITH-SCOPE; exact marked actual incidence is impossible under the frozen `m=9` source hypotheses. |
| [residue-extensions](residue-extensions/result.md) | The two maps give separate degree-three residue extensions, but neither is admitted as an actual place in a common source field. |
| [source-tree](source-tree/result.md) | The boundary tree permits private branches for distinct `B_0,B_1`; only an extra path would force a cycle. No further split obstruction. |
| [intersection-matrix](intersection-matrix/result.md) | Conditional principal matrix is two negative-definite blocks, compatible with the ambient blowup form. |
| [conductor-contact](conductor-contact/result.md) | Marked branch-conductor correction is zero; nodal curve conductor pulls back away from marks and fits the curve RH ledgers. |
| [blowdown-invariance](blowdown-invariance/result.md) | Direct adjacency varies across contractions; actual valuation identities, prime identities, and proximity data must be tracked. No prime admission follows. |
| [realization-certificate](realization-certificate/result.md) | Exact common-field/DVR certificate specified; its conditional `mu >= 24` result passed independent Luna review. |

## Scope, first gap, and preserved data

The local no-go uses the original source completion, actual first-exceptional primes `M_0,M_1`, the degree-one normalization maps of those primes to their image cubics, the exact `m=9` simple roots, and the reviewed bound `epsilon_B >= 4` for a boundary prime meeting a marked `M_r`. It does not use a pre-blowup form expansion at the final crossing. The final SNC form order is retained as `ord_{M_r}(dx wedge dy)=2` and `ord_{C_B}(dx wedge dy)>=3`.

The equation-level profile keeps both actual-prime slots, all `delta_B`, `epsilon_B` and root ramification `e_b` distinct, every signed `a_B`, all retained and missing divisors, exceptional components, and each full `T,rho,beta,k` term in its own prime/root row. No local contact, residue degree, or exceptional correction is moved between `B_0` and `B_1`.

**First remaining bridge:** classify other source incidences, including multiple-root and unmarked branches, or provide an independent upper bound on `mu`. This package supplies neither. The reviewed local no-go only refutes the exact split-marked table as an actual-source incidence profile.

**Non-claims:** no actual Keller source or split-prime realization; no exclusion of all `m=9` sources or alternate incidence tables; no `mu < 24` bound; no JC2 conclusion. No parent graph or queue status is promoted here.

## Frozen inputs

Package source-pin manifest SHA-256: `d9b320c092269a48b626eaeb1844cea2fa2312dedecb04a0370feec26085812f`. Job outputs and both independent reviews are frozen in the accompanying `freeze.json`; the local-rings result separately pins the multichart result and review used for the degree-one `M_r` normalization claim.
