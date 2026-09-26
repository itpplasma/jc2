# Adapter from distinct-image geometry to the literal row-8c sector

24 September 2026. **NARROWED; source-scope audit.** This records the exact
coverage statement a future distinct-image exclusion would need. It proves
no source exclusion and constructs no Keller pair.

## Claim and scope

The capsule covers the literal split first-free chart with both contact cases
\(m=7,9\). Its parent \(\texttt{ROW8C\_DISTINCT\_IMAGE\_SECTOR}\) is not the
full literal \(\texttt{ROW8C\_SECTOR}\). The requested consumer is the
candidate route \(\texttt{ROW8C\_GEOMETRY\_COMPLETE}\), whose remaining gate
is exactly “exclude complementary literal cases and certify case coverage.”
This record concerns only that split-chart scope. It does not address the
historical central-fibre gate or unrestricted JC2.

## Exact same-source dichotomy

Fix one unchanged hypothetical source
\[
 F=(P,Q):X=\mathbb A^2_{x,y}\longrightarrow\mathbb A^2_{P,Q},
 \qquad J(P,Q)=1,
\]
and its full finite normalizer \(\pi:Y\to\mathbb A^2_{P,Q}\), retaining
every actual prime and every active image component. Under the reviewed
split-chart and same-output active-projection hypotheses, the actual
first-exceptional missing primes \(M_0\ne M_1\) have
\[
 e(M_i)=3,\qquad f(M_i)=1,\qquad (n_P,n_Q)(M_i)=(2,3).
 \]
Both belong to this same pair and the same target frame. Write
their actual image cubics as \(\Gamma_i=(g_i=0)\), and use the gluing
parameters \(\beta_i,\alpha,\lambda,\theta,\zeta\) from the reviewed
common-chart source result. That result gives
\[
 g_i=(Y-\theta X-\zeta)^2
      -\lambda^2(X-\beta_i)(X+\alpha+\beta_i/2)^2,
 \qquad d=\beta_1-\beta_0,
\]
and
\[
 g_1-g_0=\lambda^2d(AX+K),\qquad
 A=\alpha+\tfrac34(\beta_0+\beta_1),
\]
where \(K=\alpha^2+\alpha(\beta_0+\beta_1)
+\tfrac14(\beta_0^2+\beta_0\beta_1+\beta_1^2)\).
If \(d=0\), the equations coincide. If \(d\ne0\), they are distinct:
for \(A\ne0\) their common-end contact is \(m=7\); for \(A=0\),
\(K=d^2/16\ne0\) and the contact is \(m=9\).

Thus the exact chart-level alternatives are
\[
 \Gamma_0\ne\Gamma_1\ (m\in\{7,9\})
 \quad\text{or}\quad
 \Gamma_0=\Gamma_1\ (d=0).
\]
The second branch keeps \(M_0\) and \(M_1\) as two distinct actual primes
over one reduced image component. Equality of images does not identify
source primes, residue maps, or any other prime \(B\); in particular it
does not decide whether two separately marked primes \(B_0,B_1\) coincide.
There is no \(m=7\) or \(m=9\) contact parameter for coincident cubics.
If this branch is realized by an actual source, the reviewed exact
Jacobian-order calculation gives coefficient
\(\epsilon_{M_i}=\operatorname{ord}_{M_i}(g_i\circ\pi)=3\) on each prime.
Since each has residue degree one, the common image's full degree sum counts
the two separate contributions \(3+3\); every other actual prime over that
image remains in the same sum. This necessary local contribution does not
contradict the degree identity.

## Additional theorem needed for full literal coverage

Let \(\mathcal R_{\rm lit}\) be the full literal row-8c source class consumed
by \(\texttt{ROW8C\_SECTOR}\), and let \(\mathcal R_{\rm chart}\) be the
exact split-chart carrier above. A valid adapter must prove, for each
unchanged source in \(\mathcal R_{\rm lit}\), the following exhaustive
source-level alternative:

1. it enters \(\mathcal R_{\rm chart}\), with the same \(F,X,Y,\pi\),
   complete active support, common output frame, and actual prime markings;
   then either \(d\ne0\) and a **complete** \(m=7/9\) exclusion applies, or
   \(d=0\) and a separate, source-valid coincident-image obstruction applies; or
2. it fails the chart or its same-output projection gate, and an independent
   exact exclusion covers that source with its full support and markings.

The chart-entry and case-coverage implication is not established here.
Neither is a no-go for \(d=0\). Therefore the precise additional result is
not merely “the images are distinct”: it is the complementary-source coverage
theorem above, including a coincidence-branch consumer.

