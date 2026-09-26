# Exact-J pencil restriction on every actual factor

26 September 2026. **SOURCE-SCOPED NECESSARY CONDITION; NO EXCLUSION.** For the unchanged m=9 Keller pair, the actual pullback and its complete reduced factorization satisfy one joint factor/cofactor identity on every actual component. At every source-infinity place it fixes the relative orders of the two factor gradients and their common cofactor. A line factor, if it exists, has a quadratic full-cofactor restriction. The supplied source data do not force a line or bound the nonlinear-factor shift.

## Same pair, all factors, and finite support

Fix the same affine pair ((P,Q)), with (J(P,Q)=\kappa\ne0), and set
\[
F=Q^2-P(P+1)^2=\prod_\alpha h_\alpha,
\]
where the product is the complete reduced factorization; (C_\alpha=F/h_\alpha) is the full cofactor. Reducedness is part of the reviewed source adapter. On the normalization \(\widetilde H_\alpha\) of any actual factor, the target-curve normalization coordinate (z) satisfies (P=z^2, Q=z^3+z). Differentiating this single (F) and reducing modulo (h_\alpha) gives
\[
C_\alpha J(P,h_\alpha)=2\kappa z(z^2+1),\qquad
C_\alpha J(Q,h_\alpha)=\kappa(z^2+1)(3z^2+1).                 \tag{1}
\]
In particular, eliminating the same (C_\alpha) gives the actual nonlinear-factor condition
\[
2QJ(Q,h_\alpha)=(P+1)(3P+1)J(P,h_\alpha)\quad\text{on }\widetilde H_\alpha. \tag{2}
\]
This uses no independently chosen factors or boundary germs.

For every affine place, (z) is regular: it is integral over the affine factor ring from (z^2=P), and the normalized affine curve is normal. If (e_p=\operatorname{ord}_p(z-z(p))), the full finite-root support of (1) is:

| (z(p)) | ((\operatorname{ord} C_\alpha,\operatorname{ord}J(P,h_\alpha),\operatorname{ord}J(Q,h_\alpha))) |
|---|---|
| (0) | ((0,e_p,0)) |
| (i,-i) | ((c_p,e_p-c_p,e_p-c_p)), (0\le c_p\le e_p) |
| (i/\sqrt3,-i/\sqrt3) | ((0,0,e_p)) |
| any other finite value | ((0,0,0)) |

The roots shown are simple. Thus this also records the two node-normalization fibers (z=\pm i) and both other critical values; no actual retained or missing factor is omitted.

## Every source-infinity place

Take any place (p\in\widetilde H_\alpha) over the source line at infinity. The identity (1) is an equality of rational functions there, so it retains branches even when several normalization places share one source-plane point. If (z) has a pole and (e_p=-\operatorname{ord}_p z>0), the exact pointwise condition is
\[
\operatorname{ord}_p C_\alpha+\operatorname{ord}_pJ(P,h_\alpha)=-3e_p,\quad
\operatorname{ord}_p C_\alpha+\operatorname{ord}_pJ(Q,h_\alpha)=-4e_p,
\]
therefore
\[
\operatorname{ord}_pJ(Q,h_\alpha)-\operatorname{ord}_pJ(P,h_\alpha)=-e_p,
\qquad {J(Q,h_\alpha)\over J(P,h_\alpha)}={3z^2+1\over2z}\sim {3\over2}z.
\]
If (z(p)=a\) is finite, its complete condition is instead
\[
\operatorname{ord}_p C_\alpha+\operatorname{ord}_pJ(P,h_\alpha)
 =\operatorname{ord}_p(z^3+z),\quad
\operatorname{ord}_p C_\alpha+\operatorname{ord}_pJ(Q,h_\alpha)
 =\operatorname{ord}_p((z^2+1)(3z^2+1)).
\]
These cases cover every source-infinity place, including infinity branches whose target-normalization image is finite. Summed over pole places, the two right-hand pole totals are (3\delta_\alpha) and (4\delta_\alpha), where (\delta_\alpha=\deg(z|_{\widetilde H_\alpha})). Their difference eliminates the cofactor pointwise, but neither the common shift nor (\delta_\alpha) is bounded by (1)–(2).

## Conditional line case and disposition

If an actual factor is an affine line (L=(\ell=0)), parameterize it by (u). The integral normalization coordinate (z) is polynomial on (L\simeq\mathbb A^1), since (z^2=P|_L\in\mathbb C[u]). It is nonconstant: otherwise (P,Q) are constant on (L), contradicting (J(P,Q)=\kappa\ne0). Along (L),
\[
(P',Q')=z'(2z,3z^2+1).
\]
The nonzero ambient Jacobian makes this tangent vector nonzero at every point, so (z') has no zeros and is a nonzero constant. Restricting (J(P,F)=2\kappa Q) to (L), with (F=\ell C_L), gives
\[
C_L|_L\,J(P,\ell)|_L=2\kappa Q|_L.
\]
Here (J(P,\ell)|_L) is a nonzero constant multiple of (P'=2zz'). Cancelling in the function field and extending the resulting polynomial identity across zeros gives (C_L|_L=\text{nonzero constant}\cdot(z^2+1)). Since (z) is affine-linear in (u), this restriction has degree exactly two and two simple zeros.

The line alternative remains conditional: no supplied same-source fact proves that any (h_\alpha) is linear. In the nonlinear case, (2) and the complete place-by-place support above are the actual restriction established from exact (J); they still permit an undetermined common shift at every pole place. Consequently this is a precise narrowing of the sharp scalar-family gap, not an exclusion. A further step must extract an additional relation from the same ambient (P,Q), factorization, and projective source support. The scalar arbitrary-degree family has no exact-J pair and is not used as a same-source counterexample. No m=7 constants transfer, m=9 exclusion, or JC2 conclusion follows.
