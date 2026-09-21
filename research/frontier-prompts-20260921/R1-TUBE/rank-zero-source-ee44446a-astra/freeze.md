# Frozen author inputs for independent reconstruction

Base commit: `8b4e104bf3ed96a57f30479b6194e21bf9383a4f`.
The candidate is an uncommitted isolated packet in the shared main checkout.

| File | SHA-256 |
|---|---|
| proof.md | `703b90756dd90dfa718a2f7ad096c441b067ca6c404c4460eea745f105bd1a27` |
| README.md | `9c9df09092c100ea98592e2fd6a6f1dc3ddf93295fc16443323feacf6936664a` |

Exact worktree patch SHA-256:
`1015dd72f235cffe5c7ac21ef3128e16e68f4cc2073f1de8a7ede77935ad714c`.
This hashes the concatenated `git diff --no-index -- /dev/null FILE`
outputs for the repository-relative `proof.md` path followed by the
repository-relative `README.md` path. This receipt itself is excluded.

Reproduction from the repository root:

```sh
for rank_zero_packet_file in \
  research/frontier-prompts-20260921/R1-TUBE/rank-zero-source-ee44446a-astra/proof.md \
  research/frontier-prompts-20260921/R1-TUBE/rank-zero-source-ee44446a-astra/README.md
do
  git diff --no-index -- /dev/null "$rank_zero_packet_file"
done | shasum -a 256
```

The per-file `git diff --no-index --check` commands produced no whitespace
diagnostics (exit 1 denotes the new-file diff). This is formatting
validation, not a mathematical test. No numerical search, solver receipt,
Lean check, repository gate or independent review is claimed. The author
controls are the all-parameter calculations in proof.md Section 5.

Only the three files in this isolated author directory were written.
PLAN, the proof graph, route ledger, literature registries, shared index and
Git references were not edited by this worker.
