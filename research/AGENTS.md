# Research-directory instructions

Follow root AGENTS.md. Read the assigned execution capsule with
`python3 scripts/proof_context.py --job ID`, then its exact graph inputs with
`--node NODE_ID --deps 1 --list-files`. Read only the needed proofs, reviews,
controls and checkers; refresh coverage before repeating work.

All leads/children/reviewers are Luna. Keep useful child slots full up to the
actual cap; ask the controller for same-lane work or soft spillover at handoff.
Do not pivot lanes, activate gated claims, self-review or report fictitious runs.

Children and independent reviewers return artifacts to their lead and never
commit/push. The lead owns synthesis and may fast-forward push coherent
checkpoints directly to `main`, but only under its assigned package subtree.
The controller alone edits shared queue/proof-state files and promotions. Own
only the capsule output; preserve provenance, notation and concurrent work.
