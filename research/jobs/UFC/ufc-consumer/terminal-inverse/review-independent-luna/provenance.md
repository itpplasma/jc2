# Review provenance

- Frozen packet: `research/jobs/UFC/ufc-consumer/terminal-inverse/`
- Claimed base: `97207f9a8d9fd029b9d1f5f1b70e841fe49a3aba`; `git rev-parse 97207f9a` and `git rev-parse HEAD` both returned that commit.
- Frozen target: `docs/target.md` SHA-256 `046d40ba65c8de058c3b7ae94ad42e2cd50832f05aa188f58bbde9930abda8ab`; both working-tree file and base-commit version match.
- Frozen result: `result.md` SHA-256 `3ea790b61c602b3307cde7175fe3e45e1f17ac90d1afb23241fcbd85d54a14ca`; matches `freeze.json`.
- Frozen patch: `candidate.patch` SHA-256 `8b19d44009d044345276014124f3babf6644729608fbae0e5c9f674f44f1f229`; matches `freeze.json`. Extracting the added result text from the patch gives SHA-256 `3ea790b61c602b3307cde7175fe3e45e1f17ac90d1afb23241fcbd85d54a14ca`, matching the frozen result.
- Freeze manifest SHA-256: `f7062a3751c05b6f42c022654ef98e6021d9260e0af45aeb1a6ab57a647acd83`.
- `git apply --check candidate.patch` was not a usable check in this checkout because the packet's untracked `result.md` already exists at the patch destination; this is expected and was not treated as a proof or hash failure.
- Review scope: conditional terminal implication only; no review of UFC sign/source contradiction, and no edits to graph, queue, PLAN, or result.
