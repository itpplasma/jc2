# Adversarial audit: componentwise Wronskian capacity does not allocate cubic residual

**Disposition: NARROWED.** The full Jacobian gives a valid, sharper *weighted capacity* when normal ramification is retained. It still does not imply a source-independent componentwise bound for (T_{iB}), nor a bound for the complete Wronskian coefficient divisor. The obstruction is an information-loss step: the Wronskian divisor counts normal ramification and resolution/different data, while (T_{iB}) records allocation of individual cubic zeros among marked, retained, other missing, and exceptional divisors. No frozen identity identifies these allocations. This is an arithmetic ledger control, not an actual Keller source or counterexample.

## Exact sharpened capacity

For every actual missing prime (B\to\Gamma_3), keep ρ_B (normal ramification), δ_B=f_B (residue degree), and (a_B=v_B(xy)) distinct. The frozen identities give

\[
 r_B=\rho_B-a_B\ge0,\qquad
 \mu=\sum_{Z\mid\Gamma_3}\rho_Zf_Z,
\]

where the sum includes all retained and missing primes, and

\[
 \delta_Bd_i=3I_{iB}+T_{iB},\quad T_{iB}\ge0,
 \qquad T_{iB}\le (6n-1)\delta_B-3I_{iB}.
\]

Consequently the strongest direct componentwise capacity furnished by these displayed ledgers is

\[
0\le T_{iB}\le \min\{d_i\delta_B,\ (6n-1)\delta_B-3I_{iB}\},
\qquad
\rho_BT_{iB}\le d_i\rho_B\delta_B\le d_i\mu.
\]

The final inequality is new bookkeeping with ρ_B exposed. It is useful only with a bound on the actual normalizer degree μ (or on this prime's ρ_Bδ_B); neither is bounded in the frozen evidence. It gives no uniform bound as μ varies. It applies to each sign of (a_B), while the separate CAP inequality remains only
\[
 C(P)\ge4+2n\sum_{B:a_B>0}a_B\delta_B.
\]
No term for (a_B\le0) is silently put into this positive-sign sum. The Jacobian inequality ρ_B≥a_B also does not turn the μ-capacity into a fixed constant.

## Why the componentwise inference fails

At each finite resolved point (b\in\widehat B), the exact frozen formula is
\[
 \operatorname{ord}_b\Lambda_B=\chi_{B,b}^{\Gamma_3}+s_b-1+s_b\nu_{\xi_b},\qquad
 \operatorname{ord}_b(dQ_B)=s_b-1+s_b\operatorname{ord}_{\xi_b}(q').
\]
Here χ counts all other components and source exceptionals over the curve, and ν is the target-resolution Jacobian correction. The complete divisor also has conductor/non-Gorenstein corrections at bad points and contributions at infinity. The line correction κ, this χ, and (T_{iB}) are different quantities. Thus bounding (\operatorname{div}(\Lambda_B)) would still require an incidence theorem to transfer its degree to (q'_B), then another to allocate each zero of (g_i\circ\pi) among (M_i), retained source, other missing primes, and exceptionals. Neither transfer is in the frozen controls.

In particular, the equation (r_B=\rho_B-a_B\) controls the *index* of the first nonzero transverse coefficient, not its divisor degree. For (a_B\le0), the intervening coefficients cancel to the regular target order; the positive-(a_B) CAP provides no compensating bound. For (a_B>0), CAP still depends on the unbounded (C(P)). A componentwise claim that drops any of these sign, residue, bad-locus, exceptional, or infinity terms does not follow from the Jacobian identity.

## Sharpness of what the ledgers alone say

The following is a formal degree-ledger family, not geometry. Fix an allowed m=7 profile with (d_i>0). For arbitrary (N\ge1), give one missing prime (B_N) data
\[
 \rho_{B_N}=1,\quad\delta_{B_N}=N,\quad a_{B_N}=0,\quad I_{iB_N}=0,\quad T_{iB_N}=Nd_i.
\]
Then (r_{B_N}=1), the complete cubic degree identity holds with equality, and the per-prime cap holds because (d_i\le6n-1). Set μ at least (N), and let the remaining degree mass be (\mu-N\), split among retained and missing primes with their actual ρf weights. In this formal ledger every remaining prime is retained explicitly as one of (a>0,a=0,a<0); the (a>0) sum can be zero, so CAP permits (C(P)=4). An alternative (a_{B_N}<0) also leaves CAP silent and satisfies ρ≥a. The unknown finite exceptional/conductor contributions and infinity divisors are kept as separate residual entries: the frozen identities give no numerical upper bound on them and no equality transferring them into (I_{iB}).

This realizes unbounded (T_{iB}) while satisfying the stated scalar degree, signed Wronskian-order, total-mass, and CAP constraints. It is not asserted to realize a normalizer, a Keller pair, the componentwise Λ divisor, or actual branch incidence. Therefore it falsifies only the proposed *deduction from these identities alone*, not a stronger theorem using additional source structure. The more geometric (4k) target-curve control and local transverse-jet identity from the frozen inputs are not promoted to actual sources here; the excluded distinct-missing-prime crossing profile is not used.

## First missing datum and residual

A sufficient new input would be a source-derived componentwise restriction of the relative different on every normalized actual (B), with a bound for its complete degree, explicitly resolving the conductor/non-Gorenstein locus and target/source exceptionals and including infinity. To conclude a (T_{iB}) bound, it must additionally give the complete same-source incidence of each cubic zero with (M_i), all retained and missing primes, and every exceptional divisor. The existing global identity
\[
 \sum_B T_{iB}+3\sum_B I_{iB}
 +d_i\sum_{Z\,\mathrm{retained}}\rho_Zf_Z
 +d_i\sum_B(\rho_B-1)\delta_B=d_i\mu
\]
keeps all categories but is μ-dependent and does not supply that allocation.

**Conclusion.** No actual Keller source was computed, constructed, or refuted. The exact residual is a source-valid bound on the complete componentwise different/incidence divisor, including all conductor, bad-locus, exceptional, and infinity corrections, plus the cubic-zero allocation. Without it, no source-uniform componentwise Wronskian or (T_{iB}) bound follows. No unrestricted row-8c or JC2 conclusion follows.
