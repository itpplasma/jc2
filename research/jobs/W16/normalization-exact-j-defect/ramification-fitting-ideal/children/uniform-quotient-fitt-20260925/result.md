# Uniform Fitting-minor vanishing at actual quotient points

25 September 2026. Conditional local theorem for every actual quotient point
in one admitted W16 source. It supplements the divisorial Fitting ledger with
a pair-uniform codimension-two vanishing bound. It does not determine the
exact point correction or construct a Keller source.

## Carrier and notation

Keep the literal actual-source data
\[
 R=\mathbb C[P,Q]\subset S=\mathbb C[x,y],\quad
 K_0=\operatorname{Frac}(R),\quad K_{\rm source}=\operatorname{Frac}(S),
\]
and \(A\) the integral closure of this \(R\) in \(K_{\rm source}\), with
\(R\subset A\subset S\) and the reviewed open
\(X=\operatorname{Spec}(S)\subset Y=\operatorname{Spec}(A)\).
Retain the complete set of actual missing primes \(p_i=I(M_i)\), with their
own chart data \((q_i,e_i,g_i)\). The following statement applies
separately to every actual \(i\) with \(g_i>1\); it does not replace \(p_i\)
by a prime of a Kummer cover.

At such an \(i\), the completed chart cover has ring
\(T_i=\mathbb C[[u_i,c_i]]\), and the completed local ring of the actual
normalization at the quotient point is
\[
 B_i=T_i^{\mu_{g_i}},\qquad
 (u_i,c_i)\longmapsto(\epsilon u_i,\epsilon^{-e_i}c_i),
\]
where \(g_i\mid q_i\) and \(\gcd(g_i,e_i)=1\). The map
\(B_i\to T_i\) is the chart quotient map. \(T_i\) is used only as this
cover chart; its field is not identified with \(K_{\rm source}\).

## The uniform relation

Let \(H_i\) be the invariant semigroup
\[
 H_i=\{(a,b)\in\mathbb Z_{\ge0}^2:
             a-e_i b\equiv0\pmod {g_i}\}.
\]
Choose its minimal additive generators, equivalently a Hilbert basis
\((a_{ij},b_{ij})_{j=1}^{N_i}\), and put
\(z_{ij}=u_i^{a_{ij}}c_i^{b_{ij}}\). Then
\[
 B_i=\mathbb C[[z_{i1},\ldots,z_{iN_i}]]/I_i,\qquad I_i\subset
 (z_{i1},\ldots,z_{iN_i})^2.
\]
There are at least three Hilbert basis elements. Indeed,
\((g_i,0)\) and \((0,g_i)\) are indecomposable, as is
\((\bar e_i,1)\), where \(1\le\bar e_i<g_i\) and
\(\bar e_i\equiv e_i\pmod {g_i}\). The last pair is invariant and cannot
split into nonzero invariant pairs: a summand with second coordinate zero
would have first coordinate at least \(g_i>\bar e_i\). Thus \(N_i\ge3\).

Let \(\bar P_i,\bar Q_i\in B_i\) be the actual target germs centered at the
image of this quotient point. A presentation of
\(\Omega_{B_i/\widehat R_i}\), with
\(\widehat R_i=\mathbb C[[U,V]]\) mapping to
\((\bar P_i,\bar Q_i)\), gives \(\operatorname{Fitt}_0\) by the \(N_i\)-by-
\(N_i\) minors of
\[
 \begin{bmatrix}
   \partial F_{i,\ell}/\partial z_{ij}\\
   \partial\bar P_i/\partial z_{ij}\\
   \partial\bar Q_i/\partial z_{ij}
 \end{bmatrix},
\]
where \(F_{i,\ell}\) generate the toric relation ideal. Because
\(I_i\subset(z)^2\), every relation-Jacobian row vanishes at the quotient
point. The two target rows have rank at most two there. Since \(N_i\ge3\),
every maximal minor vanishes there. Therefore, for the completed local
Fitting ideal \(\mathfrak d_i\),
\[
 \boxed{\mathfrak d_i\subset \mathfrak m_i,}
 \qquad
 \boxed{\mathfrak d_iT_i
       \subset \mathfrak m_iT_i
       =(z_{i1},\ldots,z_{iN_i})T_i
       \subset (u_i,c_i)^{\nu_i},}
\]
where
\[
 \nu_i=\min\{a+b>0:(a,b)\in H_i\}\ge2.
\]
This uses the same actual quotient point for the invariant presentation and
the two target rows; it is not a smooth-cover \(N=2\) computation.

## Compatibility with the exact-J divisorial ledger

The source exact-J equation, pulled back only to this admitted chart, is
\[
 J_{(u_i,c_i)}(\bar P_i,\bar Q_i)
       =-q_i\kappa\,u_i^{e_i-1}.
\]
It retains its literal source origin; no Kummer chart field is substituted
for \(K_{\rm source}\). The reviewed actual-normalization Fitting result also
gives
\[
 \bigl(\mathfrak d_iT_i\bigr)^{**}=(u_i^{e_i-1})
\]
at height one. The new containment is point-local and compatible with this
saturation: it supplies a uniform lower bound on the ordinary
\((u_i,c_i)\)-adic order of the pulled-back point ideal, while the saturation
records only the generic boundary order. It does not claim equality with
\((u_i,c_i)^{\nu_i}\), determine the additional monomial factors, or force a
specific excess over the divisorial hull for every \((g_i,e_i)\).

## Scope

The bound follows from the reviewed invariant action and the two actual
target germs. The condition \(R\subset A\subset S\) identifies these as the
literal Keller target germs in the actual normalization; it does not supply
their unspecified higher invariant coefficients. The exact-J equation
fixes the displayed chart determinant but does not enter the rank-at-the-
point argument. Additional minors and their precise orders still depend on
the actual \(\bar P_i,\bar Q_i\). Thus this is a pair-uniform point
vanishing constraint, not a full quotient-point Fitting formula, an actual
source construction, or a W16 exclusion. Every actual \(i\) with \(g_i>1\)
obeys the same conclusion independently, including when target image curves
coincide.
