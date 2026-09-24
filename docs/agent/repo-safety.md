# Safe writes and recoverable pruning

Preserve the shared checkout, unrelated edits, active file ownership and the
CLAUDE.md symlink. Never reset, clean, force-push, switch shared branches or
stash another process's work. Use explicit paths, inspect the final staged
patch, and refresh main before writes and push. A changed main requires a
content reconciliation, never a stale tree overwrite.

## Concurrent Git ownership

Children and independent reviewers do not commit or push. A Luna lead may push
small coherent checkpoints directly to `main` only inside its owned
`research/lane-depth/LANE/PACKAGE/**` subtree, or an explicitly grandfathered
legacy package. Proofs, narrowed residuals, useful failures and exact no-gos are
all valid checkpoint commits. The lead integrates child/reviewer artifacts and
owns the commit.

The controller is the sole writer of shared authority: `PLAN.md`,
`docs/lane-queue.yaml`, `docs/queue/*.yaml`, `docs/proof-graph.yaml`,
`docs/agent/*`, AGENTS files, scripts/tests and shared coordination files.
A lead never promotes theorem status or reallocates lanes in its own commit.

Before every lead push, refresh `main`. If another lead/controller advanced
it, verify the owned subtree, reconstruct/reconcile the commit on the new head,
and retry a fast-forward push. Never solve a race with force, reset, stale-tree
replacement or an unnecessary merge commit. Disjoint ownership is the normal
concurrency mechanism.

Before pruning, pin an ancestor containing the removed bytes. Keep the archive
locator in the canonical graph. Test retrieval and preserve original review
provenance; never replace a proof with a generated summary. Protect recent and
in-flight packets. Resolve historical files through `proof_context.py --read`
or `git show FULL_SHA:PATH`. Full Git history, not a shallow clone, is needed.
The pruning query is advisory only: it never deletes files. Review code imports,
relative references, untracked work and ownership before acting on candidates.
An archived dependency may need its entire package restored for executable replay.

No committed duplicate registries, status tables, generated views, plan backups,
large transcripts or `docs/history`. Immutable old paths remain in Git. Keep
current primary evidence and exact certificates; do not delete uncommitted bytes.
Deletion reduces HEAD's working set, not the size of existing Git history.

Exact computations default to at most 120 seconds and a named falsifier/check;
use an independent behavioral oracle for mathematical certificates. Never invent
a run or review. Never run/install/resume on faepop*/faepcr* unless the user names
the host; faepmac1/faepmac2 are exempt. Formal work follows its own local trust
policy and must retain exact source provenance and missing assumptions.

Use fast-forward commits only. A connector may publish an owned Git tree when
ordinary git is unavailable; pin the parent and recheck the branch before update.
No subtree replacement may discard changes made after that pinned parent.
