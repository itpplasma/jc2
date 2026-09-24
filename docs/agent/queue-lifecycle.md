# Package lifecycle

The lead owns one package; the controller owns transitions between IDs.
Freeze a result, obtain fresh independent review, then return one disposition:
PROVED (checkpoint only), REFUTED/NO-GO (exact implication only), NARROWED
(genuine information removed), or BLOCKED (exact attempts and missing input).
Keep the same ID when narrowing. Consume a new result across affected routes;
do not count a closed local example as closure of its universal parent.

The controller updates the node in `docs/proof-graph.yaml` and allocation IDs
in `PLAN.md`. Status, scope and next test are not copied into PLAN. Refill after
an explicit user command, fewer than three genuinely runnable packages without
useful reserve, two escalated packages, or a full reviewed wave that changes no
mathematical obligation. Queue count alone is neither a stall nor a success.
A theorem lead reports refill conditions upward rather than pivoting silently.

Run `proof_context.py --ready --summary` and `--parallel` before dispatch.
Three to five active roots is a useful capacity target, not a reason to invent
work. Record start gates explicitly. Shared evidence is not a serial dependency.
After two materially distinct failed attempts including repair, escalate the
precise residual; do not infer failure from elapsed time or one negative scan.
At handoff include sharpness and wall assessment from blocker-sharpness.md.
