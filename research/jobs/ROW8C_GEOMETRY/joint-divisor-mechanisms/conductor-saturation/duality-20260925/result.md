# Dualizing-module extension at actual m=7 contacts

**Disposition: scoped no-go for a new two-output bound; exact duality defect recorded.** On each actual m=7 prime, finite duality expresses the branch-normalized dualizing module as the finite-duality submodule of the curve dualizing module, with quotient length equal to the normalization defect. Restricting to the actual two-output ideal introduces Tor/conductor terms whose values are not fixed by that defect. The resulting local length identity is the same exact normalization excess already recorded for the actual source ideal; it gives no sign or upper bound for the complete (T_{iB}) ledger.

## Actual carrier and ideal

Fix the reviewed distinct-image literal split-chart (m=7) Keller source, its actual finite normalizer, and an actual prime (B\to\Gamma_3). At a finite marked point (y\in B), put
\[
 A=\mathcal O_{B,y},\quad \bar A=\text{the finite semilocal normalization},\quad
 C=\bar A/A,\quad \mathfrak c=(A:\bar A)=\operatorname{Ann}_A(C).
\]
The actual source identities give, with \(\Delta=P-x_*\), \(R(Y)=g_i(x_*,Y)\), and \(h_i=g_i(P,Q)\),
\[
 J=(h_0,h_1)A=(\Delta,R(Q))A.
\]
This is the common two-output ideal on the actual prime, not a target-only control. The point may be singular; the source records do not classify its local ring or conductor.

## Finite duality and the precise defect

Every one-dimensional local domain of finite type over \(\mathbb C\) is Cohen–Macaulay and has a canonical module \(\omega_A\). The finite birational normalization is maximal Cohen–Macaulay over \(A\). Applying \(\operatorname{Hom}_A(-,\omega_A)\) to
\[
0\longrightarrow A\longrightarrow\bar A\longrightarrow C\longrightarrow0
\]
and using finite duality gives
\[
0\longrightarrow \omega_{\bar A}\longrightarrow\omega_A
 \longrightarrow \operatorname{Ext}^1_A(C,\omega_A)\longrightarrow0.
\]
Here \(\omega_{\bar A}\) is the direct sum of the dualizing modules on all normalization branches, embedded by the finite-duality trace map. Since \(C\) has finite length, local duality gives
\[
\ell_A\!\left(\omega_A/\omega_{\bar A}\right)
=\ell_A\operatorname{Ext}^1_A(C,\omega_A)=\ell_A(C).
\]
Thus the conductor-supported normalization defect has an exact branch-duality length. In the Gorenstein case, after choosing a fractional differential generator, \(\omega_{\bar A}\) corresponds to \(\mathfrak c\,\omega_A\). Without the Gorenstein hypothesis the conductor alone does not identify the embedded dualizing submodule; the trace map/module type is also needed.

This formula does not evaluate the actual m=7 contact correction. Tensoring the duality sequence with \(A/J\) produces Tor terms, and the source packet gives neither the local conductor/module type nor the position of \(J\) in those modules. In contrast, the exact normalization sequence directly gives the already known equality
\[
\ell_A(A/J)=\sum_{b\mapsto y}\min\!\bigl(\operatorname{ord}_b\Delta,
             \operatorname{ord}_b R(Q)\bigr)
 +\ell_A\bigl((J\bar A\cap A)/J\bigr)-\ell_A(C/JC).
\tag{1}
\]
At a branch above a root \(\omega\) of multiplicity \(m_\omega\), the summand is \(\min(s_b,m_\omega e_b)\). Formula (1) keeps the exact contraction excess and conductor defect. Finite duality repackages the same local normalization data; it supplies no inequality between those terms and hence no bound on the individual cubic orders or \(T_{iB}\).

For an individual nonzero output \(h_i\), multiplication by \(h_i\) on the finite-length module \(C\) has equal kernel and cokernel lengths. Therefore the two corrections in (1), with \(J=(h_i)\), cancel and \(\ell(A/h_iA)=\sum_b\operatorname{ord}_b h_i\). This principal-length fact does not extend to the two-output ideal: its correction remains the exact difference shown in (1).

## Formal local control, not an actual Keller source

The cusp \(A=\mathbb C[[t^2,t^3]]\subset\bar A=\mathbb C[[t]]\) has conductor \(t^2\bar A\), and \(C\) has length one. Take
\[
 h_0=t^2,\quad h_1=t^3,\quad \Delta=t^3-t^2,\quad R(Q)=t^2.
\]
Then \(h_1-h_0=\Delta\) and \((h_0,h_1)=(\Delta,R(Q))=(t^2,t^3)\), matching the local algebraic shape of the actual m=7 ideal. The local quotient has length one, while the normalized branch quotient has length two. Here \((J\bar A\cap A)/J=0\) and \(C/JC=C\), so (1) reads \(1=2+0-1\). Also \(\omega_A= A\,dt/t^2\), \(\omega_{\bar A}=\mathbb C[[t]]dt\), and the dualizing-module defect has length one, as above. This shows explicitly that the duality defect does not erase the two-output conductor correction or turn it into a nonnegative excess. It is only a formal local control: it is not claimed to occur on an actual m=7 Keller prime.

## First missing source input and boundary

A useful two-output extension constraint would require source-derived information at every singular marked \(y\) on every actual \(B\): the local ring and conductor, the dualizing module/type (or the trace embedding), and a bound/evaluation for the correction difference in (1) for \(J=(\Delta,R(Q))\). One must then connect the resulting local lengths to the complete component-resolved individual divisors, including retained, missing, exceptional, and infinity terms. The existing source identities do not supply this adapter. Whole-fibre duality, Riemann–Hurwitz, the degree ledger, the two-output Wronskian, and the common-ideal identity remain compatible with the unresolved correction and do not determine it.

**Non-claims:** no singular marked point is asserted to exist on an actual source; the cusp is not an actual Keller realization. No estimate for \(T_{iB}\), \(\delta_B\), or \(\mu\), no m=7 exclusion, no m=9 transfer, and no parent/JC2 conclusion follows. This is a local no-go for extracting a new bound from dualizing-module extension without additional actual-source conductor data.

**Consumer:** `NORMALIZER_DIVISOR_BRIDGE`, m=7 actual-carrier scope only.
