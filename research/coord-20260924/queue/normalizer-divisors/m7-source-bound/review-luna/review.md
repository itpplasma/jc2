# Independent review: m=7 source-normalizer line-divisor budget

**VERDICT: INDEPENDENT-PASS-WITH-SCOPE.** The m=7 identity, the finite-normalizer pullback and intersection ledgers, the coefficient-three marked terms, and the positive-\(xy\) CAP contribution are valid under the frozen carrier hypotheses. The target-curve control correctly limits what can be inferred from the equations alone. No actual-source intersection upper bound or row-8c exclusion follows.

## Freeze and scope

The candidate result and patch hashes match freeze.json; every listed input hash also matches, including the three materials pinned at commit c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7 and literature/chau-2004.pdf. The frozen base commit f234d6a9b68c81b3aea432897b4703a3766816de exists. The checkout HEAD is later (81d564b813eeea483bf0dd88f844d3b4380bdefe), so this review used the freeze hashes and pinned historical commit to identify its evidence; no unrelated untracked work was changed.

The conclusions are conditional on one original polynomial Keller pair in the exact split first-free chart, exact \((2,3)\) pole orders, both actual first-exceptional primes and their common-frame equations, the complete same-output active-projection condition \(n_P(W)\ge2\), and an actual third active component with the stated Chau normalization. The m=7 subcase further assumes \(d=\beta_1-\beta_0\ne0\) and \(A=\alpha+3(\beta_0+\beta_1)/4\ne0\). These are carrier assumptions; the reviewed sources do not admit arbitrary row-8c data to them.

## m=7 equation and degree

The simultaneous gluing source gives, in the unchanged target frame,
\[
g_i=(Y-\theta X-\zeta)^2-\lambda^2(X-\beta_i)(X+\alpha+\beta_i/2)^2.
\]
Expanding the cubic factor as
\[
(X-\beta)(X+\alpha+\beta/2)^2
=X^3+2\alpha X^2+(\alpha^2-\alpha\beta-3\beta^2/4)X
-\beta(\alpha+\beta/2)^2
\]
shows directly that
\[
g_1-g_0=\lambda^2d(AX+K),\qquad
K=\alpha^2+\alpha(\beta_0+\beta_1)
+(\beta_0^2+\beta_0\beta_1+\beta_1^2)/4.
\]
Thus \(c=\lambda^2dA\ne0\), \(x_*=-K/A\), and the boxed identity is exactly \(g_1-g_0=c(X-x_*)\); its sign and constant term agree with direct expansion.

For the birational Chau normalization \((p,q)\), substitution gives \(h_1-h_0=c(p-x_*)\). Since \(\deg p=2n\) and subtracting a constant leaves that degree unchanged, this difference has degree exactly \(2n\). Hence
\[
\max(\deg h_0,\deg h_1)\ge 2n.
\]
This is only a lower bound on the maximum. Chau 2004, Theorem 1, equation (2), applies to nonproper components of this same Keller map in one target frame. Choose a generic source direction to meet the theorem's degree hypotheses. Its fixed primitive degree ray is forced to be \((2,3)\) by either actual split curve. Factoring a non-birational theorem parameterization through the birational normalization multiplies both coordinate degrees by the same covering degree; the common leading invariant \(b^2/a^3\) is unchanged because \(2\cdot3=3\cdot2\). The split curves have leading coefficients \((1,\pm\lambda)\), so this invariant is \(\lambda^2\). This supports the stated \((2n,3n)\) third-component profile; it adds no incidence statement between that component's fibers and either marked cubic.

## Finite-normalizer divisor identities

For an actual missing prime \(B\to\Gamma_3\), the restriction of the finite map to normalizations is finite of function-field degree \(f_B=\delta_B\). Each \(h_i\ne0\), since \(\Gamma_3\) differs from \(\Gamma_i\). Pullback of its affine zero divisor therefore gives
\[
\deg\operatorname{div}_0((g_i\circ\pi)|_{\widetilde B})
=\deg q_B^*\operatorname{div}_0(h_i)=\delta_B d_i,
\]
including ramification multiplicities. For a nonzero constant \(h_i\), both sides are zero under the stated degree-zero convention. Separately, \(p-x_*\) has degree \(2n\), so its pullback has zero-divisor degree \(2n\delta_B\). This is the divisor of \((g_1-g_0)\circ\pi\), up to the nonzero constant \(c\), and need not be a zero divisor of either \(g_i\circ\pi\).

The common-resolution ledger is also correct as stated. On the smooth resolution, restrict the full effective zero divisor of \(g_i\circ\pi\) to the normalized strict transform of \(B\). Local intersection multiplicities are nonnegative, and the strict transform of \(M_i\) retains coefficient \(\operatorname{ord}_{M_i}(g_i\circ\pi)=3\). Consequently
\[
\delta_Bd_i=3I_{i,B}+T_{i,B},\qquad T_{i,B}\ge0,
\]
provided \(T_{i,B}\) includes every other divisor of the total transform, in particular exceptional divisors introduced over intersections with \(M_i\). The candidate explicitly retains these terms and the retained-source and other missing components. It does not identify the line divisor with these cubic zero divisors.

