# Independent audit: m=9 common-ring continuation

**VERDICT: PASS WITH SCOPE**
**Reviewed scope:** the frozen two-chart carrier, its common ring and jet quotients, the seven boundary adapters, the chart-area convention, and finite-order/formal Jacobian correction.
**First invalid bridge:** none within this scope.

In citations below, `../result.md` and `../children/common-ring-audit.md` refer to the frozen candidate and child audit; `../../../root-support/result.md` is the pinned root-support input.

## Freeze and provenance

I reviewed `result.md` at SHA-256 `2645fd3375256c8caebdfaccae86f309d7877274a8624397b318b62fd8c3cd6b` and `candidate.patch` at SHA-256 `f29524f9514146800e9770a7e2b4d6b7161e329131680af632ff71827f574fc1`. All 17 source pins in `freeze.json` match their recorded SHA-256 values; the patch reconstructs `result.md` byte-for-byte. The pinned base `784e9df58475816e482952e86088ec9897f1a29b` exists and does not contain the candidate path. The checkout HEAD has since advanced from the recorded freeze workspace HEAD, so this review is tied to the candidate, patch, and source digests rather than the ambient checkout.

## Reconstruction

The source substitutions are consistent: with \(t=xy\), \(D=x^3y^2\), and \(s=(D-1)/t\), one has \(D=1+ts\), \(x=D/t^2\), and \(y=t^3/D\). Thus \(K=\mathbb C(t,s)\). The two blowup coordinates are \(w_0=s/t=x-t^{-2}\) and \(w_1=(s-1)/t=x-t^{-2}-t^{-1}\); on \(t\ne0\), \(w_1=w_0-t^{-1}\) and \(D_0=D_1\). The overlap stated in the result is exact. Differentiation gives

\[
dx\wedge dy=-\frac{t}{D}\,dt\wedge ds=-\frac{t^2}{D_i}\,dt\wedge dw_i.
\]

These calculations agree with the corrected child audit (`../result.md:14, 23, 35, 46`; `../children/common-ring-audit.md:7, 27, 31`).

For the intersection, set \(u=w_0\), so \(w_1=u-t^{-1}\), \(s=tu\), and \(r=tu^2-u=s(s-1)/t\). In a Laurent expansion \(f=\sum_n t^n g_n(s)\), membership in both unlocalized chart rings forces, for each \(n<0\), both \(s^{-n}\mid g_n\) and \((s-1)^{-n}\mid g_n\). Coprimality gives \(t^ng_n=r^{-n}h_n(s)\); nonnegative exponents already lie in \(\mathbb C[t,s]\). Conversely \(t,s,r\) lie in both rings. Hence \(R_0\cap R_1=\mathbb C[t,s,r]\), with relation \(tr=s(s-1)\). Since \(D=1+ts\) belongs to both rings, common localization yields

\[
A=A_0\cap A_1=\mathbb C[t,s,r,D^{-1}]/(tr-s(s-1)).
\]

The common-localization step is valid: a common fraction with denominators powers of \(D\) has a common numerator after multiplying to a shared denominator. This is the common ring of functions regular on the two specified charts; the candidate correctly does not infer that the chart union is affine (`../result.md:58, 63, 87, 90, 94`; `../children/common-ring-audit.md:40, 54, 58, 66`).

Modulo \(t\), \(A/(t)=\mathbb C[s,r]/(s(s-1))\cong\mathbb C[r]\times\mathbb C[r]\), with \(r=-w_0\) on \(M_0\) and \(r=w_1\) on \(M_1\). The displayed interpolation lift is correct. For \(k\ge1\), localizing at \(1-s\) gives \(s=tw_0\), \(r=w_0(s-1)\), and denominators \(1-tw_0\), \(1+t^2w_0\), which are units modulo \(t^k\). Thus \(A/M_0^k\cong\mathbb C[t,w_0]/(t^k)\); the symmetric calculation gives \(A/M_1^k\cong\mathbb C[t,w_1]/(t^k)\). As \(M_0+M_1=A\), CRT gives independent finite jets on both charts (`../result.md:99, 102, 111, 122`).

