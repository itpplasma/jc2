# Audit provenance

- Frozen base: `740781e372c26e529bc2d2b5d2f4901af1741228` (commit exists).
- Result SHA-256: `45fd294567815b24c92b5f88b0621af0c562a28b584825e861144d90e9e961a5` (matches freeze).
- Candidate patch SHA-256: `4748314b4c91333daa1a9c4e9e6d66c9242a6c5a9e0207e39bc737de4792c7be` (matches freeze).
- All 11 frozen input hashes were recomputed and match `freeze.json`.
- Verifier status: freeze explicitly gives `executable_verifier: null`; no packet verifier exists to run.
- Direct check: a one-off SymPy expansion of the mixed example confirmed the displayed bracket decomposition, the `Y^0` and `Y^2` rows, and `Y^2B=Z(Z-1)`. It also produced `[Y^9]J=10`.
- Exact all-row membership basis: the frozen inputs include the reviewed q=2 weight criterion and source-intersection/B2 bridge. The hostile family satisfies the criterion termwise; the mixed family belongs to `C[Y,Z,B]` by construction.
- No project shared state, queue, graph, plan, or candidate files were edited. Only these audit files were added.
