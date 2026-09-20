# RNS repair rigidity and the failed descent

20 September 2026. **AUTHOR-DERIVATION; INDEPENDENT-PASS-WITH-SCOPE.**

The invention pass was read against `origin/main@2a0b5653`; the two fresh
Luna audits were run after `origin/main@c4515e65`. This note records only the
surviving identities. It does not prove the RNS residual, JC2, or a
counterexample.

## Hypotheses

Use the literal proper-power RNS setup

\[
B=x^{u/g}y^{v/g},\quad P=p(B)+U^\circ,\quad Q=q(B)+V^\circ,
\quad J(P,Q)=1,
\]

with \(u/g,v/g>0\), \(B\) primitive, \(\rho=\deg p=gr\),
\(\sigma=\deg q=gs\), \(1<r<s\), and \(\delta=\sigma-\rho>0\). Put

\[
c=\beta s,\qquad f(T)=cT^\delta p(T)-r q(T),
\]
\[
W^\circ=rQ-cB^\delta P+f(B)=rV^\circ-cB^\delta U^\circ.
\]

The preceding reviewed upper-face lemma supplies, for every strictly positive
weight in the literal rectangles,

\[
\nu-\mu=\delta\deg(B),\qquad
V^\circ_\nu=(c/r)B^\delta U^\circ_\mu,
\]
and hence \(\deg W^\circ<\nu\).

## Repair-rigidity lemma

Let \(D=J(B,P)\). Then \(D\ne0\): otherwise the primitive-monomial
kernel gives \(P\in\mathbf C[B]\), forcing the RNS Keller equation to have a
nonconstant factor. Since \(dB(0)=0\), \(D(0)=0\), so \(D\) is a nonunit.

Direct Leibniz expansion gives the exact identity

\[
J(P,W^\circ)=r+\Lambda D,
\qquad
\Lambda=c\delta B^{\delta-1}P-f'(B).
\tag{1}
\]

The noncentral term in \(\Lambda\) is nonzero, so (1) is nonconstant and
has value \(r\) at the origin. Consequently no two polynomials in
\(\mathbf C[P,W^\circ]\) have a nonzero constant Jacobian: the chain rule
would multiply their Jacobian by the nonconstant factor in (1).

More precisely, for \(\lambda\ne0\) and \(\Phi\in\mathbf C[T_1,T_2]\),
set \(Z=\lambda W^\circ+\Phi(P,B)\). Then

\[
J(P,Z)=\lambda r+\bigl(\lambda\Lambda-\Phi_B(P,B)\bigr)D.
\tag{2}
\]

Because \(P,B\) are algebraically independent, (2) is constant exactly
when

\[
\Phi(T_1,T_2)=\lambda(cT_2^\delta T_1-f(T_2))+\psi(T_1),
\]

and then

\[
Z=\lambda rQ+\psi(P).
\tag{3}
\]

Thus a polynomial correction in \(P,B\) restores a constant Jacobian only
by undoing the coupled cancellation, up to the ordinary target shear
\(Q\mapsto Q+\psi(P)\).

## Positive-face consequence

For the Jacobian-one normalization \(\lambda=1/r\), a target-legal repair
has the form \(Q+\psi(P)\). If it remains in the original Q-rectangle,
the coprime exponents force \(\deg\psi\,\rho<\sigma\); equality would
require \(\deg\psi=s/r\), impossible. Every noncentral term of
\(\psi(P)-\psi(p(B))\) contains a factor \(U^\circ\), hence has positive
weight at most

\[
(\deg\psi-1)\rho\deg(B)+\mu<\delta\deg(B)+\mu=\nu.
\]

Therefore the exposed noncentral face of \(V^\circ\) is unchanged. Any
finite sequence of these fixed-\(P,B\) repairs has the same property.

## Review verdict and first gap

Fresh Luna reviews pass (1)--(3), the primitive-kernel and nonunit steps, the
positive-face inequality, and the southwest, automorphism, localized,
\(F_m/G_N\), and signed-face controls at their scopes.

The result **does not** construct a Keller-preserving descent. It rules out a
substantial proposed class of descents. The exact first unsupported bridge is

\[
\boxed{
\text{the coupled upper-face drop forces a legal generator change inside the
literal rectangles that lowers the next residual.}
}
\]

The theorem does not classify changes of the first generator, nonconstant
coefficients multiplying \(W^\circ\), extra generators, excursions outside
the rectangles, signed/zero/axis weights, nonprimitive \(B\), or \(r>s\)
without first swapping and renormalizing components.

The southwest polynomial control has the upper drop but nonconstant Jacobian;
the automorphism control is repaired exactly by undoing the cancellation;
localization can make the Jacobian-content factor a unit. None is an actual
Keller counterexample.

**Verdict: NEW STRUCTURAL LEMMA WITH CLEAR NEXT BRIDGE.**
