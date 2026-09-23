# Row 8c nodal residual: sign repair and the adjunction consumer

**Status:** AUTHOR-PROOF for the differential and boundary-divisor identities below; the proposed all-degree exclusion remains OPEN. This packet retires the positive-sign differential equation and isolates the exact missing boundary input. It makes no authority-file changes.

**Carrier:** The original polynomial plane \(F=(P,Q)\in\mathbb C[f,u]^2\), \(J_{f,u}(P,Q)=\kappa\in\mathbb C^*\), with
\[
F|_{L_0}=(u^2,u^3+\eta u),\qquad L_0=\{f=0\},\quad \eta\ne0,
\]
and
\[
g(x,y)=y^2-x(x+\eta)^2,\qquad g(F)=fH.
\]
Set \(t=Q/(P+\eta)\) on the normalization of \(H=0\); this is the normalization parameter of \(g=0\) and extends across the two branches over its node. The NQ contract supplies unramifiedness of \(t\) on each affine normalization component.

**Base:** `7fd12672774d596936d5a1bb151a10fa588ccc49` (HEAD and `origin/main` at the source read). The relevant source packets and the already reviewed hostile control are hash-pinned in `freeze.json`.

## 1. The exact sign and its first failure

Write \(g_x=-(3x^2+4\eta x+\eta^2)\), \(g_y=2y\). On the open set \(P+\eta\ne0\),
\[
dt=\frac{(P+\eta)dQ-QdP}{(P+\eta)^2}.
\]
Expanding the wedge product gives
\[
d(g(F))\wedge dt=
\frac{g_x(P,Q)(P+\eta)+2Q^2}{(P+\eta)^2}\,dP\wedge dQ.
\]
On \(g(F)=0\), \(Q^2=P(P+\eta)^2\), and the numerator is
\[
-(3P^2+4\eta P+\eta^2)(P+\eta)+2P(P+\eta)^2=-(P+\eta)^3.
\]
Thus the exact first equation at which the positive-sign version fails is
\[
\frac{g_x(P,Q)(P+\eta)+2Q^2}{(P+\eta)^2}=-(P+\eta),
\]
not \(+(P+\eta)\). Since \(dP\wedge dQ=\kappa\,df\wedge du\), on \(H=0\), where \(P=t^2\),
\[
d(g(F))\wedge dt=-\kappa(t^2+\eta)\,df\wedge du.
\]
On the other hand, \(g(F)=fH\) gives
\[
d(fH)\wedge dt=f\,dH\wedge dt=f\{H,t\}\,df\wedge du,
\quad \{A,B\}=A_fB_u-A_uB_f.
\]
Consequently
\[
f\{H,t\}=-\kappa(t^2+\eta).
\]
On the smooth locus of \(H\), the tangent vector \(V=H_u\partial_f-H_f\partial_u\) satisfies \(df(V)=H_u\), \(dt(V)=-\{H,t\}\). Therefore the surviving differential is
\[
\boxed{\;\kappa(t^2+\eta)\,df-fH_u\,dt=0\;},
\qquad
\omega:=\frac{df}{H_u}=-\frac{du}{H_f}=\frac{f\,dt}{\kappa(t^2+\eta)}.
\]
These identities extend meromorphically to the normalization. They are derived from the original Keller identity and the original factorization; no change of source pair is involved.

## 2. Plane adjunction gives a pointwise conductor condition

Assume \(H\) is reduced, as it is for an étale pullback of the reduced nodal cubic after removing the distinct \(f=0\) component. Let \(D=\overline{V(H)}\subset\mathbb P^2\) have degree \(m\), and let \(\widetilde D\) be the disjoint union of its normalized components. For a place \(b\in\widetilde D\setminus V(H)\), write

- \(\rho_b=\operatorname{ord}_b(Z)\), the intersection multiplicity with the line at infinity \(L_\infty=\{Z=0\}\);
- \(\lambda_b=\operatorname{ord}_b(X)\), the intersection multiplicity with \(\overline L_0=\{X=0\}\);
- \(c_b\), the conductor exponent of the plane-curve singularity on that normalization branch;
- if \(t(b)\in\mathbb A^1\), \(e_b=\operatorname{ord}_b(t-t(b))\); if \(t(b)=\infty\), \(k_b=-\operatorname{ord}_b(t)\).

Here \([X:Y:Z]=[f:u:1]\). Adjunction for a reduced plane curve gives
\[
\operatorname{div}(\omega)=(m-3)\sum_{b\mid L_\infty}\rho_b[b]-\sum_b c_b[b].
\]
The rational function \(f=X/Z\) has
\[
\operatorname{ord}_b(f)=\lambda_b-\rho_b.
\]
At a finite-target place, \(\operatorname{ord}(dt)=e_b-1\); at a place with \(t=\infty\), \(\operatorname{ord}(dt)=-k_b-1\). Also \(\operatorname{ord}(t^2+\eta)=e_b\) over either simple root of \(t^2+\eta\), is zero at other finite values, and is \(-2k_b\) over infinity. Comparing divisors in \(\omega=fdt/(\kappa(t^2+\eta))\) yields:

\[
\begin{array}{ll}
t(b)\in\mathbb A^1,\ t(b)^2+\eta\ne0:& c_b=(m-2)\rho_b+1-e_b-\lambda_b,\\[2mm]
t(b)^2+\eta=0:& c_b=(m-2)\rho_b+1-\lambda_b,\\[2mm]
t(b)=\infty:& c_b=(m-2)\rho_b+1-k_b-\lambda_b.
\end{array}
\tag{A}
\]
This is the first genuinely plane-specific consumer of the corrected differential. For a nonnodal omitted value, (A) bounds its index by the conductor and line-at-infinity contact of that same branch. At the two nodal values, the zero of \(t^2+\eta\) cancels the ramification order \(e_b\), so (A) gives no pointwise bound on the omitted index there. The formula is potentially decisive only with actual branch-level values of \(c_b,\rho_b,\lambda_b\), not just the total degree of \(H\).

