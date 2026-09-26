# m=9 all-ledger consumer: narrowed

25 September 2026. **NARROWED; no m=9 exclusion.** The complete divisor and
Jacobian ledgers are exact for each actual prime when their stated carrier
hypotheses hold. They do not exclude every actual profile. The newer source
work excludes the marked crossings on missing primes and forces each marked
simple-root point onto a retained prime; the retained global maps and their
remaining contact terms are still open.

## Claim, source, and exact scope

This audit concerns the literal m=9 carrier in one actual Keller source and
its unchanged finite normalizer $\pi:Y\to\mathbb A^2_{P,Q}$, with
$X=\mathbb A^2_{x,y}\subset Y$, actual primes $M_0,M_1$, and rational
nonproper component $\Gamma_3$. In the frozen target frame,
\[
H=y^2-x(x-3/4)^2,\quad \kappa=1/16,\quad
\nu_3(z)=(z^2,z^3+z),\quad \varphi_0=H\circ\nu_3=\tfrac7{16}z^2(8z^2+1),\quad
\varphi_1=\varphi_0+\tfrac1{16}.
\]
Thus $d_0=d_1=4$,
\[
Z_0=\{0^{[2]},\ i/(2\sqrt2),-i/(2\sqrt2)\},\qquad
Z_1=\{b_{\sigma,\tau}:\sigma,\tau=\pm1\},\quad
b_{\sigma,\tau}=\tau\sqrt{(-7+5\sigma i\sqrt7)/112}.
\]
All four roots in $Z_1$ are simple, the two root sets are disjoint, and
$0\in Z_0$ has multiplicity two. The carrier parameterization is immersive,
so the selected-root polar orders are $k_i=m_i-1$: $(m,k)=(2,1)$ at
0 and $(1,0)$ at each other root. The conductor of the nodal target cubic
is supported at $z=\pm i$, where $(\varphi_0,\varphi_1)=(49/16,50/16)$;
no marked zero or infinity term is hidden in a conductor correction.

## Exact all-prime accounting

For every actual prime $B\mid\Gamma_3$, let $q_B:\widetilde B\to\mathbb A^1_z$
be its finite residue map, $\delta_B=\deg q_B$, and $e_b$ its pointwise
ramification. For $b\mapsto\alpha\in Z_i$, restriction of the *full*
resolved zero divisor gives
\[
S_{i,B,b}=\sum_{D\ni b}c_{i,D}I_b(C_B,D)=e_bm_i(\alpha),\qquad
\sum_{\alpha\in Z_i}\sum_{b\mapsto\alpha}S_{i,B,b}=4\delta_B.
\]
Every $D$ retains its actual coefficient and provenance: retained source,
missing prime, or exceptional component. The local sum is not truncated to
$M_i$, and multiple-root weight is retained. Summing over every actual
prime with its generic coefficient $\epsilon_B$ gives the reviewed
complete finite-sheet identity
\[
4\mu=\sum_{B\mid\Gamma_3}\epsilon_B
\sum_{\alpha\in Z_i}\sum_{b\mapsto\alpha}
\sum_{D\ni b}c_{i,D}I_b(C_B,D),\qquad
\mu=\sum_{B\mid\Gamma_3}\epsilon_B\delta_B.
\]
For a missing prime $B\subset Y\setminus X$, the reviewed pointwise
source-Jacobian relation is
\[
e_b(m_i(\alpha)-k_i(\alpha))=\rho_b+1-\beta_b.
\]
Here $\rho_b=\sum_{C\ne C_B}r_C I_b(C_B,C)$ keeps every signed form order
$r_C=\operatorname{ord}_C(dx\wedge dy)$, and $\beta_b$ keeps the full
residual branch intersection. Any $T$ term is the complete sum over all
other pullback components and their full coefficients. For retained $B_i$,
the same equation is verified by the local chart only at the forced marked
point, with $3=2+1$; no all-root source-Jacobian formula is transferred to
other retained fibers.

