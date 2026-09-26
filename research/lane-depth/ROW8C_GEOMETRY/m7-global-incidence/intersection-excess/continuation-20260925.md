# M=7 common-resolution correction carried into both cubic ledgers

**Disposition: NARROWED.** The common resolution gives an exact source-indexed
line correction and an exact local coupling to each marked cubic. It does not
evaluate the correction for a specific Keller source or control the complete
cubic residual independently of the finite-normalizer degree. A reusable
source-valid aggregate bound is available at scale \(\mu\).

## Exact source and line ledger

Fix one actual m=7 split-chart Keller pair \(F=(P,Q)\), its full finite
normalizer \(\pi:Y\to\mathbb A^2_{P,Q}\), its actual third component
\(\Gamma_3\), and **every** actual missing prime \(B\to\Gamma_3\). Write
\(q_B:\widetilde B\to\widetilde\Gamma_3\simeq\mathbb A^1\),
\(\delta_B=f_B=\deg q_B\), and \(a_B=v_B(xy)\), with its sign retained.
Keep \(\mu=[\mathbb C(x,y):\mathbb C(P,Q)]\). On a common smooth resolution
of the normalizer boundary, \(P-x_*\), both cubics, and the closures of all
actual affine-fibre components, use strict transforms \(\widehat B\),
\(\widehat C_{j,\gamma}\), and \(\widehat V\); let \(E\) range over every
exceptional component in the total transform of \(P-x_*\).

For each zero \(b\) of \(\Delta_B=P_B-x_*\), retain the complete branch
relation \(\mathcal C_B(b)\) from the same resolution and set
\[
 F_{B,b}=\sum_{(j,\gamma)\in\mathcal C_B(b)}
 I_b(\widehat B,\widehat C_{j,\gamma}),\qquad
 \kappa_{B,b}=\sum_V\nu_V I_b(\widehat B,\widehat V)
             +\sum_E\epsilon_E I_b(\widehat B,E),
 \quad s_{B,b}=\operatorname{ord}_b\Delta_B.
\]
Here \(\nu_V=\operatorname{ord}_V(P-x_*)\) and
\(\epsilon_E=\operatorname{ord}_E(P-x_*)\) are the actual coefficients.
Every component meeting \(b\) contributes, including coincident fibre,
missing, and exceptional contacts. The exact total-transform identity is
\[
 s_{B,b}=F_{B,b}+\kappa_{B,b},\qquad
 2n\delta_B=\sum_{b\in\operatorname{supp}(\Delta_B)}F_{B,b}+K_B,
 \quad K_B=\sum_b\kappa_{B,b}\ge0.                 \tag{1}
\]
This is source-valid for each actual \(B\), but the current evidence supplies
no actual incidence table and hence no numerical value of \(F_{B,b}\) or
\(\kappa_{B,b}\).

## Pointwise coupling to both cubic ledgers

Let \(R(Y)=g_0(x_*,Y)=g_1(x_*,Y)\). Preserve its full root divisor
\(\sum_\omega m_\omega[\omega]\), with \(\sum m_\omega=2\), including a
possible double root. Put \(r_{B,b}=\operatorname{ord}_bR(Q_B)\); it is zero
off the root set, and at a root \(\omega=Q_B(b)\) it is
\(m_\omega\operatorname{ord}_b(Q_B-\omega)\). Define the marked-prime
intersection \(\iota_{iB,b}=I_b(\widehat B,\widehat M_i)\) and let
\(\tau_{iB,b}\) be the sum of **all** other terms in the total transform of
\(g_i\circ\pi\): retained-source components, every other missing component,
and every exceptional component, including those created while resolving
contact with \(M_i\). For each \(i=0,1\),
\[
 \operatorname{ord}_b h_i=3\iota_{iB,b}+\tau_{iB,b},\qquad
 \min(3\iota_{iB,b}+\tau_{iB,b},s_{B,b})
   =\min(r_{B,b},s_{B,b}).                            \tag{2}
\]
The common-scheme identity also gives
\[
 \min(3\iota_{0B,b}+\tau_{0B,b},
      3\iota_{1B,b}+\tau_{1B,b})=\min(r_{B,b},s_{B,b}). \tag{3}
\]
Thus at a line point with \(r_{B,b}=0\), both cubic orders are zero. If
\(0<r_{B,b}<s_{B,b}\), both orders equal \(r_{B,b}\). If
\(r_{B,b}\ge s_{B,b}\), both are at least \(s_{B,b}\) and their minimum is
exactly \(s_{B,b}\). At a vertical-only point, \(F_{B,b}=0\), so
\(s_{B,b}=\kappa_{B,b}\); the same cases apply with the full vertical and
exceptional correction as the threshold. These are statements about the
truncated common scheme. They do not bound either order above that threshold.

Summing (2) over the complete support and then over each entire affine
normalization recovers both ledgers without merging their supports or dropping
terms:
\[
 \delta_Bd_i=3I_{iB}+T_{iB},\qquad
 I_{iB}=\sum_b\iota_{iB,b},\quad
 T_{iB}=\sum_{b\in\widetilde B}\tau_{iB,b}\ge0,
 \quad i=0,1.                                         \tag{4}
\]
Zeros off \(P=x_*\) remain in \(T_{iB}\). In particular, (1) does not
allocate those zeros, and its nonnegative \(K_B\) cannot be substituted for
or used to discard any term of either \(T_{iB}\). The two full ledgers may be
added as
\[
 \delta_B(d_0+d_1)=3(I_{0B}+I_{1B})+T_{0B}+T_{1B},   \tag{5}
\]
with no signed cancellation.

