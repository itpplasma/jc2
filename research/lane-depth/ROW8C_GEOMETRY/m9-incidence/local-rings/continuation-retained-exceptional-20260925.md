# Residual m=9 local profiles: the full-J divisorial test

25 September 2026. **AUTHOR DERIVATION; scoped necessary criterion, no m=9
exclusion.** This continues the reviewed local-rings packet at the exact base
69dce916f1e872fe61059446686550cb1ce9d60f. It treats retained and contracted
components away from the already excluded marked M_i crossings.

## Local criterion

Let $q=\pi\circ\sigma$ be the unchanged finite-normalizer map on a smooth
source completion, and let $p$ map to a finite target point where two smooth
target branches meet transversely. Choose target parameters $f,g$ for the
branches, put
$$
 \Phi=f\circ q,\qquad \Psi=g\circ q,
$$
and write $\Omega_S$ for the full source form in the frozen
source-Jacobian identity.
The target-coordinate Jacobian relative to $(P,Q)$ is a unit, so the full
unchanged-Jacobian equation is
$$
 d\Phi\wedge d\Psi=U\,\Omega_S,\qquad
 U\in\widehat{\mathcal O}_{S,p}^{\times}. \tag{1}
$$
No source term or component of either pullback divisor is removed here.

For any irreducible source divisor $D$ through $p$, take a uniformizer $t$ at
its generic point and write
$$
 \Phi=t^{m_D}a,\qquad \Psi=t^{n_D}b,
 \qquad a,b\text{ units at the generic point of }D.
$$
Set $j_D=\operatorname{ord}_D(\Omega_S)$, and let bars denote residues on
$D$. Expanding the full wedge gives
$$
 d\Phi\wedge d\Psi
 =t^{m_D+n_D-1}dt\wedge
   (m_Da\,db-n_Db\,da)+t^{m_D+n_D}da\wedge db.
$$
Consequently, whenever $m_D+n_D>0$,
$$
 \boxed{j_D\ge m_D+n_D-1.} \tag{2}
$$
Equality holds exactly when the residue one-form
$$
 \eta_D=m_D\bar a\,d_D\bar b-n_D\bar b\,d_D\bar a
 \in\Omega^1_{\mathbb C(D)/\mathbb C}
$$
is nonzero. If $\eta_D$ vanishes, (1) requires at least one extra order along
$D$. For $m_D=n_D=0$, (2) is vacuous.

At a point where the relevant source curves are smooth, the complete divisor
restriction is also exact. If $C$ is not a component of
$\operatorname{div}(\Phi)$, then
$$
 \operatorname{ord}_p(\Phi|_C)
   =\sum_{D\subset\operatorname{div}(\Phi)}
       m_D I_p(D,C), \tag{3}
$$
and the analogous formula holds for $\Psi|_C$. Every retained, missing,
and contracted exceptional component through $p$ occurs in these sums. In
particular, for a smooth retained branch $B$ over $f=0$, transverse to
$g=0$,
$$
 e_b(q_B)=\operatorname{ord}_p(\Psi|_B)
   =\sum_{D\subset\operatorname{div}(\Psi)}n_D I_p(D,B), \tag{4}
$$
provided $g|_{f=0}$ is a local parameter at the target point. Formula (4)
does not apply to $\Phi|_B$, which vanishes identically on $B$.

## Profiles supplied by the test

The criterion gives the following necessary profiles without using an
M_i-crossing.

| Source divisor $D$ | Target image | $(m_D,n_D)$ | Necessary $j_D$ |
|---|---|---:|---:|
| retained $B$ over $f=0$ | the branch $f=0$ | $(1,0)$ | $0$; equality at its generic point, since $q$ is étale on $X$ |
| boundary divisor mapping onto $g=0$, not $f=0$ | the branch $g=0$ | $(0,n_D)$ | $j_D\ge n_D-1$ |
| contracted exceptional $E$ over $f=g=0$ | the intersection point | $m_E,n_E\ge1$ | $j_E\ge m_E+n_E-1$ |

For a retained $B$ whose point lies in $X$, the local map is an analytic
isomorphism. Thus the pullback of each smooth target branch is a single
coefficient-one branch, and a transverse second branch has local index one.
The reviewed retained-branch theorem says the same thing branchwise even at
singular target values: finite ramification of a retained residue map can be
supported only over points centered in $B\cap(Y\setminus X)$.

At a boundary point of a retained $B$, (2) and (4) retain the entire
exceptional/contact divisor. For example, if an exceptional $E$ contracted
to $f=g=0$ meets $B$ transversely, then $n_E$ contributes to (4), while
its own full-J constraint is $j_E\ge m_E+n_E-1$. Other components meeting
$B$ contribute additional nonnegative terms to (4); no contact is assigned
to a different prime. These inequalities are necessary, not a realization
criterion. In particular, they do not bound $m_E,n_E,j_E$ from the actual
blowup history.

