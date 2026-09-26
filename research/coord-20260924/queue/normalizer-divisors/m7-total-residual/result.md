# m=7 total residual: global mass balance and its limit

24 September 2026. **AUTHOR-PROOF; data-level no-go only.** This audits the
complete off-marked-prime residual in the reviewed m=7 carrier. It gives an
exact aggregate identity using the actual finite normalizer and the Keller
two-form, but no uniform per-prime bound. The identity is a sum of the
reviewed per-prime ledger against the generic residue-degree formula; it is
not a new incidence theorem.

## Carrier and notation

Retain the exact actual-source hypotheses of
`queue/normalizer-divisors/m7-source-bound/result.md`: one polynomial Keller
pair (F=(P,Q)) with (J(P,Q)=1), its finite normalizer
\(\pi:Y\to\mathbb A^2_{P,Q}\), the retained open plane
\(U=\mathbb A^2_{x,y}\subset Y\), the two marked primes (M_0,M_1), and
the actual third active curve \(\Gamma_3\) with Chau normalization
\(\nu_3=(p,q)\), \(\deg p=2n\), \(\deg q=3n\). Keep the common-frame
cubics (g_i), the m=7 identity
\[
g_1-g_0=c(P-x_*),\qquad c\ne0,
\]
and every sign \(a_B=v_B(xy)\).

Write
\[
\mu=[\mathbb C(x,y):\mathbb C(P,Q)].
\]
Let \(D\) run over all height-one primes of (Y) mapping onto
\(\Gamma_3\), both retained and missing. Let \(\rho_D\) be the ramification
index of the corresponding DVR extension and \(\delta_D=f_D\) its residue
degree. For a retained (D), its generic point lies in (U), so
\(\rho_D=1\) because (F|_U) is étale. Set
\[
\mu_{\rm ret}(\Gamma_3)=\sum_{D\,\mathrm{retained}\to\Gamma_3}\delta_D,
\qquad
\mu_{\rm miss}(\Gamma_3)=\sum_{B\,\mathrm{missing}\to\Gamma_3}\rho_B\delta_B.
\]

## Exact residual mass balance

At the generic point of \(\Gamma_3\), the integral closure of its target
DVR in the finite separable extension \(\mathbb C(x,y)/\mathbb C(P,Q)\)
has the usual decomposition formula
\[
\sum_{D\to\Gamma_3}\rho_D\delta_D=\mu,
\qquad
\mu_{\rm miss}(\Gamma_3)=\mu-\mu_{\rm ret}(\Gamma_3).
\]
For each missing (B\to\Gamma_3), the reviewed complete common-resolution
ledger is
\[
\delta_Bd_i=3I_{i,B}+T_{i,B},\qquad T_{i,B}\ge0,
\]
where (T_{i,B}) includes all retained-source, other missing, and
resolution-exceptional intersections, including exceptional terms above an
intersection with (M_i). Multiplying by \(\rho_B\) and summing gives the
exact identity
\[
\boxed{
\sum_{B\,\mathrm{missing}\to\Gamma_3}\rho_BT_{i,B}
=d_i\bigl(\mu-\mu_{\rm ret}(\Gamma_3)\bigr)
-3\sum_{B\,\mathrm{missing}\to\Gamma_3}\rho_BI_{i,B}.
}\tag{5}
\]
No sign class (a_B>0,=0,<0) is omitted. The line-scheme identity
\((h_i,\Delta_B)=(R(Q_B),\Delta_B)\) remains exactly as reviewed: it
identifies only the common subscheme on \(P=x_*\), and does not constrain
the rest of (T_{i,B}).

Equation (5) is an exact source-global mass balance, but it is not new
information beyond the per-prime ledger and the generic degree formula.
It replaces the unknown distribution of residual points by the equally
unknown missing residue mass \(\mu_{\rm miss}(\Gamma_3)\) and the marked
contacts \(\sum\rho_BI_{i,B}\). In particular,
\[
0\le\sum_{B\,\mathrm{missing}\to\Gamma_3}\rho_BT_{i,B}
\le d_i\mu_{\rm miss}(\Gamma_3)
\le (6n-1)\mu.
\]
This is a source-dependent aggregate. It gives no bound on a single
\(T_{i,B}\) independent of \(\delta_B\), \(\mu\), or the unknown retained
mass.

## Jacobian and signed CAP accounting

The exact two-form relation from the reviewed CAP proof gives a limited
extra bookkeeping inequality. At a missing prime over the active
\(\Gamma_3\), the target is smooth generically and the residue extension
is separable (characteristic zero), so
\[
\operatorname{ord}_B\pi^*(dP\wedge dQ)=\rho_B-1.
\]
The original Keller identity gives \(dP\wedge dQ=dx\wedge dy\). For
\(a_B>0\), the reviewed boundary calculation with
\(t=xy\), \(H=x^3y^2\) and
\(dx\wedge dy=-dt\wedge dH/H\) gives
\(\operatorname{ord}_B(dx\wedge dy)\ge a_B-1\). Hence
\(a_B\le\rho_B\). For \(a_B\le0\), this inequality is immediate from
\(\rho_B\ge1\). Thus
\[
\sum_{a_B>0}a_B\delta_B\le\mu_{\rm miss}(\Gamma_3).
\]

