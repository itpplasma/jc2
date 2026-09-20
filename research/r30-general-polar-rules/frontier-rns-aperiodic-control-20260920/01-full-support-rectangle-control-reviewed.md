# Aperiodic full-support RNS rectangle control

**Evidence class:** `INDEPENDENT-PASS-WITH-SCOPE` (Astra invention, fresh
Luna replay and center correction, 20 September 2026). This is an exact
non-Keller control; it is not a counterexample.

## Family and literal rectangles

Choose (u,v>0), (u\ne v), (1<r<s), and ((r,s)=1). Put

\[
H=x^uy^v,\quad X=x+1,\quad Y=y+1,\quad B=X^uY^v,
\]

\[
N=\lfloor s/r\rfloor,\quad \gamma=s-rN,
\quad c_k=\binom{s/r}{k},
\quad \beta=-\frac{ru}{v\gamma c_N},
\]

and define

\[
P=B^r+X,
\qquad Q=\beta\sum_{k=0}^Nc_kB^{s-rk}X^k+Y.
\]

With the prescribed RNS center (H), set

\[
U_0=P-H^r,
\qquad V_0=Q-\beta H^s,
\qquad W_0=rV_0-\beta sH^{s-r}U_0.
\]

The northeast terms cancel exactly, so (U_0,V_0) lie in the literal
rectangles with their northeast corners removed. They may contain top-edge
terms from (B^r-H^r) and (B^s-H^s); no strict southwest or all-positive-
weight claim is made.

## Correct coupled identity and defect

The original-center residual is

\[
\begin{aligned}
W_0={}&rY+\beta\bigl[r(B^s-H^s)+r\sum_{k=1}^Nc_kB^{s-rk}X^k\\
&\qquad-sH^{s-r}(B^r-H^r+X)\bigr].
\end{aligned}
\tag{1}
\]

Direct differentiation in (B,X), using

\[
rkc_k=(s-r(k-1))c_{k-1},
\]

gives

\[
\boxed{
J_{x,y}(P,Q)=
1+ru\left(X^{ru-1}Y^{rv}-X^{u\gamma+N}Y^{v\gamma-1}\right).
}\tag{2}
\]

The algebraic RNS identity is exact even with the corrected (W_0):

\[
\boxed{
J(U_0,V_0)+H^{r-1}J(H,W_0)=J(P,Q).
}\tag{3}
\]

The two displayed defect monomials have different (Y)-degrees, so the
Jacobian is nonconstant for every allowed parameter tuple. Thus this family
cannot establish a Keller pair.

## What it defeats

The first component is a polynomial submersion; for
(T=ruX^{ru-1}Y^{rv}),

\[
1=(1-T)P_x+\frac{ru^2}{v}X^{ru-2}Y^{rv+1}P_y.
\]

Both literal support lattices are (mathbf Z^2), since (P,Q) contain
nonzero (x)- and (y)-linear coefficients. For fixed (u,v), choosing
(r=2,s=2N+1) gives arbitrarily long binomial cancellation prefixes while
(P) is fixed. A small replay ((u,v,r,s)=(1,1,2,3)) gives

\[
J(P,Q)=1+2XY^2-2X^2.
\]

Therefore aperiodicity, full support, a polynomial-submersion first
component, literal rectangle membership, and arbitrarily long coupled prefixes
do not force the remaining coefficient defect to vanish.

## Mandatory nonclaims and first failure

The family is not a Keller pair and supplies no counterexample. Its translated
auxiliary center (B) has a shorter residual recurrence, but that recurrence
cannot replace the prescribed (H)-centered (W_0). The full exact equation
(J(P,Q)=1) remains untested by this control; no claim about trace regularity,
source normalization, or JC2 follows.

**First unsupported implication:**

\[
\text{aperiodicity + submersion + coupled rectangle prefixes}
\Longrightarrow
\text{the full coefficient defect must vanish or leave the rectangles}.
\]

Finite Luna checks are (1)--(3), the Bézout identity, the rectangle corner
cancellation, support lattices, and the parameter examples above. The
center correction is load-bearing.
