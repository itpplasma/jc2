# Independent review: m=7 intersection-excess continuation

**VERDICT: PASS WITH SCOPE.** Equations (1)–(7) follow from the frozen actual-carrier divisor identities, the source-ideal identity, and the all-prime finite-normalizer cycle identity. The conclusion remains an exact local threshold and a μ-scaled aggregate; there is no incidence census or μ-independent residual bound.

## Freeze and scope

The review inputs are recorded in `review-freeze.json`: base `d8e6952f4591741faedeaf6854de2a6246be9545`, candidate and patch digests, and all 16 listed dependency digests. I independently recomputed every listed SHA-256; all match. The base commit exists. The scope is the continuation for one actual m=7 split-chart Keller carrier, its full finite normalizer, every actual missing prime over the same \(\Gamma_3\), and a common resolution as stated. No other source profiles are combined.

## Reconstruction

1. **Line divisor (1).** The total transform of \(P-x_*\) on the common resolution has the strict affine-fibre components with coefficient one, all nonexceptional missing components with their actual coefficients \(\nu_V\), and every exceptional component with coefficient \(\epsilon_E\). Restriction to the normalized strict transform of \(B\) gives \(s_{B,b}=F_{B,b}+\kappa_{B,b}\). Since \(P_B-x_*\) is a nonzero degree-\(2n\) function pulled back through the finite map of degree \(\delta_B\), summing its finite zero orders gives \(2n\delta_B=\sum_b F_{B,b}+K_B\), with \(K_B\ge0\). Coincident contacts add; none is assigned away or absorbed into a cubic ledger.

2. **Local scheme threshold (2)–(3).** The frozen polynomial ideal identity is \((\Delta_B,h_i)=(\Delta_B,R(Q_B))=(h_0,h_1)\) after restriction to each normalized branch. Its local ring is a DVR, so equality of ideals gives equality of minimum orders. With \(r_{B,b}=m_\omega\operatorname{ord}_b(Q_B-\omega)\), including \(m_\omega=2\) for a double root, this proves (2), and the pair ideal proves (3). Therefore \(r=0\) forces both orders zero; \(0<r<s\) forces each to equal \(r\); and \(r\ge s\) forces both to be at least \(s\), with their minimum equal to \(s\). The vertical-only case has \(F=0\), hence threshold \(s=\kappa\). These identities truncate at \(s\); they do not bound either tail above it.

3. **Both full cubic ledgers (4)–(5).** On each complete affine normalization, the total transform of each \(g_i\circ\pi\) has marked component coefficient three and all other retained, missing, and exceptional intersections in \(\tau_{iB,b}\). Restricting and summing gives \(\delta_Bd_i=3I_{iB}+T_{iB}\) separately for \(i=0,1\). Zeros away from \(P=x_*\) remain in \(T_{iB}\); the line correction \(K_B\) is not a cubic divisor and supplies no bound or deletion of any such term. Adding the two identities gives (5) without cancellation.

4. **Cycle identity and aggregate (6)–(7).** At the generic point of \(\Gamma_3\), the finite-map cycle formula is
   \[
   \mu=\sum_{Z\,\mathrm{retained}}\rho_Z f_Z+\sum_{B\,\mathrm{missing}}\rho_B\delta_B.
   \]
   The sums are over all codimension-one points above that same target component; \(\rho\) and residue degrees are positive, and the missing-prime restriction has \(f_B=\delta_B\). Subtracting the retained contribution and the missing excess \((\rho_B-1)\delta_B\) leaves exactly \(\sum_B\delta_B\). Multiplying by \(d_i\) and inserting each complete ledger gives (6). Since \(I_{iB}\ge0\), it implies
   \[
   0\le\sum_B T_{iB}\le d_i\sum_B\delta_B
   =d_i\!\left(\mu-\sum_Z\rho_Zf_Z-\sum_B(\rho_B-1)\delta_B\right)
   \le d_i\mu\le(6n-1)\mu.
   \]
   Thus the requested inequality is valid exactly at the stated \(\mu\)-scale. It gives neither an individual-prime bound nor a bound independent of \(\mu\).

## Signs, infinity, and limits

Every actual missing \(B\) over \(\Gamma_3\) occurs in (1), (4), and the missing side of the cycle sum, regardless of the sign of \(a_B=v_B(xy)\). The separately cited \(\rho_B\ge a_B\) is sign-unrestricted; the CAP inequality uses only its established \(a_B>0\) sector. No absolute value or CAP estimate is applied to \(a_B\le0\).

Equations (1) and (4) are on the affine normalization: their zero divisors are supported at finite points. If compactified, the polynomial functions have poles at the points over infinity whose total orders balance the displayed zero degrees; those are not extra affine zero/intersection terms. The cycle identity is at the generic point of the affine \(\Gamma_3\), so no prime over its point at infinity is part of that codimension-one sum. This convention is consistent with the candidate's finite supports and degree formulas.

**FIRST BAD BRIDGE:** none within the stated claims. The first unsupported strengthening would be to turn (7) into a uniform bound, infer an individual \(T_{iB}\) bound, replace \(T_{iB}\) by \(K_B\), or claim a numerical incidence value without the same-source table.

**CONDITIONAL SUFFIX THAT SURVIVES:** the complete line decomposition, local common-scheme threshold, both full cubic ledgers, and the exact all-prime aggregate (6)–(7), all conditional on the frozen m=7 carrier and cited premises.

**NON-CLAIMS:** no actual \(\kappa_{B,b}\) or \(T_{iB,b}\) values; no \(\mu\)-independent or per-prime residual bound; no parent promotion, unrestricted row-8c conclusion, m=9 conclusion, or JC2 conclusion.

**REOPENING CONDITION:** provide one actual-source incidence table retaining every missing prime and line point, same-resolution fibre branches, vertical and exceptional components, and both complete cubic divisors, including all finite zero and infinity pole data under a stated compactification; or prove a source-valid estimate for every \(\tau_{iB,b}\) that removes \(\mu\)-dependence.
