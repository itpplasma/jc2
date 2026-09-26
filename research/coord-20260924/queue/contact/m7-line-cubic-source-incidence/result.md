# m=7 source-fibre ledger at the common cubic-difference line

24 September 2026. **AUTHOR-PROOF; source-fibre no-go, not an actual-source counterexample.**

## Exact carrier and claim

Fix the reviewed m=7 carrier of `ROW8C_M7_SOURCE_NORMALIZER_BUDGET`: one actual polynomial Keller pair $F=(P,Q)$, its actual finite normalizer $\pi:Y\to\mathbb A^2_{P,Q}$, the split first-free chart, both actual marked primes $M_0,M_1$, every actual missing prime, an actual third active component $\Gamma_3$, and the common target frame. Retain

\[
g_1-g_0=c(X-x_*),\qquad c\ne0,
\]

and $\deg p=2n$ on $\widetilde\Gamma_3$. For each actual $B\to\Gamma_3$, retain its finite normalization map $q_B$ of degree $\delta_B$, its full line divisor of degree $2n\delta_B$, and the complete ledger

\[
\delta_Bd_i=3I_{i,B}+T_{i,B},\qquad T_{i,B}\ge0.
\]

**Result.** The actual affine fibre $C=F^{-1}(x_*)$ is smooth, and $Q|_C$ is étale on every component. Its complete boundary gives an exact divisor and ramification ledger for the simultaneous zeros of $g_0,g_1$. That ledger does not assign the line-divisor points of every $B\to\Gamma_3$ to the completed source fibre, nor does it bound $T_{i,B}$. The first missing bridge is a pointwise map from those $B$-line intersections to branches of the completed actual fibre and to the full divisor over each marked cubic. A one-dimensional control below shows why the fibre facts alone permit the line points to avoid both cubic zero divisors.

This is a no-go for the proposed fibre-only incidence mechanism. It does **not** rule out an additional theorem using the full global polynomial Keller source.

## The common zero scheme on the actual fibre

Let $L_*=(X=x_*)$, $\eta=\theta x_*+\zeta$, and set

\[
R(Y):=g_0(x_*,Y)=g_1(x_*,Y).
\]

Writing
\[
L_0=2\alpha+2\beta_0+\beta_1,\qquad
L_1=2\alpha+\beta_0+2\beta_1,
\]
the carrier identities give

\[
R(Y)=(Y-\eta)^2-\rho,\qquad
\rho=-\frac{\lambda^2d^2L_0^2L_1^2}{256A^3}.
\]

The m=7 assumptions $A,d\ne0$ do not imply $\rho\ne0$. Treat the roots as a divisor
\[
D_* = \sum_\ell m_\ell[y_\ell],\qquad \sum_\ell m_\ell=2,
\]
so the double-root case is included.

Since $J(P,Q)=1$, $dP$ and $dQ$ are linearly independent at every point of the source. Thus $C$ is a smooth affine curve (possibly disconnected). On each irreducible component $C_j$, the differential $dq_j=d(Q|_{C_j})$ is nowhere zero: a nonzero tangent to $C_j$ is annihilated by $dP$, and cannot also be annihilated by $dQ$. In particular $q_j$ is nonconstant and étale.

On $C_j$, both cubic restrictions are exactly the same function:

\[
(g_0\circ F)|_{C_j}=(g_1\circ F)|_{C_j}=R(q_j).
\]

Let $\bar C_j$ be the smooth projective completion, $S_j=\bar C_j\setminus C_j$, and let $\bar q_j:\bar C_j\to\mathbb P^1$ be the extended map of degree $D_j>0$. For a boundary point $b\in S_j$ with $\bar q_j(b)=y_\ell$, put $e_b=\operatorname{ord}_b(\bar q_j-y_\ell)$. Then the complete zero divisor is

