# Pole-local resonance follow-through

10 September 2026. Input main e08e5e439ae4824d80506a1589e10c4dda49992e. The task was to use the full nonzero scalar Jacobian equation at a hypothetical resonance pole. No independent review or unrestricted JC2 proof is claimed.

## Results and their exact scope

[boundary-and-ramification.md](boundary-and-ramification.md) extends the nonintegral-ratio boundary argument to all component powers, removing gcd(p,q)=1 on that side. A suitable orientation supplies a pure leading row for every primitive unbalanced two-line pair. This closes the separate normalization-coverage obligation in the preceding dashboard, conditional on its existing two-line and rectangle reductions. The integer-ratio opposite side is not silently promoted.

The same note derives the actual ramified chain rule, all surviving Magnus constants, their forced cyclic characters, the exact scalar tail, and the complete pole-coefficient recurrence. Its final section proves that regularity of the relative-finiteness base parameters would contradict the original unit Jacobian even after ramification. It does NOT establish that regularity.

[cover-control.md](cover-control.md) gives a full family of exact unit-Jacobian pairs for the extended base derivation on a ramified cover. They retain normalization poles and fail descent to the original polynomial ring. Thus scalar nonvanishing plus polynomiality on a cover is insufficient. This is a countercontrol to that inference, not a plane Keller counterexample.

Run `python check.py` with SymPy. Two fresh processes produced identical [evidence.json](evidence.json): 1253 assertions, including an identity with a symbolic parameter proving the entire normalized control family. The checker Git blob is 6da4e20a7f0aba37115ce86841e13046d41e8101. These are self-checks, not independent review or a finite search proving JC2. No cluster work, Lean build, or external code reuse is claimed.

## Remaining terminal obligation

Use the complete original polynomial-support conditions, the fixed cyclic descent characters, and every resonant/mixed equation to force regularity or an admissible degree-decreasing polynomial transformation, uniformly in all degrees. The first scalar row has nonzero multiplier p*(beta-alpha); it does not yield an immediate contradiction. The all-degree inverse-residual radical identity remains unproved.
