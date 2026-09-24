# Retained m=9 primes: étale-locus branch support and the RH residual

24 September 2026. **PROVED / NARROWED / NO-GO.** For a retained prime
\(B\) over the reviewed rational component \(\Gamma_3\), every ramification
point of the normalized residue map over the affine target lies over a point
of \(B\) omitted from the original plane open \(X\). At the marked m=9
points the retained adapter supplies index three, so it contributes two
units of ramification per mark. The complete Riemann--Hurwitz equation is
compatible with both \(B_0=B_1\) and \(B_0\ne B_1\); it gives no degree or
field-degree upper bound. The old paired-incidence boundary-tree proof does
not transfer to these retained primes under its frozen source-prime premise.

## Frozen source and claim

Use the actual polynomial Keller pair and finite normalizer from the reviewed
m=9 source carrier. Write
\[
  X\cong\mathbb A^2_{x,y}\hookrightarrow Y,\qquad
  \pi:Y\to\mathbb A^2_{P,Q},\qquad \pi|_X=F.
\]
For an irreducible component \(B\) of \(\pi^{-1}(\Gamma_3)\) whose generic
point lies in \(X\), let
\[
  \nu_B:\widetilde B\longrightarrow B,\qquad
  q_B:\widetilde B\longrightarrow\widetilde\Gamma_3\simeq\mathbb A^1
\]
be the normalization maps, and let \(\delta_B=\deg q_B\). The bar denotes
the smooth projective completion; write \(g_B=g(\overline{\widetilde B})\).
Write \(\widetilde\Gamma_3^{\rm sm}\) for the inverse image of
\(\Gamma_3^{\rm sm}\) under the target normalization map.
At the generic point of any retained \(B\), \(\pi\) is étale and
\(\Gamma_3\) is generically smooth, so its pullback has generic coefficient
\(\epsilon_B=1\). This generic divisor coefficient is distinct from
pointwise curve-ramification \(e_b(q_B)\).
For the marked adapter primes use \(B_i\), \(b_i\in\widetilde B_i\), and
\(\alpha_i=q_{B_i}(b_i)\), for \(i=0,1\). The frozen adapter gives
\[
  \nu_{B_i}(b_i)=p_i\in M_i\subset Y\setminus X,\quad
  \alpha_i\in\widetilde\Gamma_3^{\rm sm},\quad
  e_{b_i}(q_{B_i})=3,\quad \epsilon_{B_i}=1,\quad \delta_{B_i}\ge3.
\]
The two marked target points are distinct. No assumption is made that these
are the only points in either fiber.

**Branch-support claim.** Set
\[
  \Sigma_B:=\nu_B^{-1}(B\setminus X)\subset\widetilde B.
\]
It is a finite set because \(B\) is retained and \(X\) is open. If
\(b\in\widetilde B\setminus\Sigma_B\), then the normalized residue map is
unramified at \(b\), including when the plane curve \(\Gamma_3\) is singular
at \(\pi(\nu_B(b))\). In particular,
\[
  \operatorname{Supp}(R_{\bar q_B})\cap q_B^{-1}(\widetilde\Gamma_3)
       \subseteq \Sigma_B,
\]
where the left side means the finite-target part of the ramification divisor.
Equivalently, after deleting the finite set \(q_B(\Sigma_B)\) from
\(\widetilde\Gamma_3\), the restriction of \(q_B\) is a finite étale cover
of degree \(\delta_B\).

## Proof of the branch-support claim

Since \(J(P,Q)=1\), the inverse-function criterion makes
\(F=\pi|_X\) étale at every point of the smooth surface \(X\). For
\(z=\nu_B(b)\in X\), \(\pi\) is therefore a local analytic isomorphism
of smooth surface germs.

If \(q=\pi(z)\) is a smooth point of \(\Gamma_3\), take a reduced local
equation \(f=0\) for \(\Gamma_3\). Then \(df_q\ne0\), and invertibility
of \(d\pi_z\) gives \(d(f\circ\pi)_z\ne0\). Thus the pullback curve is
smooth and reduced at \(z\), and its map to \(\Gamma_3\) is étale there.
The component \(B\) is that unique local branch; its normalization has one
point over \(z\), and \(e_b(q_B)=1\).

