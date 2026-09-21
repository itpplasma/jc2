# Exact growing-loss control execution and freeze

21 September 2026. AUTHOR-PROOF / independent review PENDING.

Command actually executed in /mnt/data/t123-coercivity:

    python check_growing_loss.py > growing-loss-checks.log 2>&1

Exit 0; Python 3.13.5; SymPy 1.14.0. Result: 424 exact named checks,
80 connected spherical ribbon passports, and one explicit algebraic
(4,14,19) seed. The graph passports construct rational functions only,
not original-source Keller monodromy. Full generated JSON is reproducible
and is not required for the all-index paper proof. Both check_growing_loss.py
and check_cap_polar.py subsequently passed py_compile.

| File | Bytes | SHA-256 | Git blob |
|---|---:|---|---|
| growing-loss-control.md | 14373 | ab7ffe9a0fc4d24e139a7a703b87a877bf69f31ef1352e6a64a7a1cd300f2148 | 4323c2c2afd60c59619c1b2b59d8ce030a8fc8d1 |
| check_growing_loss.py | 7497 | 7debec2f29dc2f4bf226e64ab77b73aff5801fd925de6a37554cb151a2ef299c | 77fd32d0ca69bcaa69b96f3af78e4de169386a44 |
| growing-loss-checks.json | 37971 | 2ab920de8d7ccecf11aa96867a257034d451ec88ebb4699b0fbe746343bc29e4 | c26b52e1179481caf4cdbdb244499cef03967ccc |
| growing-loss-checks.log | 169 | 3b42a8a6f5239ea25b5957bbf706b3c5036b63e92ca41b5271c819d659ec5b4f | 61859e8688b2f38bf5689167db7e5f3fda5e625d |
| literature-proposal.md | 2717 | 0780021bc69c664b2c7afd68e7722723f402b4f6381d320d97f625c5b54a1464 | 26a534fcf6200638ed80e54aea38ae45ae8acfcd |

Specification: exact valencies, transitivity, face passport and genus of the
all-k classical construction; independent exact polynomial-part recurrence
over Q(r,b), r^2=17, 6859 b^2=-29600+17600r; cancelled Laurent coefficients,
constant nonzero Wronskian, lifted-Jacobian divisibility, all-H degree/index/
polar identities, fixed branch Apery/delta arithmetic and normalization-degree,
cap-sign, graph-parity, and raw-monomial-perturbation mutation controls.

The literal all-index existence theorem and lift proof, not the finite H<=40
rows, give universal coverage of the CONTROL FAMILY. This does not prove
coverage of actual Keller sources. No independent mathematical review,
full repository gate, Lean or actual source reconstruction was performed.

Fresh review must reconstruct the primary polynomial-existence applicability,
squarefreeness/coprimality, homogeneous finite map, scalar quotient, exact
polynomial-part perturbation and the distinction between its local finite
germ and a globally etale map. The comparison of nominal (7,11) genus numbers
is only a numerical guard against an invalid implication, not a global curve.