## Reusable finite-normalizer bound and its limit

The reviewed all-prime cycle identity includes every retained prime
\(Z\) and every missing \(B\) over \(\Gamma_3\):
\[
 \mu=\sum_{Z\,\mathrm{retained}}\rho_Zf_Z
       +\sum_{B\,\mathrm{missing}}\rho_B\delta_B.
\]
Combining it separately with each complete ledger (4) gives the exact
source-compatible aggregate
\[
 d_i\mu=\sum_{B\,\mathrm{missing}}(3I_{iB}+T_{iB})
       +d_i\sum_{Z\,\mathrm{retained}}\rho_Zf_Z
       +d_i\sum_{B\,\mathrm{missing}}(\rho_B-1)\delta_B,
 \quad i=0,1.                                         \tag{6}
\]
Consequently
\[
 0\le\sum_B T_{iB}
 \le d_i\!\left(\mu-\sum_{Z\,\mathrm{retained}}\rho_Zf_Z
                    -\sum_{B\,\mathrm{missing}}(\rho_B-1)\delta_B\right)
 \le d_i\mu\le(6n-1)\mu.                             \tag{7}
\]
The equality (6), not just the coarse last bound, is the reusable control: it
keeps the retained/missing distinction, every normal ramification index
\(\rho_Z\), every residue degree \(f_Z\) (with \(f_B=\delta_B\)), all
marked intersections, and the entire exceptional-containing \(T_{iB}\).
It applies after summing all missing \(B\), so it includes every sign of
\(a_B\). It scales with the unknown \(\mu\), and does not give an individual
\(T_{iB}\) bound independent of \(\delta_B\) or \(\mu\).

Keep the separately reviewed signed constraints exactly in their own scope:
\[
 \rho_B\ge a_B\quad\text{for each actual }B,\qquad
 C(P)\ge4+2n\sum_{B:\,a_B>0}a_B\delta_B.             \tag{8}
\]
The first permits \(a_B\le0\); the CAP sum contains only its stated positive
sector. No absolute values are introduced, and no negative or zero \(a_B\)
prime is omitted from (1), (4), or (6). CAP has no reviewed upper bound on
\(C(P)\), so (8) does not turn (7) into a source-independent bound.

## Exact scope, first gap, and next checkpoint

The new combined information beyond the reviewed line-scheme and fibre-only
controls is the source-indexed threshold in (2): the complete missing and
exceptional correction changes \(s_{B,b}\), and thereby determines exactly
which part of each cubic order is forced by the common root scheme. Beyond
that threshold, the two individual residual tails remain free in these
identities. The \(\mu\)-scaled aggregate (6) is a reusable source-valid
capacity; it follows from the independently reviewed two-output package and
does not evaluate \(K_B\).

**Source:** one actual m=7 split-chart Keller carrier with its full finite
normalizer and actual \(\Gamma_3\). The formulas do not apply to a synthetic
mixture of unrelated target curves, fibres, or prime profiles. The current
evidence defines the common resolution abstractly but gives no actual-source
incidence census for the hypothetical carrier; neither \(K_B\) nor the
pointwise \(\tau_{iB,b}\) values have been evaluated.

**Consumer:** `ROW8C_GEOM_CONSUMPTION` / `NORMALIZER_DIVISOR_BRIDGE`, m=7
residual only. **First checkpoint:** for the same source, tabulate every
actual missing \(B\to\Gamma_3\), every zero of \(\Delta_B\), every labelled
completed-fibre branch at that same normalizer point, every vertical missing
and exceptional component with its coefficient and local contact, and both
complete cubic divisors at and away from the line. Record \(a_B,\rho_B,f_B,
\delta_B,m_\omega\), all finite and infinity contributions, and verify the
two degree identities (1) and (4) per prime before summing (6). A single
source table must own all entries; do not combine profiles from different
controls.

**Falsifiers:** an actual-source incidence table with positive
\(\kappa_{B,b}\) falsifies any zero-excess or automatic fibre-adapter claim.
An actual-source divisor inequality controlling every \(\tau_{iB,b}\),
including off-line zeros and every sign of \(a_B\), with a bound that removes
the \(\mu\)-dependence would overturn this stopping point. The reviewed
degree-4k target family remains only an equation-level warning, not such a
source counterexample.

**Sharpness:** before L2; after L3 for the explicit pointwise threshold and
the exact \(\mu\)-aggregate, while the numerical source-incidence question
remains open. **Wall:** unknown. **Information still missing:** the actual
values of all \(\kappa_{B,b}\), the same-source branch labels, and a bound on
the complete off-line and on-line \(\tau_{iB,b}\). **Disposition:** NARROWED;
no parent promotion, m=9 conclusion, unrestricted row-8c conclusion, or JC2
conclusion follows.

## Reviewed inputs

This continuation composes the frozen intersection-excess result and its
independent audit; the branch-correspondence continuation and independent
review; the actual-prime line-scheme proof/review; the full-source incidence
control/review; the source-normalizer complete ledger/review; the full
normalizer source-ideal proof/review; and the two-output Jacobian coupling
proof/review. Exact input bytes and their hashes are recorded in the adjacent
`freeze-20260925.json`. The new synthesis itself awaits an independent audit.
