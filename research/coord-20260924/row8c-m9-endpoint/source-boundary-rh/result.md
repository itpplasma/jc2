# Rational-boundary ramification budget over the m=9 third component

24 September 2026. **NARROWED; author proof, independent review required.**
This is a source-specific refinement of the complete divisor identity. It
constrains local terms along each actual normalizer boundary prime, but does
not determine its degree or exclude (m=9).

## Claim and exact scope

Assume the reviewed literal split-first-free row-8c carrier is realized by an
actual polynomial Keller map (F=(P,Q):mathbb A^2_{x,y}\to\mathbb A^2_{P,Q}),
with the reviewed finite normalization π:Y\to\mathbb A^2_{P,Q}) and actual open
source (X=\mathbb A^2_{x,y}\hookrightarrow Y). Let (\Gamma_3\) be the actual
rational nonproper-value component, with normalization
(\nu_3:\mathbb A^1_z\to\Gamma_3). In the reviewed m=9 frame,
(g_0=H,;g_1=H+\kappa), where \(\kappa\ne0\), and set
\[
\varphi_i=g_i\circ\nu_3\in\mathbb C[z],\qquad
Z_i=\{\alpha\in\mathbb A^1:\varphi_i(\alpha)=0\}.
\]
For any prime divisor (B\subset Y\setminus X) mapping dominantly to
\(\Gamma_3\), finiteness of \(\pi\) gives a finite map of normalizations
\[
q_B:\widetilde B\longrightarrow\widetilde\Gamma_3\simeq\mathbb A^1,
\qquad \delta_B=\deg(q_B)\ge1.
\]
At a point (b\in\widetilde B) over \(\alpha\in Z_i\), let
(m_i(\alpha)=\operatorname{ord}_{\alpha}(\varphi_i)). On the smooth source
completion described below, let (C_B) be the strict transform of
\(\widetilde B\). Define the complete local term
\[
S_{i,B,b}=\sum_{D\ni b}m_{i,D}\,I_b(C_B,D),
\]
where the sum runs over every component (D) of the resolved zero divisor of
(g_i\circ\pi), with its full multiplicity (m_{i,D}), including retained
source components, missing components, and exceptional components. The point
(b\) is identified with the corresponding point on (C_B\).

Then the following hold:

1. The smooth projective completion of \(\widetilde B\) is \(\mathbb P^1\),
and (q_B) extends to a degree-\(\delta_B\) morphism
\(\bar q_B:\mathbb P^1\to\mathbb P^1\).
2. For every (i\in\{0,1\}), every \(\alpha\in Z_i\), and every
(b\in q_B^{-1}(\alpha)),
\[
S_{i,B,b}=m_i(\alpha)e_b(\bar q_B).
\]
Consequently, for any finite set (A\subset Z_0\cup Z_1\) of distinct finite
roots,
\[
\sum_{\alpha\in A}\sum_{b\in\bar q_B^{-1}(\alpha)}
\left(\frac{S_{i(\alpha),B,b}}{m_{i(\alpha)}(\alpha)}-1\right)
\le 2\delta_B-2,\tag{1}
\]
where (i(\alpha)\) is the unique index with \(\alpha\in Z_i\).
The root sets are disjoint because \(\varphi_1=\varphi_0+\kappa\) and
\(\kappa\ne0\).

The weighted terms on a fixed (B) therefore arise from one rational map;
they cannot be specified independently. Inequality (1) is only a partial
ramification sum. Equality (2\delta_B-2) holds when summed over every point
of the projective source, including points over target infinity.

## Proof

The reviewed actual-source completion resolves the projective extension of the
same polynomial map by point blowups supported on the original source line at
infinity. Its full boundary is the total transform of that line, hence each
boundary component on the smooth completion is rational. In the Stein
factorization, the smooth completion maps properly and birationally to the
normal finite middle surface, and is an isomorphism over the retained open
source (X). The strict transform of a prime (B\subset Y\setminus X) is
therefore a boundary component: its generic point lies outside (X), and the
proper birational map is birational on that component. It is one of the
rational components just described. Thus (\widetilde B\simeq\mathbb P^1\).
This identifies each actual normalizer prime with the same source-boundary
valuation under the reviewed completion; no abstract boundary curve is
substituted.

