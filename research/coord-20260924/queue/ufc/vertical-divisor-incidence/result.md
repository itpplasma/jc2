# UFC_SIGN: vertical point-centre coefficient and incidence

24 September 2026. **LOCAL COEFFICIENT THEOREM WITH SCOPE; UFC_SIGN remains
OPEN.**

## Source and claim

Fix one actual polynomial Keller pair
\(F=(P,Q):U=\mathbb A^2_{x,y}\to\mathbb A^2\), with
\(dP\wedge dQ=dx\wedge dy\). Let \(f:X\to\mathbb P^1_P\) be a smooth
projective model, isomorphic over this same \(U\), on which the complete
relative-canonical identity holds:
\[
\operatorname{div}(\eta)=\sum_D k_DD-\sum_E(q_E+1)E+\sum_W c_WW,
\qquad \eta=d_{X/P}Q. \tag{LC}
\]
Here every horizontal finite-valued boundary divisor \(D\), every horizontal
\(Q\)-pole \(E\), and every vertical boundary divisor \(W\) is retained.
Fix a finite value \(p\) and a vertical boundary divisor \(V\) over \(p\).
Resolve boundary incidences. The claim is a local formula for \(c_V\), followed
by its complete-fibre incidence equation. It tests whether a point-centred
vertical divisor supplies a sign or uniform bound absent from generic RH-P.

## Coefficient at a target point

Put \(m=\operatorname{ord}_V(P-p)\). At the generic point of \(V\), choose a
uniformizer \(s\) and a parameter \(t\) along \(V\). If
\(P-p=s^m a(s,t)\), with \(a\) a unit, then the pulled-back 1-form has
\(\operatorname{ord}_V(dP)=m-1\). For the coefficient in (LC), however, the
base factor is the frame \(dP_{\rm base}\) of \(\omega_{\mathbb P^1}\), which
is nonvanishing at finite \(p\). Thus \(\eta\) is the canonical-line section
\((dP\wedge dQ)\otimes(dP_{\rm base})^{-1}\), and
\[
\boxed{c_V=\operatorname{ord}_V(dP\wedge dQ).} \tag{1}
\]
The order \(m-1\) of the pulled-back differential as a 1-form on \(X\) is
not subtracted from a coefficient in
\(\omega_X\otimes f^*\omega_{\mathbb P^1}^{-1}\). Orders are measured in
local generators; changing one multiplies by a unit.

If \(V\) maps to a finite target point \((p,q)\), put
\(n=\operatorname{ord}_V(Q-q)>0\). Writing
\(Q-q=s^n b(s,t)\), with \(b\) a unit, the wedge expansion has order at
least \(m+n-1\). Define the nonnegative excess
\[
\epsilon_V^{\rm fin}:=\operatorname{ord}_V(dP\wedge dQ)-(m+n-1)\ge0.
\]
Then
\[
\boxed{c_V=m+n-1+\epsilon_V^{\rm fin}\ge1.} \tag{2}
\]
The excess is the extra Jacobian vanishing after the two coordinate functions
both vanish along \(V\); the leading determinant may cancel.

For the point \((p,\infty)\), set \(w=1/Q\) and
\(n=\operatorname{ord}_V(w)>0\). Since
\(dP\wedge dQ=-w^{-2}dP\wedge dw\), define
\[
\epsilon_V^{\infty}:=\operatorname{ord}_V(dP\wedge dw)-(m+n-1)\ge0.
\]
The same expansion, now followed by the pole factor \(w^{-2}\), gives
\[
\boxed{c_V=m-n-1+\epsilon_V^{\infty}.} \tag{3}
\]
There is no sign for this coefficient from the local order calculation. For
a vertical prime with \(Q|_V\) finite and nonconstant, its residue varies
along \(V\), \(\operatorname{ord}_V(dP\wedge dQ)=m-1\), and this convention
gives \(c_V=m-1\). It does not apply to either point-centred case (2) or
(3).

## Complete incidence and self-intersection equation

Write the complete finite fibre as
\[
F_p=\sum_{A\in\mathcal A_p}A+\sum_{W\in\mathcal V_p}m_WW,
\qquad m_A=1.
\]
Let
\[
\begin{aligned}
H_V&=\sum_D k_D(D\cdot V)-\sum_E(q_E+1)(E\cdot V),\\
R_V&=\sum_{W\ne V}c_W(W\cdot V),\\
\Theta_V&=\sum_{A\in\mathcal A_p}(A\cdot V)
       +\sum_{W\ne V}m_W(W\cdot V).
\end{aligned}
\]
These sums retain every horizontal divisor and every other vertical
coefficient. Adjunction, (LC), and \(F_p\cdot V=0\) give
\[
H_V+c_VV^2+R_V=2p_a(V)-2-V^2,
\qquad m_VV^2=-\Theta_V.
\]
Equivalently,
\[
\boxed{m_V\bigl(H_V+R_V-2p_a(V)+2\bigr)
       =(1+c_V)\Theta_V.} \tag{4}
\]
Thus the target-point formulas specialize this exact relative-canonical
coefficient/incidence relation to
\[
\begin{array}{ll}
(p,q),\ q\in\mathbb A^1:&
m_V(H_V+R_V-2p_a(V)+2)
=(m+n+\epsilon_V^{\rm fin})\Theta_V,\\[2mm]
(p,\infty):&
m_V(H_V+R_V-2p_a(V)+2)
=(m-n+\epsilon_V^{\infty})\Theta_V.
\end{array} \tag{5}
\]
Because \(\Theta_V\ge0\), the finite-point case gives a sign for this one
**complete residual**: \(H_V+R_V-2p_a(V)+2\ge0\). It does not give a sign
for an individual branch term or for \(k_{D_0}\). At \((p,\infty)\), the
factor \(m-n+\epsilon_V^{\infty}\) has no fixed sign, so (5) gives no
branchwise sign there without an additional estimate on the excess.

