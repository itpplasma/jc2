# All-layer source Jacobian convolution and finite-order test

25 September 2026. **SCOPED NO-GO; identity proved.** The exact source equation
has a coefficientwise convolution over every positive and negative Laurent
layer of one finite pair. On the actual m=9 two-chart carrier, the corrected
N-dependent source-polynomial family satisfies the corresponding finite
linear combinations at every requested order. This supplies no elimination of
the full coefficient system and no exact Keller pair. The calculation is
specific to this m=9 chart carrier; it does not transfer to the actual m=7
source or promote the d=0 supporting complement to the historical central
gate or to JC2 coverage.

## Carrier and source support

Use the actual m=9 substitutions
\[
t=xy,\qquad D=x^3y^2,\qquad x=D/t^2,\qquad y=t^3/D.
\]
The two reviewed charts have
\[
D=1+t^2w_0\quad(U_0),\qquad D=1+t+t^2w_1\quad(U_1).
\]
For a source monomial,
\[
x^iy^j=t^mD^a,\qquad m=3j-2i,\quad a=i-j,
\]
and the inverse exponent change is \(i=m+3a,\ j=m+2a\). Its determinant is
\(-1\), so it is a lattice bijection. Hence a finite Laurent sum
\[
F=\sum_{m,a} f_{m,a}t^mD^a
\]
lies in the unchanged source ring \(\mathbb C[x,y]\) exactly when every
nonzero coefficient has
\[
m+3a\ge0,\qquad m+2a\ge0.
\tag{1}
\]
The support is finite for each source polynomial; no bound common to all
finite-jet orders is assumed.

Logarithmic differentiation gives
\[
\frac{dt}{t}\wedge\frac{dD}{D}=-\frac{dx\wedge dy}{t},
\qquad dx\wedge dy=-D^{-1}dt\wedge dD.
\]
Thus for the same source pair \(P,Q\),
\[
dP\wedge dQ=dx\wedge dy
\quad\Longleftrightarrow\quad
P_tQ_D-P_DQ_t=-D^{-1}.
\tag{2}
\]
The sign follows also from
\(\det(\partial(t,D)/\partial(x,y))=-D\).

## Exact all-layer identity

Write the one finite pair as
\[
P=\sum_{m,a}p_{m,a}t^mD^a,\qquad
Q=\sum_{n,b}q_{n,b}t^nD^b,
\]
with finite supports satisfying (1). Differentiation in the independent
Laurent coordinates \(t,D\) gives
\[
P_tQ_D-P_DQ_t
=\sum_{m,a,n,b}(mb-na)p_{m,a}q_{n,b}\,
 t^{m+n-1}D^{a+b-1}.
\]
Therefore (2) is equivalent, coefficient by coefficient for every
\((\ell,r)\in\mathbb Z^2\), to
\[
\boxed{\displaystyle
\sum_{\substack{m+n=\ell+1\\a+b=r+1}}
(mb-na)p_{m,a}q_{n,b}
=-\mathbf 1_{\{(\ell,r)=(0,-1)\}}.}
\tag{3}
\]
All sums are finite for each \((\ell,r)\). Indices \(m,n\) may be negative or
positive; (3) couples both signs through \(m+n=\ell+1\), while retaining the
source-cone restrictions on each input coefficient. Because the Laurent
monomials \(t^\ell D^r\) are linearly independent, (3) is necessary and
sufficient for this specified finite pair. It is the exact Jacobian equation
in coefficient form, not an additional consequence of chart geometry.

## What the N-dependent source-polynomial family tests

For each \(N\ge3\), the corrected finite-jet construction supplies one pair
\(P_N,Q_N\in B=(A_0\cap A_1)\cap\mathbb C[x,y]\), with the seven m=9 boundary
adapters fixed, such that
\[
dP_N\wedge dQ_N-dx\wedge dy
\in t^N A_i\,dt\wedge dw_i\qquad(i=0,1).
\tag{4}
\]
This is a separate pair for each \(N\). The construction imposes the source
support inequalities (1); its degree recurrence depends on \(N\) and gives no
uniform support ceiling.

