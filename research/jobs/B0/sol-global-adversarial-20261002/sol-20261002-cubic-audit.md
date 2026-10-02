# Cubic extension audit and multiplicative-lattice boundary

Independent adversarial reconstruction, not a Keller counterexample. Base d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa; full tracked HEAD patch fa21f772b41c87bb15d3643193397d8190f1b8d7fa83fb3ba06130df3af46825. Review input: sol-global-dmodule-20261002/worker2.md section 4, exact hash recorded in handoff.

Let R=C[t,w], B=C[z,w], t=z^3-3z. B is free rank three over R. Its generic trace-zero subspace has basis z,z^2-2. The discriminant is proportional to 4-t^2. At t=2 the double root is z=-1 and the retained simple root z=2; at t=-2 the double root is z=1 and the retained simple root z=-2. Local meridians are transpositions. The polynomial cover is connected and its two transpositions generate transitive S3, giving the standard irreducible rank-two trace-zero representation.

There are THREE different carriers:

1. B, a finite polynomial algebra, with trace-zero finite R-submodule B_0. Neither is preserved by lifted D_t: D_t z=1/(3z^2-3).
2. B[(t^2-4)^-1] and its trace-zero part: the connection on the punctured base. Its global de Rham cohomology is not zero (rank-two local system on the line minus two points has Euler characteristic -2 and no invariants, so H^1 has dimension two).
3. The reduced middle-extension D-module M inside the trace-zero generic field module. This is torsion-free but not finite over R, and its whole-space de Rham cohomology vanishes.

For carrier 3, reconstruct via the proper finite map: finite fibres have no higher sheaf cohomology, so cohomology of its direct-image constant sheaf on the target equals H^*(C^2,C)=C in degree zero. The constant-sheaf summand splits by trace divided by three; its complement therefore has zero cohomology in every degree. Locally at a branch divisor, the invariant sheet sectors extend as constant connections and the one anti-invariant sector extends as the noninteger Kummer connection. No point-supported summand occurs: the finite pushforward of the smooth curve's shifted constant sheaf is its intermediate extension. Tensor with the unaffected w-line gives the stated surface control. The local O summands and localized noninteger Kummer summand are O-torsion-free. Thus fixed meridian sectors, finite monodromy, torsion-freeness and whole-space acyclicity really coexist; the finite polynomial algebra is not this D-module carrier.

## New synthesis: the missing multiplicative finite lattice

A sufficient exact source producer is a finite R-subalgebra C of L with Frac(C)=L, containing R, preserved by both lifted commuting partial derivatives. Finiteness alone is not claimed from D-module generation or from generic finite monodromy.

Why this would be decisive: a finite module carrying an integrable connection over the smooth characteristic-zero base is locally free. Analytic parallel transport over simply connected C^2 trivializes this bundle. The Leibniz rule makes its algebra multiplication horizontal, so every fibre is the same finite-dimensional C-algebra. Generic reducedness (C is a domain inside L) then makes every fibre reduced, hence C^mu. Its analytic spectrum splits as mu disjoint copies of C^2. A domain has connected spectrum, forcing mu=1. Equivalently this finite algebra is finite etale. This is a conditional consumer, not a construction of C.

The cubic B fails exactly derivative stability, while its D-module extension satisfies stability only after losing finite multiplicative algebra structure. The punctured Kummer control fails whole-source saturation. These are separate controls and cannot be combined into a synthetic actual Keller source. The actual source S is multiplicative and derivative-stable, but its R-finiteness is the missing producer. Replacing it by an assumed finite invariant multiplicative lattice would hide the same obligation.
