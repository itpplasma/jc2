# Fresh Luna review of the g1 source-adapter control

20 September 2026. **PASS WITH SCOPE.**

Review is frozen at `main@380a92c457190a6b08a0f36ccf1ef3c839847c0f`.
The reviewed source note is
`06-astra-g1-source-adapter.md`, SHA-256
`980c2b3423b19f34088eec7565210e0d13b8e75ee1597427fc920e0707a7c3af`.
`origin/main` advanced afterward to `f04d0a28`; this review remains pinned
to the earlier note and does not certify later work.

## Replayed mathematics

- The definitions of `H`, `K`, `T`, the displayed valuations, the volume
  exponent, and the irreducible curve `R:K=0` are consistent. Its
  normalization is `C*`; the only source singularities are the two ordinary
  nodes `(i,0)` and `(-i,0)`, paired by `z` and `-z` with `z^4=-1`.
- The repaired `b(H)` and `c(H)` give an exact polynomial remainder
  `J(P_lambda,Q_lambda)-1 = 0 mod K`, including the node values. The
  polynomial `R0` and the companion primitive identity replay on the
  normalization.
- In the root chart, `P_lambda|_{z=0}=4 lambda w^2` and `Q_lambda` is `z`
  times a unit, so the completed local fibre has length two. The substituted
  degrees are `22` and `64`; the zero `z^21` coefficient and nonzero
  `z^3` coefficient force generic horizontal degree `n=1`, while the
  central degree is `n0=1`.
- The full Jacobian satisfies `J(P_lambda,Q_lambda)(0,0)=0`; on the
  auxiliary axis its leading term is `(216 lambda/5)w`, giving valuation
  `-3` at the selected boundary. The pair is therefore not Keller.

## Scope and controls

The note is a useful same-source control for normalized curve primitives,
first normal-order data, source collisions and a finite escaping end. It
does **not** supply a full quasi-finite map, the actual retained-prime ideal,
the complete multibranch nonproper record, or a polynomial Keller pair.
The localized, cusp, cyclic-node, shadow, boundary-unit and automorphism
controls are used only at their stated scopes. No trace-regularity or
completion-descent conclusion is inferred.

The exact first unsupported implication remains:

> The actual retained ideal and all other boundary records force an
> incompatibility with the whole-source equation `J=1` in the remaining
> nonmonic `g=n=1` class.

Finite follow-up checks are exact division by `K`, replay of both primitive
identities and node pairs, expansion/degree/local-fibre verification, and
optional quasi-finiteness analysis. The latter must not be promoted without
an actual global record.

This review certifies only the displayed algebra and its scope; it does not
promote the author note in the canonical proof graph or close JC2.
