# UFC_SIGN: polar-gap contact ledger and infinity-refinement obstruction

25 September 2026. **SCOPED SOURCE IDENTITIES AND NO-GO; UFC_SIGN remains OPEN.**

## Source profile and exact scope

Fix one actual polynomial Keller pair
\[
F=(P,Q):\mathbb A^2_{x,y}\to\mathbb A^2_{P,Q},\qquad
dP\wedge dQ=dx\wedge dy.
\]
Assume the reviewed G10b survivor: a horizontal \(Q\)-pole
\(E_*\in H_P\) with \(q_*=-v_{E_*}(Q)>M_*:=\max(-v_{E_*}(x),-v_{E_*}(y))\ge1\),
and a distinct strongly non-equisingular common dicritical \(D_0\) with
\(d_P(D_0),d_Q(D_0)\ge2\). Put \(\delta_*=q_*-M_*\ge1\). Use one smooth
projective model, isomorphic over this same source, with the complete relative
divisor identity
\[
\operatorname{div}(d_{X/P}Q)=\sum_{D\in\mathcal D}k_DD
 -\sum_{E\in\mathcal E}(q_E+1)E+\sum_{V\in\mathcal V}c_VV.\tag{LC}
\]
Every horizontal finite-valued divisor, every horizontal \(Q\)-pole, and every
vertical coefficient is retained. The identities below are conditional on
the reviewed LC, branchwise-contact, RH-P, and target-point coefficient
adapters in the cited evidence.

The full finite normalizer gives \(k_D=e_D-1\le\mu-1\) for every finite-valued
horizontal \(D\), including \(D_0\). In particular, it caps the marked
coefficient but not its projection degree or the point-centred vertical
coefficients. The gap gives \(q_*=M_*+\delta_*\ge2\).

## Same-source coupling that survives complete summation

Let \(d_P(T)\) denote the degree of \(P|_T\) for a horizontal divisor. On the
geometric generic fibre components \(C_i\) of genera \(g_i\), the complete
RH-P identity is
\[
\boxed{\sum_{D\in\mathcal D}d_P(D)k_D
 =\sum_{E\in\mathcal E}(q_E+1)d_P(E)+2\sum_i(g_i-1).}\tag{1}
\]
Isolating the marked polar divisor without dropping any other term gives
\[
\boxed{\begin{aligned}
k_{D_0}d_P(D_0)+\sum_{D\ne D_0}d_P(D)k_D
={}&(M_*+\delta_*+1)d_P(E_*)\\
&+\sum_{E\ne E_*}(q_E+1)d_P(E)+2\sum_i(g_i-1).
\end{aligned}}\tag{2}
\]
Thus the actual source profile supplies the lower polar contribution
\((q_*+1)d_P(E_*)\ge3d_P(E_*)\), alongside the full finite-divisor and
genus terms. Applying the reviewed coefficient caps yields only the complete
scalar inequality
\[
3d_P(E_*)+\sum_{E\ne E_*}(q_E+1)d_P(E)+2\sum_i(g_i-1)
\le (\mu-1)\sum_{D\in\mathcal D}d_P(D).\tag{3}
\]
No term in (1)–(3) is a pointwise sign statement. The genus sum can be
negative, and the other degrees remain part of the source data.

Now let \(p\) be a finite critical value of \(P|_{D_0}\), and write the
complete special fibre
\[
F_p=\sum_{A\in\mathcal A_p}A+\sum_{V\in\mathcal V_p}m_VV.
\]
For the normalized incidences set \(N_A=D_0\cdot A\) and
\(M_V=D_0\cdot V\). The branchwise fibre equation gives the complete contact
budget
\[
\boxed{d_P(D_0)=\sum_{A\in\mathcal A_p}N_A+
                    \sum_{V\in\mathcal V_p}m_VM_V.}\tag{4}
\]
In particular, contact carried only by vertical components stays in the
vertical summand. For each affine component, the complete residual is
\[
\boxed{\begin{aligned}
\Gamma_A^{\rm tot}
={}&\sum_{D\ne D_0}k_D(D\cdot A)
 -\sum_{E\in\mathcal E}(q_E+1)(E\cdot A)
 +\sum_{V\in\mathcal V_p}c_V(V\cdot A)+A^2\\
={}&2g_A-2-k_{D_0}N_A.
\end{aligned}}\tag{5}
\]
The first line retains every other horizontal divisor and every vertical
coefficient; the last term \(+A^2\) is the complete correction from all
other affine and vertical fibre components. For every vertical \(V\), the
unweighted component equation is likewise
\[
k_{D_0}M_V+\sum_{D\ne D_0}k_D(D\cdot V)
 -\sum_E(q_E+1)(E\cdot V)+\sum_Wc_W(W\cdot V)
=2p_a(V)-2-V^2.\tag{6}
\]
Weighting (5)–(6) by the fibre multiplicities cancels all vertical terms and
returns (1), so it cannot control the vertical split in (4). These identities
couple the strong-common profile, the positive polar gap, and the complete
contact budget on the same source, but they leave the residuals in (5)–(6)
unbounded by the displayed scalar data.

