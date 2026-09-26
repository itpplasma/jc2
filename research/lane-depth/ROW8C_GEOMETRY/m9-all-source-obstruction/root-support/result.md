# All seven m=9 roots force retained source incidences

25 September 2026. **AUTHOR-PROOF; fresh independent review pending.** The
source-local calculation extends the two selected simple-root adapters to
every root of $H|_{\Gamma_3}$ and $(H+\kappa)|_{\Gamma_3}$. Each of the seven
distinct root values has one forced retained prime branch at its point on
$M_0$ or $M_1$, with residue ramification index three. The two-root ledger
was not a complete source incidence table. The global grouping of these
seven local branches into actual primes, and all other fibers on every prime,
remain open. No $m=9$ or JC2 exclusion follows.

## Exact source and root data

Assume the literal $m=9$ carrier is realized by an actual Keller pair
$F=(P,Q):X=\mathbb A^2_{x,y}\to\mathbb A^2_{P,Q}$ with
$J(P,Q)=1$, its finite normalizer
$X\hookrightarrow Y\xrightarrow{\pi}\mathbb A^2$, and the reviewed split
charts $U_i\subset Y$ for actual first-exceptional primes
$M_i\subset Y\setminus X$, $i=0,1$. Keep the same source pair and both
outputs throughout. Write $(X,Y)$ for the normalized target coordinates.
The reviewed third component and two fibers are
$$
 \nu_3(z)=(X,Y)=(z^2,z^3+z),\quad
 H=Y^2-X(X-3/4)^2,\quad \kappa=1/16,\quad
 \varphi_0=H\circ\nu_3=\tfrac7{16}z^2(8z^2+1),\quad
 \varphi_1=\varphi_0+\kappa.
$$
Thus $Z_0$ has one double and two simple roots, $Z_1$ has four simple
roots, and the sets are disjoint. Every root image is smooth on both curves:
the only node of $\Gamma_3$ has normalization parameters $z=\pm i$, where
$\varphi_0=49/16$ and $\varphi_1=50/16$. The nodes of $H=0$ and
$H+\kappa=0$ are $(3/4,0)$ and $(1/4,0)$; their possible preimages under
$\nu_3$ have $Y=7z/4\ne0$ and $Y=5z/4\ne0$, respectively. Thus none is a
root image. Both normalization maps are local isomorphisms at the root
images. Write $m_i(\alpha)=\operatorname{ord}_\alpha\varphi_i\in\{1,2\}$.
The selected target branches are smooth, so their intersection order is
$m_i(\alpha)$ and the polar order is $k_i(\alpha)=m_i(\alpha)-1$.

Each $M_i\simeq\mathbb A^1_w$ maps finitely and birationally to
$\Gamma_i=\{g_i=0\}$, where $g_0=H$ and $g_1=H+\kappa$: the chart
restrictions have coordinate degrees two and three, so they generate
$\mathbb C(w)$. Consequently $M_i\to\Gamma_i$ is the normalization and is a
local isomorphism over the listed smooth intersection points. The chart
identities and reviewed source order give
$$
 U_i=\operatorname{Spec}\mathbb C[t,w,D_i^{-1}],\quad
 M_i=(t=0),\quad U_i\setminus X=M_i,\quad
 \pi^*(dx\wedge dy)=-t^2D_i^{-1}dt\wedge dw,\quad
 \operatorname{ord}_{M_i}(g_i\circ\pi)=3.
$$
These are actual open charts in the same normalizer, not formal models.

## All-root local incidence lemma

For each $i\in\{0,1\}$ and every $\alpha\in Z_i$, there is exactly one
local analytic branch of $\pi^{-1}(\Gamma_3)$ at the point
$p_{i,\alpha}\in M_i$ over $\nu_3(\alpha)$. It belongs to a unique actual
retained height-one prime $B_{i,\alpha}\mid\Gamma_3$, and its normalization
point $b_{i,\alpha}$ satisfies
$$
 e_{b_{i,\alpha}}(q_{B_{i,\alpha}})=3,\quad
 I_{p_{i,\alpha}}(B_{i,\alpha},M_i)=m_i(\alpha),\quad
  \epsilon_{B_{i,\alpha}}=1,\quad \delta_{B_{i,\alpha}}\ge3.
$$
The forced data by root type are:

| Root fiber | Number of values | $m_i(\alpha)$ | Actual local branch |
|---|---:|---:|---|
| $Z_0$, simple roots | 2 | 1 | retained; $I(B,M_0)=1$, $e=3$ |
| $Z_0$, double root | 1 | 2 | retained; $I(B,M_0)=2$, $e=3$ |
| $Z_1$, simple roots | 4 | 1 | retained; $I(B,M_1)=1$, $e=3$ |

