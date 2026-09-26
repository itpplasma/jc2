# Independent audit of the same-factor exact-J divisor ledger

26 September 2026. **NARROWING; NO DEGREE BOUND OR SOURCE EXCLUSION.** This audit checks the continuation at `continuation-luna-20260926/result.md`, using the same actual m=9 pair and one actual irreducible factor at a time. It does not treat the imported scalar family as a Keller source.

## Exact-J identities

Let $F=Q^2-P(P+1)^2=hC$, with $h$ an actual irreducible factor and $C$ its full cofactor. Exact-J squarefreeness makes $C|_{\widetilde H}$ nonzero. On the normalization of $h=0$, set $z=Q/(P+1)$ in the function field. The target equation gives $z^2=P$, $Q=z^3+z$; $z$ is regular over the affine curve because it is integral, satisfying $T^2-P=0$.

Differentiating the same factorization and restricting to (h=0) gives
\[
CJ(P,h)=J(P,F)=2\kappa Q=2\kappa z(z^2+1),
\qquad
CJ(Q,h)=J(Q,F)=\kappa(P+1)(3P+1)
=\kappa(z^2+1)(3z^2+1).
\]
The signs agree with $J(A,B)=A_xB_y-A_yB_x$. Each identity uses the same $P,Q,h,C$; neither side is assembled from separate scalar controls. The two products and both gradient restrictions are nonzero rational functions on this normalization.

## Finite places and infinity

Taking divisors gives precisely the two pullbacks in the continuation. For a finite point (p), write (e_p) for the local degree of (z), (c_p=\operatorname{ord}_p C), and (j_{P,p},j_{Q,p}) for the gradient orders. All are nonnegative since these are restrictions of affine polynomials and (z) is finite there. The four target root divisors are reduced, so their pullbacks have order (e_p). The resulting full profile is:

| (z(p)) | (c_p) | (j_{P,p}) | (j_{Q,p}) |
|---|---:|---:|---:|
| (0) | (0) | (e_p) | (0) |
| (i,-i) | any (0\le c_p\le e_p) | (e_p-c_p) | (e_p-c_p) |
| (i/\sqrt3,-i/\sqrt3) | (0) | (0) | (e_p) |
| other finite value | (0) | (0) | (0) |

In particular, only the two node-normalization fibers allow finite cofactor/gradient sharing. Summing the local degrees over each fiber yields the continuation’s totals. No inequality in these allocations gives an upper bound on \(\delta=\deg z\).

At each point (p) over infinity, put (e_p=-\operatorname{ord}_p z>0). The exact equations give
\[
\operatorname{ord}_p C+\operatorname{ord}_pJ(P,h)=-3e_p,\qquad
\operatorname{ord}_p C+\operatorname{ord}_pJ(Q,h)=-4e_p.
\]
Since \(\sum_{p\mid\infty}e_p=\delta\), the divisors of the *products* have total pole orders (3\delta) and (4\delta). This does not determine the three individual orders at any infinity point: for a chosen integer (c_p=\operatorname{ord}_p C), the equations prescribe gradient orders (-3e_p-c_p) and (-4e_p-c_p). Their difference is fixed, but their common shift is not. The signs and magnitudes of these individual orders need not be poles in every slot.

## What the ledger does not imply

The pullback divisors on the right have degree zero. Pullback along a degree-\(\delta\) map multiplies their positive and negative degrees together; it creates no absolute degree inequality. The finite tables likewise scale with \(e_p\), and the infinity equations scale with the same local degrees. Thus the same-factor divisor ledger gives neither an upper bound on \(\delta\) nor a bound on the cofactor/gradient split at infinity. This is a statement about the information in these identities, not a constructed Keller pair. In particular, the frozen N-46 scalar control has no exact-J pair and is not used as fresh certification here.

The missing input must constrain the *actual source realization*: the restrictions of (C=F/h), (J(P,h)), and (J(Q,h)) come from one pair of ambient polynomials (P,Q\in\mathbb C[x,y]), one actual factor (h\mid F(P,Q)), and the exact identity (J(P,Q)=\kappa\ne0). A source-valid estimate must link their pole orders to the pole orders of the same ambient coordinates on the projective normalization, while respecting the complementary factors and complete finite (P,Q) support. No such estimate follows from (or is supplied by) the two product divisor equations alone. Without it, this audit proves no actual line factor and no nonlinear-factor obstruction.

**Scope:** only the m=9 same-factor equations, their finite order allocations, and aggregate infinity orders. No scalar/genus control is repeated, no m=7 adapter is supplied, and no parent claim is promoted.
