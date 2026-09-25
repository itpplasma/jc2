# Marked conductor saturation on the m=7 and m=9 carriers

**Disposition: SCOPED NO-GO.** Saturating a complete marked intersection ideal by the conductor either leaves it unchanged off the conductor or erases the entire finite local intersection where it is supported on the conductor. Keeping the erased local lengths restores the exact normalization excess and conductor defect, whose actual values are not controlled by either carrier. On the m=9 target normalization the conductor is explicitly disjoint from every marked zero, so saturation is exactly a no-op there. This yields no new same-source residue/conductor restriction.

## Frozen source and question

Use the same hypothetical Keller map (F=(P,Q)), its actual finite normalizer
\(\pi:Y\to\mathbb A^2_{P,Q}\), retained open \(X_0=\mathbb A^2_{x,y}\),
and every actual retained, missing, and exceptional prime. For an actual prime
\(B\) over \(\Gamma_3\), write \(A=\mathcal O_{B,y}\), its semilocal
normalization \(\bar A\), \(C=\bar A/A\), and conductor
\(\mathfrak c=(A:\bar A)=\operatorname{Ann}_A(C)\). For the marked local
intersection ideal \(J\), test the usual conductor saturation
\[
J^{\mathrm{sat}}=J:\mathfrak c^\infty=\bigcup_{n\ge0}(J:\mathfrak c^n).
\]
The question is whether its length or residue data constrain the full actual
marked divisor ledger, with every coefficient-three prime and every local
excess retained.

## Exact saturation dichotomy

At a normal point, \(\mathfrak c=A\), hence \(J^{\mathrm{sat}}=J\). At a
singular point of an irreducible curve, \(A\) is a one-dimensional local
domain and \(\mathfrak c\) is a nonzero ideal supported at the closed point;
thus \(\sqrt{\mathfrak c}=\mathfrak m\). If \(J\) cuts a finite marked
intersection there, it is \(\mathfrak m\)-primary. For some \(N\),
\(\mathfrak c^N\subseteq\mathfrak m^N\subseteq J\), so
\[
J:\mathfrak c^N=A,\qquad J^{\mathrm{sat}}=A.
\]
Therefore saturation preserves all local marked length off the conductor and
removes all of it at a conductor-supported point. It cannot retain the
conductor-supported marked contribution as a nontrivial saturated quotient.

If those lengths are retained instead of discarded, the exact sequence is the
relevant invariant. With \(J\bar A\) the extended ideal,
\[
0\to K\to A/J\to\bar A/J\bar A\to C/JC\to0,
\qquad K=(J\bar A\cap A)/J,
\]
and consequently
\[
\ell(A/J)=\sum_{b\mapsto y}\ell(\bar A_b/J\bar A_b)
            +\ell(K)-\ell(C/JC).
\]
The two correction lengths are the contraction excess and conductor defect.
They are not nonnegative substitutes for one another and neither vanishes
from saturation alone. Any argument that reads normalized branch orders as
the full singular-point length drops these terms.

## m=7: exact actual-source ideal and its limit

The reviewed m=7 source equations are
\(g_1-g_0=c(X-x_*)\), \(R(Y)=g_i(x_*,Y)\), \(\deg R=2\). Put
\(\Delta=P-x_*\), \(r=R(Q)\), and \(h_i=g_i(P,Q)\). Polynomial division
and equality on the full finite normalizer give
\[
(\Delta,h_0)=(\Delta,h_1)=(h_0,h_1)=(\Delta,R(Q))\mathcal O_Y.
\]
On an actual branch \(b\in\widetilde B\) over a root \(\omega\) of
multiplicity \(m_\omega\), put
\(s_b=\operatorname{ord}_b\Delta\) and
\(e_b=\operatorname{ord}_b(Q-\omega)\). The restricted common ideal has
exact normalized length
\[
\ell_b\bigl(\mathcal O_{\widetilde B,b}/(\Delta,R(Q))\bigr)
   =\min(s_b,m_\omega e_b).
\]
This is only the common minimum of the two marked output orders. It does not
assign either complete cubic-zero divisor to \(M_0,M_1\), and off
\(\Delta=0\) it gives no condition on an individual zero. On a singular
actual \(B\), recovering the unnormalized local length also requires both
\(\ell(K)\) and \(\ell(C/JC)\) above. The reviewed source supplies neither
these lengths nor a bound connecting the common ideal to all individual
\(T_{i,B}\) contacts. Saturating at conductor support sets the local quotient
to zero and loses exactly the incidence one would need to retain.