Define the signed residual
\(A_i=\sum_{B\,\mathrm{missing}\to\Gamma_3}a_BT_{i,B}\). Since
\(T_{i,B}\ge0\), primes with (a_B\le0) contribute nonpositively to
this signed upper bound. The per-prime degree cap and the reviewed CAP
identity yield
\[
\begin{aligned}
A_i
&\le d_i\sum_{a_B>0}a_B\delta_B\\
&\le d_i\min\!\left\{
  \frac{C(P)-4}{2n},\ \mu_{\rm miss}(\Gamma_3)
\right\}\\
&\le (6n-1)\min\!\left\{
  \frac{C(P)-4}{2n},\ \mu
\right\}.
\end{aligned}
\]
This preserves all signs: CAP bounds only the positive sector; the
nonpositive sector helps an upper bound on (A_i), but it supplies no bound
on \(\sum_{a_B<0}|a_B|T_{i,B}\). Neither (C(P)) nor \(\mu\), nor a
uniform upper bound on either, is supplied by the reviewed chart. The
positive-sector inequality in terms of (C(P)) is the already-reviewed
CAP consequence; the \(\mu_{\rm miss}\) alternative is just the same
degree mass balance combined with the two-form inequality. Neither is a
source-uniform constant or a per-prime residual estimate.

## Why the displayed identities do not imply a uniform bound

The algebraic data admit a scaling control. Fix any m=7 curve profile with
some (d_i>0) (one exists since \(\max_i d_i\ge2n\)). Pull its
normalization back by the degree-(N) map (z=u^N). Then
\[
\delta_B=N,\qquad \deg h_i(u^N)=Nd_i,
\qquad \deg\Delta_B(u^N)=2nN,
\]
and the line-scheme ideal identity pulls back unchanged, with all
multiplicities. The ledger permits (I_{i,B}=0) and
\(T_{i,B}=Nd_i\) when the marked (M_i) is not the component through
these intersections; all of these contacts then belong to the retained,
other-missing, or exceptional part of (T). A formal degree ledger can
take \(\rho_B=1\), \(\mu\ge N\), and, for (a_B=1),
\(C(P)\ge4+2nN\). For (a_B\le0\), CAP contributes nothing from (B).
Thus the displayed degree, line-scheme, residual, generic-degree, and CAP
identities allow residuals growing linearly with (N).

Even the generic Jacobian relation at the boundary does not obstruct this
scaling. In a formal neighborhood with coordinates (t,u), set
\(z=u^N\), \(P=p(z)\), and, at the generic point where
\(P_u\ne0\),
\[
Q=q(z)+t/P_u.
\]
Then (dP\wedge dQ=-dt\wedge du). Taking (x=t^{-1}),
\(y=t^2u) gives (v_B(xy)=1) and
\(dx\wedge dy=-dt\wedge du); the residue degree is (N) and the
normal ramification index is one. For (a_B\le0), taking
\(x=t^{-1}\), (y=t^{a_B+1}+t^2u) has the same two-form and the
specified valuation sign. These are local rational-function models only:
they do not produce global polynomial (P,Q\), the actual finite
normalizer, or the marked-prime configuration. They show precisely why
the displayed local Jacobian and divisor equations alone do not force a
uniform (T_{i,B}) bound; they are not actual Keller-source
counterexamples.

## Scope and remaining source input

The closest uncontrolled term is
\(\mu_{\rm miss}(\Gamma_3)=\sum_B\rho_B\delta_B\), including its
distribution among primes of every sign, together with the full
non-(M_i) incidence (T_{i,B}). The retained source contributes the
unknown complementary degree \(\mu_{\rm ret}(\Gamma_3)\); no reviewed
estimate forces it to consume a fixed positive fraction of \(\mu\).
Likewise, etaleness controls intersections only at existing affine source
points. It does not assign each zero on a missing (B) to such a point,
bound the other missing and exceptional contacts, or force a lower bound
on the marked term \(3I_{i,B}\).

**Disposition:** NARROWED at author level. The complete divisor ledger,
generic degree, Jacobian order and CAP signs give the exact identities and
source-dependent aggregates above. The proposed source-uniform residual
bound remains OPEN. No actual Keller source is constructed or refuted; no
per-prime (T_{i,B}) bound, row-8c exclusion, m=9 conclusion, or JC2
conclusion follows. A decisive next input would be a bound on
\(\mu_{\rm miss}(\Gamma_3)\) or a source-derived lower bound on the
retained/marked contributions, with every exceptional intersection
specified.

## Frozen provenance and ownership

Working base: `608cbe36ec7d0fa6b5958ff065f3b2368058a3eb`.
The exact reviewed inputs and hashes are recorded in `freeze.json`. The
principal sources are the m=7 source-normalizer budget and its independent
review, the m=7 actual-source scheme-incidence and source-fibre packets and
reviews, and the global positive-(xy) CAP proof and review. This result
is an algebraic audit of those inputs; its local scaling control is not a
global source construction. Owned output:
`research/coord-20260924/queue/normalizer-divisors/m7-total-residual/`.
No PLAN, proof-graph, source, unrelated worktree path, commit, or push is
changed.
