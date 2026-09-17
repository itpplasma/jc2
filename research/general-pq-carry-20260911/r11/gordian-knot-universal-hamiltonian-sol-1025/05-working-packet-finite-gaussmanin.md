# Chunk 5: finite Gauss--Manin lattice consumer

2026-09-16. Status: OPEN / theorem-construction packet.

Current main re-fetched unchanged at `4e547206fa4cb54efb3dbe521851959da1bd8575`.

Relevant sibling refresh: `worker/r12-04-globalize-terminal-eigenfunction-20260916` now has a finite auxiliary power-cover theorem with genuine affine ramification. It explicitly concludes that a lattice stable under BOTH source derivations would not tolerate the transverse fractional valuation; a V-only lattice can. Rational globalization remains OPEN. This is compatible with, and sharper than, a one-direction Euler argument.

## CHUNK DECISION

**FOLLOW THROUGH** on the transverse Hamiltonian/Gauss--Manin connection.

## NEXT EXECUTABLE TARGET

Prove the following conditional consumer rigorously:

> For a Keller pair, if Friedland's module `M=A/D_Q A` is finitely generated over `R=C[P]`, then `M=0`, using (i) the already proved injectivity of `D_P` on M, (ii) torsion-freeness of a finite connection module over `C[P]`, and (iii) regular singularity of the ordinary Gauss--Manin connection at infinity.

Then deduce `D_Q` is surjective and reconstruct polynomial invertibility, either via a self-contained locally-nilpotent slice argument plus the centralizer theorem at its exact scope, or by an explicitly quoted classical theorem.

This is expected to reproduce a known finite-generation=>JC consumer more directly than Friedland's monodromy+Kaliman route. It is NOT expected to solve the missing finite-generation producer.

## LITERATURE INPUT TO VERIFY

- Friedland 2001: M finite over C[P] => polynomial connection matrix / trivial monodromy; plane JC equivalent to finite generation after Kaliman's reduction.
- Standard D-module theorem: ordinary algebraic Gauss--Manin systems (direct images of O) are regular holonomic, hence have regular singularities; Roucairol 2006 cites this as the standard theorem before studying exponential twists.
- Surjective divergence-zero derivation on C[x,y] is locally nilpotent (Berson--van den Essen--Maubach), or use the standard Keller-Hamiltonian equivalent if exact hypotheses are cleaner.

## FALSIFIERS

1. A nonzero finite polynomial connection with bijective connection operator but irregular infinity: `d/dP+1` (must be excluded by regularity).
2. A finite torsion connection module supported at a point (should be impossible in characteristic zero under a full connection; prove, don't assume).
3. A regular-singular connection whose horizontal solutions require a multivalued branch. Since the connection has no finite singularities and the base is A1, global monodromy there is trivial; the only possible monodromy is at infinity and must be compatible with a single puncture relation.
4. A meromorphic gauge at infinity that gives moderate growth but no polynomial horizontal section in the chosen lattice. Need prove entire + moderate growth and preserve nonzero section.

## FORBIDDEN INFERENCES

- finite generic H1 dimension => M finitely generated over C[P];
- regular singularity => zero connection;
- trivial monodromy alone => polynomial horizontal basis without growth control;
- injective connection operator => module zero without a finite regular lattice;
- finite generation as an established consequence of H9/H10.

## TERMINAL VALUE OF THIS CHUNK

A clean theorem reducing the Hamiltonian multi-chart strategy to ONE producer:

    prove M=A/D_QA is finite over C[P]

(or an equivalent finite regular marked lattice).

That producer is still expected to encode the same two-ended selector/gluing obstruction seen by H9/H10.
