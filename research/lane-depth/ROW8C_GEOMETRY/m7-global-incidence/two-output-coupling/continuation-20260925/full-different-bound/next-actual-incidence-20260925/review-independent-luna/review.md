# Independent audit: marked-stratum intersection budget

**Verdict: PASS WITH SCOPE.** The affine cross-ledger identity is valid for the actual carrier when intersections are defined on a common smooth resolution and summed over all branches.

For (H_\Gamma=0) defining (\Gamma_3), the general identity is
\[
\sum_{Z\mid\Gamma_3}\rho_Z I(Z,M_i)+\sum_Ec_EI(E,M_i)
=f(M_i/G_i)d_i.
\]
The normalization map \(\widetilde M_i\to\widetilde G_i\) has function-field degree (f(M_i/G_i)). Pulling back (H_\Gamma|_{\widetilde G_i}) multiplies its affine zero-divisor degree by this factor. That degree is (d_i): both sides equal the affine intersection length (\Gamma_3\cap G_i), and the normalization branch formula accounts for singular target points. On a common smooth resolution, all exceptional components of the total pullback must be included; each coefficient and intersection is nonnegative. Do not restrict non-Cartier Weil components individually on singular (Y).

In the actual source carrier (f(M_i/G_i)=1). Keeping only missing primes therefore gives
\[
\sum_{B\to\Gamma_3}\rho_BI(B,M_i)\le d_i.
\]
This is an affine finite-point statement. Projective compactification requires the full pole/infinity divisor separately. In the formal degree-six Kummer control the right side is (6d_i), confirming that omitting the residue-degree factor would be false. The Kummer control is not a Keller source.

The audit verifies the cross-ledger restriction and its nonnegative exceptional/conductor handling. It does not independently audit the separate two-output line trichotomy or make any (T_{iB}) upper-bound claim.
