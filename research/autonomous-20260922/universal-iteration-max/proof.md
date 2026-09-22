# Exact symplectic maps and autonomous Hamiltonian flows

Status: AUTHOR-PROOF; independent review pending. Owner: recovered
`universal_iteration_max`, completed by `finish_flow_argument_low`.
Source revision: `f43084fb6918dff2ad4623461d145d5da48d1c9d`.
The recovered author entry is thread `01a0c88c-38f5-7262-b8f7-6a5e2bfc3bd5`,
final derivation at 2026-09-22 10:39:51 UTC. This note freezes that derivation;
it does not assert the earlier iteration-tower claims.

The consumer is the Hamiltonian-completeness route in PLAN. Its proposed
implication from a polynomial Liouville primitive to an autonomous flow
fails on the original plane, even for an invertible linear Keller map.
This strengthens the scope of the higher-dimensional cotangent control:
no dimension transfer or hypothetical noninvertible source is needed.
The first checkpoint is the obstruction at the unique fixed point.

## An autonomous-flow obstruction

Use the convention \(\iota_{X_H}(dx\wedge dy)=dH\), so
\(X_H=H_y\partial_x-H_x\partial_y\).

**Theorem.** The polynomial automorphism
\[
 F(x,y)=(-x+y,-y)
\]
has Jacobian one and a polynomial primitive for
\(F^*(u\,dv)-x\,dy\), but is not the time-one map of any autonomous
holomorphic Hamiltonian vector field, even locally near its fixed point.
Here a local time-one representation requires a flow defined along the
time interval from zero to one for a neighborhood of that point.

**Proof.** Its inverse is \(F^{-1}(u,v)=(-u-v,-v)\), and
\[
 F^*(u\,dv)-x\,dy=-y\,dy=d(-y^2/2).
\]
Suppose that \(F=\phi_1\) for such a vector field \(X\). Autonomous
flow invariance gives \(D\phi_1(z)X(z)=X(\phi_1(z))\). At the fixed
point zero, therefore,
\[
 MX(0)=X(0),\qquad M=\begin{pmatrix}-1&1\\0&-1\end{pmatrix}.
\]
Since \(M-I\) is invertible, \(X(0)=0\). The variational equation
along this equilibrium gives \(M=\exp A\), where \(A=DX(0)\).
Hamiltonian vector fields have zero divergence, hence \(\operatorname{tr}A=0\).
The eigenvalues of \(A\) are consequently \(\lambda,-\lambda\).
Spectral mapping for the matrix exponential forces
\(e^\lambda=e^{-\lambda}=-1\), so
\(\lambda=(2k+1)\pi i\) for some integer \(k\). These eigenvalues
are distinct. Thus \(A\) is diagonalizable, and \(\exp A=-I\),
contrary to the nonzero upper-right entry of \(M\). This proves the claim.

The actual primitive \(H=-y^2/2\) generates the complete shear
\(\phi_t(x,y)=(x-ty,y)\). Its time-one map is visibly different from
\(F\). Exactness supplies a scalar primitive, not the proposed generator.

## The surviving time-dependent construction

Let \(G:\mathbb C^2\to\mathbb C^2\) be a polynomial map with
\(G(0)=0\), \(DG(0)=I\), and \(\det DG=1\). These normalizations
are obtainable from any Keller map by affine target changes. Set
\[
 G_t(z)=t^{-1}G(tz),\quad G_0(z)=z,\qquad
 V_t(z)=-DG_t(z)^{-1}\partial_tG_t(z).
\]
All coefficients are polynomial in \((t,z)\): the inverse matrix is its
adjugate because its determinant is one. The vector field is Hamiltonian
for each \(t\). To verify this without presuming global inversion, write
\(G_t=(P,Q)\) and \(W=DG_t^{-1}\partial_tG_t\). Then
\[
 W=(Q_y\dot P-P_y\dot Q,-Q_x\dot P+P_x\dot Q),
 \qquad \operatorname{div}W=\partial_t(P_xQ_y-P_yQ_x)=0.
\]
Polynomial closed one-forms on the plane have polynomial primitives
(integrate their coefficients in one variable and correct in the other),
so \(\iota_{V_t}(dx\wedge dy)\) has such a primitive, polynomial in
\(t\) as well.

For every trajectory on its interval of existence,
\[
 \frac{d}{dt}G_t(z(t))=0.
\]
Consequently, **conditional on existence through \(t=1\) for every
initial point**, its endpoint supplies a global analytic right inverse
of \(G\). The polynomial formula for \(V_t\) proves local existence,
not that conditional hypothesis. No bound excluding escape for this
particular family has been proved here. The autonomous counterexample
does not refute this time-dependent route.

## Generic periodicity does not prove completeness

The separate polynomial Hamiltonian \(H=y(1+x^2)\) gives
\[
 X=(1+x^2)\partial_x-2xy\partial_y.
\]
For real time and initial point \((x_0,y_0)\), its solution, as long as
the denominator is nonzero, is
\[
 d(t)=\cos t-x_0\sin t,\quad
 x(t)=\frac{x_0\cos t+\sin t}{d(t)},\quad
 y(t)=y_0d(t)^2.
\]
Direct differentiation verifies both differential equations and the initial
values. If \(x_0\notin\mathbb R\), the denominator has no real zero;
these solutions exist for all real time and are \(\pi\)-periodic.
This includes \(x_0=\pm i\). The exceptional set
\(\{x_0\in\mathbb R\}\times\mathbb C\) has zero four-dimensional
Lebesgue measure. For every real \(x_0\), however, \(d(t)\) vanishes
at a positive finite time, while the numerator of \(x(t)\) does not;
the trajectory escapes. Thus uniform almost-everywhere periodicity in
real time does not imply completeness. This field is a recurrence control,
not a claimed member of the special \(V_t\) family above.

## Scope and verification

The displayed identities and the two-by-two matrix argument are exact
certificates over \(\mathbb C\); no finite search or numerical evidence
is used. The autonomous obstruction also applies to every holomorphic
divergence-free vector field in two variables. It does not exclude
time-dependent Hamiltonian isotopies, compositions of autonomous flows,
or a route restricted to additional normalized hypotheses. No result here
proves or refutes unrestricted JC2. Independent review must reconstruct
the fixed-point argument and keep the completeness assumption explicit.