For each actual $B$, put $K_i=\sum_{\alpha\in Z_i}k_i(\alpha)$,
$n_i=|Z_i|$, $\nu_{i,B}=|q_B^{-1}(Z_i)|$, and
$R_{i,B}=\delta_Bn_i-\nu_{i,B}$. Full Riemann--Hurwitz gives
\[
R_{i,B}+R^{\rm out,fin}_{i,B}+R^\infty_B
=2g_B-2+2\delta_B.
\]
For missing $B$, $g_B=0$; for retained $B$, $g_B$ remains unknown. On
missing $B$, summing the pointwise source-Jacobian relation gives
\[
\delta_B(d_i-K_i)=\rho_{i,B}+\nu_{i,B}-\beta_{i,B},\qquad
\rho_{i,B}=\sum_{b\mapsto Z_i}\rho_b,\quad
\beta_{i,B}=\sum_{b\mapsto Z_i}\beta_b.
\]
The union $Z_0\sqcup Z_1$ is counted once. The RH sum partitions every root
preimage, every finite nonroot value (including singular-target fibers), and
every point over target infinity. The compactified divisor retains its pole:
\[
\operatorname{div}(\varphi_i\circ q_B)
=\sum_{\alpha\in Z_i}m_i(\alpha)q_B^*[\alpha]-4q_B^*[\infty].
\]

## What the actual-source results add

At each marked simple root $\alpha_i$, the same-source normalizer chart
proves there is a unique local component $B_i\mid\Gamma_3$ through
$p_i\in M_i$. It is retained, and its local data are
\[
(\epsilon_{B_i},I_{p_i}(B_i,M_i),e_{b_i},\rho_{b_i},\beta_{b_i},T_{b_i})
=(1,1,3,2,0,0),\qquad \delta_{B_i}\ge3.
\]
The chart fixes this local incidence, not the rest of the fiber: it does not
show that $b_i$ is the only point over $\alpha_i$, that $\delta_{B_i}=3$,
or whether $B_0=B_1$.

A separate reviewed source argument proves that distinct actual missing
primes cannot meet over an affine target point; in particular no missing
$B\ne M_i$ over $\Gamma_3$ carries a marked $M_i$ crossing. The older
boundary-tree proof also excludes a single missing prime carrying both marks.
These are missing-prime statements. The strict transform of a retained
$B_i$ has generic point in $X$, so it is not a vertex of that source
boundary tree. The conditional two-missing-prime source-order cost
\(\mu\ge24\) therefore has no actual marked-incidence antecedent. For the
forced retained marks the known DVR contribution is at least 3 if
$B_0=B_1$, or at least 6 if they are distinct; there is no reviewed upper
bound for the remaining primes or for $\mu$.

For a missing boundary component meeting $M_i$, source order gives
$r_{C_B}\ge3$ and $\epsilon_B=r_{C_B}+1\ge4$. At the transverse marked
point, restricting $f_3\circ\pi$ to the smooth $M_i$ has order one.
Effectivity would require $1\ge\epsilon_B I(B,M_i)$, which is impossible.
This is why the marked rows cannot be carried by missing primes.

The complete-sheet identity becomes more specific, but still has no ceiling.
For a missing $B$, separation gives
\[
4\delta_B=T^{\rm ret}_{i,B}+T^{\rm exc}_{i,B},
\]
so retained and exceptional contacts supply all four contacts per residue
sheet; they cannot be dropped. For retained $B$, the complete weighted
identity keeps possible $M_i$, other missing, retained, and exceptional
terms. The source ledger supplies no independent bound on these sums.

For retained $B$, $F=\pi|_X$ is étale. Its normalized residue map is
unramified at every point centered in $X$, including branchwise over singular
target points. Thus finite affine ramification is supported over
$\Sigma_B=\widetilde B^{-1}(B\setminus X)$; the marked index-three point is
permitted because it lies over $p_i\in M_i$, outside $X$. No support
restriction is asserted at target infinity.

## Hostile controls and first unsupported bridge