## Off-M_i hostile controls

The frozen retained-prime control $Y_0=\mathbb A^2_{t,w}\to\mathbb A^2_{P,Q}$,
$(P,Q)=(w,t^3)$, has a degree-three retained curve
$B=(w=\alpha)$ on $X_0=Y_0\setminus\{t=0\}$. Choose $a\ne0$ and the point
$z=(a,\alpha)$, away from every M_i-marked crossing. The target branches
$P=\alpha$ and $Q=a^3$ cross transversely there. Locally,
$u=w-\alpha$, $v=t^3-a^3$ are analytic source coordinates, and
$$
 \Phi=u,\quad \Psi=v,\quad
 \Omega_{\rm loc}=dw\wedge d(t^3)=du\wedge dv
   =d\Phi\wedge d\Psi.
$$
The complete local divisors are $\operatorname{div}(\Phi)=B=(u=0)$ and
$\operatorname{div}(\Psi)=C_a=(v=0)$, with profiles
$(m_B,n_B,j_B)=(1,0,0)$ and $(m_{C_a},n_{C_a},j_{C_a})=(0,1,0)$.
Globally $q_B:t\mapsto t^3$ has degree three, but at this chosen point its
index is one. This verifies (1)--(4) for a retained-prime local profile.

This is a local finite-map control, not a JC2 source: $X_0$ is not the
required affine plane, and the analytic coordinates above do not give global
polynomial source coordinates with volume form $dx\wedge dy$. It shows why
local étaleness and the complete divisor identity alone cannot determine the
global retained cover.

The exceptional profile is also sharp as a local Jacobian calculation. Blow
up the origin for the identity Keller map $F(x,y)=(x,y)$, in the chart
$(x,y)=(uv,v)$. The strict transform $B=(u=0)$ of $x=0$ meets the
exceptional $E=(v=0)$, and for target parameters $f=P,g=Q$,
$$
 \Phi=uv,\quad\Psi=v,\quad d\Phi\wedge d\Psi
   =v\,du\wedge dv=\Omega_S.
$$
Here the complete local divisors are $\operatorname{div}(\Phi)=B+E$ and
$\operatorname{div}(\Psi)=E$; their profiles are
$(m_B,n_B,j_B)=(1,0,0)$ and $(m_E,n_E,j_E)=(1,1,1)$. Every component
satisfies (2), with equality. This control is not an admissible completion
for the frozen m=9 source because its blowup center lies in $X$; it identifies
the needed global restriction: the actual completion is unchanged over $X$,
and every exceptional component used in the residual test must come from its
prescribed boundary resolution.

The curve-level degree-three RH/contact control in the pinned all-root ledger
is hostile in a different way: it satisfies the numerical sums but has no
component-resolved $m_D,n_D,j_D$ table. The criterion here does not promote
that profile to an actual source or rule it out.

## Scope, first gap, and next test

**Proved here:** (2) is a necessary full-J condition on each actual local
divisor, and (3)--(4) preserve the complete pullback support. It recovers the
coefficient-one, index-one local structure at retained points in $X$, and
states the missing order test for contracted exceptional divisors over a
transverse target intersection.

**First unsupported implication:** inferring that a retained prime cannot
carry the remaining index-three points from the missing-prime estimate
$\epsilon_B\ge4$, or inferring a global $\mu$ bound by summing (2).
The estimate $\epsilon_B=r_C+1\ge4$ belongs only to the stated later
boundary neighbors; retained primes have generic coefficient one. The local
inequalities do not give the actual divisor-incidence table or the remaining
terms at infinity.

**Consumer:** NORMALIZER_DIVISOR_BRIDGE (and its ROW8C_CONTACT consumer),
after independent review, may use (2)--(4) to screen source-valid local
profiles. This does not close that graph node, identify $B_0=B_1$, bound
$\mu$, or promote the m=9 carrier.

**Next test:** for each actual retained $B_i$, enumerate every point above
the marked and unmarked finite branch values other than the already treated
$M_i$-points. Locate its center in $X$ or $S\setminus X$. At each
boundary center, list every component of both complete pullback divisors and
record $(m_D,n_D,j_D,\eta_D,I_p(D,B_i))$; verify (2) and (4) component by
component, then retain all finite nonroot and infinity RH terms. The first
missing actual-source datum is this complete table, not a target-only map.

The exact base and all read research inputs are frozen in
freeze-residual-20260925.json. No graph, queue, plan, or shared authority was
edited. No independent review is claimed.