If \(q\) is a singular point of \(\Gamma_3\), do not infer smoothness of
\(B\). The same local analytic isomorphism identifies the full reduced
plane-curve germ at \(q\) with its pullback at \(z\), branch by branch. Each
branch normalization is consequently carried isomorphically to the
corresponding target branch normalization. The induced map
\(q_B:\widetilde B\to\widetilde\Gamma_3\) has \(e_b=1\) at every
normalization point over \(z\), even if the target curve and \(B\) are both
singular there. If \(z\notin X\), neither argument applies; multiple
normalization points over a singular boundary point are all retained in
\(\Sigma_B\).

Because the generic point of \(B\) lies in \(X\),
\(\nu_B^{-1}(B\cap X)\) is a dense open in the affine curve
\(\widetilde B\). Its complement \(\Sigma_B\) is proper closed in a
one-dimensional irreducible curve, hence finite. Every point outside
\(q_B(\Sigma_B)\) has all its inverse images in \(X\); the preceding
branchwise argument makes the finite map unramified there. A finite
unramified map of smooth curves is étale. This proves the stated support
restriction. The adapter marks lie in \(\Sigma_{B_i}\), so their index
three is permitted by, and does not contradict, étaleness on \(X\).

## Complete RH accounting and the two marked cases

The target normalization is \(\mathbb A^1\), with projective completion
\(\mathbb P^1\). The finite map extends to
\(\bar q_B:\overline{\widetilde B}\to\mathbb P^1\) with the same degree.
For a retained \(B\), its genus is not known to be zero: the rationality
argument in the frozen source-boundary RH result assumes \(B\subset Y\setminus
X\), which is false for this \(B\).

Keep the full ramification divisor partitioned as
\[
R_B^{\rm aff,sm}+R_B^{\rm aff,sing}+R_B^{\infty}
  =\deg R_{\bar q_B}=2g_B-2+2\delta_B.
\]
Here \(R_B^{\rm aff,sm}\) sums \(e_b-1\) over normalized points above
the smooth affine locus of \(\Gamma_3\); \(R_B^{\rm aff,sing}\) sums over
normalization points above its affine singular points, branch by branch;
and \(R_B^{\infty}\) sums over every point above the projective target
point at infinity. The first two terms are supported on \(\Sigma_B\), by
the branch-support claim. No étaleness conclusion is asserted at target
infinity.

At each marked adapter point \(e_{b_i}=3\), hence its ramification-divisor
coefficient is \(e_{b_i}-1=2\). If \(B_0=B_1=B\), the two distinct marked
points give
\[
  R_B^{\rm aff,sm}\ge4,\qquad
  2g_B-2+2\delta_B\ge4.
\]
After accounting for exactly these two marks, the unassigned RH degree is
\[
  (2g_B-2+2\delta_B)-4=2g_B+2\delta_B-6\ge0,
\]
using only \(\delta_B\ge3\). If \(\delta_B=3,g_B=0\), the marks exhaust
all RH ramification; in every other case all remaining finite-boundary,
singular-target, and infinity terms must still be retained.

If \(B_0\ne B_1\), each marked prime separately has
\[
  R_{B_i}^{\rm aff,sm}\ge2,\qquad
  (2g_{B_i}-2+2\delta_{B_i})-2
       =2g_{B_i}+2\delta_{B_i}-4\ge2.
\]
The residual ramification can lie at other actual boundary intersections,
above affine singular target points with boundary preimages, or at infinity.
The formula does not identify which. In either case the local adapter's
unique component through \(p_i\) does not imply that \(q_{B_i}^{-1}(\alpha_i)\)
has no other points.

These bounds are compatible with explicit **curve-level controls**, not
source realizations. For one mark,
\(q(u)=\alpha+u^3\) has index three at the marked affine value and its
remaining ramification at target infinity. For two marks on one degree-three
rational normalization,
\[
q(u)=\alpha_0+(\alpha_1-\alpha_0)\frac{u^3}{u^3+1}
\]
has index three over each distinct marked value, no other ramification, and
three unramified points over target infinity. On the affine cover, deleting
the marked boundary preimages leaves a finite étale cover of the complement
of those values. Thus the étale-on-\(X\) restriction and full RH do not by
themselves forbid either same-prime or separate-prime retained profiles.

For the generic DVR identity, retain every prime over \(\Gamma_3\):
\[
  \mu=\sum_{B\mid\Gamma_3}\epsilon_B\delta_B.
\]
If the two marked primes are distinct, the known retained terms contribute
at least \(3+3=6\); if they coincide, there is one known term at least
three, with two distinct marked points on its residue map. All other
retained and missing primes remain in the sum. These are lower bounds only;
no source-capacity upper bound for \(\mu\) follows.

