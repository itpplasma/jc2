# Original-plane adjunction adapter for retained m=9 primes

25 September 2026. **AUTHOR-PROOF / STRATEGY LEAD; fresh independent Luna
review required.** This exact residue identity gives no new genus bound by
itself. It is not a live status change or theorem promotion. The
rationality-producing sign is falsified by the marked index-three branches.

## Source adapter and exact identity

Fix the same actual m=9 Keller pair \((P,Q)\) with \(J(P,Q)=1\), its
finite normalizer \(Y\), and open source plane
\(X_0=\mathbb A^2_{x,y}\hookrightarrow Y\). Work over its actual
\(\Gamma_3\) with
\[
\nu_3(z)=(P,Q)=(z^2,z^3+z),\qquad
G(P,Q)=Q^2-P(P+1)^2.
\]
The node of \(\Gamma_3\) has normalization preimages \(z=\pm i\).
Apply the adapter only to an actual retained prime \(B\) over \(\Gamma_3\)
whose generic point lies in \(X_0\), so its source-plane closure is cut out
by a reduced irreducible factor \(f_B\) of \(G(P,Q)\). Assume this factor
has multiplicity one in \(G(P,Q)\) at the generic point. Missing primes
\(B\subset Y\setminus X_0\) are outside this adapter. The complementary
factor \(K_B=G(P,Q)/f_B\) retains all other source factors.

Let \(q_B:\bar B\to\mathbb P^1_z\) be the finite degree-\(\delta_B\)
map from the smooth projective normalization, and let \(g_B=g(\bar B)\).
Use the intrinsic residue differential
\[
\eta_B=\operatorname{Res}_{f_B=0}\frac{dx\wedge dy}{f_B}
=\frac{dx}{(f_B)_y}=-\frac{dy}{(f_B)_x},
\]
patchwise. Set \(E_\pm=q_B^*[\pm i]\), \(\Xi_B=q_B^*[\infty]\),
and \(R_{q_B}=\sum_b(e_b-1)[b]\).

Since \(J(P,Q)=1\), \(J(P,G(P,Q))=G_Q(P,Q)=2Q\). Differentiating
\(G(P,Q)=f_BK_B\) and restricting to \(B\) gives
\(K_BJ(P,f_B)=2Q\). The residue identity is
\(d_B P=J(P,f_B)\eta_B\). With \(P=z^2,Q=z^3+z\), cancellation of
the nonzero function \(2z\) gives the exact same-source identity
\[
\boxed{K_B\,dz=(z^2+1)\eta_B.} \tag{1}
\]
Thus
\[
\boxed{\operatorname{div}(\eta_B)-\operatorname{div}(K_B)
=R_{q_B}-E_+-E_-.} \tag{2}
\]
because \(\operatorname{div}(dz)=R_{q_B}-2\Xi_B\) and
\(\operatorname{div}(z^2+1)=E_++E_--2\Xi_B\). Away from the two node
fibers, each coefficient is \(e_b-1\), including over infinity. At a
point above either node the coefficient is \(-1\).

Taking degrees in (2) gives only
\[
2g_B-2=(2g_B-2+2\delta_B)-2\delta_B.
\]
So the adapter rewrites, but does not sharpen, retained-prime RH. The
unbounded data are the zeros and poles of \(K_B\): cross-factor contacts
and signed orders at points added to the source curve.

More precisely, let \(M_B\) be the set of forced marked points on this
prime, and let \(k_B=|M_B|\); each has index three and lies outside the node
fibers. Put
\[
R_{\mathrm{other}}(B)=
\sum_{b\notin M_B\cup q_B^{-1}(\{i,-i\})}(e_b-1),
\qquad r_\pm=|\operatorname{Supp}(q_B^{-1}(\pm i))|.
\]
The sum includes every point over target infinity. Equation (2) gives the
exact split
\[
2g_B-2=2k_B+R_{\mathrm{other}}(B)-r_+-r_-.
\]
Thus the first missing source theorem is an upper bound for this complete
remaining ramification sum, derived from the full cross-factor divisor
\(\operatorname{div}(K_B)\) and the adjunction differential at every point
added to the source curve. The existing scalar pencil ledger supplies no
such bound. This is the exact consumer: the retained-prime genus/branch
budget \(R_{B,\mathrm{finite}}=2g_B+\delta_B+r_B-2\), with the same
\(\delta_B\), complete pole fiber, \(\epsilon_B\), and signed \(a_B\).