## Blowup law at target infinity

Let \(V\) be a smooth vertical boundary component over \((p,\infty)\) on a
model where \(P\) and \(w=1/Q\) are resolved. At a generic point of \(V\), put
\[
m=\operatorname{ord}_V(P-p)>0,\qquad
n=\operatorname{ord}_V(w)>0,\qquad
\epsilon=\operatorname{ord}_V(dP\wedge dw)-(m+n-1)\ge0.
\]
Then \(c_V=\operatorname{ord}_V(dP\wedge dQ)=m-n-1+\epsilon\). Choose a
smooth point of \(V\) away from all other boundary curves and blow it up.
Call the exceptional divisor \(V'\). This is a boundary-only blowup, so the
original affine source is unchanged. The new divisor still maps to
\((p,\infty)\), and its orders are \(m,n\). Since
\(\omega_{X'/\mathbb P^1}\simeq\pi^*\omega_{X/\mathbb P^1}\otimes\mathcal O(V')\),
the relative-canonical coefficient is \(c_{V'}=c_V+1\). Therefore
\[
\boxed{\epsilon_{V'}=\epsilon_V+1,\qquad c_{V'}=c_V+1.}\tag{7}
\]

Define the complete neighbouring residual from the target-point incidence
identity by
\[
\mathcal R_W=H_W+R_W-2p_a(W)+2,
\]
where \(H_W\) includes every horizontal finite and polar divisor and
\(R_W=\sum_{Z\ne W}c_Z(Z\cdot W)\) includes every neighbouring vertical
coefficient. The generic blowup center misses the horizontal divisors, so
\(H_{V'}=0\); the only neighbour of \(V'\) is the strict transform of \(V\),
and \(p_a(V')=0\). Hence \(R_{V'}=c_V\), and
\[
\boxed{\mathcal R_{V'}=c_V+2=m-n+\epsilon_V+1.}\tag{8}
\]
The fibre multiplicity of \(V'\) equals that of \(V\), and its only
neighbouring fibre component is \(V\), so (8) also agrees with the complete
incidence formula
\(m_{V'}\mathcal R_{V'}=(1+c_{V'})\Theta_{V'}\).

Repeating at generic points on the newest exceptional gives, on the same
source, \(\epsilon_r=\epsilon_0+r\) and
\(\mathcal R_{V_r}=m-n+\epsilon_0+r\). These blowups can avoid the strict
transforms of \(D_0\) and \(E_*\); their restriction degrees, \(k_{D_0}\),
\(q_*-M_*\), \(\mu\), and the affine open set are unchanged. For each finite
\(p\), the affine fibre has a component \(A\) and \(Q|_A\) is nonconstant by
the Keller identity; a pole of its projective normalization lies over
\((p,\infty)\), where boundary blowups can create such a \(V\) if needed.

This proves a precise limitation: the raw infinity excess and complete
neighbouring residual have no source-invariant upper bound on arbitrary
allowed resolutions, even while the marked G10b data are kept fixed. It does
not show that a residual on a chosen minimal model, or a vertical component
meeting \(D_0\), is unbounded. The identity-source controls in the reviewed
vertical-point packet separately show that both signs can occur at infinity;
they have no marked strong common divisor and are not a Keller counterexample
to the G10b profile.

## Why the finite-point sign does not yet consume the polar gap

For \(V\) mapping to a finite target point \((p,q)\), set
\(n=\operatorname{ord}_V(Q-q)>0\) and retain its excess \(\epsilon_V^{\rm fin}\).
The reviewed coefficient/incidence theorem gives
\[
c_V=m_V+n-1+\epsilon_V^{\rm fin},\qquad
\boxed{\mathcal R_V=H_V+R_V-2p_a(V)+2
 =\frac{m_V+n+\epsilon_V^{\rm fin}}{m_V}\Theta_V\ge0.}\tag{9}
\]
This is a source-valid sign for the complete residual of that one
point-centred component. But \(k_{D_0}(D_0\cdot V)\) is only one term of
\(H_V\), while \(R_V\) contains all neighbouring \(c_W\). Solving (9) for
the marked term gives the exact, non-signing identity
\[
\begin{aligned}
k_{D_0}(D_0\cdot V)={}&
 \frac{m_V+n+\epsilon_V^{\rm fin}}{m_V}\Theta_V+2p_a(V)-2\\
&-\sum_{D\ne D_0}k_D(D\cdot V)
 +\sum_E(q_E+1)(E\cdot V)-R_V.
\end{aligned}\tag{10}
\]
Thus the sign alone gives no upper bound on the marked contact or a sign for
an individual branch. The positive gap divisor \(E_*\) lies over \(Q=\infty\);
on a model resolving the target map it does not meet a vertical divisor over
a finite \((p,q)\). Its contribution is instead retained in the infinity
equations, where (7)–(8) show the excess and neighbouring residual are
uncontrolled by this calculation. The branchwise contact adapter also leaves
vertical-only branches in (4), rather than assigning them to finite-Q
ramification on an affine component.

For a vertical component with finite, nonconstant \(Q|_W\), the corrected
canonical coefficient is \(c_W=m_W-1\), so its net affine BTR correction
is \((c_W-m_W)I_z(W,A)=-I_z(W,A)\). This term, together with other affine
fibre intersections and the full vertical-neighbour sum, blocks promotion of
(9) to a branchwise sign by simply reading \(c_V\ge0\). No term has been
deleted in (6), (9), or (10).

## Disposition, controls, and nonclaims

- **New exact result:** (7)–(8), the same-source boundary blowup law for
  infinity excess and the complete neighbouring residual.
- **Useful narrowing:** (1)–(6) give the complete coupling of the strong
  common divisor, the polar gap, and the all-component contact budget. The
  finite-point sign (9) is exact but has no consumer for the marked gap among
  the reviewed equations; the marked polar divisor lies in the infinity
  stratum, whose raw residual is resolution-dependent.
- **Hostile controls preserved:** the strong-common rational full-J family is
  not polynomial on all of \(\mathbb A^2\); G10c's degree-one ledger is only
  a formal scalar specialization; no surface critical point on \(E\) does
  not force \(\deg(P|E)=1\); and the identity automorphism forbids adding
  every completion DVR to the full-normalizer membership test.
- **No-go scope:** no source-uniform estimate on a fixed minimal model, no
  pointwise \(\Gamma_A(z)\) sign, no bound on the infinity excess at a
  canonical model, no positive-gradient source, no G09 exclusion, and no
  JC2 conclusion.
- **Reopening condition:** a source theorem must control the target-infinity
  excess together with its complete neighbouring residual on a specified
  model invariant, or give a branch-labelled transfer from (9) to the marked
  G10b polar gap while retaining all \(D,E,V\), affine components, and
  vertical-only contacts.

Only this owned job path is written. No graph, queue, PLAN, shared rule,
status, commit, or push is changed. No independent review is claimed.

## Evidence read

The derivation uses the exact reviewed packets listed in the live job capsule:
the G10b and G10d source boundaries, the corrected G10c scalar review, the
strong-common and finite-ramification controls, the complete vertical
specialization and its empty-vector falsifier, the branchwise contact adapter,
the full-normalizer residual audit, the target-point vertical coefficient
theorem/review, the vertical left-kernel audit, and the cross-component
normalizer no-go. The earlier `minimal-output` and `intersection-covariance`
packets in this package were also read. In particular, the superseded
`c_V=0` assertion for finite nonconstant \(Q|_V\) is not used; (LC) retains
the corrected \(c_V=m_V-1\) term.
