# Frontier entry point

This page is a pointer, not a duplicated status tree. Read the root `AGENTS.md`
and `PLAN.md`, then query the live proof graph and lane queue:

- `python3 scripts/proof_context.py --summary` for the current work map;
- `--frontier` or `--critical-paths` for mathematical dependencies;
- `--job LANE/PACKAGE/JOB` for one executable capsule;
- `--node NODE_ID --deps 1 --list-files` for the evidence behind one claim.

The proof graph owns claim status; `PLAN.md` owns lane allocation; `lane-queue.yaml`
and `queue/*.yaml` own jobs. Use the archive commit pinned in the graph for old
evidence instead of recreating removed registries or generated views.
