# GT checkpoint 1 -- global etale trace-pole control

Initial main: 712cac157cef9397eb4439c141eb3b1bd7db293c.
Refreshes: 0ce464e80ac210e7d4d30244b19a061a627f4cc8;
4defacbe4c22d21801b8b3bc743d58736ee9a6fe.
The last comparison changes PLAN only. Its new Fable CHART-gcd2 and
CHART-nonconstant-leading ownership is preserved; this packet works on the
direct trace producer and edits none of those files.

Result: the explicit classical Kulikov construction admits a globally
regular h with total Tr(h)=0 and Tr(h^2)=V(U+2V-1)/(6D). The full
normalizer has exactly one missing prime, a=2,f=1. Its source is everywhere
etale, affine, smooth, rational, factorial, unit-free and H1_dR=0, but has
H2_dR of dimension three and is not A2. This is an AUTHOR-PROOF control,
not an actual-plane exclusion and not an independent PASS.

Closest controls:
- RE-550ac6f1-astra: whole-plane polynomial source, but retained critical C*.
- WM-75bb5782-astra: global coframe on a localization, but nonconstant units
  and a logarithmic H1 class.
- CA-663c97d4-astra/02: reviewed dominant-pole detector and inverse endpoint.

New information: absence of an interior critical divisor plus the stated
stronger global affine/coframe conditions still does not force trace
regularity after the source has been weakened away from A2. The exact
normalizer and retained sheet are constructed, not inferred from a local
chart. This does not retire the literal whole-plane Keller argument.

Graph delta proposed (coordinator integration and review required):
A_20260922_GLOBAL_ETALE_KULIKOV_TRACE_CONTROL, AUTHOR-PROOF, consumer
A_20260921_SINGLE_MISSING_TRACE_REGULARITY. Attach the exact source boundary
and literature credit. Keep the consumer OPEN and CA_TWO_TRACE_ENDPOINT at
its existing independently reviewed status. No canonical graph edit here.

Decision: retire only the weakened-source global-coframe implication;
continue looking for a genuinely polynomial-plane compatibility. The direct
producer, lawful chart entrance, nondividing gcd>1 chart sector, and
nonconstant-leading sector are not closed by this checkpoint.

Independent review requested: reconstruct the geometry and global h,
verify a=2,f=1 and the retained factor, recompute the trace and topology,
and audit that this is not represented as a new Kulikov surface or a Keller
counterexample. No reviewer was launched or claimed by this connector.

Execution: the adjacent deterministic symbolic checker was run over QQ
and QQ(U,V), including failed-mutation checks. The saved receipt records
its exact hash and scope. Repository gate and Lean NOT RUN.
