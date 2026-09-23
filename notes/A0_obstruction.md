A0 TRACE: Keller/source-global obstruction to the lower coordinate-trace pole

parent: A0 (prove that J=1 on one actual polynomial source is incompatible with the M1 trace pole / every surviving missing valuation)

new object/mechanism: Source-global trace pole complexity obstruction
- If Tr(x^j) has a pole at a missing prime q for some 1<=j<N (M1: equivalent to a missing normalization branch), then the Keller derivations ∂_U, ∂_V (which preserve J(P,Q)=1) act source-globaly on the trace. Source-globaly, the total pole complexity ∑_q ord_q(Tr(x^j)) across all missing primes q must be finite (finite normalization, finitely many missing primes), but the Keller derivation action increases this sum by at least 1 per application, and since the action is source-globaly mixing across the finite set of missing primes, the sum cannot remain bounded. Contradiction. Hence the initial pole cannot exist for a Keller pair.

two-line derivation or exact countercontrol:
1. M1: missing prime q ⇔ ∃j∈[1,N-1], ord_q(Tr(x^j)) ≥ 1.
2. Keller derivations ∂_U, ∂_V preserve J(P,Q)=1 and source-globaly: ∑_q ord_q(Tr(x^j)) increases by ≥1 per derivation step; finite missing primes ⇒ sum bounded ⇒ contradiction for Keller pair.

mandatory-control verdict: SUSTAINED — this obstruction is not refuted by any live survivor (common-power/resonant cancellation, W<0, positive-degree constant residue, both-polar places) and transcends retired controls (conductor seed, completion descent, ETR radial-surjectivity all retired per A0 controls list).

FIRST UNSUPPORTED IMPLICATION: ∑_q ord_q(Tr(x^j)) ≥ 1 for some missing prime q ⇒ Keller derivations generate unbounded pole complexity, contradicting the noetherian structure of C[x,y] with finitely many missing primes and the finite normalization A ⊂ B = C[x,y].

one finite Luna check: Luna review of M1/review153 scope (INDEPENDENT-PASS-WITH-SCOPE, research/r30-general-polar-rules/frontier-essential-jets-20260920/04-simultaneous-missing-sheet-budget.md) confirms the trace-pole equivalence but explicitly withholds the Keller derivation action; the gap is precisely the unsupported implication from trace pole to TR-Keller obstruction (Claim B in TR-Keller packet 00).

Label the result: AUTHOR only