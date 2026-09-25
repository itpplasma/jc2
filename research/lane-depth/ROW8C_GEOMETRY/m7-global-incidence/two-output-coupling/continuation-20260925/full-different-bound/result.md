# M7 complete different versus cubic incidence

**Disposition: NARROWED / the curve different gives an exact decomposition, but no sharper source-valid upper bound for the complete residual.** On the registered distinct-image literal split-chart sector, the normalized cubic zero divisor is the pullback of the target intersection divisor. Its multiplicities split into a curve-ramification contribution and a separate marked-component incidence defect. The different controls the first summand only; it gives no control at unramified off-line zeros. The missing datum is the same-source marked-incidence divisor, including all boundary, singular, exceptional, and infinity corrections.

## Scope and inputs

Fix one actual m=7 polynomial Keller pair in the registered distinct-image literal split-chart sector, its full finite normalizer, the active Γ_3, and every actual prime B over Γ_3. Keep the common frame, both cubics g_i, all actual primes and retained/missing labels, signed a_B, residue degrees δ_B, and the complete ledgers
\[
\delta_Bd_i=3I_{iB}+T_{iB},\qquad i=0,1.
\]
The frozen reviewed inputs are the codimension-one Wronskian and resolution formulas and their independent review; the first-coefficient source-bound result/review; the branch-correspondence continuation; the actual-incidence audit/review; and the source packet's actual-prime, fibre, and normalizer ledgers. Exact prior hashes and base pins are preserved in the neighboring continuation freezes. The actual-incidence Kummer model remains only a formal finite-cover control, not a Keller source. No missing-prime crossing excluded by the source separation result is used.

## Exact pullback and different decomposition

Let \(q_B:\widetilde B\to\widetilde\Gamma_3\) be the finite map of degree \(\delta_B\). Define the complete target intersection divisor
\[
D_i=\operatorname{div}_0(g_i\circ\nu_3),\qquad \deg D_i=d_i,
\]
on the normalization of \(\Gamma_3\), with all finite roots and their multiplicities. The function identity \(h_i=g_i(P_B,Q_B)=(g_i\circ\nu_3)\circ q_B\) gives the exact divisor equality
\[
\operatorname{div}_0(h_i)=q_B^*D_i,
\qquad \operatorname{ord}_b(h_i)=s_b m_i(q_B(b)),
\]
where \(s_b\) is the curve-map ramification index and \(m_i(\xi)=\operatorname{mult}_\xiD_i\). Thus the full zero degree is \(\delta_Bd_i\), with no omitted branch or multiplicity.

On the common source resolution, let \(\iota_{iB,b}\ge0\) be the local intersection multiplicity with the marked divisor M_i after normalizing to \(\widetilde B\), using the ledger convention that its contribution to \(\operatorname{div}_0(h_i)\) is \(3\iota_{iB,b}\). Let \(\tau_{iB,b}\) be the complete residual multiplicity at b, retaining every other retained/missing component and every exceptional contribution. The pointwise ledger is then
\[
\boxed{\tau_{iB,b}=s_bm_i(q_B(b))-3\iota_{iB,b}.}
\]
This is the local form of the reviewed complete ledger, not an assumption that all zeros belong to M_i. Its sum gives \(T_{iB}=\delta_Bd_i-3I_{iB}\), with all signs of \(a_B\) unchanged and all residual terms included.

The curve different is \(\mathfrak D_{q_B}=\sum_b(s_b-1)b\), including points at infinity, and Riemann--Hurwitz gives \(\deg\mathfrak D_{q_B}=2\delta_B-2\) because both completed curves are rational in the frozen carrier. Substitution isolates its only contribution to the residual:
\[
\tau_{iB,b}=m_i(q_B(b))(s_b-1)
 +\underbrace{\bigl(m_i(q_B(b))-3\iota_{iB,b}\bigr)}_{\text{marked-incidence defect}}.
\]
At every unramified point, including any off-line cubic zero there, the different coefficient is zero and \(\tau=m_i-3\iota\). Consequently even a complete evaluation of the curve different leaves the residual at unramified zeros determined by the marked-incidence defect. The divisor of the surface Wronskian coefficient \(\Lambda_B\) is a separate object: its reviewed point formula contains \(\chi_{B,b}^{\Gamma_3}\), curve ramification, and the target-resolution Jacobian order, but supplies no value for \(\iota_{iB,b}\). No equality between those divisors or with \(T_{iB}\) is available.

