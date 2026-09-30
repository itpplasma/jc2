# Quadratic producer outside discriminant resonance

## Exact extension candidate

Let A=alpha(c)u^2+a(c)u+b(c), alpha!=0, b nonconstant, B in C[u,c],
J_(u,c)(A,B)=k u^m, k!=0, m>=1. Put D=a^2-4alpha b.
If deg D>deg alpha, then C[u,c] is finite over literal C[A,B].
No normal degree or coefficient degree bound is imposed on B.
This extends the monic result to nonconstant leading coefficients.
The exceptional stratum deg D<=deg alpha remains open; no selector
excludes it on arbitrary actual charts. Literal R is never localized.

## 1. Escapes with finite c

The map is dominant and quasi-finite: its only possible contracted
curve is u=0, where A=b(c) is nonconstant. The nonproper-value set is
empty or a pure curve (Jelonek 1993, Theorem 15). Every component has
an infinity Puiseux branch realizing its generic values.

Consider such a branch with u->infinity and c->c0 finite. If A is
nonconstant on its target image, use A=t as the generic image parameter.
The quadratic equation A(u,c)=t has a convergent Puiseux root c=c(t,u)
over an algebraic extension of C(t), with c bounded at u=infinity.
At fixed t, differentiation gives
 dB/du=-k u^m/A_c.
Since A_c has degree at most two in u and its coefficients stay bounded
on this branch, ord_u A_c<=2. It cannot vanish identically, since
A_c=0 and A_u=0 along a generic A-fiber would contradict J!=0.
Therefore the derivative has order >=m-2>=-1 and nonzero coefficient.
A Laurent-Puiseux B finite at infinity has derivative of order<-1;
order -1 is also impossible for a Laurent-Puiseux derivative. This
excludes every such generic branch.

If instead the component has constant A=t0, it is the vertical line
A=t0. Take its dicritical series c=phi(u,xi), with A-t0 of negative
u-order and B having a nonconstant finite limit. There is a horizontal
precursor psi for A-t0 before phi; B at that precursor has positive
order. This is the elementary precursor used in Chau, Theorem 1.2,
Section 5; Section 6 explicitly permits C((u))[c] without generic
source-coordinate assumptions. Here all series have bounded c at
u=infinity, so they fit the original fractional-series conventions.
Write B(psi,u)=p(xi)u^a+lower, a>0, and
(A-t0)(psi,u)=q(xi)+lower, deg q>0.
At phi's specialization xi0, p(xi0)=q(xi0)=0.
The leading determinant identity is j(xi)=const*p(xi)q'(xi), where
j is the leading coefficient of the Jacobian in these coordinates.
But J_(u,c)=k u^m has a nonzero constant leading coefficient in xi
for EVERY substitution c=psi(u,xi), a contradiction at xi0.
Thus no vertical component can arise from bounded c. This exclusion
retains every zero of alpha, including common zeros with a.

## 2. All c-infinity components are polynomial graphs

Let d=deg alpha and delta=deg D>d. The two roots of A=t are
 u_+=( -a+sqrt(D+4alpha t))/(2alpha),
 u_-=( -a-sqrt(D+4alpha t))/(2alpha).
Expand sqrt(D+4alpha t) at infinity by factoring the leading term of
D. Since delta>d, both expansions have coefficients in C[t], in
C[t]((c^-1/N)) for a common N. Their leading u terms have nonzero
constant coefficients independent of t: in the possible cancellation
of a leading term, the product of the roots is (b-t)/alpha, whose
leading coefficient is independent of t since b is nonconstant.
Both denominators A_u have order sigma=delta/2 and nonzero constant
leading coefficients. Along either branch,
 dB/dc |_A=t=k u^m/A_u.
Its leading order and coefficient are independent of t. If its order
is >-1, B has a pole; if it is -1, no Laurent-Puiseux primitive exists;
if it is <-1, B has a polynomial limit f(t) in C[t]. Expansions converge
uniformly on compact t sets. Thus each c-infinity nonproper component
is an entire graph B=f(A). Together with Section 1 and purity of the
nonproper set, these exhaust the components and all exceptional points.

