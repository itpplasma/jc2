# Paper frontier checkpoint

9 September 2026. Input `fd6f1900c69abab43d0746c3bfc4950ad52b03a7`.
Unrestricted JC2 remains OPEN. These are producer endpoints and direct
calculations, not independently reviewed terminal proofs. The source
correction at that commit withdraws a false exclusion of the rank route;
it supplies no new rank bound.

## The required inequality

For the actual finite normalization, retain

    mu = 1 + sum_j e_j f_j + B,
    r_P = N + n_inf - nu_P - 1 >= 0.

Here `B=sum b_j(t)` and `nu_P` is excess fiber components, not the raw number
of reducible fibers. A lower bound on `nu_P` closes this identity only if it
exceeds `N+n_inf-1`, or combines with an independent restriction on `r_P`.
An unspecified bound independent of `N` is not enough.

Kaliman's target-automorphism reduction is the proposed common setup:
`(P',Q')=alpha(P,Q)` with every `P'` fiber irreducible. The algebraic adapter
is immediate: `C[P',Q']=C[P,Q]`, so the finite normalization algebra, original
open plane, `N`, and `mu` remain the same. Provided the final coordinate is
nonconstant on every boundary image, the generic-fiber identity becomes

    r_P' = N + n_inf' - 1.

Genus, infinity points, and projection degrees must be recomputed. In
particular, genus zero would close the existing argument. The other team
reports checking Kaliman's original theorem and final generic choice; this
controller's AMS primary-PDF fetch returned HTTP 403. That source check is
not claimed as independently reproduced here. Friedland's primary paper
also records the reduction's role. This checkpoint does not promote a new
unconditional rationality statement.

## Global sheet connectivity

A local boundary point has `ell=e k+b` sheets. The `k` generic inertia
cycles of length `e` use `k(e-1)` edges. Connecting all these sheets locally
would require at most another `k+b-1` edges. Since a polynomial residue map
of degree `f` has total finite ramification `f-1`, the proposed total is

    sum_j [(e_j-1)f_j+(f_j-1)] + B = mu-1-N.

A connected graph on all `mu` sheets needs at least `mu-1` edges. Thus the
actual missing producer is a proof that the global monodromy can be
generated with these counted local edges. This generation statement has
NOT been proved. Arbitrary based conjugating paths and transport at infinity
are not accounted for by the local count.

A tree of projection permutations is insufficient: Neumann and Norbury's
two full braids `sigma_2^(-2) sigma_1 sigma_2^2` and
`sigma_1^2 sigma_2 sigma_1^(-2)` have a three-strand tree of permutations but
a nonabelian complement group. Their example is explicitly nonalgebraic at
infinity. It excludes the topological tree shortcut, not the actual
polynomial Keller case. Polynomial infinity geometry remains necessary.

## Polynomial integration

Put `delta=(-P_y partial_x+P_x partial_y)/kappa` and
`nabla=(Q_y partial_x-Q_x partial_y)/kappa`. They commute, `delta Q=1`, and
`nabla P=1`. For `M=C[x,y]/delta C[x,y]`, the second derivation descends to
a connection. The two-derivation complex is the plane's de Rham complex;
using `ker delta=C[P]` shows that the induced connection on `M` is bijective.
This does not show `M=0` or finite generation over `C[P]`.

The actual slice calculation gives, for any polynomial `f`,

    A_m(f) = sum_(j=0)^m (-1)^j Q^(j+1) delta^j(f)/(j+1)!,
    delta A_m(f) = f + (-1)^m Q^(m+1) delta^(m+1)(f)/(m+1)!.

The remaining term is not known to vanish or become integrable. Multiplying
by `Q` does not define an action on `M`: if it did, the identity
`f=delta(Qf)-Q delta(f)` would already give `M=0`. Higher integration
identities do not remove this obstruction. A separate team should seek
nonlinear polynomial termination, rather than repeat the displayed sum.

## Sources and work allocation

- T. Shioda, *Some remarks on elliptic curves over function fields*,
  Astérisque 209 (1992), 99–114, equation (3.3) and remark, pp.109–110.
  [Primary PDF](https://numdam.org/item/AST_1992__209__99_0.pdf).
  Checked for the correction in `generic-fiber-mordell-weil.md`.
- S. Friedland, *Some finitely generated modules and cohomologies and the
  Jacobian conjecture*, Ann. Polon. Math. 76 (2001), 101–112, definition
  (0.4), Theorem 1 and Corollary 2, pp.102–106.
  [Primary PDF](https://www.impan.pl/shop/en/publication/transaction/download/product/85208).
  Checked: finite `C[P]` generation implies trivial monodromy; with
  irreducible fibers it gives a coordinate. Finiteness remains unproved.
- W. Neumann and P. Norbury, *The Orevkov invariant of an affine plane
  curve*, arXiv:math/0110286v1 (26 October 2001), p.19.
  [Primary PDF](https://arxiv.org/pdf/math/0110286v1).
  Checked full braid words and the explicitly nonalgebraic scope above.
- S. Kaliman, *On the Jacobian conjecture*, Proc. AMS 117 (1993), 45–51,
  [DOI](https://doi.org/10.1090/S0002-9939-1993-1106179-7).
  Primary verification reported by the other team; controller access was
  blocked. The same-ring adapter above is a direct algebraic calculation.

The global team retains coupled geometry, full braid transport, and the
current commutative-algebra producer. The other team receives
`parallel-inversion-assignment.md` for independent nonlinear inversion.
No proof-map or formal implementation changes are part of this checkpoint.
