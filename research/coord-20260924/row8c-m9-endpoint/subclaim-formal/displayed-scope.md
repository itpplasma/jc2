# m=9 common-chart control at the reviewed displayed scope

24 September 2026. This note gives an explicit common E-chart Laurent datum
for the m=9 parameters through the displayed coefficient identities and both
first blowup restrictions. It does not assert an all-order full-J completion.

Set
\[
h(s)=s(s-1),\qquad U(s)=\frac32s-\frac34,
\]
and take the displayed coefficients
\[
\lambda=1,\quad R=S=C=D=T=G=0,\quad F=s,\quad
E=hU,\quad \theta=\zeta=0,\quad \eta=-\frac34.
\]
The corresponding common-chart truncation is
\[
P^{[0]}=t^{-2}h^2+s,\qquad
Q^{[0]}=t^{-3}h^3+t^{-1}hU.
\]
It has the polynomial-in-s coefficient layers required in (1), with the
displayed remainders set to zero for this truncation.

## Full-J coefficients used by the reviewed restriction

For the exact source chart, (4) asks for
\[
P_tQ_s-P_sQ_t=-\frac{t}{1+ts}.
\]
The right side has no terms at powers \(t^{-5},t^{-4},t^{-3}\). For the
chosen coefficients, the three left-side coefficients (5)--(6) are
\[
h^4(-2S'+3R')=0,
\]
\[
h^3(-2U'+3F')=h^3(-3+3)=0,
\]
\[
h^2(-2G'+2F'S+3(hT)')=0.
\]
Thus the truncation realizes all three reviewed full-J coefficient
conditions, using the same common E-chart and target frame.

This is only the displayed-order statement. Direct differentiation gives
\[
(P^{[0]}_tQ^{[0]}_s-P^{[0]}_sQ^{[0]}_t)
=\frac{h(s)U(s)}{t^2},
\]
which is nonzero in general and is not the exact right side of (4). The
omitted positive-t layers can contribute at this order, so this calculation
neither proves nor disproves that an exact all-order completion exists.

## Both first blowup chart restrictions

On the two charts put \(s=r+tw\), with \(r\in\{0,1\}\) and
\(\sigma_r=2r-1\). Then
\[
\frac{h(r+tw)}t=\sigma_rw+tw^2,
\]
so both pullbacks are regular polynomials in \((t,w)\):
\[
P^{[0]}_r=(\sigma_rw+tw^2)^2+r+tw,
\]
\[
Q^{[0]}_r=(\sigma_rw+tw^2)^3+
(\sigma_rw+tw^2)U(r+tw).
\]
Their restrictions to the exceptional divisors are
\[
M_0:(X,Y)=(w^2,-w^3+\tfrac34w),\qquad
M_1:(X,Y)=(w^2+1,w^3+\tfrac34w).
\]
These are restrictions of one pair of E-chart functions, with no separate
target-coordinate changes. They match (7)--(9) with
\[
\beta_0=0,\quad \beta_1=1,\quad \alpha=-\tfrac34,
\quad d_\beta=1,\quad A=\alpha+\tfrac34(\beta_0+\beta_1)=0.
\]
Consequently (10) gives \(g_1-g_0=1/16\): the two displayed image cubics
are distinct and have no affine intersection, the reviewed \(m=9\) case.

## Scope boundary

The calculation establishes compatibility with the reviewed displayed
coefficient conditions and regularity on the two formal blowup charts at
their exceptional restrictions. It does not supply a formal Laurent pair
over \(\mathbb C[s]((t))\) satisfying the exact full-J equation at every
order. In particular it does not establish that the nonzero \(t^{-2}\)
term above can be canceled by higher layers.

The chart datum is not shown to descend through
\(x=(1+ts)t^{-2},\ y=t^3(1+ts)^{-1}\) to a pair in
\(\mathbb C[x,y]\). Nor are these formal exceptional divisors shown to be
actual missing primes of a finite normalizer of one Keller pair. The
unresolved higher-order invariant here is existence of one all-order
symplectic completion on the common E-chart; source descent, normalizer
admission, and a global Keller realization are separate further conditions.