At a simple root the source branch is smooth and transverse to $M_i$. At
the double $Z_0$ root it is a unibranch cusp with source coordinate orders
$(\operatorname{ord}t,\operatorname{ord}(u-u_0))=(2,3)$, where $u$ is a
local parameter along $\Gamma_i$.

**Proof.** Near $p=p_{i,\alpha}$, choose analytic target coordinates
$(u,v)$ with $v=0$ defining the smooth branch $\Gamma_i$ and $u$ a
parameter along it. Since $M_i\to\Gamma_i$ is locally an isomorphism,
$(t,w)\mapsto(t,u\circ\pi)$ is a local source coordinate change. The source
form and target coordinate change give a Jacobian equal to a unit times
$t^2$. The exact order-three divisor identity along $M_i$ writes
$v\circ\pi=t^3h(t,u)$. The Jacobian determinant of
$(u\circ\pi,v\circ\pi)$, divided by $t^2$, has restriction at $t=0$
equal to a unit times $u_w(0,u)h(0,u)$. It is a unit at $p$. Since
$u_w(0,u_0)\ne0$, this forces $h(0,u_0)\ne0$, so $h$ is a local unit.

Let $f_3=0$ locally define $\Gamma_3$. Its restriction to $\Gamma_i$ has
zero order $m=m_i(\alpha)$ at this point. The restriction of
$f_3\circ\pi$ to $M_i$ therefore has order $m$. In the open chart $U_i$,
the only missing component is $M_i$, which does not map to $\Gamma_3$.
Every local component of $f_3\circ\pi=0$ through $p$ is consequently an
actual retained prime, with generic coefficient one. For each analytic
branch through $p$, let $I=\operatorname{ord}_b(t)>0$ and let
$e=e_b(q_B)$. Along that branch, $v\circ\pi=t^3h$ has order $3I$.
On the target branch, $g_i|_{\Gamma_3}\circ\nu_3$ has order $m$, so its
pullback by $q_B$ has order $me$. Hence
$$
                              me=3I. \tag{1}
$$
The sum of the positive integers $I$ over all local branches is $m$, by
restricting the divisor of $f_3\circ\pi$ to $M_i$. If $m=1$, (1) forces
exactly one branch with $(I,e)=(1,3)$. If $m=2$, (1) forces every $I$ even;
since their sum is two, there is exactly one branch with $(I,e)=(2,3)$.
At the double root, $u-u_0$ is a parameter on $\Gamma_3$ because its
tangent agrees with that of $\Gamma_i$; thus the branch has source orders
$(2,3)$ and is a cusp. This proves the claim for all six simple roots and
the double root.

At each forced branch, the original-chart divisor of $g_i\circ\pi$ is
exactly $3M_i$ locally. Thus its finite-root contact mass is $em=3m$, all
accounted for by coefficient three on $M_i$; no other local $g_i$ component
passes through that point. After resolving the double-root cusp, preserve
all exceptional total-transform terms: the original-chart equality does not
permit dropping them from a resolved ledger.
In the unrevolved normalizer chart, the category vector at this point is
$(S^{\rm ret},S^{\rm miss},S^{\rm exc})=(0,3m,0)$, since $M_i$ is missing.

## Complete root and prime classification

Let $\mathcal P_3$ be all actual height-one primes of $Y$ over $\Gamma_3$,
partitioned into retained $\mathcal R_3$ and missing $\mathcal B_3$. For
every $B\in\mathcal P_3$, its normalization map
$q_B:\widetilde B\to\widetilde\Gamma_3\simeq\mathbb A^1$ is finite
surjective of degree $\delta_B$. Thus **every** such $B$, not just the seven
marked primes, has a fiber over every $\alpha\in Z_0\sqcup Z_1$:
$$
 \sum_{b\mapsto\alpha}e_b=\delta_B,\quad
 S_{i,B,b}:=\sum_{D\ni b}c_{i,D}I_b(C_B,D)=e_bm_i(\alpha),\quad
 \sum_{\alpha\in Z_i}\sum_{b\mapsto\alpha}S_{i,B,b}=4\delta_B.
$$
Each sum includes every component, with $D$ separated into actual retained,
actual missing, and resolution-exceptional components. The seven forced
points are one distinguished point in their corresponding root fibers; if
$\delta_B>3$, the remaining degree in that fiber is not classified.

