# Independent Luna Low review — Q4 marked quotient and source consumer

## Freeze

- Base commit: `f7189dd71842ae24c41d488acf0598599ed95c19` (matches `HEAD`).
- Author inputs and dependencies were checked against `freeze.json`; every listed SHA-256 matched, including `proof.md`, all cited proofs/reviews, and `candidate.patch` (`375155796a226ccf7519c50de19e9b9fad1c274063a1e50d0d2a9977ea5d4962`). The proof hash is `25af9e9304dbb47861ae3cb06ebd3d0ab26b910c49b0d711449a81b20000c7a4`.
- The working tree had unrelated untracked research packets before this review. I did not change author files or authoritative docs.

## Verdicts

**Marked quotient: PASS-WITH-SCOPE.** For each of the eleven roots `alpha` of the reviewed Q4 polynomial, and a sufficiently small disk `A` containing no other bad parameter, the full affine complement group has the asserted quotient presentation

`G_a = G_alpha / <<[r,s]>>` for `a in A minus E`, in the stated common marked `F4` frame. I found no invalid bridge among the discriminant accounting, disk choice, external braid transport, spectator isolation, local node/tacnode relations, quotient direction, or treatment of infinity.

**Original Keller source consumer: PASS-WITH-SCOPE.** Conditional on the actual complete nonproper divisor being this `C_alpha`, commuting actual branch meridians force the source monodromy image to be cyclic; the transfer argument then forces degree one, contradicting a counterexample. This is a new abelian-image adapter, not the older theorem whose premise is an abelian complement group. It does not establish that a Q4 member is realized by a Keller source.

## Quotient reconstruction

The bb5 discriminant is monic in `y` and has the reviewed form

`u (x+3)(x^2-3x+9)^3 f10(a,x)^2`.

At each Q4 embedding the exact source-filter certificate gives `f10(alpha,x)=(x-x0)^2 f8`, with `f8` squarefree of degree eight and all listed roots separated from the fold and cusp values. Thus there are exactly twelve distinct finite discriminant abscissae at `alpha`: the tacnode coordinate, eight nodes, two cusps, and the fold. At nearby regular `a`, the double `f10` root splits into two simple roots in `D0`; the eight other `f10` roots remain individually in their own disks. Nonvanishing of the leading coefficient and the full degree-ten root count exclude roots escaping to infinity or appearing outside these disks. Since the exceptional parameter set is finite, a disk about each `alpha` can exclude every other point of `E`.

The external skeleton is fixed and avoids every discriminant point for every parameter in `A`. On `A x K`, the four-root configuration is continuous; boundedness on this compact set permits one fixed fibre basepoint `Y`. Parameter transport at the common abscissa `b` identifies the fibre groups. For each external lasso, its homotopy over the parameter path identifies its braid after precisely this common basepoint transport. It therefore preserves the entire based braid and its Artin relation subgroup, including any entanglement in the outer stem. This proves identity of all eleven external relation subgroups, not merely their exponent sums or conjugacy classes.

Because `p` is unramified on the chosen `D0`, its four roots give analytic graph branches there. The two spectator graph values and their differences from the colliding pair stay in disjoint vertical disks throughout `A x D0`; hence every internal braid lies in this same embedded `B2` and there is no spectator winding. The exact contact order two at `alpha` gives winding number two for the labelled difference and hence boundary braid `sigma^4`. At nearby parameters its two simple zeros give two ordinary nodes, each with braid `sigma^2`. The internal stems may differ by `B2` transport, but `sigma^2` is central in `B2`, so both based node relators are the same after the one outer connector.

With the stated Artin convention, `sigma^2` conjugates `r,s` by `c=rs`; its fixed subgroup relations have normal closure `<<[r,s]>>`. The `sigma^4` fixed relations are equivalent to `(rs)^2=(sr)^2`, or equivalently to `c^2` centralizing `r,s`; they are contained in `<<[r,s]>>`. The common connector applies one automorphism to both relation sets, preserving containment. Thus, in the same `F4`, the tacnode presentation has `N_ext N_tac`, while the two node presentation has `N_ext N_com`, proving the quotient in the claimed direction. The quotient map is surjective and is the identity on the common generators, so any representation killing `[r,s]` factors with exactly the same image.

The affine monic Zariski–van Kampen presentation uses all finite base lassos. It has no residual base stable letter once these lassos are filled, and no projective relation at infinity is added. Monicity excludes vertical components/asymptotes. Therefore the argument introduces no untracked infinity relation. The isolated-tacnode degree-nine control is consistent: it lacks `N_ext`, and the author explicitly does not claim `G_alpha` itself is cyclic.

## Actual-source consumer reconstruction

The reviewed branch-separation input applies to the two smooth analytic branches at the actual tacnode: in their common local frame, the branch factors have disjoint sheet supports and commute. Choosing that common local connector for `r,s` is compatible with the fixed outer connector above; the internal braid calculation is invariant under the available `B2` stem changes. Thus the original monodromy representation `rho:G_alpha -> S_mu` kills `[r,s]` and factors through `G_a=Z`; its image is cyclic (in particular abelian).

For `U=A2 minus F^{-1}(C_alpha)` and `V=A2 minus C_alpha`, the original Keller map restricts to a connected finite etale cover of degree `mu`. The groups `H1(U,Z)` and `H1(V,Z)` are freely generated by irreducible-component meridians. Etaleness at affine points sends each source meridian to the positive meridian of the target component it dominates. Transfer satisfies `F_* tr = mu id`; as the target meridians form a basis, every target component must have at least one affine source component above it. Hence every positive target meridian has a fixed sheet in the transitive action.

A transitive abelian permutation image acts freely: if one element fixes one sheet, commutativity makes it fix every translate of that sheet, hence every sheet. Therefore each target meridian acts trivially. Target meridians normally generate the full affine complement group, so the whole monodromy is trivial; transitivity then gives `mu=1`. This reconstructs the older reviewed transfer consumer with the logically sufficient hypothesis “abelian image,” and does not silently assume that `G_alpha` itself is abelian. The composition uses the same original Keller source and does not treat the nearby curve as a new Keller image.

## Scope

The quotient theorem is a statement about the specified Q4 family and its full affine complement presentations near each Q4 root. The source exclusion is conditional on actual realization as the complete irreducible nonproper divisor with the cited actual-source hypotheses. No Q4 source realization, broader R6 class coverage, or unrestricted JC2 conclusion follows.