The two intersections with \(L_0\) enter exactly. Since
\[
H(0,u)=-\kappa(u^2+\eta),
\]
the affine intersections are simple at \(u=\pm a\), \(a^2=-\eta\). Bezout gives the remaining intersection \(m-2\) at \(p_\infty=\overline L_0\cap L_\infty\). Hence
\[
\sum_{b\mid L_\infty}\rho_b=m,
\qquad \sum_{b\text{ over }p_\infty}\lambda_b=m-2,
\qquad \lambda_b=0\text{ away from }p_\infty.
\]
These equalities do not fix the individual conductor exponents in (A).

## 3. The summed condition is a no-go, not an exclusion

Let \(B\) be the finite-target omitted places of \(t\), \(B_0=\{b\in B:t(b)^2+\eta=0\}\), and let \(r\) be the number of places over \(t=\infty\). Put \(n=\sum_T n_T=\sum_{b\mid t=\infty} k_b\), where \(n_T\) is the degree of \(t\) on a normalized affine component. Let \(q\) be the number of such components, \(G=\sum_T g_T\), and \(\delta_{\rm aff},\delta_\infty\) the total delta invariants of \(D\) in the affine plane and at infinity.

Summing (A), using Riemann–Hurwitz on each (t_T), the plane-genus formula, and (sum_{b\mid\infty}c_b=2\delta_\infty), gives
\[
\boxed{\;\sum_{b\in B_0}e_b=2n-2-2\delta_{\rm aff}.\;}
\tag{B}
\]
For clarity, the algebra is: with \(R=\sum_{b\in B}(e_b-1)=n+r+2G-2q\), \(\Lambda=\sum\lambda_b=m-2\), and \(C_\infty=\sum_{b\mid\infty}c_b=2\delta_\infty\), summing the three lines of (A) gives
\[
\sum_{B_0}e_b=-(m-1)(m-2)-r+R+n+C_\infty.
\]
Since \(2G-2q=(m-1)(m-2)-2(\delta_{\rm aff}+\delta_\infty)-2\), this is (B).

But (B) is already the nodal-fibre count. Each of the two fibres \(t=\pm a\) has degree \(n\); its affine part consists of one simple point of \(H\cap L_0\) and one point from each affine node of \(H\). At a line intersection \(f=0,u=u_0=\pm a\), \(H_u=-2\kappa u_0\ne0\), so \(H\) is the complementary smooth branch at the target node; its \(t\)-value is \(-u_0\), opposite to the branch followed by \(L_0\). Étaleness of \(F\) makes the only affine singularities of \(H\) ordinary nodes over the node of \(g=0\), and each such node contributes once to each fibre. Thus each omitted nodal fibre has total index \(n-1-\delta_{\rm aff}\), giving (B) without adjunction. So the global sum of the differential/adjunction equations adds no restriction beyond the already known nodal fibre count and RH. It cannot be used as an all-degree exclusion.

The pointwise conditions (A) remain stronger than this sum. The exact first open bridge is to determine or bound \(c_b,\rho_b,\lambda_b\) at every boundary branch of the *actual original-plane NQ carrier*. The current Prop D gives only \(m\), the support of the boundary points, and total \(L_0\)-contact; Props E and N(iv) give the cover indices and unramified affine map. They do not supply those branchwise conductor/contact values. No inference of finiteness of \(T\to\mathbb A^1_t\) is used: only the completion \(\widetilde T\to\mathbb P^1_t\) is finite.

## 4. Hostile sign control

On the reviewed \(X=\operatorname{Spec}\mathbb C[c,c^{-1},u]\cong\mathbb C^*\times\mathbb A^1\) control, set \(f=c+2/3\), \(\eta=-1\),
\[
P=u^2+f,
\quad Q=u^3+\tfrac32cu,
\quad \kappa=J_{c,u}(P,Q)=\tfrac32c,
\quad H=-\frac{36c^2+27cu^2-24c-18u^2+4}{36}.
\]
Its nodal normalization is parametrized by
\[
c=(2-z^2)/3,\quad u=(2z-2/z)/3,\quad t=-(z+2/z)/3.
\]
At \(z=3\),
\[
f=-5/3,\ f'=-2,\ \kappa=-7/2,\ t=-11/9,\ t'=-7/27,\ H_u=8,
\]
so
\[
\kappa(t^2-1)f'=fH_ut'=280/81,
\]
whereas their sum is \(560/81\ne0\). Thus the corrected negative sign survives the exact control, and the positive sign fails. This source is not the original plane and its Jacobian is a nonconstant unit, so it tests the sign and curve-only implications but does not carry plane adjunction (A) under constant \(\kappa\). Its reviewed scope is pinned in `freeze.json`.

## Verdict and next checkpoint

- **Sign:** the stated positive-sign form is false; the first bad equation is the wedge coefficient displayed in §1. The negative-sign form is exact.
- **Useful consumer:** the branchwise conductor equations (A), combining the exact differential with both source-line intersections and the missing-place data.
- **No-go:** their aggregate (B) is tautological, so RH, degree, and nodal-fibre counts alone still cannot exclude the carrier.
- **Open test:** extract actual boundary branches of \(H\) on the NQ compactification and compare their conductor exponents and line contacts with (A). No current packet provides this complete divisor data, so no all-degree exclusion is claimed.
- **Control:** the \(\mathbb C^*\times\mathbb A^1\) map passes the corrected differential with nonconstant Jacobian unit; it has no original-plane constant-Jacobian source divisor to which (A) applies.
