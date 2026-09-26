# Review provenance

- Reviewed packet: `../result.md`
- Frozen base commit: `117ed60745402fe6964669866bd2287c9da192d9`
- Frozen result SHA-256: `b278f52b2ea1adbe2cdb3135b10c54f7e3400fa559a4892d11abbd8af3666e56` (matched)
- Frozen candidate patch SHA-256: `f6cb6c91461f4b24ee6b1477a7b4cfd1b8b935d0455dfbce56f7510f6be9bba1` (matched)
- Frozen input hashes: all four named inputs in `../freeze.json` matched on review.
- Candidate patch check: reverse `git apply --check` succeeded against the working tree; the frozen base does not contain the newly added result path. Forward check in the live tree reports that the untracked result already exists, as expected.
- Method: independent hand derivation of both Jacobian coefficients, root-order analysis of the rational ODE, direct degree-cap check from the membership criterion, and arithmetic/parity check of the explicit controls.
- No source files, graph, queue, PLAN, or promotion state were changed.
