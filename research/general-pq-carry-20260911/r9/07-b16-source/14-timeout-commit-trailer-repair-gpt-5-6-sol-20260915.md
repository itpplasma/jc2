# R9-07 provenance repair for timeout checkpoint trailer

Status: workflow/provenance repair only; no mathematical change.

Commit `3632292893068362d07834a0bf753437d7344e3c`, which added the failed-computation checkpoint `13-one-drop-probe-timeout-gpt-5-6-sol-20260915.md`, accidentally ended its commit message with a mistyped session trailer containing `391b3T9`.

The exact repository-required trailer is:

`Claude-Session: https://claude.ai/code/session_01VfzLkUZF391YGr3T9pj2VD`

History is intentionally not amended or force-updated. This repair records the defect explicitly; all subsequent commits use the exact trailer above.

## PERSISTENCE DECISION

FOLLOW THROUGH with the already recorded quadratic-algebra sparse retry. This provenance repair changes no mathematical inference and accepts no output from the timed-out computation.