The coefficient \(k_{D_0}(D_0\cdot V)\), when present, is only one summand
of \(H_V\). Other finite-valued horizontal terms have the same positive
orientation; all \(Q\)-pole terms have negative orientation; and \(R_V\)
contains every neighbouring vertical coefficient. Consequently (5) supplies
no upper bound on the marked term. On multiplying the component equations by
their fibre multiplicities and summing, every vertical term again cancels by
\(W\cdot F_p=0\); the result is generic RH-P. No new source-uniform bound on
\(k_{D_0}\) follows.

## Exact actual-source control at \((p,\infty)\)

Take the identity Keller pair \((P,Q)=(x,y)\), with
\(X_0=\mathbb P^1_P\times\mathbb P^1_Q\) and \(U=\mathbb A^2\). These
blowups are all on the boundary, so the model remains isomorphic over the
same actual source. Near \((p,\infty)\), use \(t=P-p\) and \(w=1/Q\).
The horizontal pole \(E=(Q=\infty)\) has \(q_E=1\) and coefficient \(-2\).
Blowing up \(t=w=0\) gives an exceptional vertical curve \(V_1\) with
\((m,n,\epsilon^\infty,c)=(1,1,0,-1)\).

This actual source also separates the two proposed coefficient conventions.
After the first blowup, blow up the intersection of the strict transforms of
\(A=(P=p)\) and \(V_1\). The new divisor \(V_2\) has chart
\(t=s^2u,\ w=s\), so \((m,n,\epsilon^\infty)=(2,1,0)\) and
\(\operatorname{ord}_{V_2}(dP\wedge dQ)=0\), hence \(c_{V_2}=0\) by (1).
The full fibre is \(A+V_1+2V_2\); its incidences are
\(A\cdot V_2=V_1\cdot V_2=E\cdot V_1=1\), and its self-intersections are
\(A^2=V_1^2=-2,\ V_2^2=-1\). With \(c_{V_1}=-1\), \(c_{V_2}=0\), and
the complete horizontal pole coefficient \(-2E\), the (VS) sides on
\(A,V_1,V_2\) are respectively \((0,0),(0,0),(-1,-1)\). The fibre
relations are \(-2+2=0\), \(-2+2=0\), and \(2(-1)+1+1=0\). At
\(A\cap V_2\), the pole of \(Q|_A\) has order one and the branchwise
correction is \((c_{V_2}-m_{V_2})I(A,V_2)=(0-2)\cdot1=-2\). Multiplicity
weighting gives the same RH-P total \(-2\).

This contradicts the subtraction formula
\(c_V=\operatorname{ord}_V(dP\wedge dQ)-(m_V-1)\) for the coefficient in
(LC). The discrepancy is the difference between the nonvanishing base-line
frame \(dP_{\rm base}\) and its image, the 1-form \(dP\) on \(X\), whose
order is \(m_V-1\). In the local model \(P=u^m,Q=t\), the canonical-line
frame is \((du\wedge dt)\otimes(dP_{\rm base})^{-1}\), while the section
corresponding to \(dQ\) is
\(m u^{m-1}(du\wedge dt)\otimes(dP_{\rm base})^{-1}\). The class of \(dt\)
in the torsion-free relative differential extension is a unit instead; using
that extension changes the divisor convention and requires rederiving (VS).
The upstream claim needing separate audit is
`global-residual-bound/result.md`, lines 86–92: it asserts \(c_V=0\) for
finite, nonconstant \(Q|_V\), whereas (1) gives \(c_V=m_V-1\). The exact
identity-source control here is at \((p,\infty)\); it does not itself
instantiate the finite, nonconstant-\(Q|_V\) case. Its frozen upstream packet
is `global-residual-bound/freeze.json` (SHA256
`523187cfd5e81283ad1c2662c8c4635690716513b5ed2de3d933a23f2f22a266`). This
packet records the convention conflict and point-control; it does not edit or
independently re-review that upstream result.

