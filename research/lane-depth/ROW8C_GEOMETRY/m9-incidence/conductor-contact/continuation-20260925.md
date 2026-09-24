# Complete conductor and retained-contact ledger

25 September 2026. **SCOPED NO-GO.** The conductor correction vanishes at
every finite zero of either marked equation on the frozen third-component
normalization. The complete divisor and Riemann–Hurwitz identities remain
compatible with both (B_0=B_1) and (B_0\ne B_1). These curve controls do
not realize an actual source.

## Frozen scope

Base commit: `c4ad863afae3fafd483e8d34ec5c6bfae6e714dc`. The prior capsule
output is preserved; its input hash and all reviewed inputs are recorded in
`continuation-freeze.json`. The target frame is
\[
H=Y^2-X(X+1)^2,\quad \kappa=1/16,\quad
\nu_3(z)=(z^2,z^3+z),
\]
\[
\varphi_0=\tfrac7{16}z^2(8z^2+1),\qquad
\varphi_1=\varphi_0+\tfrac1{16}.
\]
Thus $d_i=\deg\varphi_i=4$, with zero multiplicity patterns
$(2,1,1)$ and $(1,1,1,1)$. The selected roots in the split ledger are
simple. $Z_0\cap Z_1=\varnothing$.

## Where the conductor enters

The affine curve $Y^2=X(X+1)^2$ has one node, with normalization preimages
$z=\pm i$. Its conductor ideal in $\mathbb C[z]$ is
$(z^2+1)$. At those points
\[
\varphi_0(\pm i)=49/16,\qquad \varphi_1(\pm i)=50/16,
\]
so neither marked zero divisor meets the conductor. The projective point at
infinity is smooth. Consequently the branch conductor exponent $c_\alpha$
is zero at every finite root $\alpha\in Z_0\cup Z_1$, and at infinity.

At a smooth branch, write its primitive normalization as $\gamma(t)$ and let $f$ be a reduced local equation. Since the branch is smooth, the gradient of $f$ and the derivative of $\gamma$ are both nonzero at $t=0$. For regular $h$ with $m=\operatorname{ord}_t(h\circ\gamma)>0$, set $k=\operatorname{ord}_t\{f,h\}(\gamma(t))$. The chain rule writes $(f_x,f_y)|_\gamma=\lambda(t)(y'(t),-x'(t))$ with $\lambda(0)\ne0$, and hence $\{f,h\}|_\gamma=\lambda(t)(h\circ\gamma)'$. Therefore
\[
k=m-1.
\]
Thus the polar order is $k=m-1$ at every root in this carrier; at the selected simple roots $m=1,k=0$. The earlier general singular-branch formula $k=m-1+c_\alpha$ has exact scope “reduced irreducible plane branch over characteristic zero, primitive normalization, and regular $h$ of positive branch order”; its cited primary source remains unpinned, so it stays conditional and is not used here. This smooth-branch calculation adds no term to the Cartier divisor restriction below.

For the divisor identity, let $R\subset S$ be a reduced curve local ring and its finite
normalization, with finite-length quotient $Q=S/R$. For a nonzerodivisor
$h$, multiplication on $Q$ has kernel and cokernel of equal length.
The exact sequence $0\to R\to S\to Q\to0$ then gives
\[
\operatorname{length}(R/hR)=\operatorname{length}(S/hS).
\]
Thus even at a singular point the local Cartier intersection length already
equals the sum of orders on all normalized branches. There is no additional
conductor correction to the full divisor sum.

## Full source-divisor identity