\[
\operatorname{div}_0(R(\bar q_j))
=\operatorname{div}_0(R(q_j))|_{C_j}
 +\sum_\ell\sum_{b\in S_j:\,\bar q_j(b)=y_\ell}m_\ell e_b[b],
\qquad \deg=2D_j.
\]

Every retained point over $y_\ell$ has $q_j-y_\ell$ order one, so its multiplicity in the common zero divisor is exactly $m_\ell$. The omitted finite-value contribution is entirely at boundary points. Riemann–Hurwitz gives the further exact aggregate identity

\[
\sum_{b\in S_j}(e_b(\bar q_j)-1)=2g(\bar C_j)-2+2D_j,
\]

where $e_b(\bar q_j)$ is the ramification index, including at poles. There is no finite ramification in $C_j$; the formula allows arbitrary distribution of boundary values among finite values of $Q$ and infinity.

For finite-value $b\in S_j$, $F|_{C_j}$ extends to $Y$ at $b$ by properness of the finite map $Y\to\mathbb A^2$. The extension records the actual omitted point over $(x_*,\bar q_j(b))$. It may lie on several components of the omitted locus. This completion statement does not identify it with a prescribed point of a prescribed $B\to\Gamma_3$.

## What this says about an actual $B\to\Gamma_3$

The line divisor on $\widetilde B$ is

\[
D_{B,*}:=\operatorname{div}_0((P\circ\pi)|_{\widetilde B}-x_*),
\qquad \deg D_{B,*}=2n\delta_B.
\]

On a common resolution of the actual normalizer, write the total transform of $P-x_*$ as $\sum_{E\in\mathcal E_*}m_EE$, retaining all strict and exceptional components above $L_*$. Restriction to $\widetilde B$ gives

\[
D_{B,*}=\sum_{E\in\mathcal E_*}m_E\,I(\widetilde B,E),
\]

with local intersection multiplicities and all multiplicities retained. Thus the degree $2n\delta_B$ is apportioned among:

- closures of the actual smooth affine-fibre components $C_j$;
- missing primes whose image is the vertical line $L_*$, if present;
- exceptional components of the chosen resolution.

No term may be dropped. A missing prime over $L_*$ has $n_P(L_*)=0$, so it contributes zero to the reviewed CAP identity even when $a_Z>0$. CAP consequently does not allocate $D_{B,*}$ to retained-fibre branches.

At a point of $D_{B,*}$, the common target value of $g_0,g_1$ is $R(q)$. It is zero precisely when the target point is one of the roots of $D_*$. At every other line point both cubics are nonzero. Hence only the part of $D_{B,*}$ lying over $D_*$ can meet either cubic zero divisor. Even at such a point, deciding whether its contribution belongs to $3I_{i,B}$ or to $T_{i,B}$ requires the complete local incidence with every component over $g_i=0$; the fibre ledger alone does not decide it.

Moreover, $T_{i,B}$ includes zeros of $g_i|_{\widetilde\Gamma_3}$ away from $P=x_*$. The projective completion of this single fibre has no information about those points. Thus even a complete classification of its boundary over $D_*$ would not bound the full residual $T_{i,B}$.

## Exact fibre-level control and no-go

Take the already reviewed m=7 target control

\[
(\lambda,\theta,\zeta,\alpha,\beta_0,\beta_1)=(1,0,0,0,0,1),
\quad (p,q)=(z^2,z^3+z).
\]

Then $x_*=-1/3$, $R(Y)=Y^2+1/27$, and its two roots are $y_\pm=\pm i/(3\sqrt3)$. The line-divisor roots on $\widetilde\Gamma_3$ are $z=\pm i/\sqrt3$; their $q$-values are $\pm2i/(3\sqrt3)$, not $y_\pm$. Direct substitution gives

\[
g_0(p,q)=2z^4+z^2,\qquad
g_1(p,q)=2z^4+\tfrac74z^2+\tfrac14,
\]

and both equal $-1/9$ at both line roots. So the complete line divisor can miss both simultaneous cubic zero divisors.