At each point, the three nonnegative contact totals satisfy
$$
 S^{\rm ret}_{i,B,b}+S^{\rm miss}_{i,B,b}+S^{\rm exc}_{i,B,b}
       =e_bm_i(\alpha).
$$
These are category sums of the full coefficient-times-intersection terms,
not freely chosen source data. The complete weighted identity for either
$i$ is
$$
 4\mu=3\sum_{B\in\mathcal P_3}\epsilon_B I_{i,B}
 +\sum_{B\in\mathcal P_3}\epsilon_B
    (T^{\rm ret}_{i,B}+T^{\rm miss}_{i,B}+T^{\rm exc}_{i,B}),
$$
where $I_{i,B}$ is the full root-fiber intersection with $M_i$ and each
$T$ is the full contact from the indicated category after separating the
coefficient-three $M_i$ term. Explicitly,
$$
 I_{i,B}=\sum_{\alpha\in Z_i}\sum_{b\mapsto\alpha}I_b(C_B,M_i),
$$
and each $T$ sums coefficient-times-intersection over all root fibers and
all components in its category other than $M_i$. This identity is
bookkeeping, not an independent capacity bound.

Let $R=Z_0\sqcup Z_1$, the seven distinct marked values. The unresolved
grouping is the partition of $R$ by equality of the forced actual retained
primes $B_\alpha$. Thus every candidate incidence table has one retained
prime block per part; no forced marked branch is missing, and an exceptional
curve cannot replace an actual height-one prime. This does not exclude other
points of the same fibers on boundary or resolution-exceptional components.
For a block of size $r$, the prime has $\delta_B\ge3$ and its marked points
contribute index three in distinct fibers. Riemann--Hurwitz on its projective
normalization of genus $g_B$ gives
$$
 2r\le 2g_B-2+2\delta_B,\qquad g_B+\delta_B\ge r+1.
$$
This is only a necessary constraint on each partition block. At a marked
value carried by $B$, the remaining degree in that fiber is $\delta_B-3$;
at unmarked values it is $\delta_B$. Those residual fibers may split among
additional points, with contacts divided among retained, missing and
resolution-exceptional terms by the full ledger above. Retained genus is
unbounded in the current evidence; RH does not decide whether $B_0=B_1$,
bound $\delta_B$, or bound $\mu$. For a retained preimage lying in $X$, $F$ is
étale and $e_b=1$. Finite branching of retained $q_B$ can occur only over
points omitted from $X$. The seven forced $e=3$ points lie on
$M_i\subset Y\setminus X$.

For a missing $B\in\mathcal B_3$, the source-boundary theorem gives
$\widetilde B\simeq\mathbb P^1$ and total ramification $2\delta_B-2$.
Its generic divisor coefficient is
$\epsilon_B=\operatorname{ord}_B(\pi^*f_3)=r_{C_B}+1$, with the signed
source-form order $r_{C_B}$ retained.
Pairwise separation of actual missing primes over the finite target excludes
every crossing of $B$ with $M_i$ or another distinct missing component.
Thus its $M_i$ contact and other-missing contact terms vanish at every
finite root, but its fibers over all seven root values still exist. Their
contact is carried by retained and exceptional terms, with exact signed
source-form identity (in its reviewed missing-prime scope)
$$
 e_b(m_i(\alpha)-k_i(\alpha))=\rho_b+1-\beta_b,\quad
 \rho_b=\sum_{C\ne C_B}r_C I_b(C_B,C),\quad
 r_C=\operatorname{ord}_C(dx\wedge dy).
$$
Keep every signed $r_C$, the full residual $\beta_b$, and all finite and
infinity ramification. Since the root branches here are smooth,
$k_i=m_i-1$; no divisibility or uniform bound follows from this equation.
The complete missing-prime contact identity is
$$
                  4\delta_B=T^{\rm ret}_{i,B}+T^{\rm exc}_{i,B}.
$$
It is not a capacity bound.

For a retained $B$, the generic divisor coefficient is $\epsilon_B=1$.
It may meet $M_i$ at the seven distinguished points; all other boundary,
retained, missing and exceptional terms remain in the root ledger. Do not
call a retained prime missing merely because its normalization has boundary
punctures.

Keep three different valuation quantities apart:
$$
 \epsilon_B=\operatorname{ord}_B(\pi^*f_3)>0,\quad
 \delta_B=[\kappa(B):\kappa(\Gamma_3)],\quad e_b=e_b(q_B).