The closest profile to a universal-triplicity claim is the reviewed degree-two
curve control
\(q(u)=(\eta u^2+\gamma)/(u^2+1)\), with distinct
\(\gamma,\eta\notin Z_0\cup Z_1\). Every point above all seven roots is
unramified; the two units of Riemann--Hurwitz occur over the two other finite
values, and infinity is unramified. Assigning the full contact
\(S=e_bm_i(\alpha)\) to the aggregate residual gives $\sum S=8=\delta_Bd_i$ for
each output. This satisfies the displayed numerical identities but assigns no
actual components or source prime, and is not a Keller-source counterexample.

The marked degree-three controls are also hostile to a curve-equation
exclusion: one degree-three map can carry both distinct finite marks, with
three unramified points over infinity, or separate maps can carry one mark
each and put their other ramification at infinity. Each uses the full
Riemann--Hurwitz total; both controls retain all root fibers and the double
root. Neither identifies its curve with a prime in the fixed $Y$.

The first bad bridge in the older paired argument is
\[
\text{actual prime }B\mid\Gamma_3\ \Longrightarrow\ B\subset Y\setminus X.
\]
The cited rational-boundary/tree theorem has that missing-prime hypothesis;
the retained adapter shows the marked $B_i$ are interior. For the newer
all-prime identities there is no bad algebraic step: the unsupported step
would be to infer from those necessary identities that every remaining
actual profile is excluded. They leave retained-prime maps, all other
rootwise component assignments, exceptional corrections, and finite and
infinity ramification undetermined.

**Weakest currently identified missing source premise:** a source-derived
constraint on the complete all-prime contact capacity (or equivalent rigid
classification) that includes the retained $B_i$, the retained-plus-
exceptional residuals on missing primes, and every other actual prime. For a
capacity route, the required bound is on the actual full weighted sum
\(\sum_B\epsilon_B(3I_{i,B}+T^{\rm ret}_{i,B}+T^{\rm miss}_{i,B}+T^{\rm exc}_{i,B})=4\mu\);
the present identity alone is tautological and provides no independent
upper bound. A separate \(\mu<24\) bound would only address the old
conditional two-missing-prime profile, whose incidence premise is excluded.

## Disposition, sharpness, next test

- **MODE / RESULT:** FALSIFY; narrowed source-side no-go for marked missing-prime crossings, not all actual m=9 profiles.
- **Consumer:** `ROW8C_GEOM_CONSUMPTION`, through `NORMALIZER_DIVISOR_BRIDGE`; this does not close its m=9 source-intersection requirement or its m=7 requirement.
- **sharpness_before / after:** L3 / L3 for the explicit m=9 profile ledger. Exact source data remove the marked missing-prime cases and force retained local marks, but do not leave a finite or rigid actual-prime classification. The parent source bridge remains L2.
- **information_removed:** the two-slot \(\mu\ge24\) argument cannot be transferred to the forced retained primes; the tree exclusion cannot be applied to an interior retained curve.
- **wall:** unknown.
- **Review status:** author synthesis; the direct Luna Max run is preserved as an exploratory cross-check, not the formal review gate. A fresh Luna Low review is required after this freeze.
- **Next source test:** in the unchanged $Y$, compute the complete generic-DVR decomposition over \(\Gamma_3\), decide $B_0=B_1$, and recover each actual $q_B$, degree/genus, all fibers over $Z_0\sqcup Z_1$, finite nonroot and infinity ramification, and every coefficient-times-intersection term by retained/missing/exceptional component. This is the first data set that can test the full weighted capacity rather than another curve slot.

## Frozen evidence boundary

The result was reconstructed against the exact candidate and review packets listed
and hash-pinned in `source-pins.json`. Their own freeze files preserve their
original base commits and worktree patch digests; this capsule additionally
pins the current checkout base and every used input hash in `freeze.json`.
No graph, queue, plan, or other worker output was edited. No actual-source
profile, all-root triplicity, m=9 exclusion, or JC2 conclusion is claimed.
