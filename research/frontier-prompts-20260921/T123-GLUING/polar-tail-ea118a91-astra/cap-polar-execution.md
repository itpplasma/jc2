# Cap-polar candidate execution and freeze

21 September 2026. AUTHOR-PROOF / independent review PENDING.

Command actually run in /mnt/data/t123-coercivity:

    python check_cap_polar.py > cap-polar-checks.log 2>&1

Python 3.13.5; SymPy 1.14.0; exit 0.
367 named checks; 52 invariant-function controls; 1101 quadratic-character
rows; 4625 scalar cap-arithmetic rows. Finite regressions do not prove source
applicability or universal coverage. No independent review, Lean or repository
gate was performed. Full JSON output is reproducible, not committed here.

| File | SHA-256 | Git blob |
|---|---|---|
| cap-polar-coercivity.md | 6ac5c942295c33fb9beb108447fc506ff1d0fa60bfb31a22200190f84d7188d9 | e80a8d364c08ef338fd855dda63902a6161de2d0 |
| check_cap_polar.py | dba7085f8b3bc30b724dabcfaefd043b7704ee38276cccc0a535f3981f1fd20c | a1d2e7182fdbd7987dfdc5d33a45a3def0290a9f |
| cap-polar-checks.json | bfdfa410c16c03750d2a40e08b721d7d104806f5db82ad1adfe541fb451a542e | 05636b525d84c6444befd3fb95ab79766c517214 |
| cap-polar-checks.log | 503c482880c3d4c9cd68bb90de2f9684e4153bf0a693d66cf6b9a4bd875ff1cb | 58050dd4c7d219d4e98f778573540b1401e321bb |

Specification: character congruence and signed cap identities; local gradient
colength via Weierstrass resultant valuation; rank-A flat length under pulling
back PARTIALS; invariant Hessian classification; loss-one equality controls;
noninvariance, nonfaithfulness, wrong sign, wrong chain-rule and nonintegral
polar mutants. The two cusp seeds in the script are actual finite-map controls,
not source-realization assertions; the all-index successor is separate.

Consumer: arbitrary bounded-actual-polar-loss source termination under the
whole-Seifert actual cap hypotheses. The candidate improves both the germ
scope and the ramification bound of the prior explicit-class result.
First remaining implication: global growing-loss sources and independent
verification of the same-normalization endpoint/collar/cap inputs.

The proof itself derives the universal inequality, not a tested cutoff.
The fresh reviewer must reconstruct the exact weighted Bezout/flat-length
argument and source composition. No result in this file promotes the graph.
