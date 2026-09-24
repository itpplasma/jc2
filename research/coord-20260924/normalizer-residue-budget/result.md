# Pointwise residue ramification from the unchanged source Jacobian

24 September 2026. **NARROWED; author proof, independent audit requested.**
This gives a local source-Jacobian identity at every normalized root, and an
exact consequence when a simple root lies on one of the two known
order-three source primes. It does not determine the incidence at all roots
or exclude the $m=9$ endpoint.

## Setup and notation

Assume the reviewed actual polynomial source
$F=(P,Q):\mathbb A^2_{x,y}\to\mathbb A^2_{P,Q}$, its finite normalizer
$\pi:Y\to\mathbb A^2$, and the same-source smooth completion
$S\supset X=\mathbb A^2$. Write $\bar F:S\to\mathbb P^2$ for the resolved
map and $\Omega=dx\wedge dy=\bar F^*(dP\wedge dQ)$. Its divisor is
supported on the full reduced SNC boundary $E=S\setminus X$.

Let $B\subset E$ be the strict transform of an actual prime of
$Y\setminus X$ dominating the actual rational component $\Gamma_3$.
Its normalization map $q_B:\widetilde B\to\widetilde\Gamma_3\simeq
\mathbb A^1$ is the actual finite-normalizer map. Fix
$\alpha\in\widetilde\Gamma_3$ with
$m_i(\alpha):=\operatorname{ord}_\alpha(g_i\circ\nu_3)>0$, where
$g_0=H$, $g_1=H+\kappa$, and take any $b\in q_B^{-1}(\alpha)$.
Let $e=e_b(q_B)\ge1$. Let $C_\alpha$ be the analytic branch of
$\Gamma_3$ selected by $\alpha$, and choose a reduced local equation
$f_\alpha(P,Q)=0$ for that branch. Define
\[
k_i(\alpha)=\operatorname{ord}_\alpha
 \bigl(\{f_\alpha,g_i\}\circ\nu_3\bigr),\qquad
\{f,g\}=f_Pg_Q-f_Qg_P.
\]

At $b$, take a local parameter $t=0$ for $B$, and a parameter $v$ on $B$
centered at $b$. Write
\[
f_\alpha\circ\bar F=t^aU(t,v),\quad U(0,v)\not\equiv0,
\qquad
\Omega=t^{r_B}A(t,v)\,dt\wedge dv,
\]
where $a=\operatorname{ord}_B(f_\alpha\circ\bar F)$ and
$r_B=\operatorname{ord}_B\Omega$. Put
\[
\beta_b=\operatorname{ord}_{v=0}U(0,v),\qquad
\rho_b=\operatorname{ord}_{v=0}A(0,v).
\]
The number $\beta_b$ is the full local intersection of $B$ with every
other component of $\operatorname{div}(f_\alpha\circ\bar F)$, weighted
by its total-transform coefficient. It includes retained-source,
missing, and exceptional branches. Since $E$ is the full SNC boundary
and $\Omega$ has no divisor on $X$, $\rho_b=0$ if no other boundary
component meets $B$ at $b$; if one component $C$ meets it, then
$\rho_b=\operatorname{ord}_C\Omega$.
If further boundary blowups are used to resolve any divisor, take the same
definitions on that common refinement, retaining every new component and
its coefficient.

## Pointwise identity

For every such $B,\alpha,b$,
\[
\boxed{e\bigl(m_i(\alpha)-k_i(\alpha)\bigr)
       =\rho_b+1-\beta_b.}                                      \tag{1}
\]
The divisorial comparison in the same calculation also gives
\[
\boxed{a=r_B+1.}                                                \tag{2}
\]

To prove this, the actual restriction of $g_i$ to $B$ is
$\varphi_i\circ q_B$, so $g_i\circ\bar F|_B$ has order
$e\,m_i(\alpha)$ in $v$. The chain rule and unchanged full Jacobian give
\[
d(f_\alpha\circ\bar F)\wedge d(g_i\circ\bar F)
 = (\{f_\alpha,g_i\}\circ\bar F)\,\Omega.                       \tag{3}
\]
The bracket is not identically zero on $C_\alpha$: $g_i\circ\nu_3$ is
nonconstant in characteristic zero, and $f_\alpha$ is reduced. Thus its
generic order along $B$ is zero. Expanding the left side of (3) at $t=0$
gives exact $t$-order $a-1$, so comparison with $\Omega$ proves (2).
Divide (3) by $t^{r_B}=t^{a-1}$ and restrict to $B$. The left coefficient
is $aU(0,v)\,\partial_v(g_i\circ\bar F|_B)$, of $v$-order
$\beta_b+e m_i(\alpha)-1$. The right coefficient has order
$e k_i(\alpha)+\rho_b$. Equating orders proves (1).

