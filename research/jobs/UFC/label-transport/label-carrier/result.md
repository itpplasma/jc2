# Normalized branch carrier and component incidence

26 September 2026. **NARROWING: branch points have a common carrier; affine component transport remains blocked.**

## Setup and scope

Fix the common smooth projective model `f:X -> P1_P` used for the complete relative-canonical identity, and a horizontal irreducible divisor `D0` on that model. Let `nu:D0_tilde -> D0` be its normalization. Since `D0` is projective and horizontal, `g=f o nu:D0_tilde -> P1_P` is finite and surjective. The normalized branch labels over a parameter `p` are the points `b` of `g^{-1}(p)`, with multiplicity recorded by the ramification index of `g` at `b`. This defines labels on one common compactification; it does not depend on choosing an irreducible component of an individual fibre.

For every fibre component `C` of `f^{-1}(p)`, retain the incidence relation

    I_p = { (b,C) : b in g^{-1}(p), nu(b) in C }.

Do not replace this relation by a function from branch labels to components. If `nu(b)` is a point where fibre components meet, the same normalized branch point is incident to each such component. The label `b` itself remains unique, while its component incidence need not be.

## What survives a split

The persistent datum is the point `b` on the fixed curve `D0_tilde` (and its ramification index over `p`), not a component name transported from a nearby fibre. At a split fibre the components are distinct irreducible curves in `f^{-1}(p)`; `I_p` records each incidence separately. Thus the construction never reuses one exclusive component label for two components. It also supplies no canonical matching between components on opposite sides of the exceptional value. Such a matching would require extra local or global transport data.

When an incidence point lies in the original affine source, the Keller condition makes the affine `P`-fibre smooth, with pairwise disjoint irreducible components. It is then on exactly one affine component. But this uniqueness applies only after proving that the marked point is affine. A point on `D0` at infinity, or a vertical-only branch, is not an affine point; the incidence relation does not transfer either into an affine point of a chosen component. The construction therefore respects, but does not fill, the source-transfer gap identified by the affine-fibre packets.

## Disposition

This gives a common normalized carrier and a no-reuse incidence convention on the fixed model. It narrows the requested transport: branch-point identity persists, but affine-component identity across a split does not follow. The four input packets prove smoothness, disjointness, and unramifiedness on affine fibres, and rule out higher affine contact; they do not prove that a normalized `D0` branch is affine or that it lies on a uniquely selected affine component. No pointwise `UFC_SIGN` bound follows. In the sign architecture, `T1` (`q_E <= M_E` and its symmetric inequality) remains separate from `T2`; this incidence construction proves neither. Likewise the `rho=1` chart control excludes only an unconditional `rho>=2` claim and does not settle the positive-gap/G10b route to `T1`.

This is scoped to the fixed model and its complete incidence data. It does not assert model-independent raw excess invariance, a cross-fibre component matching, a source sign theorem, or a `T2`/JC2 conclusion.

## Provenance

Dispatched base: `8f80d6be36f361b5f86190bea776a5c936a6eca6`. The assigned affine-component, two-fibre, finite-source-unit, and nonlinear-certificate packets and UFC_SIGN path sections A-B were read from this checkout. No shared graph, queue, plan, rule, or other capsule was changed. The exact uncommitted patch digest is recorded in `freeze.json`.

## Cross-fibre carrier test: Stein factorization is too coarse

There is a natural proper carrier on the fixed projective model: take the Stein factorization

    X --h--> B --pi--> P1_P,

where `B` is a normal projective curve, `pi` is finite, and `h` has connected fibres. The map `h o nu` transports each normalized `D0` branch to a connected-fibre label in `B`; over an unramified point of `pi` these labels continue locally, and monodromy only permutes the sheets. At a ramification value, the finite map `pi` records the specialization of those connected-fibre labels. This is a genuine cross-fibre carrier for connected components of complete fibres.

It does not give the requested affine irreducible-component transport. A connected special fibre may be reducible, with distinct irreducible components joined at boundary points. Its single `B` label then groups those components, while the affine pieces can be disjoint after the boundary is removed. Conversely, `h o nu` records where a boundary branch lies in that connected fibre, not that the branch point belongs to the affine source. Thus Stein labels cannot distinguish affine components across a boundary split, and the extra incidence relation `I_p` remains necessary. No uniqueness or bijection from `B` labels to affine fibre components follows.

**Disposition of the test:** the proper connected-fibre carrier exists, but is strictly coarser than a carrier of affine irreducible components and branch-to-affine-point assignments. Obtaining the latter requires additional source data controlling how each affine component closes in `X` and how the marked branch lands relative to the affine open source at every exceptional value. The current inputs do not supply that data. This is a precise block, not a counterexample to a stronger theorem about actual Keller pairs.