This yields a precise conditional componentwise estimate if the missing incidence data are supplied: for every subset S of points of \(\widetilde B\),
\[
\sum_{b\in S}\tau_{iB,b}
=\sum_{b\in S}m_i(q_B(b))(s_b-1)
 +\sum_{b\in S}(m_i(q_B(b))-3\iota_{iB,b}).
\]
The first sum is bounded by the multiplicity-weighted restriction of the complete curve different; the second is not bounded by any reviewed different, Wronskian, fibre, or line-scheme identity. The automatic positivity \(\tau\ge0\) only gives \(3\iota_{iB,b}\le s_bm_i(q_B(b))\), an upper bound for marked incidence that gives no upper bound for the residual.

All other reviewed terms remain separate in this calculation. The surface Wronskian coefficient still has
\[
\operatorname{ord}_b\Lambda_B=\chi_{B,b}^{\Gamma_3}+s_b-1+s_b\nu_{\xi_b},
\]
where \(\chi\) includes every other retained and missing divisor and source-resolution exceptional through b, and \(\nu\) is the target-resolution Jacobian order. At singular points the normalization/conductor exact sequence retains both contraction excess and \(C/JC\); the good-locus dualizing identity does not evaluate those terms. The compactification retains the full point at infinity for \(q_B\), for the Wronskian/divisor comparison, and for each source component. On the finite normalizer, every prime Z over \(\Gamma_3\) remains in \(\mu=\sum_Z\rho_Z\delta_Z\), with retained \(\rho_Z=1\), missing-prime \(\rho_B\), and the signed balance \(\sum_Z(\rho_Z-a_Z)\delta_Z\ge0\); no \(a_B\le0\) term is dropped or merged into the positive-sign sector. These identities do not change the pointwise incidence defect above, and no Wronskian, conductor, exceptional, or infinity contribution is assigned to it without an actual source incidence table.

## No-go boundary and exact missing source datum

There is no sharper upper bound for \(T_{iB}\) from the curve different alone under the frozen evidence. The obstruction is pointwise, not a dropped global correction: at a point with \(s_b=1\), the different contributes zero, while the residual is \(m_i-3\iota\). The reviewed identities allow neither a positive lower bound on \(\iota\) at off-line zeros nor a source-derived upper bound for their total residual. The resultant and common line ideal constrain simultaneous zeros and line points only; they do not constrain this individual marked-incidence defect. The degree-nine Kummer incidence control realizes a complete branch table but is explicitly not an original-plane Keller source, so it cannot fill this gap.

The requested sharper source-valid bound therefore remains unproved. The exact new source datum needed is, for every actual B and each i, the same-normalizer divisor table
\[
\bigl(q_B,\;s_b,\;m_i(q_B(b)),\;\iota_{iB,b},\;
      \text{all other retained/missing contacts},\;
      \text{all source and target exceptional corrections}\bigr)_b,
\]
with the complete finite and infinity divisor, the actual conductor/non-Gorenstein and normalization-contraction corrections at singular points, and all retained/missing labels. Its marked-incidence defect must have an independent source-derived upper bound on every B and both i. To control off-line cubic zeros, the table must include each individual zero and its allocation among M_i, every other actual source component, and every exceptional divisor. A bound on \(\mathfrak D_{q_B}\), the generic signed Wronskian order, \(\chi\), or total Riemann--Hurwitz ramification without that incidence datum cannot control the unramified terms.

This result does not identify the Wronskian divisor with \(T_{iB}\), does not infer a source counterexample from a formal cover, and does not close the m=7 parent or unrestricted JC2. It narrows the first gap to an explicit marked-incidence defect on each actual normalized B, together with its complete bad-locus and infinity corrections.