Define the finite Laurent residual
\[
E_N=P_{N,t}Q_{N,D}-P_{N,D}Q_{N,t}+D^{-1}
=\sum_{\ell,r}e^{(N)}_{\ell,r}t^\ell D^r.
\tag{5}
\]
In terms of the coefficients of \(P_N,Q_N\),
\[
e^{(N)}_{\ell,r}
=\sum_{\substack{m+n=\ell+1\\a+b=r+1}}
(mb-na)p^{(N)}_{m,a}q^{(N)}_{n,b}
+\mathbf 1_{\{(\ell,r)=(0,-1)\}}.
\tag{6}
\]
Exact J=1 is exactly the stronger statement \(e^{(N)}_{\ell,r}=0\) for every
integer pair. Since \(dt\wedge dD=t^2dt\wedge dw_i\), (4) says
\[
E_N(t,D_i)\in t^{N-2}A_i\qquad(i=0,1).
\tag{7}
\]
Thus the family tests finite chart expansions of the full Laurent residual.

On \(U_0\), generalized binomial expansion at \(D=1\) turns (7) into
\[
\boxed{\displaystyle
\sum_r {r\choose j}e^{(N)}_{k-2j,r}=0
\quad(j\ge0,\ k<N-2).}
\tag{8}
\]
On \(U_1\), use
\[
(1+t+t^2w_1)^r
=(1+t)^r\left(1+\frac{t^2w_1}{1+t}\right)^r
=\sum_{j\ge0}{r\choose j}t^{2j}w_1^j(1+t)^{r-j}.
\]
Consequently (7) gives
\[
\boxed{\displaystyle
\sum_{\ell,r}e^{(N)}_{\ell,r}{r\choose j}
{r-j\choose k-\ell-2j}=0
\quad(j\ge0,\ k<N-2).}
\tag{9}
\]
Here \({u\choose v}=0\) for \(v<0\), and for integer \(u\) and \(v\ge0\)
it is the generalized binomial coefficient. Each displayed coefficient sum
is finite: the residual has finite Laurent support, and a fixed chart order
bounds the possible \(j\).

Equations (8) and (9) are precisely the low-order coefficient cancellations
forced on the N-th pair by its two chart congruences. The construction proves
these cancellations for every finite \(N\) while preserving source-polynomial
membership and the seven boundary adapters. It does not prove (3) for any
one pair: (3) would require all residual coefficients in (5) to vanish, not
only the chart-weighted sums below \(N-2\). The construction supplies no
common source-support bound, so it gives no tail argument; the N-dependent
sequence is not asserted to
converge in \(\mathbb C[x,y]\). The family is therefore neither an exact
Keller-pair counterexample nor a contradiction to (3).

## Result and consumer

This calculation retires only the proposed bridge that the all-layer
coefficient transcription, by itself, obstructs the m=9 source jets. To get
a source-specific obstruction, one must eliminate (3) under the two support
inequalities together with the actual global source/divisor data, or prove
another constraint that is not just a finite chart truncation. The present
finite-order family shows that no fixed finite chart order supplies that
constraint on this carrier.

**Scope:** the formulas use the displayed actual m=9 source substitutions
and its two chart family. No corresponding actual m=7 chart derivation is
made. The d=0 complement remains supporting scope work; no automatic
historical central-gate or JC2 coverage follows.

**Consumer:** this is a scoped no-go/control for
ROW8C_GEOM_CONSUMPTION: the proposed all-layer identity is proved, but it
does not close the source-specific-intersection-upper-bound or
paired-fibre-source-obstruction obligation. It does not alter authoritative
status.

## Frozen inputs

Exact input hashes, base commit, and the candidate patch digest are recorded
in the adjacent freeze manifest. The N-dependent source-polynomial claim is
used at its stated finite-order scope only.
