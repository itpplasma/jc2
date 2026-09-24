# Polar divisor test for the m=7 actual-prime ledger

**Disposition: exact polar identity; no source-uniform componentwise bound.** This tests whether the polar divisor of the restricted target coordinate (Q) can bound the first transverse Wronskian coefficient or the complete (T_{iB}). The frozen inputs yield a degree-dependent bound on each finite zero of (dQ_B); they do not bound the Wronskian coefficient or allocate the cubic residual. This is an identity on the actual carrier, not a new Keller source or a source-level counterexample.

## Scope and actual-prime accounting

Use the frozen actual m=7 Keller carrier, finite normalizer, actual (Gamma_3), and every actual prime (B\toGamma_3). Let (\bar B\simeq\mathbb P^1) be its normalization, (delta_B) the residue degree, (\rho_B) the normal ramification index, and (a_B=v_B(xy)). Keep retained and missing primes distinct. The frozen inputs do not enumerate the actual primes or give their individual ((\rho_B,\delta_B,a_B)); hence the table below is a per-prime identity, not an evaluated roster. No prime or sign class is discarded.

The normalized map (\bar B\to\widetilde\Gamma_3\simeq\mathbb P^1) has degree (delta_B); write it as (phi_B). In the frozen Chau parametrization, (Q|_{\widetilde\Gamma_3}=q(t)) is a polynomial of degree (3n). Thus (Q_B=q\circ\phi_B) is a rational function of degree (D_B=3n\delta_B). Let (k_B) be the number of distinct points in its pole fiber (equivalently, the number of points of (\bar B) above the unique infinity of (widetilde\Gamma_3)); (1\le k_B\le\delta_B).

For any nonconstant rational function (f) on (\mathbb P^1), if its pole divisor has degree (D) and support size (k), then (df) has pole order (e_p+1) at a pole of order (e_p), hence total pole degree (D+k). Since (\deg\operatorname{div}(df)=-2), its zero divisor has degree (D+k-2). Applied to (f=Q_B):
\[
\boxed{\deg (dQ_B)_0=3n\delta_B+k_B-2\le(3n+1)\delta_B-2.}
\]
This includes all finite and infinity contributions: the differential has total pole degree (3n\delta_B+k_B) at the (k_B) points over infinity, and total zero degree (3n\delta_B+k_B-2). In particular, for every finite line point (b\in\operatorname{div}(P_B-x_*)),
\[
0\le\operatorname{ord}_b(dQ_B)\le3n\delta_B+k_B-2.
\]
If (b) is a ramification point of (phi_B) over finite (t), the exact chain rule is
\[
\operatorname{ord}_b(dQ_B)=e_b(\phi_B)\,\operatorname{ord}_{t}(dq)+e_b(\phi_B)-1.
\]
This is the polar/ramification decomposition; it does not identify (b) with a same-normalizer-point completed fibre branch.

## Relation to the Wronskian and cubic ledger

For the complete Wronskian coefficient on (B), the frozen formula gives
\[
\mathcal W_B=u^{a_B-1}\mathcal L_B(u),\qquad
\operatorname{ord}_{u=0}\mathcal W_B=\rho_B-1,
\qquad r_B:=\operatorname{ord}_u\mathcal L_B=\rho_B-a_B\ge0.
\]
This holds for (a_B>0,=0,<0). It supplies no upper bound on (r_B). The polar identity bounds only the (dQ_B) summand in the resolved point formulas; those formulas also contain the unrestricted intersection sum \(\chi_{B,b}^{\Gamma_3}\), target-resolution Jacobian order \(\nu_{\xi_b}\), and singular/conductor corrections. At line roots, the finite-point polar bound is at most ((3n+1)\delta_B-2), which still scales with the actual residue degree and is not a uniform componentwise bound.

For each actual (B), retained or missing, and (i=0,1), the complete frozen ledger remains
\[
\delta_Bd_i=3I_{iB}+T_{iB},\qquad
0\le T_{iB}\le(6n-1)\delta_B-3I_{iB}.
\]
The scheme identity on \(P=x_*\),
\((h_i,\Delta_B)=(R(Q_B),\Delta_B)\), only controls the common line subscheme. A bound on (dQ_B) at its points neither counts the individual zeros of (h_i) off the line nor allocates them among (M_i), retained components, other missing components, and exceptionals. Consequently it gives no bound sharper than the displayed degree-dependent ledger for the complete (T_{iB}).

| Actual-prime class | Polar identity | Frozen sign/degree information | Missing terms for the proposed bound |
|---|---|---|---|
| Retained (D\to\Gamma_3) | Same formula with (delta_D), (k_D) | (\rho_D=1) by etaleness on the retained open; no individual (a_D) roster supplied | Wronskian (r_D=1-a_D); complete source incidences and bad-locus data |
| Missing (B\to\Gamma_3), (a_B>0) | Same formula | (a_B\le\rho_B); CAP gives (C(P)\ge4+2n\sum_{a_B>0}a_B\delta_B), but no bound on (C(P)) | (r_B=\rho_B-a_B), conductor/exceptional terms, and cubic-zero allocation |
| Missing (B\to\Gamma_3), (a_B=0) | Same formula | CAP contributes no positive-sector control | (r_B=\rho_B); same missing terms |
| Missing (B\to\Gamma_3), (a_B<0) | Same formula | CAP contributes no positive-sector control | (r_B=\rho_B+|a_B|); same missing terms |

The incidence correction identity available in the frozen audit is only
\[
2n\delta_B=\sum_j(\widehat B\cdot\widehat C_j)+K_B,
\quad
K_B=\sum_V\nu_VI_b(\widehat B,\widehat V)+\sum_E\epsilon_EI_b(\widehat B,E)\ \text{summed over line points},
\]
with same-normalizer-point labels for retained completed fibre branches. The abstract identity does not evaluate any row: no actual branch labels, contacts, vertical coefficients/contacts, or exceptional coefficients/contacts are supplied per (B,b). The excluded distinct-missing-prime crossing profile is not used.

For the proposed full polar-to-Wronskian bridge, the exact first gap is the absence of a source-derived componentwise estimate for \(\chi_{B,b}^{\Gamma_3}\), the restricted different/Jacobian term \(\nu_{\xi_b}\), and the compactified singular/conductor corrections, with the infinity divisor resolved per actual (B). For the (T_{iB}) consumer there is the additional independent gap: a complete incidence census of every zero of each (h_i), including off-line points, among marked, retained, missing, and exceptional components. The frozen inputs provide neither census.