The reviewed third-component result gives
\(\widetilde\Gamma_3\simeq\mathbb A^1\), whose smooth projective completion is
\(\mathbb P^1\). The finite map (q_B) between affine normalizations extends
to a morphism between their smooth projective completions, preserving its
degree; call it \(\bar q_B\).

At (b\mapsto\alpha\), orders under composition give
\[
\operatorname{ord}_b((g_i\circ\pi)|_{\widetilde B})
=e_b(\bar q_B)\operatorname{ord}_{\alpha}(\varphi_i).
\]
On the smooth completion, restrict the full resolved divisor
\(\operatorname{div}_0(g_i\circ\pi)=\sum_Dm_{i,D}D\) to (C_B\). Since
(g_i\) does not vanish identically on \(\Gamma_3\), the restriction is a
zero-dimensional divisor, and its coefficient at (b) is exactly the sum
of local intersection multiplicities
\(\sum_{D\ni b}m_{i,D}I_b(C_B,D)=S_{i,B,b}\). This proves the local
identity with every component multiplicity included.

Riemann--Hurwitz for \(\bar q_B:\mathbb P^1\to\mathbb P^1\) gives
\(\sum_{b\in\mathbb P^1}(e_b-1)=2\delta_B-2\). Restricting that nonnegative
sum to the points above the distinct roots in (A), and using the local
identity, proves (1).

## Consequence and remaining gap

The reviewed chart calculation fixes the generic coefficients
\(m_{0,M_0}=m_{1,M_1}=3\) for the two named actual first-exceptional primes.
If such a component meets this particular (B) over a simple root, its
contribution is at least three; the exact local identity then forces
(e_b(\bar q_B)\ge3\), spending at least two units of the budget in (1).
This conditional statement does not identify which (B) meets (M_i), at
which root, or what other components meet there. At a multiple root, the
factor (m_i(\alpha)) must be retained when inferring ramification.

This adds actual-source information absent from abstract finite-normalizer
controls: every relevant boundary normalization is rational. It does not
determine \(\delta_B\), its ramification profile, the incidence of (M_0,M_1\)
with a given (B), or the complete local terms at every root. The first
unsupported bridge is now the actual-source incidence and ramification data
for all branches over all finite roots, including every other source or
missing component. No (m=9\) exclusion follows.

## Curve-level control only

In the frozen target frame
\(H=y^2-x(x-3/4)^2\), \(\kappa=1/16\),
\(\nu_3(z)=(z^2,z^3+z)\), the two restrictions have root patterns
\((2,1,1)\) and \((1,1,1,1)\). Choose a simple root (a\in Z_0\) and a
root (b\in Z_1\). The map
\[
q(u)=a+(b-a)\frac{u^3}{u^3+1}
\]
has degree three. Its only ramification points are (u=0\), of index three
over (a\), and (u=\infty\), of index three over (b\): differentiating
shows the only finite critical point away from poles is (u=0\), and in the
local parameter (1/u\) the order over (b\) at infinity is three. The
three poles (u^3=-1\) are unramified and map to target infinity. Hence
\(\mathbb P^1\setminus\{u^3=-1\}\to\mathbb A^1_z\) is finite of degree three.
The local terms over (a,b\) are tripled, while terms over the other roots
are not, since those roots are not branch values.

This is only a curve map with a local divisor profile. It is not a finite
surface normalizer, an open plane source, or a Keller pair, and does not meet
the complete actual-source hypotheses. It records that rationality plus the
two named order-three terms alone do not fill the incidence gap.

**Disposition: NARROWED.** The next requirement is a theorem determining the
actual ramification and incidence of \(q_B\) from the unchanged polynomial
source and full Jacobian. No source realization, full-premise control,
(m=9\) exclusion, or JC2 conclusion is claimed.
