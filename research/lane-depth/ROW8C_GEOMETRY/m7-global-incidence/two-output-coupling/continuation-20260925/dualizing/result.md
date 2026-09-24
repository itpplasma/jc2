# Dualizing/different test for the m=7 transverse coefficient

**Disposition: exact identity plus no-go at the full component divisor.** The dualizing-conductor route reproduces the pointwise Wronskian divisor formula and bounds its curve-ramification summand by Riemann–Hurwitz. It does not bound the complete first transverse coefficient or (T_{iB}) from the frozen actual-source data: the component intersections, bad-locus conductor terms, and compactification-at-infinity contribution remain unestimated. This is not a source counterexample.

## Scope

Fix the frozen hypothetical original Keller pair (J(P,Q)=1), its actual finite normalizer, every actual prime (B) over (Gamma_3), and the full ledger
\[
\delta_Bd_i=3I_{iB}+T_{iB}.
\]
Here (a_B=v_B(xy)) is signed, (delta_B=f_B), and (T_{iB}) retains intersections with every other retained or missing source component and every resolution exceptional divisor. The attempted route is a source-valid upper bound for the divisor of the first nonzero transverse coefficient, strong enough to bound these (T_{iB}). No distinct-missing-prime crossing profile is used.

## What dualizing adjunction actually gives

On the good Gorenstein–Cartier locus (U) of the normalized component, the frozen finite-normalizer adjunction identity is
\[
R_{\bar q_B}|_U\sim
\nu_B^*((D_\pi+B-\pi^*\Gamma_3)|_B)|_U
-C_B|_U+\bar q_B^*C_{\Gamma_3}^{\rm cond}|_U.
\]
At the generic point of (B), the normal different cancels exactly:
\[
(\rho_B-1)+1-\rho_B=0.
\]
Thus this identity does not supply a positive residual coefficient there. It is an identity only on (U); it leaves the finite non-Gorenstein/non-Cartier locus, the normalization-conductor orders, and infinity uncomputed. In particular, it is not an upper inequality for the coefficient divisor.

The independently established resolved point formula says, for every finite (b\in\widetilde B),
\[
\operatorname{ord}_b\Lambda_B
=\chi_{B,b}^{\Gamma_3}+(s_b-1)+s_b\nu_{\xi_b},\qquad
\chi_{B,b}^{\Gamma_3}=\sum_{D\ne\widehat B}m_DI_b(\widehat B,D).
\]
This keeps all other retained/missing components and source resolution exceptional divisors in \(\chi\); \(s_b\) is curve-map ramification, not \(\rho_B\); \(\nu\) is the target-resolution Jacobian order. These are the full terms, not just the different at the generic point.

Riemann–Hurwitz does bound the ramification summand on the complete smooth projective normalization:
\[
\sum_{b\in\widetilde B}(s_b-1)=2\delta_B-2,
\]
with infinity included. Hence, for the finite points in the displayed formula,
\[
\sum_{b\text{ finite}}\operatorname{ord}_b\Lambda_B
\le 2\delta_B-2+\delta_B\deg(\nu|_{\widetilde\Gamma_3})
       +\sum_{b\text{ finite}}\chi_{B,b}^{\Gamma_3},
\]
where the target-resolution term is a pullback divisor and the last sum is not bounded by this argument. The omitted infinity orders of \(\Lambda_B\) are not zero by convention; a complete divisor comparison must include them. Even the displayed finite bound therefore has an uncontrolled source term.

## Why the missing term does not turn into the cubic ledger

The \(\chi\)-sum is an intersection of \(\widehat B\) with the other components of the total transform of \(\Gamma_3\), with their actual multiplicities. It is not the marked-cubic intersection \(I_{iB}\), the P-line correction, or \(T_{iB}\). The frozen source ledger gives only
\[
\delta_Bd_i=3I_{iB}+T_{iB},\qquad
0\le T_{iB}\le(6n-1)\delta_B-3I_{iB},
\]
which is already proportional to the unrestricted residue degree. Neither the dualizing identity nor RH assigns individual zeros of (g_i\circ\pi) to these fiber intersections. Adding the conductor exact sequence also does not help numerically: the singular-point length requires both the contraction excess and \(C/JC\), whose actual values are absent.

The whole-source finite-flat identities retain all primes and signs,
\[
\mu=\sum_{Z\mid\Gamma_3}\rho_Zf_Z,
\qquad \sum_Z(\rho_Z-a_Z)f_Z\ge0,
\qquad \sum_{B:a_B>0}a_B\delta_B\le\mu,
\]
but contain no bound on \(\mu\), and CAP covers only (a_B>0). Thus they do not bound \(\chi\), the coefficient divisor, or (T_{iB}) uniformly, especially for (a_B\le0). Keeping the retained primes, every missing (B), all exceptional terms, and the infinity contribution does not improve this conclusion.

## First missing bridge and falsifier

**First missing bridge:** an actual-source estimate for the complete componentwise different/incidence divisor on each normalized (B), including \(\chi\), bad-locus contraction and conductor defects, and all infinity terms, together with a proved map from that divisor to each individual cubic-zero contribution in (T_{iB}). The frozen inputs do not provide these quantities or such a map.

**Falsifier:** an exact calculation on the same actual normalizer that bounds this complete divisor and proves its termwise incidence with both marked-cubic source divisors, for every actual (B) and every sign of (a_B), including the compactified points. That would reopen the bound. The present no-go is limited to the dualizing/different and RH route with the frozen data; it makes no claim that a stronger source theorem is impossible.
