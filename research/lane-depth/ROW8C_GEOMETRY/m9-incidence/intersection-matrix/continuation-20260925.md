# Source-line proximity for a same-prime retained profile

25 September 2026. **PROVED CONDITIONAL PROXIMITY CONSTRAINT; no profile
exclusion.** In the surviving hypothetical profile where the two selected
simple-root branches belong to one retained prime $B\mid\Gamma_3$, the
projective closure of its original-plane source curve has degree at least
four. More generally, a retained prime carrying marked roots of total
multiplicity $s_B$ has source-curve degree at least $2s_B$. The residual
line-at-infinity and exceptional contributions remain explicit below.

## Frozen scope and inherited actual incidences

The requested source freeze is main
`69dce916f1e872fe61059446686550cb1ce9d60f`; the checkout advanced while this
task was running. The companion freeze file records the exact tracked blobs
from that base and SHA-256 values for the uncommitted evidence used here. No
later authority edit is used.

Assume one hypothetical original Keller source
$F=(P,Q):X=\mathbb A^2_{x,y}\to\mathbb A^2_{P,Q}$, with $J(P,Q)=1$, its
same finite normalizer $X\hookrightarrow Y\xrightarrow{\pi}\mathbb A^2$,
and its smooth source completion $p:S\to\mathbb P^2_{x,y}$ obtained by
point blowups over the original line $L_\infty$. The input chart and
independently reviewed all-seven-root result give the actual open charts
$$
 U_i=\operatorname{Spec}\mathbb C[t,w,D_i^{-1}],\quad
 M_i=(t=0),\quad U_i\setminus X=M_i,\quad
 x=D_i t^{-2},\quad y=t^3D_i^{-1},\quad D_i|_{M_i}=1,
$$
for $i=0,1$. Thus $M_i$ is missing and
$(v_{M_i}(x),v_{M_i}(y))=(-2,3)$. The reviewed root-support result supplies
one actual retained branch over each finite root $\alpha\in Z_i$, with
$$
 I_{p_{i,\alpha}}(C_{B_{i,\alpha}},M_i)=m_i(\alpha),\quad
 e_{b_{i,\alpha}}(q_{B_{i,\alpha}})=3,\quad
 \epsilon_{B_{i,\alpha}}=1,\quad \delta_{B_{i,\alpha}}\ge3.
$$
Here $m_0$ has pattern $(2,1,1)$, $m_1$ has pattern $(1,1,1,1)$, and the
seven roots are distinct. At each simple-root point the existing local row
is $(I,e,\rho,\beta,T)=(1,3,2,0,0)$. The missing-prime separation and tree
controls do not apply to these retained $B_{i,\alpha}$.

The profile tested here is the permitted same-prime case: choose simple
$\alpha_0\in Z_0$, $\alpha_1\in Z_1$, and suppose the actual retained
primes coincide, $B_{0,\alpha_0}=B_{1,\alpha_1}=B$. This is a conditional
source profile, not an admission of the equation-level curve slots and not a
source construction. The two points are distinct because the root sets are
disjoint.

## Actual incidence block and signed intersection data

Write $\overline C_B\subset\mathbb P^2$ for the projective closure of the
affine source curve represented by $B$, $d_B=\deg\overline C_B$, and
$C_B\subset S$ for its strict transform. Use a common source blowup model
that leaves the reviewed open charts unchanged at their marked finite
points; no blowup is needed there, since the map is regular and the boundary
in $U_i$ is the single smooth curve $M_i$. On that model the selected local
intersections are actual transverse edges of multiplicity one:
$$
 I_{p_0}(C_B,M_0)=1,\qquad I_{p_1}(C_B,M_1)=1.
$$
The distinct original centers give $M_0\cdot M_1=0$. The curve $C_B$ is
retained, so it is not a vertex of the reduced boundary tree; these two
incidences do not invoke or violate the tree no-go for missing boundary
primes.

For clarity, the actual three-curve intersection block has the form
$$
\begin{pmatrix}
 d_B^2-\sum_jm_{B,j}^2 & s_{B,0}+u_{B,0} & s_{B,1}+u_{B,1}\\
 s_{B,0}+u_{B,0} & -1-r_0 & 0\\
 s_{B,1}+u_{B,1} & 0 & -1-r_1
