# Exact-J factor constraints at every source-infinity branch

26 September 2026. **SOURCE-SCOPED NECESSARY CONDITION; NO EXCLUSION.** For
the one unchanged m=9 Keller pair, the pullback factor and its *full* cofactor
are coupled on every actual component, including every branch at source
infinity. The resulting nonlinear-factor condition is exact, but the supplied
boundary data do not force a line component or turn the condition into a
degree bound.

## Same-factor identities

Fix the actual pullback $F=Q^2-P(P+1)^2$, with $J(P,Q)=\kappa\ne0$, and an actual irreducible
factorization $F=hC$. Exact-J implies $F$ is reduced: away from the target
node the target curve is smooth and the map is étale, while at the node its
two local branches are distinct and transverse. Thus $C$ is the complete
cofactor of $h$, with no repeated factor. Use
\(J(A,B)=A_xB_y-A_yB_x\). Differentiating the *same* (F) in the two
coordinate directions and reducing modulo (h) gives
\[
 C J(P,h)=2\kappa Q,\qquad
 C J(Q,h)=\kappa(P+1)(3P+1)\quad\pmod h.                 \tag{1}
\]
The second sign follows from
\(J(Q,F)=G_PJ(Q,P)=-\kappa G_P\).

Let \(\widetilde H\) be the normalization of (h=0), and let
\(z\in\mathbb C(\widetilde H)\) be the normalization parameter of the target
nodal cubic. On this *actual* component,
\(P=z^2,\ Q=z^3+z\). In particular the restrictions in (1) use the same
source pair and cofactor, not separately interpolated boundary germs. Since
these functions are not identically zero, eliminating (C) yields the exact
nonlinear-factor identity
\[
 2Q\,J(Q,h)=(P+1)(3P+1)\,J(P,h)\quad\hbox{in }\mathbb C(\widetilde H),
 \qquad
 C J(P,h)=2\kappa(z^3+z),\quad
 C J(Q,h)=\kappa(z^2+1)(3z^2+1).                    \tag{2}
\]
These equations apply to each actual factor of the complete pullback and
retain its actual full cofactor.

For any source-infinity place \(p\in\widetilde H\), set
\(e_p=-\operatorname{ord}_p(z)\) when (z) has a pole. Then (e_p>0),
\(\operatorname{ord}_p Q=-3e_p\), and
\(\operatorname{ord}_p((P+1)(3P+1))=-4e_p\). Equations (1) give the
pointwise, joint order conditions
\[
 \operatorname{ord}_p C+\operatorname{ord}_p J(P,h)=-3e_p,\qquad
 \operatorname{ord}_p C+\operatorname{ord}_p J(Q,h)=-4e_p,
 \qquad
 \operatorname{ord}_p J(Q,h)-\operatorname{ord}_p J(P,h)=-e_p. \tag{3}
\]
The leading unit ratio is fixed as well:
\(J(Q,h)/J(P,h)\sim(3/2)z\). No pole of (C), no other factor, and no
source-infinity point is dropped in (1)–(3). At an infinity place with finite
\(z(p)\), the applicable condition is the full order form of (2):
\[
 \operatorname{ord}_p C+\operatorname{ord}_pJ(P,h)
   =\operatorname{ord}_p(z^3+z),\quad
 \operatorname{ord}_p C+\operatorname{ord}_pJ(Q,h)
   =\operatorname{ord}_p((z^2+1)(3z^2+1)).             \tag{4}
\]
This includes the node values (z=\pm i) and the other finite critical values;
zeros there must be retained with their actual orders.

## Line-factor specialization

If an actual affine line (L\) is a factor, (1) proves the stronger full
cofactor restriction. Parameterize (L\simeq\mathbb A^1_u). The relation
\(Q^2=P(P+1)^2\) implies (z=Q/(P+1)\) satisfies (z^2=P\), and integral
closedness of \(\mathbb C[u]\) makes (z\) a polynomial. It is nonconstant:
otherwise both (P,Q) are constant on (L), contradicting (J(P,Q)=\kappa\).
Etaleness makes the tangent derivative
\(z'(2z,3z^2+1)\) nowhere zero, so (z'\) is a nonzero constant. If
\(F=lC\) with affine linear equation (l=0) for (L), then
\(J(P,l)|_L=dP/du=2zz'\). The first identity in (1) therefore gives
\[
             C|_L=(\kappa/z')(z^2+1).                 \tag{5}
\]
Hence the *entire* cofactor restriction has degree two and has two simple
zeros. This does not establish that the actual pullback has a line factor.

## Disposition

For a nonlinear factor, (2)–(4) are the actual joint factor/cofactor
restriction at all its source-infinity places. They refine the scalar
Riemann–Hurwitz/genus budget by retaining the factor-gradient and cofactor
orders, but the current m=9 evidence supplies no values or upper bounds for
the orders of (C,J(P,h),J(Q,h)) at the unmarked places. Thus these exact
identities alone give no degree or residue-degree ceiling and do not reject
the sharp scalar family at the full-source gate. The missing discriminator is
a source-derived restriction on these simultaneous orders (or proof that a
line factor occurs); choosing separate factors or boundary coefficients at
different orders would not satisfy (2).

**Scope:** unchanged m=9 source assumptions and all actual factors/infinity
places. No m=7 transfer, m=9 exclusion, or JC2 conclusion.
