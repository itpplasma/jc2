# Independent review: m=9 cubic pencil and target-curve control

VERDICT: PASS WITH SCOPE.

REVIEWED SCOPE: Frozen candidate `subclaim-pencil/result.md`, including its coordinate reduction from the reviewed ROW8C-MULTICHART-GLUING equations; critical locus and finite-fiber geometry; rationality/nonconstancy and submersion consequences; and the stated scope of the target-curve example.

FIRST BAD BRIDGE: None in the stated, qualified claims. The target-curve example is not a full-complement or Keller-source control, and the candidate explicitly disclaims that stronger role.

## Freeze and provenance

I checked the SHA-256 for the candidate and all four inputs in `review-freeze.json`; every digest matches. The repository HEAD at review was `3029406ae1bada5de9e5ae5e7e08d0d47141278b`, whereas the frozen base is `a99d5e72bc0ca305f18965869800ec6827d91f5d`; this audit is against the exact pinned files, not a claim that the checkout is at the frozen base. I left the candidate and authority files unchanged.

## Coordinate reduction

Write $b_r=\beta_r$, $d=b_1-b_0\ne0$, and impose $\alpha+\tfrac34(b_0+b_1)=0$. With
\[
x=X-b_0,\quad y=Y-\theta X-\zeta,\quad a=3d/4,
\]
the two squared factors in (8) reduce as follows:
\[
X+\alpha+b_0/2=x-a,\qquad X+\alpha+b_1/2=x-d/4=x-a/3.
\]
Also $X-b_0=x$ and $X-b_1=x-d$. Consequently
\[
g_0=y^2-\lambda^2x(x-a)^2=:H,
\]
\[
g_1=y^2-\lambda^2(x-d)(x-a/3)^2=H+\lambda^2d^3/16.
\]
For the last identity, use $d=4a/3$:
\((x-d)(x-a/3)^2-x(x-a)^2=-4a^3/27=-d^3/16\).
Thus $\kappa=\lambda^2d^3/16=4\lambda^2a^3/27\ne0$, and the marked curves $g_0=0,g_1=0$ are precisely $H=0,H=-\kappa$. The reduction is correct, including the sign of the second fiber.

## Critical points and finite fibers

The derivatives are
\[
H_y=2y,\qquad H_x=-\lambda^2(x-a)(3x-a).
\]
Since $a\lambda\ne0$, the only critical points are $(a,0)$ and $(a/3,0)$; their values are $0$ and $-4\lambda^2a^3/27=-\kappa$. At these points $H_{yy}=2$ and $H_{xx}=-2\lambda^2a,+2\lambda^2a$, respectively, while the mixed derivative is zero. Each critical point is therefore an ordinary nondegenerate quadratic singularity of its fiber. There are no other affine singularities, and the projective cubic is smooth at infinity, so each critical fiber has exactly one ordinary node.

For any finite (t\), the fiber equation is
\[
y^2-\lambda^2x(x-a)^2-t=0.
\]
The right-hand polynomial in $x$ has degree three with nonzero leading coefficient, so it is not a square in $\mathbb C[x]$; viewed as a monic quadratic in $y$, the equation is irreducible over $\mathbb C(x)$, hence in $\mathbb C[x,y]$. Its homogenization has only the point $[0:1:0]$ at infinity, where the $Z$-derivative is nonzero. A noncritical affine fiber is therefore a smooth projective plane cubic and has genus one. This verifies irreducibility of every finite fiber, nodality of the two critical fibers, and genus one for every other finite fiber.

## Third component and submersion deductions

If the irreducible rational curve \(\Gamma_3\) were contained in a fiber, it would equal that irreducible fiber. It cannot equal a smooth noncritical fiber because its normalization is rational whereas the smooth projective completion has genus one; by the stated distinctness it cannot equal either marked nodal fiber. Hence (H|_{\Gamma_3}\) is nonconstant. This is a valid consequence, but it gives no marked source-divisor or local-monodromy correspondence for the intersections with the critical fibers.

Assuming the stated complete nonproper-value set $S$ contains both marked fibers, it contains their critical points. Thus $dH$ has no zero on $U=\mathbb A^2\setminus S$, and $H|_U$ is a submersion. On a finite étale source cover over $U$, the differential of the source map is invertible; the chain rule gives that $H\circ(P,Q)$ is a submersion there as well. These deductions are conditional on the candidate's stated full-complement/finite-étale setup and yield no contradiction on their own.

## Target-curve control and exact scope

For $a=\lambda=1$, $H=y^2-x(x-1)^2$. Along the primitive rational parametrized curve $(x,y)=(s^2,s^3)$,
\[
H|_{\Gamma_3}=s^6-s^2(s^2-1)^2=2s^4-s^2,
\]
which is nonconstant. This is an exact target-curve witness that rationality, the displayed critical cubic pencil, and the resulting nonconstancy condition are mutually compatible. It rules out an attempted exclusion that relies only on those target-curve facts and claims that every rational third curve must lie in a pencil fiber or have constant $H$-value.

It does **not** realize the complete nonproper-value set, a finite étale cover, or a polynomial Keller map. Accordingly it does not refute a stronger implication using additional full-complement or source-Jacobian information, and it is not a countermodel to the actual-source hypotheses. The candidate correctly calls this a target-curve control rather than a full control. “No-go” is justified only in the scoped sense that these pencil/rationality/submersion deductions do not themselves exclude $m=9$; no actual-Keller-source inference is retired.

CONDITIONAL SUFFIX THAT SURVIVES: The coordinate/fiber classification; rationality implies (H|_{\Gamma_3}) is nonconstant under the stated distinctness assumptions; and the submersion statements under the full-complement and finite-étale hypotheses.

UNNECESSARY DEPENDENCIES: The coefficient-gluing derivation is needed only to obtain the common-frame equations (8) and endpoint relation. Once those are granted, the pencil and fiber calculation is direct. The target-curve computation is independent of the source-normalizer construction.

NON-CLAIMS: No full Keller-source control, no contradiction from the full complement or Jacobian, no Γ₃ divisor correspondence, and no unrestricted row-8c or JC2 conclusion.

REOPENING CONDITION: Any stronger exclusion must add an independently justified bridge from source-normalizer places to the divisors and based local monodromy on \(\Gamma_3\), or another source-side consequence not present in this packet.
