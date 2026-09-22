# Round 4 addendum: affine-fibre torsion

22 September 2026. Completed Max strategy checkpoint; round 4 remains
frozen. This addendum changes the next test, not the unrestricted OPEN status.
Writing base: `547dcb7ece76cbe05a06b6e60a1ba54efa20825c`.

The [torsion dictionary](../fibre-torsion-dictionary-low/proof.md) now has
a fresh independent pass. For a nonsingular polynomial u with geometrically
integral generic fibre and `ker(delta:S->S)=C[u]`, put
`H=S/delta(S)`, where `delta=Jac(u,-)`. If the ORIGINAL smooth affine
fibre `u=c` has `r_c` connected components, then

    H[u-c] is canonically isomorphic to C^(r_c)/C,
    (component constants represented by h) |-> [delta(h)/(u-c)].

Thus H is torsion-free exactly when every affine fibre is connected.
Connectedness of the complete normalizer fibre does not supply this
condition. A connection alone also does not imply torsion-freeness:
`C(u)/C[u]` with differentiation is the elementary countercontrol.
The finite stable-module consumer uses finite generation to remove torsion;
that argument cannot be applied to the whole H without its hypothesis.

The reviewed original-plane control `u=x+x²y` makes the failure explicit.
Its complete logarithmic lattice is `C[u] x`, with constant generic residue.
Nevertheless its canonical connection satisfies
`nabla[x]=-[1]`, where `[1]` is nonzero u-torsion, and successive derivatives
give classes of arbitrarily large torsion order. The generic class of x is
horizontal. This source has a rational primitive but lacks a polynomial mate
and the source-unit ideal; its lattice ideal is `(x)`.

For an actual genus-zero Keller source, reviewed constant residues do imply
`nabla[U_D]=0` AFTER localization. With `T=ker(H->H tensor_B C(u))`, the
remaining obstruction is therefore the C-linear jump

    J: U_D -> T/nabla(T),   a |-> nabla[a] mod nabla(T).

As an author-level observation, J is injective: a vanishing jump would let
one subtract torsion to obtain a horizontal class in H; the reviewed
polynomial-Poincare kernel calculation then contradicts generic logarithmic
nonexactness. This is C-linearity, not B-linearity, and it does not eliminate
the jumps.

There is no demonstrated new producer in counting these jumps. Normalized
genus-zero logarithmic functions factor through vertical fibre components
in the factorial source. Their jumps record those component multiplicities.
This author-level comparison recovers the old vertical-divisor information;
no additional rank inequality or source exclusion is promoted from it.

The torsion author and reviewer are finished. No further genus-zero worker
is queued until a new original-source property constrains the actual jump
geometry. `connection_lattice_producer_max` retains first proof priority:
control compact-period denominators and the global localization kernel using
the polynomial primitive and full source-unit lattice together. The next
periodic strategy checkpoint is triggered by its substantive producer result
or exact obstruction, rather than by another generic-rank calculation.
