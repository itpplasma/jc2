# Scheme-theoretic source ideal on the full m=7 normalizer

**Disposition: NARROWED (AUTHOR-PROOF; exact named-scope identity).** In the reviewed m=7 carrier, the
pullback of the target line/cubic intersection ideal to the full finite
normalizer is exactly \( (P-x_*,R(Q)) \), before restricting to any missing
prime or resolving the boundary. Every subsequent scheme restriction and
normalization branch carries that same ideal. Its branch multiplicity is an
explicit minimum of local orders. This strengthens the location of the
previous ideal identity, but supplies no incidence census or bound on the
complete \(T_{iB}\) residual.

## Carrier and equations

Fix the reviewed actual m=7 Keller source, its full finite normalizer
\(\pi:Y\to\mathbb A^2_{P,Q}\), the common target frame, and the actual
third component \(\Gamma_3\) with every actual prime \(B\to\Gamma_3\).
Use the reviewed equations
\[
 g_1-g_0=c(X-x_*),\qquad c\in\mathbb C^*,\qquad
 R(Y)=g_0(x_*,Y)=g_1(x_*,Y),\quad \deg R=2.
\]
No target-only curve or unreviewed sibling result is used. Write
\[
 f=X-x_*,\quad \Delta=f\circ\pi=P-x_*,\quad
 r=R\circ\pi=R(Q),\quad h_i=g_i\circ\pi.
\]

## Exact target and full-normalizer ideal identities

Polynomial division by \(X-x_*\) gives polynomials \(k_i\) such that
\[
 g_i(X,Y)=R(Y)+(X-x_*)k_i(X,Y).
\tag{1}
\]
Together with \(g_1-g_0=cf\), this gives equalities of ideals in
\(\mathbb C[X,Y]\):
\[
 (f,g_i)=(f,R),\qquad (g_0,g_1)=(f,R),\qquad
 (f,g_0,g_1)=(f,R).
\tag{2}
\]
For the middle equality, \(f=c^{-1}(g_1-g_0)\) lies in \((g_0,g_1)\),
and (1) then puts \(R\) in that ideal. These are ideal equalities,
not equalities after taking radicals.

Extending (2) to the full normalizer gives
\[
 (\Delta,h_i)\mathcal O_Y
   =(\Delta,r)\mathcal O_Y
   =(h_0,h_1)\mathcal O_Y
   =(\Delta,h_0,h_1)\mathcal O_Y.
\tag{3}
\]
Thus the scheme-theoretic pullback of the target intersection
\(V(f,g_i)\) or \(V(g_0,g_1)\) is the same closed subscheme of \(Y\),
with ideal \((\Delta,R(Q))\). Equation (1) proves the identities in each
local ring \(\mathcal O_{Y,y}\), including singular points of \(Y\).
No smoothness, flatness, reducedness of the pulled-back scheme, or
set-theoretic argument is needed.

Ideal extension commutes with every later restriction: for the closed
subscheme \(B\subset Y\), its normalization \(\widetilde B\), and any
common resolution \(\rho:\mathcal X\to Y\), the image ideals are generated
by the images of the same two functions. In particular
\[
 (\Delta_B,h_i|_{\widetilde B})
   =(\Delta_B,R(Q_B))
   =(h_0|_{\widetilde B},h_1|_{\widetilde B}).
\tag{4}
\]
This is a scheme-theoretic restriction statement; it does not assert that
the full divisor of \(h_i\) equals the line divisor.

## Local multiplicities

Let \(y\in Y\) lie over \((x_*,\omega)\), where \(\omega\) is a root of
\(R\) of multiplicity \(m_\omega\in\{1,2\}\). Put
\(\eta=Q-\omega\). Locally \(R(Q)=u\eta^{m_\omega}\) with \(u\) a
unit, so the pulled-back ideal at \(y\) is exactly
\[
 \mathcal J_y=(\Delta,\eta^{m_\omega})\mathcal O_{Y,y}.
\tag{5}
\]
At a point whose target has \(P\ne x_*\), or has \(P=x_*\) and
\(R(Q)\ne0\), the ideal is the unit ideal. The full normalizer scheme is
therefore supported over the two-root divisor of \(R\), with a double-root
scheme retained when \(m_\omega=2\). Equation (5) specifies the actual
local multiplicity as the length of its local quotient; the finite map's
local branch distribution is not fixed by (5) alone.

For every branch point \(b\in\widetilde B\) above \(y\), let \(t\) be a
uniformizer, set
\[
 s_b=\operatorname{ord}_b(\Delta_B),\qquad
 e_b=\operatorname{ord}_b(Q_B-\omega).
\]
Then \(R(Q_B)=t^{m_\omega e_b}\cdot\text{unit}\), and (4) gives
\[
 \operatorname{length}_{\mathcal O_{\widetilde B,b}}
  {\mathcal O_{\widetilde B,b}\over(\Delta_B,R(Q_B))}
   =\min(s_b,m_\omega e_b).
\tag{6}
\]
This holds for each root, including a double root, and counts every
normalization branch separately. Write
\(D_{*,B}=\operatorname{div}_0(\Delta_B)\) and
\(D_{i,B}=\operatorname{div}_0(h_i|_{\widetilde B})\), with
\(\wedge\) denoting coefficientwise minimum. The length in (6) is the
common divisor multiplicity
\(D_{*,B}\wedge D_{0,B}=D_{*,B}\wedge D_{1,B}\); it does not identify
either individual order \(\operatorname{ord}_b h_i\) with \(s_b\).
The root multiplicity \(m_\omega\), branch order \(e_b\), source
ramification, and the coefficient three on the named \(M_i\) remain
distinct quantities.

