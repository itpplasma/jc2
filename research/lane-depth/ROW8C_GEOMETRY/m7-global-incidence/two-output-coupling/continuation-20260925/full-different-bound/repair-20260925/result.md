# M7 finite different versus cubic incidence — corrected candidate

**Disposition: NARROWED / the curve different gives an exact finite-zero decomposition, but no sharper source-valid upper bound for the complete finite residual.** The correction distinguishes affine zeros from signed divisors on projective completions. The finite incidence defect remains uncontrolled by the curve different alone.

## Scope and setup

Fix one actual $m=7$ polynomial Keller pair in the registered distinct-image literal split-chart sector, its full finite normalizer, active $\Gamma_3$, and every actual prime $B$ above it. Keep both cubics $g_i$, every actual prime and retained/missing label, signed $a_B$, residue degree $\delta_B$, and all source, conductor, exceptional, and infinity terms. This is a curve-different/incidence statement in that registered sector; it does not close the $m=7$ parent, unrestricted row-8c, or JC2.

Let $q_B:\widetilde B\to\widetilde\Gamma_3$ have degree $\delta_B$, with projective completion $\bar q_B:\bar B\to\bar\Gamma_3$. Put $f_i=g_i\circ\nu_3$, $d_i=\deg f_i$, and let $D_i=\operatorname{div}_{0,\mathrm{aff}}(f_i)$ be its effective finite zero divisor, of degree $d_i$. Distinct-image scope gives $f_i\ne0$. Set $h_i=f_i\circ q_B$, and write $m_i(\xi)$ for the multiplicity in $D_i$, and $s_b$ for the ramification index of $q_B$.

## Finite zeros and completed divisors

For every affine $b\in\widetilde B$,
\[
\operatorname{ord}_b(h_i)=s_bm_i(q_B(b)),\qquad
\operatorname{div}_{0,\mathrm{aff}}(h_i)=q_B^*D_i,
\qquad \deg\operatorname{div}_{0,\mathrm{aff}}(h_i)=\delta_Bd_i.
\]
Thus the order formula is an affine-curve statement, equivalently the coefficient formula for the effective zero divisor. On projective completions, the separate signed identities are
\[
\operatorname{div}_{\bar\Gamma_3}(f_i)=D_i-d_i[\infty_{\Gamma_3}],\qquad
\operatorname{div}_{\bar B}(h_i)=\bar q_B^*D_i-d_i\bar q_B^*[\infty_{\Gamma_3}].
\]
In particular, at each $\zeta\in\bar q_B^{-1}(\infty_{\Gamma_3})$, the order is $ -s_\zeta d_i$ when $d_i>0$; these poles are not coefficients of the effective finite zero divisor or of $T_{iB}$.

On the common source resolution, let $\iota_{iB,b}$ be the normalized local intersection with the marked component $M_i$, whose divisor coefficient is $3\iota_{iB,b}$. For finite zeros $b\in\operatorname{Supp}(q_B^*D_i)$, define the nonnegative residual
\[
\tau_{iB,b}=s_bm_i(q_B(b))-3\iota_{iB,b}\ge0,\qquad
T_{iB}=\sum_{b\in\operatorname{Supp}(q_B^*D_i)}\tau_{iB,b}=\delta_Bd_i-3I_{iB}.
\]
All other retained/missing contacts and exceptional components of the effective zero total transform remain in $\tau$. The exact finite-zero split is
\[
\tau_{iB,b}=m_i(q_B(b))(s_b-1)+\bigl(m_i(q_B(b))-3\iota_{iB,b}\bigr).
\]
The first term is the multiplicity-weighted curve-different contribution; the second is the separate marked-incidence defect. At unramified off-line zeros the different term vanishes, and the line-scheme identity does not determine the individual incidence defect. If $d_i=0$, $f_i$ is a nonzero constant and the finite zero divisor and $T_{iB}$ are empty.

For every subset $S\subseteq\operatorname{Supp}(q_B^*D_i)$, the same split and subset estimate apply only on those finite zero points:
\[
\sum_{b\in S}\tau_{iB,b}=
\sum_{b\in S}m_i(q_B(b))(s_b-1)+\sum_{b\in S}(m_i(q_B(b))-3\iota_{iB,b}).
\]
No such pointwise $\tau$ decomposition or subset estimate is asserted at infinity. For the rational completed curves in this registered actual-source carrier, full Riemann–Hurwitz still counts every point, including infinity:
\[
\mathfrak D_{q_B}=\sum_{b\in\bar B}(s_b-1)b,\qquad
\deg\mathfrak D_{q_B}=\sum_{b\in\bar B}(s_b-1)=2\delta_B-2.
\]
This full ramification count does not absorb or remove the pole divisor above.

## Separate corrections and conclusion

At finite points the reviewed Wronskian formula remains $\operatorname{ord}_b\Lambda_B=\chi_{B,b}^{\Gamma_3}+s_b-1+s_b\nu_{\xi_b}$. Its $\chi$, target-resolution term $\nu$, all exceptional and bad-locus corrections, conductor terms, and every point over infinity stay distinct from $T_{iB}$ and from the curve different's finite-zero summand. A completed Wronskian or principal-divisor comparison must retain its infinity contributions.

Therefore the reviewed identities control the weighted ramification summand but do not bound the separate marked-incidence defect at unramified off-line zeros. The formal Kummer control is not an original-plane Keller source. The no-go conclusion is only that the curve different alone gives no sharper source-valid bound for $T_{iB}$ in this reviewed $m=7$, distinct-image literal split-chart incidence scope. Additional same-source incidence data could still give a bound; no universal no-go or parent closure follows.