Now repeatedly blow up a smooth point on the newest exceptional, away from
its neighbouring components. For the resulting chain, charts at the newest
component \(V_j\) are
\[
t=s,\quad w=su_1\ (j=1),\qquad
t=s,\quad w=s+s^ju_j\ (j\ge2).
\]
Hence \(m_j=n_j=1\), \(\operatorname{ord}_{V_j}(dt\wedge dw)=j\),
\(\epsilon_{V_j}^{\infty}=j-1\), and \(c_{V_j}=j-2\) (including
\(c_{V_1}=-1\)). For a chain of length \(N\ge2\), every fibre multiplicity
is one; its incidence graph is
\(A-V_1-\cdots-V_N\), with \(E\) meeting \(V_1\). The self-intersections
are \(A^2=-1\), \(V_j^2=-2\) for \(j<N\), and \(V_N^2=-1\). The
coefficients satisfy every vertical equation: at \(V_1\),
\(2-2=0= -2-V_1^2\); at an interior \(V_j\),
\(-2(j-2)+(j-3)+(j-1)=0= -2-V_j^2\); and at \(V_N\),
\(-(N-2)+(N-3)=-1= -2-V_N^2\) (for \(N=2\), the last expression is
\(0-1=-1\)). The fibre relation holds at each vertex by its displayed
self-intersection and incidence numbers.

At the affine component \(A\), \(Q|_A\) has one simple pole at
\(A\cap V_1\). Its signed differential order is \(-2\), exactly the
branchwise correction \((c_{V_1}-m_{V_1})I(A,V_1)=(-1-1)\cdot1\). The
generic fibre has genus zero, and its sole horizontal pole contributes
\(-2\) to RH-P. The multiplicity-weighted sum of all special-component
equations is also \(-2\); the vertical coefficients cancel exactly.
Yet \(c_{V_N}=N-2\) is unbounded as the allowed boundary resolution is
refined, with this same actual source and unchanged generic RH-P. This is a
model-dependence control, not an actual-source example with a marked finite
horizontal \(D_0\).

The sign failure at \((p,\infty)\) is also exact. Instead of the generic
second blowup above, blow up the intersection of \(V_1\) with the strict
transform of \(w=0\). In the new chart \(t=r,w=r^2v\), the new divisor
\(V_2\) has \((m,n,\epsilon^\infty,c)=(1,2,0,-2)\). Now
\(A-V_1-V_2-E\) is the incidence chain, with \(E\) horizontal; all fibre
multiplicities are one, \(A^2=-1,V_1^2=-2,V_2^2=-1\), and
\((c_{V_1},c_{V_2})=(-1,-2)\). The component equations on \(A,V_1,V_2\)
have left and right sides respectively \((-1,-1),(0,0),(-1,-1)\); the fibre relations
hold as well. For \(V_2\), \(\Theta=1\) and
\(H+R-2p_a+2=-2-1+2=-1=(1+c_{V_2})\Theta\). The same actual source and
RH-P therefore realize a negative complete residual at \((p,\infty)\).
The generic-point blowup chain above realizes positive residuals, while the
first divisor has zero residual factor. No sign is forced by (LC), (VS), the
fibre relation, and RH-P at this target infinity point.

## Exact gap and scope

The finite normalizer controls height-one valuations over target curves. It
does not control the exceptional excess \(\epsilon_V^\infty\) over a target
point, nor the complete neighbouring residual \(R_V\). The missing
source-global input is an estimate, on one fixed source model with its full
incidence data, that relates this excess and the pole/fibre residual to the
marked branch contacts of \(D_0\). It must retain all \(D,E,W,A\) terms;
generic RH-P removes precisely the vertical information in (4). The
fixed-selector adapter still has the local correction
\((c_V-m_V)I_z(V,A)\), with no known sign at \((p,\infty)\).

This is a scoped no-go for deriving a new \(k_{D_0}\) bound from the listed
relative-canonical, fibre, contact, and generic RH-P identities alone. It is
not a non-implication theorem for all nonlinear source geometry, and it does
not exhibit a Keller source with positive \(k_{D_0}\) or a finite-valued
horizontal \(D_0\). The local theorem and exact identity-source controls add
no UFC_SIGN or JC2 conclusion.

- **Exact first gap:** source-global control of \(\epsilon_V^\infty\) and the
  complete residual in (4) for target-point vertical divisors on a fixed
  source resolution, coupled to the normalized \(D_0\)-branch contacts.
- **Next test:** on one actual source with a marked finite-valued \(D_0\),
  compute (1)–(5) at a finite critical \(p\), including every divisor over
  \((p,\infty)\), and derive a source estimate invariant under further
  boundary blowups.
- **Non-claims:** no bound on \(k_{D_0}\), no sign for the infinity-point
  residual, no arbitrary realization of local coefficients, and no JC2
  result.

## Provenance

The exact base, inputs, result digest, and candidate-patch digest are recorded
in `freeze.json`. Only this package directory is owned. No PLAN or proof-graph
edit, commit, or push was made.