## Frozen source-prime premise audit

The older paired-incidence packet froze the same-source chart, the
source-boundary RH result, and the all-root curve profile. Its input manifest
at research/coord-20260924/queue/contact/m9-source-incidence/freeze.json
labels the source-boundary input as saying that “each actual
finite-normalizer prime over \(\Gamma_3\)” has a rational boundary strict
transform. But the pinned source-boundary theorem's exact hypothesis is
\(B\subset Y\setminus X\): it proves rationality and a boundary strict
transform for **missing** primes. The pinned source interface says
\(S\to Y\) is unchanged over \(X\); it does not put retained primes in the
boundary.

The exact old source-tree candidate has SHA-256
\(\texttt{a62f3278edfb682f7c6159f02293ab9f88ede70d7f88ee62b01cac5f4983d074}\)
and its freeze records base
\(\texttt{81d564b813eeea483bf0dd88f844d3b4380bdefe}\).
That freeze pins the source-boundary result at SHA-256
\(\texttt{114d91760fa98b0dd04fc3da5788311eb78e9fa1e3bd976ef56986918e08b702}\).
The source-interface input is the historical blob
research/frontier-global-20260920/C/201-actual-keller-source-interface.md
at \(\texttt{c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7}\), SHA-256
\(\texttt{1894446186b2eb2de07599a12f03140c36812f53e221f84ab314a8a125e409be}\).
Its stated correspondence places the open source \(X\) unchanged in \(S\)
and the missing locus in \(S\setminus X\); it does not turn a retained
generic point into a boundary point.

Indeed, for a retained \(B_i\), the generic point lies in \(X\). The
same-source completion is an isomorphism over \(X\), so the strict transform
of \(B_i\) has generic point in the interior \(X\), not in the boundary
\(S\setminus X\). A nonboundary curve can meet both \(M_0\) and \(M_1\);
the tree of boundary components alone gives no prohibition. The retained
adapter therefore supplies no argument forcing \(B_0\) and \(B_1\) apart.

This identifies a missing premise in the old paired-incidence proof when
read for retained primes. It does **not** refute a separate theorem that
might exclude such an interior curve by other source data. The old
boundary-tree conclusion is preserved for actual missing/boundary primes
under its stated source-boundary correspondence; the newer actual
missing-prime separation result independently preserves the no-crossing
conclusion for distinct missing primes. Neither applies to the retained
adapter primes.

## Disposition, first gap, and graph handoff

**PROVED:** On a retained actual \(B\), the normalized residue map is
unramified at every normalization point whose center is in \(X\). Over
affine target, all branch points therefore lie over
\(B\cap(Y\setminus X)\); after removing their target values the map is a
finite étale cover. Singular target and source branches are handled by the
local analytic isomorphism branch by branch.

**NARROWED:** The frozen source-tree proof establishes its paired-incidence
claim when \(B\) is a boundary/missing prime. Its cited source-prime
correspondence does not establish this for the retained \(B_i\); the adapter
shows \(B_i\) is interior. Do not apply the boundary-tree node to \(B_0=B_1\)
without a new interior-curve argument.

**NO-GO for this consumer:** The marked indices consume four RH units if the
same retained prime carries both marks and two units on each prime if they
are separate. The complete RH identities and étale-on-\(X\) condition admit
the displayed curve-level profiles. No actual retained-prime profile,
\(\delta_B\), \(g_B\), \(B_0=B_1\) relation, complete boundary intersection
set, infinity ramification, or \(\mu\) ceiling is determined.

**First global gap:** Determine, in the unchanged \(Y\), the finite sets
\(\Sigma_{B_i}\), all residue fibers over the marked values, the relation
between \(B_0,B_1\), and every finite and infinite ramification point; then
couple those data to the remaining generic primes in
\(\mu=\sum\epsilon_B\delta_B\). An actual-source theorem beyond
étaleness and RH is required for an exclusion.

**Suggested graph-scope correction (controller only):** Narrow
ROW8C_M9_PAIRED_INCIDENCE_NO_GO to the source-tree argument for
\(B\subset Y\setminus X\), or mark the retained-prime application as
unproved. Preserve its valid missing-prime conclusion and leave the
same-prime retained case open. No graph, queue, plan, or shared authority
file was edited in this packet.

This packet constructs no actual Keller source or source-compatible
countermodel and makes no claim about unrestricted JC2.
