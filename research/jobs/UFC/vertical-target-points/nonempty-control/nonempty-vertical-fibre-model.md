# Nonempty vertical vector calculation

Source: `F=(P,Q)=(x,y)` on `U=A^2`, with `dP wedge dQ=dx wedge dy`; target base is `P^1_P`. Start with `X=P^1_x x P^1_y`, where `U` is the complement of `H_x={x=infinity}` and `D_Q={y=infinity}`. The relative form `eta=d_{X/P^1_P}Q=dy` has divisor `-2 D_Q`; all vertical coefficients are zero.

Choose a finite target value `p` and blow up the boundary point `(x=p,y=infinity)`, obtaining `pi:X' -> X` and `f'=pr_x o pi`. This is an isomorphism over the same `U`, so the source polynomial pair, complete affine source, and Jacobian remain exactly the same. The complete new boundary is `H_x`, the strict transform `D'_Q`, and exceptional `V=E_p` (with `H_x` and `D'_Q` understood as strict transforms where applicable).

The relative canonical divisor formula is `K_{X'/P^1}=pi^*K_{X/P^1}+E_p`. Since `pi^*D_Q=D'_Q+E_p`,

`div(eta) = pi^*(-2D_Q)+E_p = -2D'_Q-E_p`.

Thus the complete vertical coefficient list is: over the selected finite point `p`, the boundary component `E_p` has `c=-1`; the affine-fibre closure `A'_p` has coefficient `0`; at every other finite target point, the affine-fibre closure has coefficient `0`; over target infinity, `H_x` has coefficient `0`. The Q-pole section `D'_Q` is horizontal with coefficient `-2` in `div(eta)`. There are no other vertical components. In particular the vertical vector is nonempty and is distinct from the unblown empty-vector control.

The complete special fibre is `f'^*(p)=A'_p+E_p`, with both multiplicities one, `(A'_p)^2=E_p^2=-1`, and `A'_p.E_p=1`. The Q-pole section meets `E_p` once and is disjoint from `A'_p`. Directly, `div(eta).E_p=(-2)(D'_Q.E_p)+(-1)E_p^2=-2+1=-1=2g(E_p)-2-E_p^2`; also `div(eta).A'_p=(-1)(E_p.A'_p)=-1=2g(A'_p)-2-(A'_p)^2`. These retain the horizontal pole and both fibre components in the special-fibre identity.

Quantified change: before blowup, every vertical coefficient is `0`; after blowup, the selected finite-fibre boundary vector is `(c_{E_p})=(-1)`, with all other target-point and target-infinity coefficients still `0`. The gain is one explicit source-compatible, nonempty vector and an exact incidence calculation. There is no positive sign gain: `det DF=1` remains constant, and this identity source has no marked target-polar divisor carrying the requested positive gradient-ideal order. The first falsifier of any inference from “nonempty vertical vector” to the UFC_SIGN positive sign is this model itself. It is only a compactification/model-dependence control, not a T1 realization or a sign theorem.

Residual: the special-fibre canonical identity balances the new `c=-1` against the retained horizontal Q-pole contribution and the full fibre incidence; it does not bound or force a positive marked `Gamma_A` order. No actual-source marked sign is established. Review status: author calculation only; no independent review.
