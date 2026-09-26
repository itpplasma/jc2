# q=2 subdiagonal pair: exact B2 Hamiltonian recurrence

26 September 2026. Conditional on the reviewed q=2 chart-intersection
adapter, this packet rewrites the full source Poisson system on its exact
Danielewski presentation. It derives a finite mixed-weight recurrence and
identifies why the recurrence alone is not a new obstruction. It does not
produce an actual admitted chart or a bracket-one pair.

## Carrier and field distinction

Use source coordinates $(X,Y)$ with source Jacobian $\operatorname{Jac}(X,Y)=1$,
and the reviewed intersection generators
\[
x=Y,\qquad v=1-XY^2,\qquad w=X^2Y^2-X.
\]
They satisfy
\[
\mathcal B=\mathbb C[x,v,w]/(x^2w-v(v-1)),\qquad
\{x,v\}=x^2,\quad \{x,w\}=2v-1,\quad \{v,w\}=2xw.
\]
In the common function field $X=-w/v$, so this is the reviewed source
intersection inside $\mathbb C[X,Y]$. The chart fields remain distinct:
$K_{\rm source}=\mathbb C(\omega^2,Y)\subsetneq
K_{\rm cover}=\mathbb C(\omega,Y)$. The B2 generator $w$ is distinct from
the cover parameter $\omega$. Everything below is conditional on
$P,Q\in\mathcal B$, which is the intersection conclusion for the specified
chart, not a chart-admission theorem.

## The two source Hamiltonian derivations

For a representative $F(x,v,w)\in\mathcal B$, define $D_F=\{F,-\}$ using
the source bracket transported to $\mathcal B$. The exact derivation on its
three generators is
\[
\begin{aligned}
D_F(x)&=-x^2F_v-(2v-1)F_w,\\
D_F(v)&=x^2F_x-2xwF_w,\\
D_F(w)&=(2v-1)F_x+2xwF_v.
\end{aligned}
\]
Thus the derivations for the same source pair are these formulas with
$F=P$ and $F=Q$. In source coordinates they are
\[
D_P=P_X\partial_Y-P_Y\partial_X,\qquad
D_Q=Q_X\partial_Y-Q_Y\partial_X.
\]
For example,
\[
\begin{aligned}
D_P(x)&=P_X,&D_P(v)&=-2XY P_X+Y^2P_Y,\\
D_P(w)&=2X^2Y P_X-(2XY^2-1)P_Y,
\end{aligned}
\]
and likewise for $Q$. These agree with the displayed B2 derivation whenever
$P,Q\in\mathcal B$. If $\{P,Q\}=\kappa$, then
$D_P(Q)=\kappa$, $D_Q(P)=-\kappa$, and $[D_P,D_Q]=0$ by Jacobi.

## Exact homogeneous components and bracket formula

Give $\mathcal B$ the grading
$\mathrm{wt}(x)=-1,\ \mathrm{wt}(v)=0,\ \mathrm{wt}(w)=2$. The defining
relation is homogeneous and the bracket has degree $-1$. Each homogeneous
piece is a free rank-one $\mathbb C[v]$-module:
\[
\mathcal B_n=M_n\mathbb C[v],\qquad
M_n=\begin{cases}
x^{-n},&n\le0,\\
w^k,&n=2k>0,\\
xw^{k+1},&n=2k+1>0.
\end{cases}
\]
This is the source q=2 weight $2a-j$ on $X^aY^j$. The sibling
`negative-weight-bracket` packet uses its negative as the B2 grading; all
weight indices translate by $n_{sibling}=-n$.
Write $P=\sum_nP_n$, $Q=\sum_mQ_m$ with finite support, and
$P_n=x^{a_n}w^{c_n}f_n(v)$,
$Q_m=x^{A_m}w^{C_m}g_m(v)$ using the corresponding $M_n,M_m$.
A direct Leibniz expansion gives
\[
\begin{aligned}
\{x^aw^cf(v),x^Aw^Cg(v)\}
={}&x^{a+A+1}w^{c+C}
       \bigl((a-2c)fg'+(2C-A)f'g\bigr)\\
 &+(aC-cA)(2v-1)x^{a+A-1}w^{c+C-1}fg.
\end{aligned}
\]
Omit the second summand when its scalar coefficient is zero, before
interpreting any exponent. Both summands have weight
$\mathrm{wt}(F)+\mathrm{wt}(G)-1$. After using $x^2w=v(v-1)$, this is
a polynomial in the unique standard generator $M_{n+m-1}$ times a
polynomial in $v$. Call it $\mathscr B_{n,m}(f_n,g_m)$.

Consequently, the full source Jacobian condition is exactly
\[
\boxed{\quad
\sum_{n+m=r+1}\mathscr B_{n,m}(f_n,g_m)
=\begin{cases}\kappa,&r=0,\\0,&r\ne0,\end{cases}
\qquad r\in\mathbb Z.\quad}
\]
This convolution includes all positive, zero, and negative weights. It is
equivalent to $\{P,Q\}=\kappa$, not an extra equation beyond the full source
Jacobian system. The derivation $D_{P_n}$ has degree $n-1$; the component of
weight $r$ in $D_P(Q)$ is the same sum over $n+m=r+1$.

## Interface with the subdiagonal rows

