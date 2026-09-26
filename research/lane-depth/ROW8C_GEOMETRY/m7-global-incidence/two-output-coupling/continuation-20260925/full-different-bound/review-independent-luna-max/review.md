# Independent Luna Max review: M7 complete different versus cubic incidence

**Verdict: REPAIR for the completed-curve order statement; PASS WITH SCOPE for the finite zero-divisor decomposition and incidence-gap conclusion.** The exact correction is to distinguish the affine zero divisor from the signed principal divisor at infinity. This does not change the finite residual ledger or turn the scoped limitation into a universal no-go.

## Freeze and provenance

The reviewed result is `research/lane-depth/ROW8C_GEOMETRY/m7-global-incidence/two-output-coupling/continuation-20260925/full-different-bound/result.md`, SHA-256 `6a258cd47c11842e87a648028182d2f87d6dcc528924b5a79f13cbfc54e941ca`. Its adjacent freeze has SHA-256 `63528e3fb4a166a28ef5939b317c561877cd8697fc0e46e5935c14616b32355e`. All ten listed input hashes match. The assigned base `fa05a2d86e2c48285ea1786edc3142394d5947f4` exists and equals checkout `HEAD`; the predecessor freeze and its result/review are byte-identical to that base. The predecessor candidate patch matches its frozen hash `bc45d7e6d638bbdd37ba33c0d15ed0a5afe2ee967e83718c5fa85ea89193856d`.

For the claimed rational-source Riemann–Hurwitz value, I also checked the same-source boundary-completion result and its independent Luna Max review in `research/coord-20260924/row8c-m9-endpoint/source-boundary-rh/`. Their scope proof applies to the same actual polynomial Keller source regardless of the m=7 versus m=9 target frame: every actual normalizer prime in the missing boundary has rational normalization. Its historical source-interface proof and review at commit `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7` hash-match that packet. Thus the use of \(\deg\mathfrak D_{q_B}=2\delta_B-2\) is valid for the registered actual-source carrier, with the full ramification divisor including every point over target infinity.

## First exact defect and repair

Put $f_i=g_i\circ\nu_3\in\mathbb C[z]$, $d_i=\deg f_i$, and $D_i=\operatorname{div}_0(f_i)$ on the affine normalization. Distinct-image scope makes $f_i\ne0$. The finite map of affine normalizations gives $h_i=f_i\circ q_B$, so for every affine $b\in\widetilde B$,
\[
\operatorname{ord}_b(h_i)=s_b\,m_i(q_B(b)),\qquad
\operatorname{div}_0(h_i)=q_B^*D_i.
\]
This includes all finite roots with their multiplicities, ramified or unramified, and \(\deg\operatorname{div}_0(h_i)=\delta_Bd_i\). If $d_i=0$, $f_i$ is a nonzero constant and both zero divisors are empty.

The pointwise formula is not a signed-order identity at every point of the projective completions. There,
\[
\operatorname{div}_{\bar\Gamma_3}(f_i)=D_i-d_i[\infty_\Gamma],\qquad
\operatorname{div}_{\bar B}(h_i)=\bar q_B^*D_i-d_i\bar q_B^*[\infty_\Gamma].
\]
For every \(\zeta\in\bar q_B^{-1}(\infty_\Gamma)\), $\operatorname{ord}_\zeta(h_i)=-s_\zeta d_i$ when $d_i>0$, while $m_i(\infty_\Gamma)=0$. The displayed \(\operatorname{ord}_b(h_i)=s_bm_i(q_B(b))\) must therefore be read on the affine curve (or only at zeros / as the coefficient of the effective zero divisor). If intended on the completion, it omits the pole term above. The zero-divisor pullback itself is exact and needs no correction.

The residual \(T_{iB}\) is the finite effective zero/intersection residual; it does not include negative pole orders at infinity. Infinity ramification still belongs to \(\mathfrak D_{q_B}\) and to the complete Riemann–Hurwitz sum. A completed principal-divisor comparison must keep the poles separately.

