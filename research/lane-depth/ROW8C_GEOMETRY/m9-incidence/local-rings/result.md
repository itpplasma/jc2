# Split m=9 marked crossings: completed local form and source cost

24 September 2026. **AUTHOR-PROOF, scoped local no-go; independent review requested.** The marked \(g_r\)-divisor and contact data alone are locally compatible. The complete pullback divisor of the reduced equation of \(\Gamma_3\), combined with the reviewed source-boundary cost, contradicts the required marked incidence on even one actual prime. This excludes realization of the exact split profile under the frozen hypotheses; it does not exclude the \(m=9\) carrier or other incidence ledgers.

## Completed local rings

Let \(S\) be the frozen smooth source completion, \(\sigma:S\to Y\) its proper map to the finite normalizer, and \(\pi:Y\to\mathbb A^2\) the finite normalizer map. Assume one marked row is realized by an actual prime \(B_r\) meeting the source strict transform \(\widetilde M_r\). At the final SNC crossing \(p_r\), choose parameters \((u,v)\) in \(R_r=\widehat{\mathcal O}_{S,p_r}\simeq\mathbb C[[u,v]]\) with \(\widetilde M_r=(u=0)\) and \(C_{B_r}=(v=0)\). Do not carry forward the pre-later-blowup coefficient of \(dx\wedge dy\): the correct final form is
\[
\Omega=dx\wedge dy=U(u,v)u^2v^{r_{C_{B_r}}}\,du\wedge dv,
\qquad U\in R_r^\times,
\]
where \(r_{M_r}=2\), and the later-neighbor bound gives \(r_{C_{B_r}}\ge3\).

Put \(G_r=g_r\circ\pi\circ\sigma\). The pinned source-divisor identity gives \(\operatorname{ord}_{\widetilde M_r}G_r=3\). The selected simple root and \(e_b(q_{B_r})=3\) give \(\operatorname{ord}_{C_{B_r}}(G_r|_{C_{B_r}})=3\). Since \(I_{p_r}(\widetilde M_r,C_{B_r})=1\), in the completed ring
\[
G_r=u^3A_r(u,v),\qquad A_r(0,0)\ne0.
\]
This records the full marked row \(3=3I+T\) with \(I=1,T=0\); no other component of the resolved \(g_r\)-divisor contributes at this point.

## Complete local divisor obstruction

Let \(f_3\) be a reduced local equation of \(\Gamma_3\) at the common target point \(q_r=\pi\sigma(p_r)\), and put \(\Phi_r=f_3\circ\pi\circ\sigma\) in \(R_r=\mathbb C[[u,v]]\). Its effective divisor includes the actual component \(C_{B_r}=(v=0)\) with coefficient \(\epsilon_{B_r}=\operatorname{ord}_{B_r}(\pi^*f_3)\), because \(C_{B_r}\) represents the same source valuation. Keep every other component explicitly:
\[
\operatorname{div}(\Phi_r)=\epsilon_{B_r}[C_{B_r}]+\sum_{D\ne C_{B_r}}m_D[D],\qquad m_D\ge0.
\]
Since \(\widetilde M_r\) maps dominantly to the distinct component \(\Gamma_r\), it is not a component of \(\operatorname{div}(\Phi_r)\), so restriction to \(\widetilde M_r=(u=0)\) is defined and gives
\[
\operatorname{ord}_{p_r}(\Phi_r|_{\widetilde M_r})
=\epsilon_{B_r}I_{p_r}(\widetilde M_r,C_{B_r})+
  \sum_{D\ne C_{B_r}}m_DI_{p_r}(\widetilde M_r,D)
\ge\epsilon_{B_r},
\]
because the marked profile has \(I_{p_r}(M_r,C_{B_r})=1\). This sum includes every retained, missing, or exceptional pullback component; no term is discarded or transferred.

The same order is one. The selected roots avoid the node of \(\Gamma_3\): for \(\nu_3(z)=(z^2,z^3+z)\), the node has preimages \(\pm i\), while \(\varphi_0(\pm i)=49/16\) and \(\varphi_1(\pm i)=50/16\). Thus all selected roots lie on its smooth locus. Simplicity of the root and immersion of \(\nu_3\) give \(dg_r(q_r)\ne0\), so \(\Gamma_r\) is smooth at \(q_r\) and meets \(\Gamma_3\) transversely. For the exact \(m=9\) case, the reviewed multichart formula gives the linear coefficient of the \(\widetilde M_r\) parameterization as
\[
\mathsf D_r=\lambda\sigma_r\left(\tfrac32\beta_r+\alpha\right),\quad
\alpha=-\tfrac34(\beta_0+\beta_1),\quad \sigma_0=-1,\ \sigma_1=1.
\]
Distinct cubics give \(d_\beta=\beta_1-\beta_0\ne0\), hence \(\mathsf D_0=\mathsf D_1=3\lambda d_\beta/4\ne0\). The full parameterization, in parameter \(\xi\), is \((X,Y)=(\xi^2+\beta_r,\lambda\sigma_r\xi^3+\theta\xi^2+\mathsf D_r\xi+\epsilon_r)\); its derivative cannot vanish because simultaneous vanishing would require \(\xi=0=\mathsf D_r\). It is finite (\(\xi\) is integral over the first coordinate) and birational (the coordinate degrees two and three generate the parameter field). Thus the normalization of \(\widetilde M_r\) maps isomorphically over the smooth point \(q_r\). Hence \(f_3\) restricted to \(\widetilde M_r\) has a simple zero, and
\[
\boxed{1=\operatorname{ord}_{p_r}(\Phi_r|_{\widetilde M_r})
\ge\epsilon_{B_r}\ge4,}
\]
which is impossible. This excludes either marked actual incidence individually. The closed-point index \(e_b(q_{B_r})=3\) controls \(G_r|_{C_{B_r}}\); \(\epsilon_{B_r}\ge4\) is the generic multiplicity of \(f_3\) along \(C_{B_r}\). They are distinct indices.