The hostile m=7 target-curve control \((p,q)=(z^2,z^3+z)\) has
\(p-x_*=z^2+1/3\) in the frozen frame; at its two zeros both cubic
restrictions equal \(-1/9\). Thus the line/common ideal has no individual
cubic zero there. This control is not an actual Keller source, but it
falsifies the target-only transfer from common-ideal saturation to full
marked incidence. The exact source identity remains valid; the missing
adapter is actual pointwise component allocation for every \(B\), together
with the two singular-length corrections and the complete off-line,
exceptional, retained/missing, and infinity terms.

## m=9: whole target conductor misses the marks

For the frozen normalization
\(\nu_3(z)=(z^2,z^3+z)\) of
\(Y^2=X(X+1)^2\), the whole-curve conductor pulls back to
\((z^2+1)\), supported at \(z=\pm i\). The two marked output restrictions
are
\[
\varphi_0=\tfrac7{16}z^2(8z^2+1),\qquad
\varphi_1=\varphi_0+\tfrac1{16},
\]
with \(\varphi_0(\pm i)=49/16\) and
\(\varphi_1(\pm i)=50/16\). Hence
\[
(\varphi_i):(z^2+1)^\infty=(\varphi_i)
\quad(i=0,1),
\]
and the same holds for the joint marked zero ideal. The conductor divisor has
degree two on the target normalization, but is disjoint from both marked
zero divisors. Under any actual residue map \(q_B\), the pullback conductor
points therefore lie outside the selected marked fibers. The reviewed
retained-root adapter still says each selected simple root lies on a retained
\(B_i\), with local map index three and complete marked contact
\(S=3=3I(M_i)+T\) conditional on that incidence. The conductor changes none
of these local equations.

The exact rational controls remain compatible with the complete curve
identities: one degree-three map can carry both distinct marks, or two maps
can carry them separately; all other root fibers, poles at infinity, and
Riemann–Hurwitz ramification are retained. These are curve controls, not
actual-source realizations. Thus saturation cannot decide \(B_0=B_1\),
bound the unmarked primes, or produce a \(\mu\) ceiling. The missing adapter
is still the same-source list of actual primes, complete maps and fibers,
and all retained/missing/exceptional contact coefficients, not a local
conductor correction at the marks.

## Result and boundary

The saturation dichotomy is exact and source-independent. It shows why this
operation adds no useful information: away from conductor it is the identity;
at conductor it erases the finite-length incidence; and retaining that
incidence restores unknown \(K\) and \(C/JC\) terms. On the m=9 target curve
the marked support is already disjoint from the conductor, so there is not
even a local correction to exploit. The m=7 common ideal remains a genuine
same-source identity but controls only a shared minimum, not the full
individual contact ledgers.

**First missing bridge:** a source-derived adapter evaluating (or bounding)
\(K=(J\bar A\cap A)/J\) and \(C/JC\) at each singular marked point on each
actual prime, plus a component-resolved map from those local ideals to every
individual zero of each \(g_i\circ\pi\), including all exceptional and
infinity terms. For m=9 this must also identify the actual relation between
\(B_0,B_1\) and the unmarked fibers. The inherited records provide no such
adapter.

**Non-claims:** no actual source counterexample or realization; no exclusion
of m=7 or m=9; no bound on \(T_{i,B}\), \(\delta_B\), or \(\mu\); no parent
closure or unrestricted JC2 conclusion. The rational curve controls are not
Keller sources.

**Review boundary:** this is a local algebra derivation plus exact
substitution into the previously reviewed m=7/m=9 source records. An
independent audit should check the saturation convention and the local
one-dimensional conductor argument; it must not promote the curve controls
to actual source data.