## What normalization can change

The ideal identities (3)--(4) do not change under normalization, but quotient
lengths on a possibly singular \(B\) need not equal the sum of lengths on
\(\widetilde B\). Here is the exact correction, so no conductor term is
silently discarded. At a point \(y\in B\), put
\[
 A=\mathcal O_{B,y},\quad \bar A=\text{the semilocal normalization of }A,
 \quad C=\bar A/A,\quad J=(\Delta_B,R(Q_B))A.
\]
The conductor ideal is \(\mathfrak f=(A:\bar A)=\operatorname{Ann}_A(C)\).
All quotients below have finite length at a point of the common scheme. The
natural maps give the exact sequence
\[
 0\longrightarrow K\longrightarrow A/J
  \longrightarrow \bar A/J\bar A
  \longrightarrow C/JC\longrightarrow0,
 \qquad K=(J\bar A\cap A)/J.
\tag{7}
\]
Consequently
\[
 \operatorname{length}(A/J)-
 \sum_{b\mapsto y}\min(s_b,m_\omega e_b)
 =\operatorname{length}(K)-\operatorname{length}(C/JC).
\tag{8}
\]
The kernel \(K\) is the image of the normalization \(\operatorname{Tor}_1\)
map; explicitly it is the contraction excess \(J\bar A\cap A\) modulo
\(J\). The cokernel \(C/JC\) is the conductor-defect contribution.
Equations (7)--(8) are local algebra, not an assertion that these terms
vanish for an actual missing prime. They vanish when \(A\) is already
normal. No source data in the reviewed carrier evaluate them at singular
points of \(B\).

## Compatibility with the reviewed incidence ledgers

On the reviewed common resolution, for a line point \(b\) the branch
correspondence gives
\[
 s_b=\sum_{(j,\gamma)\in\mathcal C_B(b)}
       I_b(\widehat B,\widehat C_{j,\gamma})
       +\kappa_{B,b},
\]
where \(\kappa_{B,b}\) retains every vertical-missing and exceptional
coefficient and contact. Substitution in (6) gives the exact common-scheme
multiplicity
\[
 \min\!\left(
 \sum_{(j,\gamma)\in\mathcal C_B(b)}
       I_b(\widehat B,\widehat C_{j,\gamma})+\kappa_{B,b},
       \operatorname{ord}_b R(Q_B)
 \right).
\tag{9}
\]
Thus local pullback does not drop multiple fibre branches or vertical and
exceptional excess. At a reviewed vertical-only point, \(\mathcal C_B(b)
=\varnothing\), so \(s_b=\kappa_{B,b}\); the reviewed two-output
trichotomy then applies exactly as stated: if \(r_b=\operatorname{ord}_bR(Q_B)<s_b\),
\(\operatorname{ord}_b h_i=r_b\) for both \(i\); if \(r_b\ge s_b\),
both orders are at least \(s_b\) and their minimum is \(s_b\). This uses
that reviewed theorem only at its actual m=7 scope and does not assign the
vertical terms to cubic components.

## Contribution and residual limit

Beyond the prior set-theoretic support and the identity already proved on
\(\widetilde B\), (3) records the equality on the entire finite normalizer
before any restriction; this globalization is formal from the same reviewed
polynomial identities and adds no new source-incidence premise. Equations
(5)--(8) separate three objects that can otherwise
be conflated: the local scheme on \(Y\), its restriction to the possibly
singular prime \(B\), and the branch divisor on \(\widetilde B\). This
makes the only normalization-length correction explicit.

It does **not** bound the complete \(T_{iB}\). For the reviewed carrier,
\(\delta_B\) is the degree of \(\widetilde B\to\widetilde\Gamma_3\),
\(d_i\) is the degree of the restricted cubic polynomial, and \(I_{iB}\)
is intersection with the named marked prime \(M_i\); the remainder
\(T_{iB}\) sums all other retained, missing, and exceptional terms. The
scheme in (3) records only the common intersection of the two cubics with
\(P=x_*\). Off that line,
\(\Delta\) is a unit in the restricted ideal, so (3) places no condition
on an individual zero of \(h_i\). Even on the line, (6) controls only the
minimum of the two local orders. The full reviewed ledger
\(\delta_Bd_i=3I_{iB}+T_{iB}\) still includes every individual cubic
zero. Neither

**First gap:** actual same-source incidence and local equations for every
\(B\)-point, including singular points of \(B\), plus a separate bound
for the residual individual cubic divisors. The reviewed formulas determine
the common ideal but do not evaluate its source-specific distribution or the
normalization defect in (8).

**Falsifier:** a source-valid m=7 point with \(g_1-g_0\ne c(P-x_*)\), or
with a branch multiplicity inconsistent with (6), would refute the claim at
its named scope. A nonnormal actual \(B\) for which (8) has nonzero right
side would refute any stronger identification of raw quotient lengths with
normalized branch counts; it would not refute the ideal identity.

**Consumer:** \(ROW8C_GEOM_CONSUMPTION\) / \(NORMALIZER_DIVISOR_BRIDGE\),
m=7 scope only. The result is a source-side scheme refinement; it closes no
parent node, excludes no m=7 carrier, and says nothing for m=9, unrestricted
row 8c, or JC2.