Thus the split profile's curve equations, full root fibers, contact ledger, and per-slot RH budgets remain equation-compatible, but its assigned marked rows cannot be transferred to actual source crossings under the frozen hypotheses. This is a scoped no-go for that incidence profile, not for the \(m=9\) carrier.

## First generic actual-source cost

This is a different index from the closed-point ramification \(e_b(q_{B_r})=3\). Let \(r_C=\operatorname{ord}_{C}(dx\wedge dy)\) and let \(\epsilon_B=\operatorname{ord}_{B}(\pi^*f_{\Gamma_3})\) at the generic point, for a reduced equation of the smooth generic target branch. The reviewed full-J divisor identity is
\[
\boxed{\epsilon_B=r_{C_B}+1.}
\]
The blowup history supplies the lower bound when \(C_B\) meets \(M_r\): \(r_E=1\), \(r_{M_r}=2\); a later exceptional neighbor created at a smooth point of \(M_r\) has order \(2+1=3\), one inserted at \(M_r\cap E\) has order \(2+1+1=4\), and one inserted at \(M_r\cap D\) with an existing neighbor \(r_D\ge3\) has order \(2+r_D+1\ge6\). Induction gives \(r_{C_B}\ge3\) for every later neighbor. The only older possible neighbor is \(E\), excluded by \((\operatorname{ord}_E P,\operatorname{ord}_E Q)=(-2,-3)\); \(C_B\ne M_r\) since their image components differ. Consequently
\[
\boxed{\epsilon_{B_r}=r_{C_{B_r}}+1\ge4.}
\]
If the two distinct marked slots are actual primes with \(\delta_{B_0}=\delta_{B_1}=3\), the generic-DVR sum, retaining every other actual prime, gives
\[
\mu=\sum_{B\mid\Gamma_3}\epsilon_B\delta_B
\ \ge 3\epsilon_{B_0}+3\epsilon_{B_1}\ \ge24.
\]
The terms from all other \(B\)'s remain in the sum and are nonnegative. No upper bound \(\mu<24\) is in the pinned evidence or needed for the local no-go. The split profile survives only as equation-level curve data; its full root fibers, double-root multiplicity, and per-slot \(T,\rho,\beta,k\) ledger remain exactly as in the pinned split-prime result. No signed \(a_B\), retained-divisor term, exceptional term, or other prime contribution is inferred or reassigned here.

## Provenance and boundary

Base commit: `570518ba1380042ca20d526f0702443abc0bb823`. All 14 working-tree input hashes in `../source-pins.json` were checked at dispatch; manifest SHA-256: `d9b320c092269a48b626eaeb1844cea2fa2312dedecb04a0370feec26085812f`.

Core pins: split ledger `queue/contact/m9-split-prime/result.md` (`bc5da39b…`), independent review (`955681f1…`); source adapter `queue/contact/m9-split-primes-source-adapter/result.md` (`0e3913c5…`) and independent review (`227bdb08…`, PASS WITH SCOPE); source divisor order `row8c-m9-endpoint/source-divisor/result.md` (`fc3ffa11…`) and review (`12592ab0…`); boundary/RH result `row8c-m9-endpoint/source-boundary-rh/result.md` (`114d9176…`); all-root complete-contact ledger `normalizer-residue-budget/all-root-incidence/result.md` (`42c63c38…`). The additional multichart parameterization source is `strategy-execution/ROW8C-MULTICHART-GLUING/result.md` (SHA-256 `5ca58161e61e19c202aecbb45cd9cec80c3d35fe31474d79a9e53c8d9d2387a2`) with review `review-luna/review.md` (SHA-256 `eaa7eabd333ec6f9604b68c1203067eaab3d246dd41485db22bd2811896dae94`); both are also listed in `freeze.json`. All remaining exact pins are in the package manifest. This note adds the completed local divisor-restriction argument; its no-go remains pending independent review and does not promote the m=9 parent claim.
