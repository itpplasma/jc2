# Coupled RNS upper-face drop

20 September 2026. **AUTHOR-DERIVATION, INDEPENDENT-PASS-WITH-SCOPE (review 185).**

Base of the Astra packet: \`main@01ca7333cffc8d636581de09907ae570ff6697\`.
This note records a positive-weight structural lemma for the literal
proper-power RNS residual. It is not a proper-power exclusion and gives no
JC2 conclusion.

## Setup and exact identity

Let \(B=x^{u/g}y^{v/g}\), where \(g=\gcd(u,v)\), and write

\[
H=B^g,\qquad \rho=gr,\quad \sigma=gs,\qquad 1<r<s,\quad (r,s)=1.
\]

Project a polynomial to its monomials in \(\mathbf C[B]\). After separating
that central part, write the same source pair as

\[
P=p(B)+U^\circ,\qquad Q=q(B)+V^\circ,
\]
\[
p(B)=B^\rho+\Pi U,\qquad q(B)=\beta B^\sigma+\Pi V,\qquad
\Pi U^\circ=\Pi V^\circ=0.
\]

The residual equation is exactly
\[
p'(B)J(B,V^\circ)-q'(B)J(B,U^\circ)+J(U^\circ,V^\circ)=1. \tag{1}
\]
The coupled exposed residual is
\[
W^\circ=rV^\circ-\beta s B^{\sigma-\rho}U^\circ. \tag{2}
\]
The primitive monomial kernel used below is
\[
\ker J(B,-)=\mathbf C[B]. \tag{3}
\]

## Positive-weight upper-face theorem

Fix a positive weight \(\omega=(a,b)\), \(a,b>0\), and put
\[
d=\deg_\omega B,\quad \mu=\deg_\omega U^\circ,\quad
\nu=\deg_\omega V^\circ,\quad \tau=a+b.
\]
For the literal RNS rectangles,
\[
\mu<\rho d,\qquad \nu<\sigma d. \tag{4}
\]
If the exposed upper faces are nonzero, then necessarily
\[
\nu-\mu=(\sigma-\rho)d, \tag{5}
\]
and their faces satisfy
\[
V^\circ_\nu={\beta\sigma\over\rho}B^{\sigma-\rho}U^\circ_\mu
={\beta s\over r}B^{\sigma-\rho}U^\circ_\mu. \tag{6}
\]
Consequently,
\[
J(U^\circ_\mu,V^\circ_\nu)
={\beta\sigma(\sigma-\rho)\over\rho}
 B^{\sigma-\rho-1}U^\circ_\mu J(U^\circ_\mu,B)\ne0. \tag{7}
\]
In particular \(W^\circ\ne0\), and
\[
\deg_\omega W^\circ<\nu. \tag{8}
\]

### Proof

The three candidate Jacobian weights in (1) are
\[
A=\rho d+\nu-\tau,\qquad
B_0=\sigma d+\mu-\tau,\qquad
C=\mu+\nu-\tau.
\]
By (4), \(A-C=\rho d-\mu>0\) and \(B_0-C=\sigma d-\nu>0\).
If one of \(A,B_0\) strictly dominates the other, its top term must vanish;
(3) would put the corresponding face in \(\mathbf C[B]\), contrary to the
central projection. Hence the two dominant terms tie, giving (5) and the
coefficient relation (6). Direct differentiation gives (7); its coefficient
is nonzero because \(\beta\ne0\), \(\sigma>\rho\), and
\(J(U^\circ_\mu,B)\ne0\) for a noncentral face. Equation (8) follows because
the degree-\(\nu\) part of (2) cancels by (6).

## A second valid rigidity fact

At the source origin \(dB(0)=0\). Moreover \(1,P,Q\) are linearly independent
over \(\mathbf C(B)\): a relation would, after clearing denominators and
differentiating, force the nonzero Jacobian \(J(P,Q)=1\) to vanish. Therefore
no nonconstant central perturbations preserve the Jacobian:
\[
J(P+f(B),Q+g(B))=J(P,Q)=1
\quad\Longrightarrow\quad f,g\in\mathbf C. \tag{9}
\]
The statement is interpreted after clearing rational coefficients; it is not a
pointwise evaluation of a rational relation at \(B=0\).

## Controls and exact boundary

The southwest-corner control is non-Keller and does not satisfy the coupled
relation (2). Laurent/localized solutions can satisfy the action identities
but leave the literal polynomial rectangles. Triangular automorphisms show
that a charge or width invariant alone cannot be an obstruction: central
perturbations can preserve \(J=1\) outside the forbidden RNS sector. The
\(F_m\), \(G_N\), and nonmonic \(e=4\) controls are respectively non-Keller,
non-quasi-finite/non-Keller, and outside this RNS ansatz.

The first unsupported implication is exactly
\[
\text{strict upper-face drop of }W^\circ
\Longrightarrow
\text{a Keller-preserving polynomial descent inside the rectangles}. \tag{10}
\]
The factor \(B^{\sigma-\rho}\) need not be a target polynomial, so replacing
\(V^\circ\) by \(W^\circ\) is not a legal target automorphism. Signed or zero
weights, later generator changes, source coverage, and the passage from the
central projection to the original RNS support remain open.

## Finite verification tasks

1. Replay (1)--(8) for the recorded RNS coefficient examples, including the
noncentral-face nonvanishing condition.
2. Check (9) symbolically after clearing \(\mathbf C(B)\)-coefficients.
3. Construct an adversarial positive-weight pair with a new common generator
in the leading Jacobian-zero faces and test whether (10) can be repaired by a
legal shear or approximate-root step.

**Verdict:** NEW STRUCTURAL LEMMA WITH CLEAR NEXT BRIDGE.
