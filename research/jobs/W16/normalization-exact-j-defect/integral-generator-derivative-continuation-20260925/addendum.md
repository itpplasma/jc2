# Continuation: codimension-one ramification step

This continuation repairs one proof bridge in the frozen author packet
`../integral-generator-20260925/result.md`. It leaves that packet verbatim and
leaves its mathematical conclusion unchanged: for a generic primitive
integral element, at least one exact-J derivative has a pole at some actual
missing height-one prime, with the numerator-versus-denominator valuation
identity retained. This is a compatible ramification defect, not a W16
contradiction.

## Replacement argument for existence of a ramification divisor

Let `pi:Y=Spec(A)->A^2_C` be the finite dominant normalization map in the
finitely generated field extension `L/K_0`, with degree `d>1`. Suppose there
were no ramification at any height-one prime of `Y`. A normal surface is
regular away from finitely many closed points. Remove from the target the
images of those points. Also remove the images of the non-étale locus that
remains; this is a closed set, and it has no codimension-one component under
the supposition, so it is a finite set. Call the union `Z` and put
`U=A^2_C\\Z`.

Over `U`, the source `Y_U` is regular. The restricted finite morphism
`Y_U->U` is flat: locally, its source is Cohen--Macaulay, its target is
regular, and both have dimension two, so the finite-module form of miracle
flatness applies. By construction it is unramified, hence finite étale. The
open complex surface `U=C^2\\Z` is simply connected (deleting finitely many
points from real four-dimensional space does not change its fundamental
group). The integral scheme `Y_U` is connected. Therefore this finite étale
cover has degree one, contradicting `d>1`. Thus some height-one prime of
`Y` is ramified over a target height-one prime.

The Keller source open `X=Spec(S)` is étale over `Spec(R)` because
`J(P,Q)=kappa!=0`. Hence the ramified height-one prime cannot lie in `X`; it
is one of the actual missing boundary primes. The remainder of the local
transversality and generic-coefficient argument in the frozen packet applies
unchanged.

This argument uses only the actual finite normalization and its actual
boundary. The common Kummer normalization remains context for chart coverage;
it is not used as the field of the integral generator.

## Scope

The continuation does not assert stability of `A` under either derivation,
`A=S`, or an impossible finite stable module containing the retained
reciprocal. It supplies no contradiction from the ramification defect alone.
