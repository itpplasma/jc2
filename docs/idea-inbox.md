# Plane Jacobian proof ideas

## 1. The tree of tangent directions on a degenerating source line

**Status: REFUTED** — [lane-20261212-tangent-tree-obstruction.md](lane-20261212-tangent-tree-obstruction.md).
At \((M,a,e)=(2,3,2)\) with all three cube-root conjugates \(s\mapsto\zeta_3 s\),
explicit globally polynomial pairs \(P=u_N^2+s_N\), \(Q=u_N^3+\frac{3}{2}s_N u_N\)
in \(\mathbb C[X,Y]\) (built from \(U_0=\frac13(X^3Y^2-1)X^2Y\) and \(S_1=XY\))
are curl-free everywhere, glue across the entire tree, have limiting cusp
\((u^2,u^3)\) with reduced tangent map \([2:3u]\) of degree \(1\), have
\(\operatorname{ord}_s F_X=1=a-M\), and satisfy \(\det(F_X,F_Y)=-\frac12+O(s^N)\)
to arbitrary finite order \(N\) (explicitly \(-\frac12+10s^2u^2+O(s^3)\) at \(N=2\)).
No finite-order truncation inequality on the tangent tree can exclude \(e\le M\).

**Claim to test.** At every pole of the [forced coordinate](../research/experiments/cross-library/forced-ramified-direction-20261117/result.md),
choose source coordinates \(X,Y\) of orders \(-M,a\) with \(a>M\).
Write \(e\) for the ramification index. Exclude \(e\le M\) by tracking
the entire rational map of tangent directions as \(Y\to0\). This would
give \(b=\min\lceil e/M\rceil\ge2\) over these poles. The stronger
target is exclusion of every such pole, which suffices by C23.

**Mechanism.** For outputs \(F=(P,Q)\) with Jacobian \(\kappa\ne0\)
put \(Y=s^a\). Over the Laurent series field in \(s\), resolve
\[
 G=[P_X:Q_X]\colon\mathbb P^1_X\to\mathbb P^1.
\]
Mark infinity and the roots of three generic linear combinations of
\(P_X,Q_X\). Keep on every component both the degree of the reduced
map and the common order of the two entries before cancellation.
At the component of the missing divisor use the expansion
\[
 X=h(s)+s^{e-a}u,\qquad \operatorname{ord}_s h=-M.
\]
Here the exponent follows by comparing the area forms in \((s,u)\).
For the limiting output curve \(F_0(u)\),
\[
 s^{e-a}F_X\longrightarrow F_0'(u).
\]
Thus a bad component carries order \(a-e\ge a-M>0\) at radius
exponent \(e-a<0\). Its reduced tangent map has positive degree
because the image is not a line. Count its degree after removing
the common factor of the derivatives.

**First gap.** Prove a bound on the common order along this path using
the *second* column of the polynomial frame. In each chart subtract
\(X_s F_X\) from the derivative of the transformed output at fixed
\(u\) and divide by \(a s^{a-1}\) to recover \(F_Y\). Require the
same two polynomial columns on adjacent charts, including
\(\partial_Y F_X=\partial_X F_Y\) and
\(\det(F_X,F_Y)=\kappa\). Seek a telescoping inequality giving
\(\operatorname{ord}_s F_X<a-M\) at every nonconstant tangent component
of this type. Degree conservation alone loses the common order.

**Cheapest falsifier.** Start with \((M,a,e)=(2,3,2)\) and its
conjugate centres under \(s\mapsto\zeta_3s\), where \(\zeta_3\) is a
primitive cube root of unity. Try gluing the two columns at their
parent with the determinant fixed through order zero. A surviving
model kills any inequality using only that truncation. Include all
three conjugates.

**Library difference.** C23 counts poles of a coordinate. R1 permits
finite local jets. The proposed invariant also keeps the scalar removed
from a rational tangent map at each vertex and compares sibling branches
using one curl-free polynomial frame. The [line-degree identity](../research/experiments/cross-library/line-degree-ratio-20261211/result.md)
discards these factors.

## 2. A moving critical-value equation for the inverse branches

**Status: WALL** — [lane-20261212-moving-critical-values.md](lane-20261212-moving-critical-values.md).
Verified exact identities \(H_t=Q(r,Y)\), \(Q_X(r,Y)=-\kappa/H_Y\),
\(r_t=-H_Y H_{tt}/\kappa\), generic squarefreeness of \(P_X+tQ_X\) (from
\(\gcd(P_X,Q_X)=1\)), and the frozen-principal-part corollary (bounded \(H\)
forces \(r_t=O(Y^{-1-\alpha})\), so \(r_0(Y)\) is \(t\)-independent).
Confirmed split clusters with unbounded \(H,H_t\) on \(F_1,F_3\).
Wall: in generic linear coordinates, a missing prime \(E\) has linear
translation \(r_0(Y)=c_E Y\) while target-infinity roots have a different slope
\(c_W Y\ne c_E Y\) (by C23); the Packet 1 polynomial family realizes a split
bounded-\((H,H_t)\) cluster with exact affine \(t\)-dependence and
\(r_t=-H_Y H_{tt}/\kappa+O(Y^{-N/2})\) to arbitrary order \(N\). Closing the
gap requires a global coupling between bounded and unbounded clusters.

**Claim to test.** In generic linear source coordinates \(X,Y\), scale
\(P\) to be monic of degree \(d\) in \(X\), and write \(\kappa\) for
the resulting Jacobian. Seek to show that polynomial evolution in
\(Y\) of all the critical values forces every inverse branch over
bounded \((P,Q)\) to stay bounded. Properness would finish the target.

**Mechanism.** On the simple-root locus let \(r_i(Y)\) be the roots of
\(P_X\), and \(c_i=P(r_i,Y)\). Write a prime for differentiation in
\(Y\). Polynomial division gives a polynomial part \(B\) and
\[
 \frac{Q_X}{P_X}
 =B-\kappa\sum_i\frac{1}{c_i'P_{XX}(r_i,Y)(X-r_i)}.
\]
The velocities \(c_i'=P_Y(r_i,Y)\) are units on the affine critical
curve. Now replace \(P\) by \(P+tQ\) before division. For a critical
value \(H(t,Y)\) at a moving root \(r\), differentiation gives
\[
 H_t=Q(r,Y),\qquad r_t=-H_Y H_{tt}/\kappa.
\]
Consequently the principal parts of the moving roots are integrals
of products of derivatives of the critical values. Their symmetric
functions are also the coefficients of \(P_X+tQ_X\) divided by its
leading coefficient.

**First gap.** At \(Y=\infty\) classify clusters with bounded
\(H,H_t\) using this evolution and the affine dependence on \(t\)
of the *unnormalized* root polynomial. Test whether a divergent
common translation of a cluster must extend to all roots and hence
be removable by a source shear. A separate necessary bridge is to
capture every escaping sheet by such a cluster. Use the tangent
direction of its limiting image to choose \(t\), allowing a varying
root near that direction.

**Cheapest falsifier.** Compute the root motion for
\(P=X+(Y+X^2)^2, Q=Y+X^2\) and then after another triangular
automorphism. Reject any translation criterion that detects a split
cluster without requiring bounded \(H,H_t\). Check repeated roots
before extending the simple-root calculation.

**Library difference.** The [G14 discriminant](../research/coord-20260924/G14-source-critical-value/result.md)
uses critical values on a fixed nonproper curve. Here the roots live
on source lines and move with the target pencil. G8 gives exactness
on an output fibre. It does not impose the affine dependence of the
root polynomial on the pencil parameter.
