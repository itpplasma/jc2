# All-layer Jacobian identity: exact equation is the only new restriction

25 September 2026. **SCOPED NO-GO.** In the common function field coordinates
\(t=xy\), \(D=x^3y^2\), exact source membership gives a finite Laurent support
condition, and \(J(P,Q)=1\) gives the following complete coefficient convolution.
It couples every positive and negative \(t\)-layer of the *same* source pair.
However, this identity is just the exact Jacobian equation written coefficientwise;
it supplies no further obstruction without solving or eliminating its constrained
coefficient system. The reviewed \(N\)-dependent construction only tests a finite
chart-adic truncation in the larger chart intersection and does not furnish source
coefficients to which the source convolution can be applied.

## Source coordinates, carrier, and two-form

The exponent matrix for \((t,D)=(xy,x^3y^2)\) has determinant \(-1\). Thus

\[
x^iy^j=t^mD^a,\qquad m=3j-2i,\quad a=i-j,
\qquad (i,j)=(m+3a,m+2a).
\]

This is a bijection of exponent lattices. Consequently a finite Laurent expansion
\(F=\sum_m t^m p_m(D)=\sum_{m,a} f_{m,a}t^mD^a\) represents an element of
\(S=\mathbb C[x,y]\) exactly when every nonzero coefficient has
\(m+3a\ge0\) and \(m+2a\ge0\). Each \(p_m\) is a Laurent polynomial and only
finitely many \(m,a\) occur. This describes source membership in the ambient field;
it is stronger than membership in the chart intersection
\(A=\mathbb C[t,s,r,D^{-1}]\), \(tr=s(s-1)\). In particular, a general element
of \(A\) need not have support satisfying these exponent inequalities.

For the two-form, logarithmic differentiation gives
\[
\frac{dt}{t}\wedge\frac{dD}{D}
=-\frac{dx\wedge dy}{xy}=-\frac{dx\wedge dy}{t},
\qquad dx\wedge dy=-D^{-1}dt\wedge dD.
\]
Therefore for \(P,Q\in S\),
\[
dP\wedge dQ=dx\wedge dy
\quad\Longleftrightarrow\quad
P_tQ_D-P_DQ_t=-D^{-1},
\]
where derivatives are in independent coordinates \((t,D)\) in the function field.
The minus sign and factor \(D^{-1}\) are essential.

## Full finite coefficient range

Write the *same* pair as
\[
P=\sum_{m,a}p_{m,a}t^mD^a,\qquad
Q=\sum_{n,b}q_{n,b}t^nD^b,
\]
with finite supports \(E_P=\{(m,a):p_{m,a}\ne0\}\) and
\(E_Q=\{(n,b):q_{n,b}\ne0\}\). Source membership imposes the two inequalities
above on every point of both supports. Direct differentiation yields
\[
P_tQ_D-P_DQ_t
=\sum_{(m,a)\in E_P}\sum_{(n,b)\in E_Q}
(mb-na)p_{m,a}q_{n,b}\,t^{m+n-1}D^{a+b-1}.
\]
Thus the all-layer identity is, for every pair of integers \((\ell,r)\) in the full
finite envelope
\[
\ell\in[m_-+n_--1,m_++n_+-1],\qquad
r\in[a_-+b_--1,a_++b_+-1],
\]
where each min/max ranges over its finite support (and empty support gives the zero
polynomial),
\[
\boxed{\displaystyle
\sum_{\substack{(m,a)\in E_P,(n,b)\in E_Q\\
 m+n=\ell+1,\ a+b=r+1}}
(mb-na)p_{m,a}q_{n,b}
=-\mathbf 1_{(\ell,r)=(0,-1)}.}
\tag{1}
\]
Coefficients outside the occupied envelope are zero as well; including target index
\((0,-1)\) even when it lies outside the input envelope makes clear that the
constant two-form must be supplied. Equivalently, grouping by \(k=m+n\), set
\[
C_k(D)=\sum_{m+n=k}\bigl(mp_mq_n'-np_m'q_n\bigr).
\]
If \(m_-,m_+\) and \(n_-,n_+\) are the extreme occupied \(t\)-layers of the two
polynomials, the complete range is \(m_-+n_-\le k\le m_++n_+\), and
\[
C_1(D)=-D^{-1},\qquad C_k(D)=0\quad(k\ne1).
\tag{2}
\]
Expanding each Laurent polynomial in \(D\) in (2) gives exactly (1), so (1) does
not omit cancellations between monomials or between positive and negative layers.

## Test against the reviewed finite-jet family

The common-ring continuation constructs, for every finite \(N\), a pair
\((P^{[N]},Q^{[N]})\in A\) with
\[
dP^{[N]}\wedge dQ^{[N]}-dx\wedge dy
\in t^N\mathcal O_{U_i}\,dt\wedge dw_i\quad(i=0,1).
\]
Here \(D=1+t^2w_0\) on \(U_0\), and \(D=1+t+t^2w_1\) on \(U_1\), so
\(dt\wedge dD=t^2dt\wedge dw_i\) on either chart. If
\(J_{t,D}=P_tQ_D-P_DQ_t\), this finite-jet statement is exactly
\[
J_{t,D}+D^{-1}\in t^{N-2}\mathcal O_{U_i}\quad(i=0,1).
\]
It tests only the first finitely many chart expansions at the two divisors. It is
compatible with (1) to those chart orders, but it does not verify (1) as a Laurent
identity in independent \((t,D)\): substitution of the two chart expressions can
hide cancellations among distinct Laurent layers, and the packet does not give
explicit coefficients \(p_{m,a},q_{n,b}\) for a finite pair in \(S\). Its recursive
formal limit is likewise in the completion of \(A\), not proved to lie in \(S\).

The separate source-intersection continuation proves that
\(B=A\cap\mathbb C[x,y]\) surjects onto the two boundary coordinate rings. Thus
boundary values (including the seven marks) can be realized by source polynomials.
That result does not place the finite-jet lifts in \(B\), and it does not make their
Jacobian exact away from the boundary. The two membership statements must remain
distinct: \(A\) is regular on both charts; \(B\) additionally obeys source support
conditions (equivalently, the two valuation tests in the source-intersection
continuation).

## No-go and first missing input

Equation (1) is a necessary and sufficient coefficient transcription of the
defining exact equation \(J(P,Q)=1\) for a specified finite source pair. It is
therefore an all-layer identity, but by itself it adds no source restriction beyond
that equation. The finite-jet family confirms compatibility through every chosen
finite chart order inside \(A\); it cannot be used as a counterexample or as a test
of exact source polynomiality.

**Scoped no-go:** this continuation derives no obstruction for the original source
pair and makes no claim about a Keller pair or the m=9 case. The first missing input
is an explicit finite pair in \(B\) (or a coefficient-level universal solution or
elimination of (1) with the source support inequalities) on which a non-tautological
source constraint can be tested. Until that input is supplied, the exact-J
coefficient identity is only the defining equation in the desired coordinates.

## Frozen inputs

Base commit and input hashes are recorded in `freeze.json`. The repository had
unrelated working-tree changes before this result; no shared state or neighboring
job files were modified.
