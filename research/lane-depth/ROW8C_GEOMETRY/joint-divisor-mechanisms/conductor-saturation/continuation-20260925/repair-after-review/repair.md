# Conductor-saturation repair after independent review

**Disposition: scoped no-go retained, with one m=9 pointwise source refinement.** The independent review is right that the m=9 computation of \(\Gamma_3\)'s target-curve conductor does not identify the conductor of an actual prime \(B\). A separate reviewed m=9 source-adapter record does prove that the two selected adapter points lie on smooth actual primes, so the actual-prime conductor is the unit ideal at those two points only. No all-marked-fibers or m=7 actual-conductor conclusion follows.

This addendum supplements the frozen candidate and reviews. It does not replace or edit them. It is frozen at base commit 99e6908c17286b38e0cc497e09fe5fe709efb00a (tree d4c1fe2ea2e962857a0ffda49a1d6f1deec57444). Input byte hashes are in the sibling freeze.json.

## Carrier labels that must remain separate

For a target curve \(\Gamma_3\), let \(\mathfrak c_{\Gamma_3}\) denote the conductor of its normalization. For an actual prime \(B\) and a point \(y\in B\), write
\[
A_{B,y}=\mathcal O_{B,y},\qquad
\mathfrak c_{B,y}=(A_{B,y}:\overline A_{B,y}),\qquad
C_{B,y}=\overline A_{B,y}/A_{B,y}.
\]
The pullback of \(\mathfrak c_{\Gamma_3}\) to \(\widetilde B\) is not, by notation or by finiteness of \(q_B:\widetilde B\to\widetilde\Gamma_3\), the conductor \(\mathfrak c_{B,y}\). The m=9 target calculation can locate the former; actual local rings or source charts are needed to locate the latter.

## What the m=9 target-curve calculation proves

For the target nodal curve \(Y^2=X(X+1)^2\) with normalization \(\nu_3(z)=(z^2,z^3+z)\), its normalization-conductor ideal is \((z^2+1)\), supported at \(z=\pm i\). The frozen restrictions satisfy
\[
\varphi_0(\pm i)=49/16,\qquad \varphi_1(\pm i)=50/16.
\]
Thus each target zero ideal \((\varphi_i)\subset\mathbb C[z]\), and their joint zero ideal, is unchanged by saturation with this target-normalization conductor. For any finite actual residue map \(q_B\), the preimages of the target conductor support lie over \(z=\pm i\), outside the marked root fibers. This statement concerns \(q_B^*\mathfrak c_{\Gamma_3}\) only. It does not show that \(\mathfrak c_{B,y}\) is a unit at every actual marked point, nor that actual-prime saturation is a no-op throughout the marked ledger.

The low review's warning therefore stands: this target computation alone cannot establish normality of an actual \(B\). The ambiguous phrase “pullback conductor points” in the candidate must be read as “preimages of the target-curve conductor support,” never as the support of the actual-prime conductor.

## Separate actual m=9 restriction at the two selected adapter points

There is a narrower actual-source fact in the independently reviewed record research/lane-depth/ROW8C_GEOMETRY/m9-incidence/residue-extensions/result-retained-classification-20260924.md. For each selected simple-root adapter mark \(p_i\), that record places \(p_i\) in the smooth open normalizer chart \(U_i\subset Y\), proves that \(M_i\) is smooth, and uses the simple restriction
\[
1=\operatorname{ord}_{p_i}((f_3\circ\pi)|_{M_i})
=\sum_{D\ni p_i} n_D I_{p_i}(D,M_i)
\]
to show that the unique actual component \(B_i\) through \(p_i\) has coefficient one and \(I_{p_i}(B_i,M_i)=1\). In this smooth surface chart, intersection number one with the smooth \(M_i\) makes \(B_i\) smooth and transverse at \(p_i\). Consequently
\[
A_{B_i,p_i}\text{ is a regular one-dimensional local ring},\qquad
\overline A_{B_i,p_i}=A_{B_i,p_i},\qquad
\mathfrak c_{B_i,p_i}=A_{B_i,p_i}.
\]
Therefore \(J:\mathfrak c_{B_i,p_i}^{\infty}=J\) for every local ideal \(J\subset A_{B_i,p_i}\). For the individual marked output, the same source record gives order three on \(B_i\), so its local length three is retained by actual-prime conductor saturation. The companion output is a unit there, so the joint two-output ideal is the unit ideal.

This is a genuine source-specific conductor restriction at the two selected adapter points. It does not come from the target conductor calculation. Its scope is exactly those \(p_i\in B_i\cap M_i\); it does not classify other actual primes or other preimages of the full root sets \(Z_0,Z_1\). No global smoothness or conductor-divisor statement for the actual \(B_i\) is claimed.

## m=7 and the remaining actual-prime conductor data

For m=7, the reviewed source-ideal packet proves the actual ideal identity and the branch minimum
\[
\ell_{\widetilde B,b}\bigl(\mathcal O_{\widetilde B,b}/(\Delta,R(Q))\bigr)
=\min(s_b,m_\omega e_b).
\]
At a singular actual \(B\), it leaves the exact terms
\[
K=(J\overline A\cap A)/J,\qquad C/JC
\]
unevaluated; the first-coefficient source bound likewise leaves actual conductor and bad-point corrections open. Thus the normalized branch minimum is not an actual-prime conductor census, and it does not determine the local length correction on a singular \(B\).

For either carrier, at any actual one-dimensional local domain \(A=A_{B,y}\) with finite-colength marked ideal \(J\), ordinary conductor saturation has the reviewed dichotomy:

- if \(A\) is normal, \(\mathfrak c=A\) and \(J:\mathfrak c^\infty=J\);
- if \(A\) is singular, \(\sqrt{\mathfrak c}=\mathfrak m\), so some \(\mathfrak c^N\subseteq J\), \(J:\mathfrak c^N=A\), and saturation erases the full finite local quotient \(A/J\).

It is identity away from actual conductor support and loses conductor-supported finite local length. The m=9 adapter points above are in the first case. Existing records do not determine which case holds at every other actual marked point, or supply the m=7 correction lengths needed for a source-specific gain.

## Repair map and return condition

1. Preserve the local saturation dichotomy, normalization length sequence, m=7 common-ideal minimum, and m=9 target-curve conductor computation exactly at their stated carriers.
2. Qualify every m=9 saturation conclusion from \((z^2+1)\) as target-normalization-only. Do not infer an actual-prime conductor statement from \(q_B\)'s pullback of that support.
3. Add the independently sourced local exception: actual-prime saturation is the identity at the two selected m=9 adapter points because the local \(B_i\) are smooth there.
4. Keep actual-prime conductor support open at all other marked points and primes. Reopening a broader m=7/m=9 claim requires, point by point, source-derived \(A_{B,y}\) or conductor support and the needed length data (for m=7, \(\ell(K)-\ell(C/JC)\)), alongside the complete component-resolved contact ledger.

No curve control is promoted to an actual source. No m=7 or m=9 exclusion, complete \(T_{i,B}\) bound, \(\mu\) ceiling, parent closure, or unrestricted JC2 conclusion follows.