For a prime $B$ over $\Gamma_3$, write
$q_B:\widetilde B\to\mathbb P^1_z$ for its projective residue map,
of degree $\delta_B$, and let $e_b(q_B)$ be its ramification index.
For every finite root $\alpha\in Z_i$, with
$m_i(\alpha)=\operatorname{ord}_\alpha\varphi_i$, normalization gives
\[
\operatorname{ord}_b((g_i\circ\pi)|_{\widetilde B})
=e_b(q_B)m_i(\alpha).
\]
On a common smooth resolution write the full zero divisor as
$\operatorname{div}_0(g_i\circ\pi)=\sum_D c_{i,D}D$, including every
retained, missing, and exceptional component with its full coefficient.
Then
\[
S_{i,B,b}:=\sum_{D\ni b}c_{i,D}I_b(\widetilde B,D)
=e_b(q_B)m_i(\alpha),
\qquad
\sum_{\alpha\in Z_i}\sum_{b\mapsto\alpha}S_{i,B,b}
=\delta_Bd_i=4\delta_B. \tag{1}
\]
Every point over every root is included. In the compactified divisor the
remaining pole is also exact:
\[
\operatorname{div}(\varphi_i\circ q_B)
=\sum_{\alpha\in Z_i}m_i(\alpha)q_B^*[\alpha]
-4q_B^*[\infty]. \tag{2}
\]
The zero and pole degrees are both $4\delta_B$; all ramification over
finite nonroots and over infinity remains in Riemann–Hurwitz.

At a selected simple root the retained-prime adapter forces $e_b=3$, hence
equation (1) fixes the complete local sum $S_{i,B,b}=3$. If the
coefficient-three component $M_i$ passes through that point with
intersection $I_b(\widetilde B,M_i)=1$, it contributes exactly three.
This saturates the sum and no other component contributes at that point.
This is conditional: the reviewed no-crossing result removes
such a term when both curves are distinct missing primes, but $B_i$ here is
retained. The boundary-tree argument and its $\mu\ge24$ conditional cost
do not transfer to retained $B_i$.

## Joint compatibility test

If one retained prime carries both marks, the roots are distinct. Each index
three point consumes two units of Riemann–Hurwitz, so
\[
4\le 2g_B+2\delta_B-2,
\qquad
R_{\rm remaining}=2g_B+2\delta_B-6\ge0.
\]
The degree-three rational map
\[
q(u)=a+(b-a)\frac{u^3}{u^3+1}
\]
has total ramification exactly at $u=0,\infty$, of index three over the
two marks $a,b$. Its three poles are unramified points over target
infinity; it is unramified over every other finite root. This fills the whole
RH total $4=2\cdot3-2$ and all fibers in (1) remain complete. For each
$i$, their weighted zero total is $4\cdot3=12$, including the double
root of $Z_0$.

If the marks lie on distinct retained primes, use separate degree-three maps
$q_i(u)=a_i+u^3$, with the selected mark totally ramified and the remaining
ramification index three over infinity. Each map has RH total four; every
other finite root is unramified and each complete weighted zero total is
again $12$. These examples are only equation-compatible curve profiles.

The reviewed constraints therefore decide neither $B_0=B_1$ nor
$B_0\ne B_1$. Retained primes have generic coefficient one, so the two
cases contribute at least $3$ or $6$, respectively, to
$\mu=\sum_B\epsilon_B\delta_B$; the other actual primes have no reviewed
upper bound. No conclusion about $\mu$ follows.

## Disposition and exact missing data

The conductor correction is zero at all marked roots and infinity, and the
full resolved divisor formula has no conductor remainder. The only new
source restriction here is the exact local saturation rule following (1).
It does not decide which components actually pass through each marked
normalizer point. The next source data required are:

- whether the two forced retained branches are the same prime, and their
  actual maps $q_B$, degrees, and complete fibers;
- every rootwise incidence and coefficient in (1), including retained,
  missing, and exceptional components, together with $T,\rho,\beta,k$;
- all finite nonroot and infinity ramification points, and the remaining
  primes in the degree sum for $\mu$.

The finite-crossing exclusion remains confined to distinct actual missing
primes. No actual source profile, $m=9$ exclusion, or JC2 conclusion is
claimed.
