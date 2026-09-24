# UFC vertical-specialization cheap falsifier

24 September 2026. **Exact rational-control computation; no actual-source
claim.**

## Frozen inputs and scope

This computation uses the frozen source control
UFC_STRONG_DICRITICAL_RELATIVE_CANONICAL_CONTROL and the result/review for
UFC_VERTICAL_SPECIAL_FIBRE_ACCOUNTING. The computation began with HEAD at
3450a34d4f6a132eb9520a61b72d3ab3b33fd60b; the frozen source-control packet
was based at 2ea28830635fb6ad9b5c69d73004a268e487e998, and the vertical
specialization packet at d2fbad65182d5c23f27c9283e72b2b061eee94ea. Exact
input digests and output hashes are in freeze.json.

Use the rational control, in coordinates $(s,t)$,
\[
x=s^{-1}+s^{n-1}t,\quad y=s,\quad
P=t,\quad Q=t^3+s^n/n,\quad P^*=t+Q^{-1},\quad Q^*=Q.
\]
Its domain corresponding to the original chart is $U=\{sQ\ne0\}$. Direct
differentiation gives
\[
dx\wedge dy=s^{n-1}dt\wedge ds=dP^*\wedge dQ^*
\quad\text{on }U.
\]
Thus this is a full-J rational control on $U$, not a polynomial pair on all
of $\mathbb A^2$.

Put $\alpha^4=3$, $p=4\alpha/3$, and
\[
G_p(t)=t^4-pt^3+1
=(t-\alpha)^2\left(t^2+\frac{2\alpha}{3}t+\frac{\alpha^2}{3}\right).
\]
The other two roots are
$\rho_\pm=\alpha(-1\pm\sqrt{-2})/3$. Coefficients lie in
$K=\mathbb Q(\alpha)$; explicit roots and the n=2 chart constant
$c=\sqrt{-2}/2$ lie in $K(\sqrt{-2})$. The n=3 chart constants lie in
$K(\sqrt[3]{-1/3},\zeta_3)$. Component counts below are geometric, over
$\bar K$.

## Resolution model and complete special fibre

Take $X$ to be the smooth surface obtained from
$\mathbb P^1_s\times\mathbb P^1_t$ by the minimal point-blowup resolution
of the rational pencil $P^*=N/D$. It is an isomorphism over $U$. At the only
pencil base point, the corner $u=1/s=v=1/t=0$,
\[
N=v^3+n u^n(1+v^4),\qquad D=v^4+n u^n v.
\]

The boundary branches produced there are horizontal over the finite p-line:
one for n=2 and three for n=3. The exact local charts are as follows. For
n=2, choose $c^2=-1/2$ and set $v=z^2$, $u=c z^3(1+z^8w)$. Substitution into
$N/D$ gives
\[
P^*=z^{-2}\frac{1-(1+z^8w)^2(1+z^8)}{1-(1+z^8w)^2}.
\]
The intermediate direction $w=-1/2+z\lambda$ has
$zP^*\to-2\lambda$, so $P^*$ has a pole at its generic point. The next
direction $w=-1/2+z^2r$ has $P^*\to-2r$. For n=3, choose the three constants
$c_j^3=-1/3$, set $v=z$, $u=c_jz(1+z^4w)$, and $B=1+z^4w$. Then
\[
P^*=z^{-1}\frac{1-(1+z^4)B^3}{1-B^3},
\qquad w=-1/3+zr\quad\Longrightarrow\quad P^*\to-3r.
\]
The generic direction before this last blowup is a pole. Thus the terminal
divisors map nonconstantly to the finite base and earlier exceptional
divisors in these chains map to infinity. None is a vertical component over
$p=4\alpha/3$. The other boundary curves over finite p are also horizontal:
$D_0=(s=0)$, $E_\infty=(s=\infty)$, and these $T_j$. The divisor $Q=0$
maps to $p=\infty$.

For the finite fibre, the exact equation is
\[
(p-t)Q=1,\qquad
s^n=n\frac{G_p(t)}{p-t}.
\]
The valuation at $t=p$ is $-1$, so the Kummer equation is irreducible
over $\bar K(t)$ for both n=2,3. Hence the affine locus has one
geometrically irreducible component $A$, with fibre multiplicity one.
The complete fibre decomposition on this minimal pencil resolution is
\[
F_p=A,\qquad \mathcal A_p=\{A\},\quad m_A=1,\qquad
\mathcal V_p=\varnothing.
\]
There are no values $c_V=\operatorname{ord}_V(d_{X/P^*}Q^*)$ over this
finite p to list. The node/cusp at $D_0\cap A$ is retained on the smooth
surface $X$; (VS) uses its arithmetic genus.

