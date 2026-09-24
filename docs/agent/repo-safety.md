# Repository safety and integration protocol

Read this file before substantive writes, commits/pushes, or work in the shared
checkout.

## Shared checkout

Codex and Fable/Claude may share the checkout on `main`; separate-checkout
contributions may arrive through Git. Preserve the `CLAUDE.md` symlink.

Never reset, clean, force-push, switch branches, or stash another process's
work. Preserve unrelated edits and untracked files. Connector silence does not
imply idleness.

Before substantial work, important writes, commits, and final synthesis:

1. inspect/fetch `origin/main`;
2. compare changed dependencies with the package's frozen base;
3. reconcile incoming work without restarting unrelated mathematics.

Stage explicit owned paths only; never `git add .` or `git add -A`. Inspect
the staged diff immediately before committing because HEAD/shared index can
change.

During an explicit coordinator integration window, other writers should not
push. If main advances, reapply the *content* of owned changes to the new head;
do not overwrite concurrent work.

## Commit granularity

Publish theorem-sized chunks: proof/refutation, decisive checker/certificate
when needed, fresh review, and controller-owned PLAN/graph updates after
review. Avoid status-only/formatting churn and fragment commits.

The route ledger changes only when a mechanism is established/retired or a
recorded reopening condition is satisfied. The proof graph changes for
mathematical evidence, not merely priorities or ideas.

## Computation

Use checks proportional to the claim. Default to fast incremental runs and
keep each exact computation under two minutes unless the active package has an
explicitly justified exception. Preserve nonzero failure exits and actionable
logs. A behavioral oracle must test independent information rather than
reimplementing the same assertion.

## Protected hosts

Never run, schedule, install, or resume work on any `faepop*` or `faepcr*`
host unless the user explicitly names that host. `faepmac1` and `faepmac2`
are exempt.

## Push discipline

Use fast-forward writes only. Never force. If main moved after preparing a
commit, refresh and reconcile before moving the branch. Stage/commit only owned
files and report the pushed SHA.
