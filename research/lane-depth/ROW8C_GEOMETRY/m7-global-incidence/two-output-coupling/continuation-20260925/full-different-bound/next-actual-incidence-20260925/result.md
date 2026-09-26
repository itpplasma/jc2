# M7 unramified marked-incidence cross-ledger

**Disposition: SOURCE-VALID RESTRICTION / no upper bound for the complete residual.** Restricting the target-curve divisor to the degree-one marked normalizer prime gives an independent, finite intersection budget for all marked contacts over the actual third curve. It constrains the marked part of the cubic ledger; it does not bound its nonmarked residual above.

## Carrier and exact local identities

Fix the reviewed actual m=7 Keller pair (F=(P,Q)), (J(P,Q)=1), its full finite normalizer (pi:Y\to\mathbb A^2_{P,Q}), the two actual marked primes (M_i\to G_i=V(g_i)), and an actual (Gamma_3\ne G_i). Use the common target frame, (g_1-g_0=c(P-x_*)), the actual primes (Z\mid\Gamma_3) (retained and missing), and every exceptional component on a common source resolution. The source-normalizer proof gives (e(M_i/G_i)=3) and (f(M_i/G_i)=1), hence (operatorname{ord}_{M_i}(g_i\circ\pi)=3). Keep (\rho_Z=operatorname{ord}_Z(\pi^*\Gamma_3)), (delta_Z=f_Z), and the signed (a_Z=v_Z(xy)) distinct.

For a missing (B\to\Gamma_3), write (h_i=g_i(P_B,Q_B)), (d_i=deg\operatorname{div}_{0,\mathrm{aff}}(g_i\circ\nu_3)), and (m_i(\xi)=\operatorname{ord}_\xi(g_i\circ\nu_3)). At a finite zero (b\in\widetilde B) over (\xi), the complete effective total transform of (g_i\circ\pi), restricted to the normalized strict transform of (B), gives
\[
 s_bm_i(\xi)=3\,\iota_{iB,b}+\tau_{iB,b},\qquad \tau_{iB,b}\ge0.
\]
Here \(\iota_{iB,b}\) is the local contact with the strict transform of (M_i); \(\tau\) sums every other retained, missing, and resolution-exceptional component with its coefficient and contact. The same equality on a common smooth resolution includes every branch at conductor or bad points. Thus at an unramified finite zero,
\[
 m_i(\xi)=3\,\iota_{iB,b}+\tau_{iB,b},\qquad
0\le\iota_{iB,b}\le\left\lfloor m_i(\xi)/3\right\rfloor.
\]
In particular, a simple or double unramified zero cannot lie on (M_i). This is a same-source coefficient restriction; it does not assert that the zero is on a particular other component.

## Restricting the full-normalizer divisor to (M_i)

Let (H_\Gamma=0) define (\Gamma_3). On a common smooth resolution \(r:\widehat Y\to Y\), the full pullback divisor is
\[
\operatorname{div}(H_\Gamma\circ\pi\circ r)
 =\sum_{Z\mid\Gamma_3}\rho_Z\widehat Z+\sum_E c_EE,
 \qquad c_E\ge0.
\]
The sum over (Z) includes every retained and missing prime; the second sum includes every resolution-exceptional component. Restrict this divisor to the smooth strict transform \(\widehat M_i\), which is the normalization of (M_i). Since (M_i\to G_i) has function-field degree one, (H_\Gamma|_{\widetilde M_i}) has affine zero-divisor degree (d_i). Indeed, both that degree and (d_i) are the affine intersection length (\Gamma_3\cap G_i); normalization-branch orders give the same length at singular target points.

Writing (I_{iZ}=\widehat Z\cdot\widehat M_i\) for the sum of all finite local intersections on this resolution, restriction gives the exact affine identity
\[
\boxed{
 d_i=\sum_{Z\mid\Gamma_3}\rho_Z I_{iZ}
       +\sum_E c_E(E\cdot\widehat M_i).
}\tag{1}
\]
All terms are nonnegative. The formula uses normalized curves and a common resolution, so singular branches, conductor behavior, and exceptional contacts are retained; restricting non-Cartier Weil components separately on singular (Y) would not be valid. At a smooth finite intersection point (p\in\Gamma_3\cap G_i), its local version says that the target intersection multiplicity (m_i(\xi)) is apportioned among \(\rho_Z\)-weighted contacts of **all** primes (Z\mid\Gamma_3) with the unique point of \(\widetilde M_i\) over (p), plus any exceptional term over (p). For a selected unramified zero (b\in B\), one summand is \(\rho_B\iota_{iB,b}\); hence
\[
 \rho_B\iota_{iB,b}\le m_i(\xi),
\]
with the other-prime and exceptional summands explicitly accounting for the difference. At singular target points use the branch-summed version of (1), not a single-branch equality.