$$
The signed source exponent used in the center-signature ledger is
$a_B^{\rm src}=v_B(xy)=v_B(x)+v_B(y)$; it is not $\epsilon_B$.
Retain the full pair $(v_B(x),v_B(y))$: both nonnegative means retained,
and either negative means missing. The sign of $a_B^{\rm src}$ alone cannot
distinguish them. For example, the actual $M_i$ have signature $(-2,3)$ and
$a_{M_i}^{\rm src}=1>0$, yet are missing. Contracted exceptional curves with
closed target center are not extra members of $\mathcal P_3$, but their
signed orders and full intersections remain in $\rho,\beta,T^{\rm exc}$.

The full generic degree formula remains
$$
                         \mu=\sum_{B\in\mathcal P_3}\epsilon_B\delta_B.
$$
The previous conditional $\mu\ge24$ argument required two distinct marked
missing primes. The all-root local theorem forces the seven marked primes to
be retained, and missing-prime separation independently forbids such
crossings; that conditional cost has no actual-source antecedent.

## Scope, information gained, and residual

**Exact scope:** distinct-image literal $m=9$ split-chart sector under the
reviewed actual normalizer, chart, order-three, root-data, and missing-prime
separation hypotheses. This is not an unrestricted JC2 result.

**Information removed:** the incidence type at all seven finite
$\Gamma_3\cap\Gamma_i$ root values is fixed: one retained prime branch per
value, with $(I,e)=(1,3)$ at six simple values and $(2,3)$ at the double
value. No actual missing prime or unresolved exceptional component can
replace those forced branches. The two selected-root-only ledger is strictly
weaker. An abstract one-mark degree-three map is not excluded as the residue
map of one prime if the other forced root marks lie on other primes. No actual
source prime with that full map is constructed here, and the map is not a
complete all-prime profile.

**Sharpness before/after:** before, only the two selected simple-root
incidences on $M_0,M_1$ were source-forced. After, the same open-chart and
full-J calculation forces all seven. The global partition of those marks
into retained primes, each $\delta_B$, genus, all other fibers of all primes,
and all residual/exceptional contacts remains unknown. The per-prime RH and
full DVR identities do not bound those quantities.

**First remaining gap:** determine the equivalence classes
$(i,\alpha)\sim(i',\alpha')\iff B_{i,\alpha}=B_{i',\alpha'}$, and the
complete residue maps, boundary punctures, remaining root fibers, signed
$a_B^{\rm src}$, $(\epsilon_B,\delta_B)$, and exceptional contact data on the
same normalizer. A stronger source invariant must constrain this partition
or its ramification beyond $g_B+\delta_B\ge r+1$.

**Falsifier:** an actual source satisfying the frozen chart and root
hypotheses but with any simple root lacking its unique retained
$(I,e)=(1,3)$ branch, or with a double-root local branch other than the
unique retained $(I,e)=(2,3)$ branch, contradicts the local calculation
and pinpoints a failed input. A full actual incidence table realizing the
remaining unconstrained assignments would falsify any proposed stronger
all-root exclusion built only from the displayed necessary identities; an
equation-level curve assignment is not sufficient.

**Next test:** use the seven forced punctures as one coupled marked divisor
on the actual retained source curves. For each equivalence class of marks,
retain the complete projective normalization and monodromy of $q_B$, then
combine its root fibers with the same-source boundary incidence of $M_0,M_1$.
A useful result must constrain the partition or branch divisor uniformly, or
exhibit a source-valid remaining incidence table. Do not repeat the one-mark
RH ledger, assign a root to only one prime, or import the missing-boundary
$\mu\ge24$ estimate.

**Consumer:** sharpens ROW8C_M9_RESIDUAL_INCIDENCE_CONTROLS_NO_GO and
NORMALIZER_DIVISOR_BRIDGE; it does not promote either node or close
ROW8C_GEOM_CONSUMPTION.

**Frozen evidence used:** reviewed source chart and missing-prime separation
(ROW8C_M9_ACTUAL_MISSING_PRIME_SEPARATION); exact order-three source divisor
(ROW8C_M9_SOURCE_DIVISOR_ORDER); retained-root local adapter
(ROW8C_M9_RETAINED_ROOT_PRIME_ADAPTER); retained branch support
(ROW8C_M9_RETAINED_BRANCH_SUPPORT); m=9 root and pencil data
(ROW8C_M9_PENCIL_FIBRE_CLASSIFICATION); source center signature
(ROW8C_M9_SOURCE_CENTER_BLOWDOWN_INVARIANCE); and complete finite-sheet
identity (ROW8C_M9_COMPLETE_FINITE_SHEET_BUDGET). The independent reviews and
exact input hashes are listed in freeze.json.