Write
\[
P=a_0(X)Y^p+A(X)Y^{p-1}+\cdots,\qquad
Q=b_0(X)Y^s+B(X)Y^{s-1}+\cdots,
\]
where $p=dh$, $s=dk$, $\gcd(h,k)=1$, and
$a_0=\alpha\rho^h$, $b_0=\gamma\rho^k$. The reviewed first two source
Jacobian rows give, for $U=A/a_0$, $V=B/b_0$, $Z=kU-hV$,
\[
dZ'+(\rho'/\rho)Z=0.
\]
For $0<R=\deg\rho<d$, the polynomial-root argument forces $Z=0$, hence
\[
B=\frac{k\gamma}{h\alpha}\rho^{k-h}A,
\]
with the corresponding divisibility when the exponent is positive. For
$R=0$, the same ODE says only that $Z$ is constant; it does not force
$Z=0$. The displayed subdiagonal relation is a known source-J consequence,
not a new consequence of the B2 grading.

The exact translation of a source weight component is also useful. For
$F=\sum_{a,j}c_{a,j}X^aY^j$, its weight-$n$ part maps to $M_nf_n(v)$ with
\[
f_n(v)=\begin{cases}
\displaystyle\sum_{2a-j=n}c_{a,j}(-1)^a(v-1)^a,&n\le0,\\[4pt]
\displaystyle v^{-k}\sum_{2a-j=2k}c_{a,j}(-1)^a(v-1)^{a-k},&n=2k>0,\\[4pt]
\displaystyle v^{-(k+1)}\sum_{2a-j=2k+1}
 c_{a,j}(-1)^a(v-1)^{a-k-1},&n=2k+1>0.
\end{cases}
\]
The reviewed all-row membership conditions make these quotients polynomials.
For a fixed weight, $f_n(v)$ combines coefficients from multiple source
$Y$-degrees. The four subdiagonal rows $a_0,A,b_0,B$ do not determine the
full $f_n,g_m$; lower rows in the same weights remain available to cancel
mixed-sign contributions in the recurrence.

## Finite support and hostile controls

For a fixed source $Y$-degree $D$, membership forces positive even weights
$n\le D$, positive odd weights $n\le D-2$ (odd parity raises the minimum
possible source $Y$-degree to $n+2$), and negative weights $n\ge-D$.
Thus fixed $p,s$ give finite support and finitely many recurrence rows.
At the highest output weight only the highest pair contributes, so that pair
must Poisson-commute. This endpoint condition is necessary but does not
force a contradiction; the equations then move inward and sum distinct
mixed-sign pairs.

For example, $P=x+w,Q=w$ has top bracket $\{w,w\}=0$, but its lower mixed
component gives $\{x,w\}=2v-1$. For $P=x+w,Q=v+x^3$, two pairs contribute
at output weight $-2$:
\[
\{x,v\}=x^2,\qquad \{w,x^3\}=-3(2v-1)x^2,
\]
while $\{w,v\}=-2xw$ contributes at weight $1$. The full bracket is
$x^2(4-6v)-2xw$, nonconstant. These finite B2 examples illustrate endpoint
and middle-weight cancellation only; they do not have the requested
subdiagonal profile.

Two further direct controls address nonzero subdiagonal $U$. Let
$\beta=w=X^2Y^2-X$. The dependent pairs $P=H^2,Q=H^3$ have zero Jacobian
and lie in $\mathcal B$ for either
\[
H=(XY^2)^3+Y^5 \quad(d=6,\rho=X^3,R=3),
\qquad
H=\beta^3Y^3+Y^8 \quad(d=9,\rho=X^6,R=6).
\]
In each case $U=2/X^R$, $V=3/X^R$, so $Z=3U-2V=0$ despite $U\ne0$.
They are zero-J controls, not nonzero-J evidence.

The $(d,R)=(6,3)$ profile overlaps the independently reviewed hostile
control in `research/jobs/W16_REFILL/q2-subdiagonal/negative-weight-bracket/`;
that packet uses $Q=H^3+Y+\beta$. The verifier here independently checks
the simpler $Q=H^3+Y$ variant and additionally the $(d,R)=(9,6)$ profile,
which lies in the strict $2R>d$ range.

A stronger nonzero-J row control is obtained for either same $H$ by
$P=H^2-\lambda\beta$, $Q=H^3+Y$, with $\lambda\ne0$. Direct exact
differentiation gives
\[
J(P,Q)=2H H_X-3\lambda H^2J(\beta,H)-\lambda\beta_X.
\]
For $(d,R)=(6,3)$ this has $\deg_Y J=19$; for $(9,6)$ it has
$\deg_Y J=28$. In both cases it follows exactly that the top two source
Jacobian rows vanish, $[Y^0]J=\lambda$, and
$[Y^2]J=-2\lambda X$. Thus even nonzero $U$, the top two rows, and the
constant row do not imply the full Jacobian equation. These are finite
same-ring controls, not full Keller pairs; the nonzero-J examples fail at
the $Y^2$ row. The accompanying exact verifier recomputes every stated
coefficient by source differentiation.

## Result and residual

The mixed-weight recurrence is exact and finite for each fixed degree, but
it is the full B2 bracket-one problem in graded form. No finite-support
obstruction for the requested subdiagonal profiles follows from grading or
endpoint equations alone. A formal infinite tail does not settle finite
pairs. The remaining opportunity is a new same-array implication combining
the subdiagonal relation and all-row membership with interior recurrence
rows, or a degree-uniform obstruction for that coupled system. No chart
admission, unrestricted W16 result, queue update, or JC2 conclusion follows.