Any coincidence-branch consumer must be derived on this same \(F\) and full
normalizer. It must keep \(M_0\ne M_1\), their \((e,f)=(3,1)\) and
\((n_P,n_Q)=(2,3)\) data, and every actual prime over their common image.
If it uses another component \(\Gamma_3\), it must recover all actual
\(B\to\Gamma_3\), with residue degree \(\delta_B=f_B\), retained or missing
status, every source mark and the map \(q_B:\widetilde B\to\widetilde
\Gamma_3\), plus all finite, infinity, and exceptional terms. It must not
reuse the distinct-image \(B_i\) adapter without proving those same
correspondences in the coincident branch.

In the distinct \(m=7\) branch, the existing full-source identity for each
actual missing \(B\to\Gamma_3\) is
\[
 \delta_B d_i=3I_{i,B}+T_{i,B},\qquad T_{i,B}\ge0.
\]
Here \(T_{i,B}\) includes every other retained, missing, and exceptional
component in the total transform. The signed capacity data
\(a_B=v_B(xy)\) must remain attached to each actual \(B\); the known
bound \(C(P)\ge4+2n\sum_{a_B>0}a_B\delta_B\) controls only the positive
sector and supplies no bound for the complete residual.

In the distinct \(m=9\) branch, the complete degree ledger is
\[
\mu=\sum_{B\mid\Gamma_3}\epsilon_B\delta_B,
\]
with every actual prime \(B\) above \(\Gamma_3\), including retained and
missing primes. Keep resolution-exceptional corrections in the complete
local divisor terms; they are not omitted when deriving this degree ledger.
At the two marked simple-root
points the reviewed adapter gives retained \(B_i\), \(\epsilon_{B_i}=1\),
pointwise ramification \(e_{b_i}(q_{B_i})=3\), and
\(\delta_{B_i}\ge3\); \(B_0=B_1\) and \(B_0\ne B_1\) are both allowed.
At each marked point its complete local divisor term is
\(3=3I_{p_i}(B_i,M_i)+T_{i,B_i,b_i}\), with
\(I_{p_i}(B_i,M_i)=1\), \(T_{i,B_i,b_i}=0\),
\(\rho_{b_i}=2\), and \(\beta_{b_i}=0\). This local equality says nothing
about unmarked intersections or the remaining actual primes.
These pointwise indices are not the residue degrees \(\delta_B\).
The missing-prime tree bound cannot be transferred to these retained primes.
Every signed \(a_B\), all other primes, and infinity and exceptional terms
must still appear in any source-level bound.

These ledgers are constraints on one actual source, not interchangeable
slots. A proposed adapter fails if it collapses the two \(M_i\), changes the
target frame between them, truncates the \(B\)-sum, drops any sign \(a_B\),
or combines prime assignments from different sources.

## Frontier and falsifier

**Established:** the same-source coefficient identities give the exact
distinct/coincident dichotomy above. Reviewed m=7 and m=9 source ledgers
retain more than the two named primes; neither ledger closes its current
source residual.

**First gap:** no reviewed source theorem proves \(d\ne0\), excludes the
coincident-image branch, or maps every full literal row-8c source into the
exact split-chart carrier. The formula for \(g_1-g_0\) explicitly permits
\(d=0\); its coefficient-level allowance is not an actual Keller-source
realization.

**Falsifier:** an actual source in the declared literal class with \(d=0\)
and a complete same-source normalizer ledger surviving the proposed
coincidence obstruction falsifies that obstruction. An actual literal source
outside the chart and projection gate falsifies any claim that chart entry
alone is exhaustive. No such source-valid counterprofile is established by
the cited records. A target-only cubic or abstract incidence ledger would
not be a source-valid falsifier.

**Consumer:** \(\texttt{ROW8C\_GEOMETRY\_COMPLETE}\to
\texttt{ROW8C\_SECTOR}\), conditional on a complete distinct-image
exclusion and the complementary-source theorem above.

**Information removed:** distinctness is a genuine hypothesis of the
\(m=7/9\) geometry. When \(d=0\), its contact classification and contact
consumer do not apply; the two actual source primes and the full \(B\)-ledger
remain.

**Sharpness:** before L1 (full literal source sector); after L2 (the exact
missing coincidence and chart-coverage branches). Wall: unknown. This
narrowing proves neither direction of a source exclusion.

**Next test:** on one frozen original pair and its full \(Y\), test whether
the coefficient condition \(d=0\) is source-forced, source-forbidden, or
survives. For every surviving branch, derive the complete actual-prime map
and contact table, retaining each \((\delta_B,\epsilon_B,a_B)\), every
\(T_{i,B}\) or m=9 branch/infinity correction, and every marking. Separately
prove chart/projection-gate coverage for the literal sector. Return a
reviewed source obstruction or an exact source-valid counterprofile.

## Non-claims

No actual Keller source is constructed or excluded here. The distinct-image
parents \(\texttt{ROW8C\_CONTACT}\) and
\texttt{NORMALIZER\_DIVISOR\_BRIDGE} remain open. This does not discharge
the historical central-fibre condition, classify unrestricted row 8c, or
resolve JC2.