Dropping only nonnegative terms in (1) yields the source-valid aggregate restriction
\[
\boxed{
 \sum_{B\ \mathrm{missing},\ B\to\Gamma_3}\rho_B I_{iB}\le d_i\le6n-1,
 \qquad I_{iB}=\sum_b\iota_{iB,b}.
}\tag{2}
\]
It covers every sign of (a_B); it does not use CAP's positive-(a_B) sector. The more general right side is \(f(M_i/G_i)d_i\); the actual source's (f=1) is essential. The finite affine identity does not absorb source or target infinity: on each projective completion retain the full pole divisor over every infinity point separately.

## Both-output line check and Wronskian boundary

At an unramified finite line point with (P_B=x_*) and (R(Q_B)=0), the reviewed two-output ideal identity gives \(\min(\operatorname{ord}_bh_0,\operatorname{ord}_bh_1)=1\). For each output attaining order one, the coefficient-three relation forces \(\iota_{iB,b}=0\) and \(\tau_{iB,b}=1\). Equation (1) then requires the unit target intersection on \(M_i\) to be carried by some other actual prime over \(\Gamma_3\), or by a retained/exceptional term; it does not identify which prime or lift. In particular the chosen (B,b) cannot meet both marked components at such a point.

The exact Wronskian formula remains
\[
\operatorname{ord}_b\Lambda_B
 =\chi_{B,b}^{\Gamma_3}+s_b-1+s_b\nu_{\xi_b}.
\]
For (s_b=1), this is \(\chi+\nu\). Neither term is (\iota) or (\tau); (1) is the proved cross-incidence map, and no equality of \(\chi\) with a cubic contact is used. A global Wronskian comparison still needs the complete divisor of \(\Lambda_B\), with its target-resolution, conductor/non-Gorenstein, source-exceptional, bad-locus, and infinity corrections.

## What the global ledger now says

Combining (2) with the complete cubic ledger
\[
 \delta_Bd_i=3I_{iB}+T_{iB}
\]
gives a new **lower** bound, not an upper bound:
\[
 T_{iB}\ge d_i\delta_B-3\left\lfloor d_i/\rho_B\right\rfloor,
 \qquad
 \sum_B T_{iB}\ge d_i\left(\sum_B\delta_B-3\right).
\]
The second inequality is over all missing (B\to\Gamma_3); if its right side is negative it is vacuous. The cross-ledger cap is genuinely independent of the curve different and of (mu), because it restricts the full pullback of (\Gamma_3) to (M_i). It does not give the lower bound on (I_{iB}) needed for an upper bound on (T_{iB}).

The remaining all-prime Jacobian identities still read
\[
 \mu=\sum_{Z\mid\Gamma_3}\rho_Z\delta_Z,
 \qquad \sum_Z(\rho_Z-a_Z)\delta_Z\ge0,
 \qquad C(P)\ge4+2n\sum_{a_B>0}a_B\delta_B.
\]
The last inequality has no reviewed upper bound on (C(P)) and says nothing about (a_B\le0). The complete cubic aggregate
\[
 \sum_BT_{iB}+3\sum_BI_{iB}
 +d_i\sum_{Z\ \mathrm{retained}}\rho_Z\delta_Z
 +d_i\sum_{B\ \mathrm{missing}}(\rho_B-1)\delta_B=d_i\mu
\]
is still the finite-normalizer degree decomposition. It does not turn (2) into a (T_{iB}) upper bound or bound the divisor of \(\Lambda_B\). The formal scalar ledger (I=0,T=\delta d_i,a=0,\rho=1) remains compatible for arbitrarily large δ when μ is allowed to grow; this is only an underdetermination control, not a normalizer or Keller source.

The degree-nine formal Kummer normalizer in the hostile audit is a useful check on the residue-degree factor: it has (f(M_i/G_i)=6), (d_i=5), and two (B') terms with (I_{iB'}=15), so the general identity gives (30=6d_i). It is not an original-plane Keller source. The target-curve control also has no normalizer and cannot test (1).

## Consumer and scope

This supplies a source-valid restriction for `ROW8C_M7_DIFFERENT_INCIDENCE_DECOMPOSITION` / `NORMALIZER_DIVISOR_BRIDGE`: the total marked intersection over all actual primes above (\Gamma_3) is at most (d_i), and a specified unramified point's marked contact is constrained by both the coefficient-three and dual-restriction identities. It does **not** bound the complete (T_{iB}) above, evaluate every actual incidence row, close the m=7 parent, or imply unrestricted row-8c/JC2. The missing datum for an upper bound remains a same-source lower bound on marked allocation, or a complete componentwise census of the non-(M_i) cubic divisor with all signed primes and finite/infinity corrections.
