# Worker 7: joint H/D actual-pair test

26 September 2026. **Disposition: precise block; the profile-level first-row
test is narrowed, and the requested actual-pair elimination cannot be instantiated
from the capsule evidence.** Scope is `W16_SCOPE_ASSEMBLY` only.

## Exact system and discriminator

For each fixed collection of actual distinct-q charts and one source pair with
finite source degrees (p,s), use the common coefficients (f_j(x),g_j(x))
throughout. For chart (i), substitute
\[
 x=t_i^{q_i},\qquad y=t_i^{n_i}(c_i-\beta_i(t_i)),\qquad n_i=q_i+e_i.
\]
Impose every coefficient equation in every H row
\[
 H_{i,\ell,F}=\sum_{j=\ell}^{D_F}{j\choose\ell}
 a_{F,j}(t_i^{q_i})(-\beta_i)^{j-\ell}
 t_i^{n_i(D_F-j)},\qquad \deg H_{i,\ell,F}\le n_iD_F,
\]
for (F=P,Q) and (0\le\ell\le D_F). Impose every coefficient equation
in every D row
\[
 \sum_{\ell+m=r+1}(m A_{i,\ell}'B_{i,m}-\ell A_{i,\ell}B_{i,m}')
 =[-q_i\kappa u_i^{e_i-1}]_{r=0},\quad =0\ (r\ge1),
\]
on the pullbacks of those same arrays, with \(\kappa\ne0\). Keep actual finite
degrees, aggregate coincident exponents before coefficient extraction, and retain
all cross-chart equalities on shared source indices.

For a *given actual instance*, this is a finite polynomial system (I) in the
finite source coefficients and \(\kappa\). Its precise inconsistency
discriminator is whether the ideal remains proper after saturation
\(I:\kappa^\infty\) over the actual chart coefficients. A proper saturated
ideal gives only an algebraic candidate: it still must satisfy the source
embedding and source/cover membership predicates. This setup is not an
elimination result because the capsule gives no actual chart tuple to fix the
coefficients of (I).

## What is and is not established

The existing \((q,e,\beta)=(2,1,t^2),(3,1,t^2)\) example remains only a
necessary-profile witness. Its first beta-bearing H row terms sit below the
allowed degree bounds, so setting shared active tail coefficients to zero shows
no forced first-row mismatch. It does not supply actual admitted charts or a
Keller pair, and hence cannot be substituted as the requested actual instance.
No complete H/D incompatibility or jointly compatible actual finite arrays have
been produced here.

**Hostile falsifier:** independently solve each chart for its own arrays and
combine the solutions; or treat a profile-level beta witness as an admitted
chart. Either bypasses the common source arrays and invalidates the claim.

**Exceptions / boundary:** this block says nothing for a singleton chart,
equal-q pairs, or charts without two actual unequal-q admissions for the same
source. The q>1 source field \(\mathbb C(x,y)\) remains distinct from the cover
field \(\mathbb C(t_i,c_i)\); cover regularity cannot certify source membership.
No chart admission, universal coverage, W16 result, or JC2 result follows.

**Downstream consumer:** `W16_SCOPE_ASSEMBLY`. To resume this test, supply or
derive one actual admitted unequal-q chart pair for a single source (including
all beta coefficients) and its finite source arrays or a valid finite degree
bound; then instantiate the joint ideal and test the saturated system.

**Suffix:** `worker7-joint-actual-pair-block-20260926`.