The same fibre data have an exact smooth affine curve control. Put $a_\pm=\pm2i/(3\sqrt3)$, $f(u)=(u-a_+)(u-a_-)$, and

\[
C^{\rm fib}=\{(u,v)\in\mathbb A^2:f(u)v=1\},\qquad
P^{\rm fib}=x_*+f(u)v-1,\qquad Q^{\rm fib}=u.
\]

The fibre $P^{\rm fib}=x_*$ is smooth and isomorphic to $\mathbb A^1\setminus\{a_+,a_-\}$; $Q^{\rm fib}$ is étale on it. Its complete boundary is $a_+,a_-,\infty$. The shared divisor $R(Q^{\rm fib})$ has two simple retained zeros $y_\pm$, while the two boundary values $a_\pm$ match the $\widetilde\Gamma_3$ line-root values and are not cubic zeros. This exactly satisfies the smooth-fibre, nonvanishing-derivative, completion, and simultaneous-zero ledger above, with no line/common-zero incidence.

This is deliberately only a source-fibre control, not a Keller pair: $J(P^{\rm fib},Q^{\rm fib})=-f(u)$, not $1$. It does not refute a theorem using the full original plane. It shows that the smooth affine fibre and its complete one-variable divisor data do not supply the missing assignment to every actual $B$. The prior target-curve example independently shows the same separation on $\widetilde\Gamma_3$; neither control is promoted to an actual source.

## Exact scope, first bridge, and next falsifier

**Scope proved.** In the exact m=7 carrier, $P=x_*$ is a smooth affine fibre, $Q$ has no critical point on it, the two pulled-back cubics have the common zero divisor $R(Q)$, and each projective fibre completion obeys the displayed divisor and Riemann–Hurwitz identities. The line divisor on each actual $B$ has degree $2n\delta_B$ and can be apportioned only after all fibre, vertical-missing, and exceptional components are retained.

**First remaining bridge.** For every actual $B\to\Gamma_3$, identify each point of $D_{B,*}$ with its actual point(s) in $Y$, determine whether the completed $C_j$ reaches that same point, record its $Q$-value and boundary ramification, and list every component of $g_i^{-1}(0)$ through it. Then separately control the $g_i$-zeros on $B$ with $P\ne x_*$. Without this complete pointwise source incidence, there is no estimate on $T_{i,B}$ from the fibre ledger.

**Cheapest falsifier of a fibre-only bridge.** In the exact control above, the two points $p=x_*$ on $\widetilde\Gamma_3$ have $g_0=g_1=-1/9$, while the source-fibre common zero values are $Q=y_\pm=\pm i/(3\sqrt3)$. Any implication that $P=x_*$ alone makes a line-divisor point a cubic zero is false. For an actual-source bridge, the next decisive check is one actual $B$ for which a point of $D_{B,*}$ either is not reached by any completed $C_j$, or is reached with $Q\notin\{y_\ell\}$; retain all vertical missing and exceptional components in that check.

**Non-claims.** No actual Keller source is constructed or refuted. No inequality for $T_{i,B}$, upper bound on $d_i$, exclusion of row 8c, m=9 result, or JC2 conclusion follows. The result narrows only the proposed $P=x_*$-fibre incidence route.

## Provenance and ownership

Working base: `3450a34d4f6a132eb9520a61b72d3ab3b33fd60b`.

Frozen inputs read: `research/coord-20260924/queue/normalizer-divisors/m7-source-bound/{result.md,review-luna/review.md,freeze.json}`; the archived exact split application and Theorem RM proof/review at `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`; and the reviewed source CAP proof/review at `research/coord-20260924/row8c-global-active-support/{proof.md,review-luna-low/review.md}`.

Owned output: `research/coord-20260924/queue/contact/m7-line-cubic-source-incidence/`. No PLAN, proof-graph, source, unrelated worktree path, commit, or push is changed. The result is not independently reviewed; its scope is author-level until fresh review.