At the critical point $t=\alpha$, $G_p$ has order two. For n=2, the two
points over $t=\alpha$ are unramified in the normalization and the local
curve has a node. For n=3, there is one point of index three and the local
curve is the $(2,3)$ cusp. In both cases its delta invariant is one. The
other two roots $\rho_\pm$ are simple.

The branch data for $s^n=nG_p(t)/(p-t)$ are:

| Place on $\mathbb P^1_t$ | Kummer-function order | n=2: points, index | n=3: points, index |
|---|---:|---:|---:|
| $t=\alpha$ | $2$ | $2,1$ | $1,3$ |
| $t=\rho_+,\rho_-$ | $1$ each | $1,2$ each | $1,3$ each |
| $t=p$ | $-1$ | $1,2$ | $1,3$ |
| $t=\infty$ | $-3$ | $1,2$ | $3,1$ |

Riemann–Hurwitz gives normalization genera 1 and 2, respectively. After the
pencil resolution, flatness gives $p_a(A)=2$ for n=2 and $p_a(A)=3$ for n=3,
agreeing with the normalization genus plus the single node/cusp delta
invariant.

## Boundary intersections and tested equations

The complete finite-valued horizontal boundary cuts are
\[
D_0\cdot A=4,\qquad T_j\cdot A=1\ (j=1,\ldots,\delta),\qquad
E_\infty\cdot A=1,\quad \delta=\gcd(n,3).
\]
Here $k_{D_0}=n-1$, each $T_j$ has $k_{T_j}=n/\delta-1$, and $E_\infty$
is polar with $q_E=n$. There are no other finite-fibre boundary cuts. Since
$F_p=A$, one has $A^2=0$.

**(VS).** The left side is
\[
4(n-1)+\delta(n/\delta-1)-(n+1)=4n-5-\delta.
\]
The right side is $2p_a(A)-2-A^2=4n-5-\delta$. Numerically:

| n | $\delta$ | $p_a(A)$ | (VS) left = right |
|---:|---:|---:|---:|
| 2 | 1 | 2 | 2 |
| 3 | 3 | 3 | 4 |

**(2)–(4).** These have no vertical-component instances because
$\mathcal V_p=\varnothing$. Thus the exact $c_V$-vector is empty in this
minimal resolution; this computation does not test a nonvacuous bound on
vertical coefficients.

**(5).** On the normalization of $D_0$,
\[
P^*|_{D_0}=t+t^{-3},\qquad
\operatorname{ord}_{t=\alpha}(P^*|_{D_0}-p)=2.
\]
There is no vertical contact term, and the branch contact on $A$ is exactly
two: for n=2, two local branches contribute $1+1$; for n=3, the
normalization parameters have $t-\alpha=z^3$, $s\sim z^2$, contributing
two. The remaining two $D_0$-branches over $\rho_\pm$ have contact one
each. This accounts for all $D_0\cdot A=4$.

**(7).** Selecting $C=A$,
\[
\begin{aligned}
R_7={}&2p_a(A)-2-A^2
-\sum_{D\ne D_0}k_D(D\cdot A)
+\sum_E(q_E+1)(E\cdot A)-\sum_Vc_V(V\cdot A)\\
={}&4n-4=4(n-1).
\end{aligned}
\]
Thus $R_7/(D_0\cdot A)=n-1=k_{D_0}$. For n=2, this is $4/4=1$;
for n=3, it is $8/4=2$.

The attached falsifier.py independently checks the factorization in
$\mathbb Q[\alpha]/(\alpha^4-3)$, Kummer ramification/genus counts, the
full-J determinant, the two exact infinity-chart limits, and the integer
equalities in (VS), (5), and (7).

## Falsifier disposition

Both critical specializations satisfy (VS), (5), and residual (7); (2)–(4)
are vacuous because this minimal model has no finite vertical component.
The exact family formula $k_{D_0}=n-1$ with fixed
$(d_P(D_0),d_Q(D_0))=(4,3)$ and polar gap one still rules out a uniform
bound deduced only from full-J, those strong-common degrees, the polar gap,
and generic/special fibre lattice identities: the two requested fibres are
consistent checkpoints, and the same control exists for every n>=2. This
result says nothing about a proposed bound on nonempty $c_V$-vectors, since
none occurs at this finite value in the chosen resolution.

This control has poles on the affine loci $y=0$ and $Q=0$. It is not a
polynomial map on all of $\mathbb A^2$, not an actual Keller source, and
implies nothing about JC2 or realization by a polynomial source.