The pinned root data are used locally and consistently. The normalized maps are
\(\nu_0=(z^2,z^3-3z/4)\), \(\nu_1=(z^2+1,z^3+3z/4)\), and \(\nu_3=(z^2,z^3+z)\). They give
\(H\circ\nu_3=(7/16)z^2(8z^2+1)\) and \((H+1/16)\circ\nu_3=H\circ\nu_3+1/16\): two simple roots and one double root for the first fiber, and four simple roots for the second. The boundary derivative pairs generate the unit ideal because their coordinates have no common zero; invertible affine target changes and affine parameter changes preserve this. At the double root \(z=0\), \(\nabla H=(-9/16,0)\), \(\nabla G_3=(-1,0)\), \(\nu_0'(0)=(0,-3/4)\), and \(\nu_3'(0)=(0,1)\). Both curves are smooth and tangent, and \(H\circ\nu_3=(7/16)z^2+O(z^4)\) gives contact exactly two. The remaining six marks are smooth as recorded in the pinned root source (`../../../root-support/result.md:21, 28, 39`; `../result.md:127, 150, 163`).

The sign and affine target determinant are handled correctly. If \(L\) has linear determinant \(\Delta\), then \(dX\wedge dY=\Delta\,dP\wedge dQ\). For the initialized jets \(P=p_i+t^3a_i+O(t^4)\), \(Q=q_i+t^3b_i+O(t^4)\),

\[
P_tQ_{w_i}-P_{w_i}Q_t=3t^2(a_iq_i'-b_ip_i')+O(t^3).
\]

Thus \(3(a_iq_i'-b_ip_i')=-1\) matches the leading term \(-t^2/D_i\). In normalized coordinates this is \(-\Delta\), as stated. Since \(g_i\circ\gamma_i=0\) and \(dg_i\) at each marked smooth point is a nonzero normal covector to the boundary tangent, the same condition makes the \(t^3\) coefficient of \(g_i(L(P,Q))\) nonzero at all seven marks. Together with the order-two chart Jacobian, this supplies the local unit hypotheses for the adapter. At the double root, \(2e=3I\) and \(\sum_j n_jI_j=2\) force one branch with \((I,e)=(2,3)\); at a simple root, \(e=3I\) and \(\sum_j n_jI_j=1\) force \((I,e)=(1,3)\). This is local branch data only; it does not assign the branches to global normalizer primes (`../result.md:168, 174, 182, 202`; `../../../root-support/result.md:53, 100, 106`).

For the induction, if the current two-form error begins as \(t^nR_i(w_i)\), its coefficient \(R_i\) is polynomial because \(D_i\equiv1\pmod t\). Choose \(u_iq_i'-v_ip_i'=1\) and prescribe
\[
\alpha_i=-R_iu_i/(n+1),\qquad \beta_i=-R_iv_i/(n+1).
\]
The jet quotient/CRT lifts these boundary values to \(\alpha,\beta\in A\). Adding \(t^{n+1}(\alpha,\beta)\) changes the order-\(n\) coefficient by
\((n+1)(\alpha_iq_i'-\beta_ip_i')=-R_i\); tangential correction terms and products have higher \(t\)-order because the initialized normal corrections start at \(t^3\). The base mismatch begins at \(n=3\), so iteration gives a pair in \(A\) for every finite \(N\), and compatible choices give a pair in \(\widehat A\) satisfying the identity coefficientwise (`../result.md:213, 222, 227, 233, 243`).

## Scope and surviving suffix

No step proves that these elements of \(A\), or the formal limit in \(\widehat A\), lie in the embedded source ring
\[
\mathbb C[x,y]=\mathbb C[D/t^2,t^3/D]\subset K.
\]
Nor does the finite congruence give an exact global equation away from the chart boundaries, an actual polynomial Keller pair, global retained-prime identification, or an \(m=9\) exclusion. The valid conclusion is that the two specified chart rings have the stated common ring, their boundary jets lift independently, and those finite/formal chart data are compatible with all seven local root adapters and the chart Jacobian to arbitrary finite order. A source-polynomiality obstruction still needs a constraint on \(A\cap\mathbb C[x,y]\), or an equivalent same-source valuation/support identity retaining the complete divisor ledger and exact full-J equation (`../result.md:252, 256, 264, 270`).