## Why the marked coefficient is three

At the first blowup over \(s=i\), write \(s=i+tw\), so \(t=xy\) is a uniformizer of \(M_i\) and \(ds=t\,dw+w\,dt\). The exact chart calculation gives
\[
dx\wedge dy=-\frac{t^2}{1+t(i+tw)}\,dt\wedge dw,
\]
of order exactly two. The actual restriction \(P|_{M_i}=v^2+\beta_i\) is nonconstant, so its tangential derivative \(P_w(0,w)\) is generically nonzero (here \(v\) differs from \(w\) by a constant). Since \(g_i\) is the reduced irreducible marked cubic, \(\partial_Yg_i\) is nonzero generically on it; thus \(dP\wedge d(g_i(P,Q))\) is a unit multiple of the pullback of the original Keller form.

Write \(g_i(P,Q)=t^ku\) with \(u\) a unit at the generic point and \(k\ge1\). The leading coefficient of \(dP\wedge d(t^ku)\) is
\[
-kP_w(0,w)u(0,w)t^{k-1},
\]
which is nonzero. Its exact order is \(k-1\), while the Keller form has exact order two. Therefore \(k=3\). This proves the coefficient on the strict transform of the named \(M_i\); it does not make \(M_i\) the only component of the total transform. The residue-one and projection-degree facts used for the marked primes are supplied by the frozen split-face application, not inferred from this differential calculation.

## CAP contribution and limit

The reviewed CAP identity is for the whole original polynomial \(P\):
\[
C(P)=W(P)-\deg P(x,0)-\deg P(0,y)
=\sum_{Z\text{ missing},\ a_Z>0}a_Zf_Zn_P(W_Z).
\]
It retains all missing primes with positive \(a_Z=v_Z(xy)\), including index-one primes and primes with constant \(P\) (the latter have \(n_P=0\)). It is not a census of primes with \(a_Z\le0\), and no chart bound on \(C(P)\) is established.

Each marked \(M_i\) has \(a_{M_i}=1,\ f_{M_i}=1,\ n_P(\Gamma_i)=2\), hence contributes two and together contributes four. Each \(B\to\Gamma_3\) with \(a_B>0\) contributes \(a_B\delta_B(2n)\); all other positive-\(a_Z\) terms are nonnegative. This proves
\[
C(P)\ge4+2n\sum_{B\to\Gamma_3,\ a_B>0}a_B\delta_B.
\]
It caps only that weighted positive-\(xy\) sector. It gives no estimate for \(d_i\) or \(T_{i,B}\), and says nothing about primes over \(\Gamma_3\) with \(a_B\le0\). The pinned support control with \(C(P)=8\) is correctly limited: it is not a Keller source, so it warns against a capacity upper bound from those support data but does not falsify CAP for actual sources.

## Target-curve control and first missing bridge

For the stated control, \(d=1,\ A=3/4,\ K=1/4\), so \(c=3/4,\ x_*=-1/3\). With \(p=z^2,\ q=z^3+z\), we have \(z=q/(p+1)\), so the parametrization is birational and has the required \((2,3)\) degrees and leading ratio. Direct substitution gives
\[
h_0=2z^4+z^2,\quad h_1=2z^4+\tfrac74z^2+\tfrac14,\quad
h_1-h_0=\tfrac34(z^2+\tfrac13).
\]
At each of the two roots \(z^2=-1/3\), both \(h_i=-1/9\ne0\); both cubic restrictions instead have degree four. Thus the m=7 equations and line-divisor count alone do not identify its support with either cubic divisor, or upper-bound either \(d_i\). This is an exact curve control only: it has no original-plane Keller pair, actual finite normalizer, or actual-prime incidence, and cannot refute a stronger theorem using the full source.

**FIRST UNSUPPORTED BRIDGE: none in the candidate's stated conditional claims.** The first missing source input is exactly the one identified by the candidate: an actual-source incidence relation between the zeros of \(P-x_*\) on every \(B\to\Gamma_3\) and the full zero divisors of \(g_i\circ\pi\), or a source estimate for the complete residual \(T_{i,B}\). Etaleness at an existing retained-source point supplies neither the point on each boundary fiber nor an exhaustive divisor map to \(\widetilde\Gamma_3\). The target control refutes the proposed equation-only identification, not any stronger theorem that uses additional actual-source hypotheses.

**SCOPE:** retain the exact m=7 carrier and all actual primes and resolution terms. No upper bound on \(d_i\), actual-source obstruction, m=9 conclusion, arbitrary row-8c admission/exclusion, or JC2 conclusion is established.
