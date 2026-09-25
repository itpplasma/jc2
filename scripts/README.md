# Research tooling

## Worker interface

The public research interface is intentionally small:

```text
python3 scripts/proof_context.py status
python3 scripts/proof_context.py dispatch [--runtime PATH]
python3 scripts/proof_context.py job JOB_ID
```

`dispatch` is read-only. It ranks all runnable capsules globally by derived JC2
marginal gain and applies diminishing-return penalties after each proposed slot.
It does not launch agents and stores no manual priority or success probability.
The mathematical query engine lives in `_proof_context_graph.py` as controller
implementation detail, not a worker-facing menu.

## Push gate

`python3 scripts/gate.py` validates the graph/evidence and reruns changed frozen
checks. Use the default incremental mode for normal pushes, `--fast` for the
short subset, and `--all` only when a complete replay is needed. `--freeze`
records hashes and provenance only for checks that actually ran and passed.
Exact computations support only their stated scope; finite checks are never a
universal proof certificate.
