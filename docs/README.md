# Research state

Read the root `AGENTS.md` first. The canonical records are:

- `target.md`: the unrestricted theorem or counterexample target;
- `proof-graph.yaml`: mathematical claims, evidence and scoped dependencies;
- `../PLAN.md`: lane order and capacity;
- `lane-queue.yaml` and `queue/*.yaml`: executable packages and child jobs.

Use `../scripts/proof_context.py --summary`, `--job ID`, and `--node ID
--deps 1 --list-files` to retrieve only the needed context. Historical evidence
is available through the archive commit pinned in the proof graph. Do not
recreate removed registries, snapshots or generated status views.
