# Lead audit: repeated-root Euler stratum

**Verdict: exact narrowing with the full-profile elimination open.** For the retained profile (S=s^4) and (Z=V/(6s^{12})), direct differentiation gives

\[
2S Z'+S'Z = \frac{sV'-10V}{3s^9}.
\]

Equating this to the stated (-2\kappa/3) gives (sV'-10V=-2\kappa s^9). If (V=\sum_i v_i s^i), the coefficient multiplier is (i-10), so (v_i=0) except (v_9=2\kappa) and the free (v_{10}). This yields exactly (6s^2G_1-5A_1=C s^{10}+2\kappa s^9), without dividing by (A_1) or removing the multiplicity-six root.

The worker correctly stops before claiming elimination: the additional Euler equation has not been shown to make every maximal-minor patch empty, and no full-array point is supplied. This is only the residual aligned ((d,h,k)=(3,2,3)) profile. It does not settle the arbitrary-(P) family or W16. No parent promotion is made.

Review base: `cad573c12911ab688aa21afc9cea734e9539237a`.