## 3. Every such graph is the critical image

Fix one graph and set C=B-f(A). On its corresponding root v(c) of
A=t0, C has negative c-order. Here A_u(v,c) has order sigma=delta/2,
and alpha has order d<2sigma. For z=xi c^-sigma,
 A(v+z,c)=t0+A_u(v,c)z+alpha z^2
is bounded, so C(v+xi c^-sigma,c) has strictly negative order, with
polynomial coefficients in xi. Expand C(v+z,c)=sum d_i(c)z^i.
Some d_i with i>=1 is nonzero: otherwise C is a polynomial in c alone,
and C(v(c),c) having strictly negative c-order forces C=0, contradicting
J(A,C)=k u^m. This uses the active nonproper-graph hypothesis.
Now choose rho=min_(i>=1,d_i!=0)(-ord d_i/i)>-sigma.
The truncated precursor psi of v above rho, with free xi c^rho, has
 C(psi,c)=q(xi)+negative terms, deg q>0,
 A(psi,c)=p(xi)c^a+lower, a=max(sigma+rho,d+2rho)>0.
If both exponents coincide their leading terms give a nonzero quadratic
p; otherwise the indicated linear or quadratic term gives p.
At the specialization xi0 representing v, p(xi0)=q(xi0)=0.
The determinant calculation in result.md Section 3 gives
 j(xi)=-a p(xi)q'(xi).
As J=k psi^m, any nonzero prefix above rho would make j constant.
Hence that prefix vanishes, psi=xi c^rho, and xi0=0 since m>=1.
It follows C(0,c)=0 identically, exactly as in that section.
Therefore B(0,c)=f(b(c)). Two nonproper graphs f1,f2 must coincide,
because (f1-f2)(b(c))=0 and b is nonconstant. If the nonproper set is
nonempty it is exactly this one graph, and the whole critical image
lies on it.

## 4. Finiteness

Apply result.md Section 4 verbatim: after the literal target shear
C=B-f(A), outside C=0 there is a connected finite etale cover of
A1 x Gm, so the normalization is the cyclic affine plane C[A,w],
w^n=C. The normal source plane is an open subplane of it; its constant
units forbid a divisor in the complement, and normality plus affineness
forbid a codimension-two complement. Thus the map is finite, contradicting
nonempty nonproper set. Hence T/R is finite.

## Boundary and source accounting

Before this extension the producer required constant leading coefficient
and deg_u A=2 (with arbitrary deg_u B). Now arbitrary alpha is admitted
when delta>d. For actual charts the existing reciprocal-integrality
consumer applies once this producer's hypotheses hold. The square-root
resonance delta<=d is not excluded. There the leading coefficient of
sqrt(D+4alpha A) depends on A, so the finite image need not be a graph;
a cusp is not a cyclic-cover line. No new actual-source premise excludes
that stratum, nor charts with both primitive normal degrees >=3.
The covering degree used here remains [C(u,c):C(A,B)], distinct from
source degree and intrinsic ramification indices.

Primary premises additionally used:
- Z. Jelonek, The set of points at which a polynomial map is not proper,
  Ann. Polon. Math.58 (1993), Theorem15, printed p.259 (purity); local
  literature/jelonek-1993-nonproper.pdf, SHA256
  30b497466c1c27923a918db1c7277e90485667647fb3f2d6505f3f2c26ef420e.
- N.V. Chau, arXiv:0710.5212v1, Theorem1.2 and Sections5-6, printed
  pp.3,7-8; local literature/chau-arxiv-0710.pdf, SHA256
  177e9589273c01b2ed507b0d38381b33fdbe919236f39fca680c413be33e3311.
Only the bounded-c vertical precursor uses Chau's formal-coordinate
extension. The graph-to-critical-image bridge is derived directly.