No divisor is discarded in $\beta_b$. Separately, restriction of the
complete zero divisor of $g_i\circ\bar F$ gives
\[
e\,m_i(\alpha)=
\sum_{D\ni b}\operatorname{ord}_D(g_i\circ\bar F)I_b(B,D),     \tag{4}
\]
where the sum includes every retained-source, missing, and exceptional
component $D$.

If $C_\alpha$ is smooth, choose $f_\alpha$ as a smooth local parameter
transverse to it. The bracket restricted to the branch is, up to a unit,
the derivative of $g_i|_{C_\alpha}$, giving
$k_i(\alpha)=m_i(\alpha)-1$. Hence (1) simplifies to
\[
e=\rho_b+1-\beta_b.                                             \tag{5}
\]
Every simple root has a smooth selected branch and obeys (5). For a
singular selected branch, (1) remains the proved statement; the polar
order $k_i(\alpha)$ must be computed rather than replaced by the
smooth-branch value.

## Consequence at the known coefficient-three primes

The reviewed source chart gives
$\operatorname{ord}_{M_i}\Omega=2$ and
$\operatorname{ord}_{M_i}(g_i\circ\bar F)=3$. Suppose $b\in B\cap M_i$
lies over a simple root of $g_i\circ\nu_3$. The boundary is SNC, so
$\rho_b=2$; (5) gives $e=3-\beta_b\le3$. Equation (4) gives
\[
e=3I_b(B,M_i)+T_b,\qquad T_b\ge0,
\]
where $T_b$ is the sum of every other weighted $g_i$-divisor
intersection, including retained-source components. Since
$I_b(B,M_i)=1$ on the SNC completion, these inequalities force
\[
e=3,\qquad \beta_b=0,\qquad T_b=0.                             \tag{6}
\]
Thus the residue map is exactly triply ramified at this incidence point,
and no other branch of either local pullback contributes there. This
accounts for the residue ramification; it does not descend triplicity to
the target root, whose multiplicity here is one.

More generally, at any smooth-branch root where $B$ meets $M_i$,
\[
e=3-\beta_b,\qquad
m_i(\alpha)(3-\beta_b)=3I_b(B,M_i)+T_b.                          \tag{7}
\]
The actual incidence and $\beta_b$ remain necessary data. At a smooth
point of $B$ away from other boundary components, positivity in (5)
forces $\beta_b=0$ and $e=1$. At a corner with a different boundary
component $C$, (5) instead gives
$e=\operatorname{ord}_C\Omega+1-\beta_b$.
More generally, (1) accounts for the residue index exactly whenever its
right side and the target polar order are known: if
$3\nmid(m_i(\alpha)-k_i(\alpha))$, it determines $e\bmod3$ from
$\rho_b+1-\beta_b$. At a smooth-branch $M_i$ corner in (6), it instead
forces $e\equiv0\pmod3$.

## Falsifier, scope, and missing datum

The cheapest falsifier for deriving target triplicity from the
boundary-RH budget alone is its existing degree-three curve control
$q(u)=a+(b-a)u^3/(u^3+1)$: it has index three at two selected simple
roots and index one at other roots, with total ramification
$4=2\cdot3-2$. It is not an actual-source counterexample. It is also
compatible with (5)--(6): the two index-three points can match source
values $\rho=2,\beta=0$, exactly the known $M_i$ corner case. The control
lacks an unchanged source $F$, its form $\Omega=dx\wedge dy$,
the boundary incidence $B\cap M_i$, and the full pullback data defining
$\beta_b$. These are the source data needed to decide whether a proposed
ramification profile is realized.

This adds a pointwise full-J source restriction beyond the reviewed
per-prime Riemann--Hurwitz identity: at smooth branches it expresses
$e_b$ exactly as a boundary-form order plus one minus the complete
other-branch intersection. It still does not determine those two terms
for every $B,\alpha,b$. No global all-root triplicity, $m=9$ exclusion,
actual Keller realization, or JC2 conclusion follows. The sharp remaining
datum is the incidence table of $B$ with the full boundary and with every
component of the local pullbacks of $C_\alpha$ and $g_i=0$; equivalently,
the values of $(\rho_b,\beta_b,k_i(\alpha))$ at every normalized root.
