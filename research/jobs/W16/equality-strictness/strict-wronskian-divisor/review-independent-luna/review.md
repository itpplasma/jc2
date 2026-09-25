# Independent audit: strict Wronskian divisor

Fresh review prompt used: “Starting from the exact frozen candidate and its listed dependencies, independently reconstruct the strict degree ranges, Wronskian factorization/sign/endpoints, common-power deduction including constant leading polynomial, all source Jacobian and membership equations, and the root-specialized equations. Test each newly appended specialization directly. Identify the first invalid implication, or state PASS WITH SCOPE.” I did not rely on the embedded review claims in the freeze.

## Verdict

**PASS WITH SCOPE.** I found no bad bridge in the stated coefficient setting. The conclusion is conditional on the terminal key-form hypotheses and the all-(r) equality exclusion; it is not a source-pair exclusion or a JC2 result. The appended root-specialized system and its both-zero / one-zero reductions are valid.

## Reconstructed checks

The terminal identity (J(P,W)=h\kappa Q^{h-1}) gives
\((h-1)q\le p+w-1\), hence (w\ge dL+1). The supplied equality exclusion applies also to constant (r): at equality put (N=p+q-1=d(h+k)-1); (\Omega=kA_zB-hAB_z=\Delta z^{N-1}), where
\(\Delta=-N a_0\gamma/b_0^{h-1}\ne0\). The equality top coefficient of (J(P,W)), together with this formula, gives
\(d r\Delta'-r'\Delta=N\kappa r\). A constant \(\Delta\) is impossible for every nonzero polynomial (r), so a root exists. At such a root, the four special-fiber cases use the exact Jacobian; in the two nonzero cases `A_0=aR^h,B_0=bR^k`. If all roots of `R` are zero, then `R=c z^m` for some `m\ge0` (`m=0` is allowed when `r(s_0)\ne0`). For `m<d`, both specialized powers have degree at least two; for `m=d`, both are constant. In either case both `t`-derivatives vanish at `t=0`. The one-zero cases give respectively \(\Delta'=h\kappa\) or \(k\kappa\), while the lowest order of the differential equation gives \((d-m)h=N\) or \((d-m)k=N\); both contradict (N=dh+dk-1). Thus the integer strict floor is (dL+2\le w<dhk).

Set (D=dhk-w), (N=d(h+k)-1=p+q-1). The strict floor gives
\[
1\le D\le dhk-(dL+2)=N-1,\qquad N-D=w-dL-1\ge1.
\]
The defining identity is exactly (B^h-\lambda A^k=z^D G), with all coefficients from degree (0) through (dhk) retained in the displayed convolution. Formal root extraction gives the stated common unit (U\pmod {z^D}), including the vacuous higher terms when (D=1).

For (X=B^h/(\lambda A^k)=1+z^D G/(\lambda A^k)), direct differentiation gives
\(\Omega/(AB)=-(\log X)_z\), with sign as printed. Therefore (\Omega\) is divisible by (z^{D-1}) in \(\mathbb C[s,z]\), not merely in the fraction-series ring. Since its degree is at most (N), and its (z^N) coefficient (kp a_pb_q-hq a_pb_q) vanishes, \(\deg_z\Xi\le N-D\). At the top possible degree, the coefficient is
\(h a_p b_{q-1}-k a_{p-1}b_q\). At the lower endpoint,
\[
\Xi(s,0)=-D a_0\gamma/b_0^{h-1}
=-D\alpha\gamma/(\beta^{h-1}r^L).
\]
This last display is initially a fraction-field identity; it is polynomial because the left side is polynomial. The separate top coefficient of (J(P,W)), whose right side has lower degree by \(N-D\ge1\), gives (w r'\gamma-d r\gamma'=0). Factoring (g=\gcd(d,w)), valuations in the UFD \(\mathbb C[s]\) give (r=\rho R^{d/g}), \(\gamma=\gamma_0R^{w/g}), including constant (r) / constant (R). Since (w-dL\ge2) is a positive multiple of (g), (e=(w-dL)/g\ge1); hence \(\Xi(s,0)\) is the nonzero constant factor times (R^e), with no unhandled constant-(r) case.

The exact determinant (J(P,Q)=\kappa) gives (E=\kappa z^N); its complete coefficient row (9) has the correct (i+j=n) indexing after the (t^N) scaling. The two other determinant identities follow by differentiating (W=Q^h-\lambda P^k), with signs (J(P,W)=h\kappa Q^{h-1}) and (J(Q,W)=\lambda k\kappa P^{k-1}); the (z^\delta) shift in (10) is correct. Membership rows (11) are the negative-power coefficients in the (c)-expansion under (t=u^3c-u^2), for (F=t^D\sum_m f_m(s)z^m); they retain every (r_0,\ell\) row.

At a root (s_0) of (R), all terms in (12) are polynomial specializations. The first equation and the determinant row imply the both-zero case is impossible. If only (A_0=0), then (P(s_0,t)=0) and (P_sQ_t=\kappa), so both factors are nonzero constants; writing (Q=ct+e) gives (A_s=(\kappa/c)z^p), (B_0=z^{q-1}(c+ez)). Differentiating the power identity and substituting into \(\Omega_s\) gives \(\Delta'(s_0)=h\kappa\): the (ez\) terms cancel by (kp=hq). In the symmetric case (B_0=0), (P=ct+e), (Q_s=-\kappa/c); substitution gives \(\Delta'(s_0)=k\kappa\), again with the degree-(N) terms cancelling. The lowest-order contradictions above then apply because (r(s_0)=0). If both specializations are nonzero, all five equations remain coupled, as the text says. Membership rows specialize without division by a leading coefficient.

Finally, (z=0) means (t=\infty) under (z=1/t), so a zero of \(\Xi(s,0)\) is not a finite affine critical point. For every finite (z_0\ne0), (E(s_0,z_0)=\kappa z_0^N\ne0); any zero of \(\Xi\) there is a regular point of the source map. The text draws no stronger conclusion from these zeros.

## Provenance and scope

The frozen result hash and candidate-patch hash match exactly. All ten listed dependency hashes in `freeze.json` match the current files. The pinned base commit exists; this result path is absent at that base, and the supplied additive patch exactly equals the new-file diff for the frozen result. The final specialization additions are verified above as direct evaluations/differentiations of the exact identities, not treated as evidence by themselves.

Scope remains the selected (q_{chart}=1,n=3,\beta(s)=s) coefficient carrier and the stated key-form hypotheses. No exact pair is constructed or excluded; no chart admission, transfer to other charts, literal target integrality, or unrestricted JC2 conclusion follows.
