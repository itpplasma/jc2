# Independent audit: all-root source-Jacobian and boundary-RH ledger

24 September 2026. **VERDICT: PASS WITH SCOPE**
(INDEPENDENT-PASS-WITH-SCOPE).

## Freeze and scope

I audited the frozen result.md at base commit
4b1bdcf1f5c95e14fe54e33b8bdc119e0ba376c6, SHA-256
42c63c38772c2eba543552940bdeabd7f820e3035e38d76a2bbe8ace962a31f1.
The candidate patch digest is
b44aa72161cd2d7b3f4e745a274d9a189b711c92eee06cd66c0a2e57001b1beb;
its added-file lines reconstruct result.md byte-for-byte. The candidate
freeze digest is recorded in review-freeze.json; all 19 frozen input
digests match their live files or stated archive commits.

There is **no first bad bridge** among equations (1)--(7), the RH partitions,
the conditional simple-root consequence (8), or the stated equation-level
profile. These claims are valid under the stated actual-source hypotheses and
the cited reviewed pointwise and source-boundary results. The degree-three
profile is a curve-level assignment to the equations, not an actual-source
example.

## Identity and divisor audit

Write $h=f_\alpha\circ\bar F=t^aU$, $G=g_i\circ\bar F$, and
$\Omega=t^{r_B}A\,dt\wedge dv$. On the selected reduced branch,
$G|_B=\varphi_i\circ q_B$. It is nonconstant, so in characteristic zero its
tangential derivative is generically nonzero; the reduced-branch bracket is
therefore generically nonzero. Comparing generic normal orders in
$dh\wedge dG=(\{f_\alpha,g_i\}\circ\bar F)\Omega$ gives $a-1=r_B$.
After division and restriction to $B$, the tangential orders are
$\beta_b+e_bm_i(\alpha)-1$ and $\rho_b+e_bk_i(\alpha)$, proving (1), with
the polar order retained for singular branches.

Summing over fibers uses $\sum_{b\mapsto\alpha}e_b=\delta$, giving (2).
The identity $R_i=\delta n_i-\nu_i$ then gives (3). For each $i$, points
above $Z_i$, other finite values, and infinity partition the source of
$\bar q_B$, so Riemann--Hurwitz gives (4). Since $Z_0,Z_1$ are disjoint,
the corresponding partition over their union gives (5), counting each
ramification point once.

Restricting the full effective zero divisor of $g_i\circ\bar F$ to the
smooth curve $B$ gives local order $e_bm_i(\alpha)$. Its local intersection
expansion includes every divisor component with its full coefficient,
proving (6). Splitting off a component $M_i$ of coefficient three gives
(7), with $T$ still the sum of all remaining components. At a simple-root
SNC incidence with $M_i$, (1) gives $e=3-\beta$, while (6) gives
$e=3+T$. Nonnegativity forces $e=3$, $\beta=T=0$, so the incidence costs
two RH units.

## Degree-three profile check

For $q(u)=a+(b-a)u^3/(u^3+1)$ with $a\ne b$, the only ramification is index
three at $u=0$ over $a$ and at $u=\infty$ over $b$. The three points over
target infinity are simple poles and unramified. Total ramification is
$2+2=4=2\delta-2$; the source point $u=\infty$ is correctly counted over
the finite selected root.

The displayed multiplicities give
$(K_0,\nu_0,\rho_0,\beta_0,R_0)=(1,7,2,0,2)$ and
$(K_1,\nu_1,\rho_1,\beta_1,R_1)=(0,10,2,0,2)$. Equation (2) reads
$9=2+7$ and $12=2+10$; equation (3) gives $R_i=2$ in each case. Each
index has root ramification two, ramification two over the other index's
chosen branch value, and none elsewhere, so (4) reads $2+2=4$. For the
union, $R_Z=4$, all other ramification terms vanish, and (5) reads $4=4$.

The complete contacts are $3+3+6=12=\delta d_0$ and
$3+9=12=\delta d_1$. At the two $M_i$ rows residual contact is zero; at
the other listed points, the assigned $T_b=e_bm_i(\alpha)$ accounts for
the full contact. The selected branches are smooth because
$(2z,3z^2+1)$ never vanishes simultaneously, so $k_i=m_i-1$ is valid at
every listed root, including the double root.

## Scope limit and first missing constraint

The profile assigns numerical values to the root fibers of $q_B$ and to
the local ledger variables. It constructs neither $F$ nor
$\Omega=dx\wedge dy$, an actual finite-normalizer prime $B$, or the actual
divisors whose incidences produce those values. It proves neither that an
actual source realizes the profile nor that an actual source must avoid it.
The first missing geometric constraint is the actual all-root source-
incidence table for each $B$: intersections with $M_0,M_1$ and every other
boundary component (fixing $\rho$); every full pullback-divisor
intersection (fixing $T$); the residual branch intersections (fixing
$\beta$); and the actual polar orders $k_i$.

Accordingly, the displayed equations imply no all-root triplicity, no
$m=9$ exclusion, and no JC2 conclusion. They establish the pointwise and
summed accounting identities under the reviewed actual-source hypotheses,
and show that this numerical package alone leaves the $m=9$ profile
equation-compatible.