## Missing source hypothesis and first test

A sufficient hypothesis for rationality would be that \(R_{q_B}\) is
supported only above \(\{i,-i\}\). Equivalently, require
\(\operatorname{div}(\eta_B)-\operatorname{div}(K_B)\le0\) away
from \(E_++E_-\); (2) then forces no ramification there. If
\(r_\pm=\#\operatorname{Supp}(q_B^{-1}(\pm i))\), RH becomes
\[
2g_B-2+2\delta_B=(\delta_B-r_+)+(\delta_B-r_-),
\quad 2g_B-2=-r_+-r_-.
\]
Since each \(r_\pm\ge1\), this forces \(g_B=0\) and
\(r_+=r_-=1\). It would feed the retained-prime genus/branch consumer
while keeping the same \((\epsilon_B,a_B)\) and complete pole fiber.

This sign is false for the current marked carrier: the selected simple-root
marks have \(e_b=3\) at smooth values \(\alpha\ne\pm i\), so (2) gives
\(\operatorname{ord}_b(\eta_B)-\operatorname{ord}_b(K_B)=2\). The
all-root packet reports this at all seven roots. A weaker source estimate
must retain these positive defects and bound every other cross-factor and
source-infinity term. No such estimate follows from (1) or the scalar
pencil ledger.

**First decisive test:** on the same actual \((P,Q,Y,\pi)\), compute
\(f_B,K_B\), and the full divisor in (2) on each marked retained
normalization, including every point over infinity and all other-factor
contacts. The simple sign fails at a marked point; accept a weaker adapter
only if it independently bounds the remaining signed divisor and improves
complete RH. **Stop rule:** if this computation reduces to (2) plus RH with
no such independent bound, record no-go and stop this adapter.

## m=7 coefficient dictionary

On an unblown smooth source-plane patch \(f_B=0\), choose \(u=f_B\) and
tangent parameter \(t\), with
\[
dx\wedge dy=(A(0,t)+O(u))\,du\wedge dt.
\]
For the stated wedge order, the residue convention
\(\eta_B=dx/(f_B)_y=-dy/(f_B)_x\) gives
\(\eta_B=-A(0,t)dt\). Where target resolution is the identity and
\(\rho_B=1\), the m=7 leading normal coefficient satisfies
\[
\Lambda_B(t)dt=-\eta_B.
\]
After source/target resolution the corresponding Jacobian divisors remain:
the target \(\nu_{\xi_b}\), other total-transform terms
\(\chi_{B,b}^{\Gamma_3}\), and source-resolution factors are not removed.
This dictionary does not identify \(\Lambda_B\) with
\(m_i-3\iota_{iB,b}\), so it gives no sharper m=7 unramified off-line
incidence bound.

## History and adjacent Picard scope repair

The required archive query used ref
\texttt{c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7}. Historical B0/42--43
prove a cross-factor residue identity but no sign. B0/49--50 provide
literal-support polynomial controls matching every fixed finite Keller jet
along one factor while keeping a positive defect; they fail global Keller
at \((0,0)\), where \(J(P_n,Q_n)=0\). A one-factor finite-jet argument
therefore cannot provide the missing global divisor bound.

The adjacent
\texttt{joint-divisor-mechanisms/relative-picard/result.md} (SHA-256
\texttt{cde183eb42df219bd7420f0a8d243171b30ccd24fed2ce931b87e2c89088978b})
overstates rationality. Lines 26--30 prove it only for boundary primes
\(B\subset Y\setminus X_0\); lines 35--39 and 63--74 apply
\(\bar B\simeq\mathbb P^1\), \(\operatorname{Pic}^0(\bar B)=0\) to
a generic prime; lines 3--5 claim every normalizer prime. Its independent
review (SHA-256
\texttt{f60210df5b71a7fee1f09b325d08ca7594d72c0c306514fa07b10e5bc65cc12b})
repeats the m=9 overreach at lines 32--34. Narrow repair: apply rationality
and Pic-zero only to missing boundary primes. For retained primes keep the
principal-divisor class equation \([D_{i,B}]=d_i[\Xi_B]\), but do not infer
Pic-zero or reduction to degree. The corrected m=9 pencil packet explicitly
leaves retained genera open.

**Disposition:** exact adapter and scoped no-go; no m=9 or JC2 exclusion.
The missing input is a source-specific divisor estimate for \(K_B\) and
\(\eta_B\), including all points added at infinity and the forced positive
marked defects.
