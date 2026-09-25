# Research tooling

Public interface:

```text
python3 scripts/proof_context.py status
python3 scripts/proof_context.py dispatch [--runtime PATH]
python3 scripts/proof_context.py job JOB_ID
```

Dispatch is read-only and fixed to 7 leads x 7 workers. Each lead receives one
proof consumer and seven coherent workers, anchored in one package when
possible. The only manual scheduling input is the 0-5 consumer leverage prior in
`docs/lane-queue.yaml`; all other allocation is automatic. No lane order,
per-lane quota, probability or job priority exists.

The mathematical query engine in `_proof_context_graph.py` is controller
implementation detail.

`python3 scripts/gate.py` remains the push gate for graph/evidence/checker
validation. Exact computations support only their stated scope; finite checks
are never universal proof certificates.