## Finite-point multiplicity audit

On a common smooth resolution, let $C_B$ be the strict transform corresponding to the same normalized branch $b$, and write the full effective zero divisor of $g_i\circ\pi$ as \(\sum_Dm_{i,D}D\). Because $B$ is not a component of this divisor, restricting to $C_B$ gives, at every finite zero,
\[
\operatorname{ord}_b(h_i)=\sum_{D\ni\hat b}m_{i,D}I_{\hat b}(C_B,D).
\]
The strict transform of the named marked component \(M_i\) has coefficient \(3\) in this divisor by the reviewed m=7 source-order calculation. With \(\iota_{iB,b}=I_{\hat b}(C_B,\widehat M_i)\), the remaining terms define a nonnegative finite residual:
\[
\tau_{iB,b}=s_bm_i(q_B(b))-3\iota_{iB,b}\ge0,
\qquad
T_{iB}=\sum_{b\text{ affine}}\tau_{iB,b}=\delta_Bd_i-3I_{iB}.
\]
All other retained and missing components and every exceptional component of the effective total transform remain in \(\tau\), including exceptionals created while resolving an intersection with \(M_i\). This is a branchwise normalized identity; if one descends to a singular local intersection length, the contraction excess and conductor quotient terms \(K\) and \(C/JC\) must also be retained. They are separate from the curve different.

At finite zeros the algebraic split is exact:
\[
\tau_{iB,b}=m_i(q_B(b))(s_b-1)+
\bigl(m_i(q_B(b))-3\iota_{iB,b}\bigr).
\]
The first term is the multiplicity-weighted curve-different contribution. At an unramified off-line zero it vanishes, leaving \(m_i-3\iota_{iB,b}\); the line ideal/common-zero identity does not determine this individual incidence. At a simple such zero, nonnegativity forces \(\iota=0\) and \(\tau=1\). Ramification at a finite root multiplies its target zero order by \(s_b\); the curve different supplies only the \(m_i(s_b-1)\) portion.

At the line locus, set \(\sigma_b=\operatorname{ord}_b(P_B-x_*)\). The frozen DVR ideal identity gives
\[
\min\{\operatorname{ord}_b(h_i),\sigma_b\}
=\min\{\operatorname{ord}_b(R(Q_B)),\sigma_b\}.
\]
This controls the common scheme on the line only. The curve ramification \(s_b\), line order \(\sigma_b\), normal ramification \(\rho_B\), and residue degree \(\delta_B\) are distinct quantities; no line-order multiplicity is substituted for a curve-different coefficient.

## Other divisors and scope

The resolved surface Wronskian formula
\[
\operatorname{ord}_b\Lambda_B=\chi_{B,b}^{\Gamma_3}+s_b-1+s_b\nu_{\xi_b}
\]
is a separate finite-point identity. Its \(\chi\) and target-resolution term \(\nu\), the curve different, conductor/bad-locus terms, and \(T_{iB}\) are distinct. No reviewed identity identifies \(\operatorname{div}(\Lambda_B)\) with the cubic residual. The target and source exceptional corrections and all points above infinity remain required in any complete Wronskian comparison. The signed \(a_B\) sectors and positive-sector CAP remain separate; no nonpositive-sign prime is removed.

Accordingly, the valid conclusion is only that the reviewed curve-different identities control the weighted ramification summand, not the separate marked-incidence defect or complete \(T_{iB}\), especially at unramified off-line zeros. The formal Kummer and target-curve controls are not original-plane Keller sources. This is not a universal no-go: additional same-source incidence data could still give a bound. No m=7 parent, unrestricted row-8c, or JC2 conclusion follows.

**Repair requested:** state explicitly that the order and \(\tau\) formulas range over the affine normalized curve/finite zero divisor; when completing, display the pole divisor \(-d_i\bar q_B^*[\infty_\Gamma]\) separately. The finite-zero decomposition and narrowed scope need no other change.