\end{pmatrix}_{(C_B,M_0,M_1)} .
$$
Here $m_{B,j}$ is the multiplicity of the evolving source-curve transform at
the $j$-th actual blowup center, $r_i$ counts later centers on the evolving
exceptional $M_i$, $s_{B,i}$ is the sum of root multiplicities carried by
$B$ from $Z_i$, and $u_{B,i}\ge0$ is every other actual intersection with
$M_i$, including contacts over target infinity. In the selected two-root
profile $s_{B,0},s_{B,1}\ge1$. The signs on the exceptional diagonals are
the actual blowup signs; $C_B^2$ has the exact displayed formula but its
sign is not determined by these inputs. The block does not assign signs to
an abstract principal submatrix.

## Numerical source-line constraint

Let $L'$ be the strict transform of the original source line at infinity.
On this same blowup surface,
$$
 p^*L_\infty=L'+\sum_E\lambda_E E,
 \qquad \lambda_E=\operatorname{ord}_E(p^*L_\infty)\ge0.
$$
The source chart fixes, rather than guesses, the two relevant coefficients:
$$
 \lambda_{M_i}=\operatorname{ord}_{M_i}(1/x)
 =\operatorname{ord}_{M_i}(t^2/D_i)=2.
$$
Since $C_B$ is distinct from every boundary component, all the actual
intersections $C_B\cdot L'$ and $C_B\cdot E$ are nonnegative. Projection
formula and the total-transform decomposition therefore give the exact
proximity identity
$$
\begin{aligned}
 d_B
 &=C_B\cdot p^*L_\infty\\
 &=C_B\cdot L'+2(C_B\cdot M_0)+2(C_B\cdot M_1)
       +\sum_{E\ne M_0,M_1}\lambda_E(C_B\cdot E)\\
 &=2s_B+R_B,
\end{aligned}
$$
where $s_B=s_{B,0}+s_{B,1}$ and
$$
 R_B=C_B\cdot L'+2u_{B,0}+2u_{B,1}
       +\sum_{E\ne M_0,M_1}\lambda_E(C_B\cdot E)\ge0.
$$
This keeps every remaining boundary/exceptional proximity term. In
particular, for the selected same-prime pair, $s_B\ge2$ and
$$
 \boxed{d_B=4+R_B\ge4.}
$$
If this same retained prime carries all seven forced root branches, then
$s_B=4+4=8$ and $d_B\ge16$. Across any partition of the seven marks among
retained primes, summing the block inequalities gives
$\sum_Bd_B\ge16$. These are degrees of source-plane curves; they are not
the residue degrees $\delta_B$ and give no bound on $\mu$.

The identity is stable under further point blowups because the total
transform $p^*L_\infty$, including its exceptional coefficients, is kept.
Individual strict-curve intersections may change under blowup; the lost
intersection is carried by the exceptional total-transform term. The
coefficients $\lambda_E$ are not the signed Jacobian orders
$r_E=\operatorname{ord}_E(dx\wedge dy)$, nor the signed source
coefficients $a_B$. No $\rho$, $\beta$, $k$, $T$, or signed $a_B$ term from
any other prime/root is set to zero, moved, or cancelled. Contracted
exceptional components remain in local divisor-contact ledgers even though
they are not generic primes in $\mu=\sum_{B\mid\Gamma_3}\epsilon_B\delta_B$.

## Scope and first gap

The new restriction is the source-plane proximity cost $2s_B$ for an
actual retained prime block. It gives a concrete degree constraint for the
same-prime profile and records its actual $C_B$-to-$M_i$ adjacency while
keeping $M_i$ missing, $B$ retained, and all exceptional terms separate.
The unprovided data are $d_B$, the full multiplicity/proximity sequence
$(m_{B,j})$, $r_i$, all $\lambda_E$ and intersections in $R_B$, the
partition of all seven roots among primes, and each retained prime's
complete residue map and remaining fibers. The result does not show that
$R_B$ is small, does not identify $B_0=B_1$, and does not exclude the
same-prime profile, $m=9$, or JC2.

**Falsifier:** an audit of the frozen chart changing
$\operatorname{ord}_{M_i}(1/x)=2$, or a same-source closure of degree below
$2s_B$ carrying the specified actual branches. A stronger exclusion would
require actual proximity data bounding $R_B$ or a separate source identity
linking $d_B$ to the complete residue maps.

**Consumer:** `NORMALIZER_DIVISOR_BRIDGE`, m9-incidence/intersection-matrix.
This continuation is a scoped constraint only; it does not change shared
graph, queue, PLAN, or parent status.
