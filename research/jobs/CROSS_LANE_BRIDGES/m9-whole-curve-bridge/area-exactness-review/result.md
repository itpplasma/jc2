# Area exactness review: next-test disposition

Frozen against base `cad573c12911ab688aa21afc9cea734e9539237a`. This is a fresh, scoped resolution of the capsule's `next_test`, not a new source profile or an m9 exclusion.

## Decision

No source-forced nonexact profile of `x dy` can survive the universal same-source primitive under L3's hypotheses. For every actual normalized component of the stated Keller source, `x dy` is exact in that component's own function field. Thus the M9-AREA contradiction mechanism is unavailable for this source class as formulated. This does not show that any hypothetical curve profile is source-realizable, nor does exactness prove or disprove existence of the source. Keep M9-INCIDENCE and M9-ENDPOINT as distinct alternatives.

## Same-source primitive

Put `kappa=J(P,Q) != 0` and `theta=P dQ-kappa*x dy`. In coordinates, `theta=A dx+B dy` with `A=P Q_x` and `B=P Q_y-kappa*x`. Then

`B_x-A_y = J(P,Q)-kappa = 0`.

A closed polynomial one-form on `A^2_C` has a polynomial primitive `K`: integrate `A` in `x`; closedness makes the residual `dy` coefficient independent of `x`, so it can then be integrated in `y`. This `K` is built from the same original `P,Q`.

On each normalized component in the L2 setup, the map to the nodal-target normalization has `P=z^2`, `Q=z^3+z`. Hence

`P dQ = (3z^4+z^2) dz = d(3z^5/5+z^3/3)`.

Pulling `theta=dK` and this identity to the component gives

`x dy = d f`,  `f=(3z^5/5+z^3/3-K(x,y))/kappa`.

The same polynomial `K` and source coordinates `x,y` occur on every component. This is rational exactness in the actual component field, not an inference from residues or from a separately chosen curve control.

## Complete-pole test and scope

Let `Cbar` be the smooth projective completion of one normalized component and `omega=x dy`. On its affine normalization, `x,y` are regular, so `omega` has no affine poles. Its possible poles on `Cbar` lie among **all** omitted points: retain every omitted end over finite `z` and every point over `z=infinity`; do not discard points based on a chosen chart or branch. For each such point `p`, inspect `ord_p(omega)` and set

`D_omega = sum_p max(-ord_p(omega)-1,0) p`,

where the sum can equivalently range over every point of `Cbar` (non-poles contribute zero). In characteristic zero, a pole of a rational primitive of order `n` differentiates to a pole of order exactly `n+1`. Therefore for this exact `omega=df`, `f` has no poles away from poles of `omega`, and its order at a pole of order `m` of `omega` is at most `m-1`. Thus `f` belongs to `L(D_omega)` and `omega` belongs to `d L(D_omega)`. Exactness also forces every residue to vanish, including at the retained finite and infinite boundary places.

No component equations or local uniformizers are specified here, so individual boundary points, their exact orders, a complete Riemann–Roch basis, and a profile-specific matrix certificate cannot be listed. They are unnecessary to decide this next test: the same-source primitive universally supplies membership. The result blocks only an argument that an actual component must have nonexact `x dy`; it does not rule out actual components, and it does not establish the source hypotheses for arbitrary curve controls such as `x=z, y=1/z`.

## Evidence

- Capsule contract and next test: `docs/queue/cross-lane-bridges.yaml`, `area-exactness-review`.
- L3: `research/coord-20260926/cross-lane-bridges/lemmas.md`.
- Complete pole-bounded exactness lemma C1: `research/coord-20260926/connector-global-bridges/architecture-fallbacks.md`.
- m9 mechanism scope: `research/coord-20260926/proof-paths/geometry-path.md`, section B.
