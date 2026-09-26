# G13 freeze digest correction

The original `freeze.json` records worktree patch SHA-256
`8184f0ca28683878d9f5b6ad1857327979f9d13a83643fd33cc857cd8515d48e`.
That value does not match the declared `git diff --no-index --binary`
convention, as the independent review also reports.

Recomputation from the repository root, against the unchanged candidate and
the same base commit (`de4c2a107186eeec260021c83740fa3a409a2290`):

```text
git diff --no-index --binary /dev/null research/coord-20260924/strategy-execution/G13-unequal-r-source-reduction/result.md
SHA-256: a909b89dc0d39194da8f381b17113da996969d1a583c184cce29058c4ffb42d0
```

The path in the diff header is part of the hashed bytes, so running the same
command from inside the candidate directory gives a different digest. The
canonical repository-root command above matches the independent review's
recomputation. The candidate SHA-256 and all 15 frozen input hashes match the
original freeze. The review's verdict is `PASS WITH SCOPE`; it treats this as a
provenance discrepancy, not a mathematical defect. The original freeze record
is preserved unchanged.
