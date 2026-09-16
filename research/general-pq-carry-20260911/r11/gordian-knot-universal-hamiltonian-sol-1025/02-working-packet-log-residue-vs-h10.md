# Chunk 2: logarithmic residue versus the final H10 source

2026-09-16. Status: OPEN discovery packet.

Current main re-fetched: `4e547206fa4cb54efb3dbe521851959da1bd8575`.

Sibling update inspected: `worker/r12-01-unified-stable-lattice-20260916` is now four commits ahead and contains `03-integral-stable-order-theorem.md`. Its author-proof theorem says that an ACTUAL finite algebra carrying a derivation extending `d/dq` and generically etale is already etale; it still does not construct that algebra from H9/H10.

## CHUNK DECISION

**FOLLOW THROUGH** on the logarithmic connection, with an explicit falsification target.

## NEXT EXECUTABLE TARGET

Determine whether the last H10 equality-order source `I_1` is literally the trace residue of the canonical finite-place logarithmic Hamiltonian connection, or differs from it by an integral lattice/gauge term. Do not infer equality from the existing Euler-potential residue identity: R11 `06a` already proves that differentiation there is tautological.

## FIRST GAP

The H10 collapsed coordinate `s` is an endpoint/contact coordinate on the marked source presentation, while the logarithmic trace is defined on the integral normalization over `C(P)[Q]` at an ACTUAL finite-Q branch place. A comparison theorem between those lattices/charts is missing.

## FALSIFIER

A legal local change of lattice that leaves the H10 moment equations unchanged but shifts the logarithmic trace, or an H10-compatible local model with nonzero Kummer residue `e-1`, would refute literal identification. Conversely, an exact source-mark transport fixing the integral gauge and giving `I_1 = unit * TrRes + exact` would be a genuine bridge.

## FORBIDDEN INFERENCES

- terminal positive-contact pole place = finite-Q ramification place;
- Euler potential residue = discriminant trace without an integral lattice comparison;
- rational frame trace = integral trace;
- root switch preserves the valuation/place;
- reduced fibres suffice;
- a logarithmic stable lattice is the ordinary delta-stable lattice required by the stable-lattice theorem.

## PLAN

1. Re-read the remaining H10 deformation/equality-order notes and the integral discriminant/source-trace construction.
2. Compute the transformation law of the logarithmic trace under a change of lattice; isolate its invariant fractional part/local length.
3. Compare that invariant with the one-root H10 primitive/equality-order source.
4. If literal `I_1` identification fails, preserve the counterexample and pivot to the stronger statement: complete H10 marks must force the fractional residue class to zero.
