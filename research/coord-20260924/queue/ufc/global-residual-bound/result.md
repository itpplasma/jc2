# UFC_SIGN: finite-normalizer cap on the complete affine residual

24 September 2026. **SOURCE-VALID SIGNED AGGREGATE BOUND WITH SCOPE.** The
pointwise residual, its sign, and the vertical exceptional residual remain
open.

## Exact source, model, and added source input

Fix one actual polynomial Keller pair
\[
 F=(P,Q):U=\mathbb A^2_{x,y}\longrightarrow Y=\mathbb A^2_{P,Q},
 \qquad dP\wedge dQ=dx\wedge dy.
\]
Put \(S=\mathbb C[x,y]\), \(R=\mathbb C[P,Q]\),
\(K=\operatorname{Frac}(R)\), \(L=\operatorname{Frac}(S)\), and
\(\mu=[L:K]\). Let \(N\) be the **full integral closure** of \(R\) in
\(L\), \(X_N=\operatorname{Spec}N\), and \(\pi:X_N\to Y\) the finite
normalization map. The original source \(U\) embeds as the open immersion
\(j:U\hookrightarrow X_N\), and \(F=\pi\circ j\). These are the original
source and common normalizer; no rational replacement is made.

Use the same smooth projective resolution \(f:X\to\mathbb P^1_P\),
isomorphic over this \(U\), and the complete relative-canonical divisor
identity (LC) from the reviewed UFC branchwise adapter. Mark a horizontal
boundary divisor \(D_0\) on which \(P\) is nonconstant and \(Q\) is finite
at the generic point. Fix a finite critical value \(p\) of \(P|_{D_0}\),
resolve all incidences, and write
\[
 F_p=\sum_{A\in\mathcal A_p} A+\sum_{V\in\mathcal V_p}m_VV,
 \qquad m_A=1.
\]
Every divisor in (LC), every fibre component, every branch, and every
intersection correction below is retained. The result is conditional on
these exact model conventions and the already reviewed LC/BTR/RH-p adapter.

## New normalizer adapter: \(k_{D_0}\le\mu-1\)

Let \(v=v_{D_0}\) be the normalized divisorial valuation of \(L\). Since
both target coordinates are finite at the generic point of \(D_0\),
\(R\subset\mathcal O_v\). The valuation ring is integrally closed, so it
also contains \(N\). Let
\[
 \mathfrak p=\{a\in N:v(a)>0\}\subset N.
\]
The residue of \(P\) is nonconstant on \(D_0\), hence transcendental over
\(\mathbb C\). The center \(\mathfrak p\) therefore has residue
transcendence degree one and height one in the finite surface \(X_N\).
Normality makes \(N_{\mathfrak p}\) a DVR. It is contained in \(\mathcal O_v\),
and both have fraction field \(L\), so the two DVRs are equal. Thus \(D_0\)
is the actual height-one prime of the full finite normalizer over its target
image curve \(B_0\subset Y\), not an auxiliary completion valuation.

Let \(e_0\) be its ramification index over the DVR at the generic point of
\(B_0\), and let \(f_0\) be its residue degree. The finite extension
\(L/K\) gives \(e_0f_0\le\mu\), in particular \(e_0\le\mu\). At the
generic point of \(B_0\), choose a local equation \(u\) and a separating
parameter \(t\) along the curve. In characteristic zero the residue
extension is separable; locally \(u=s^{e_0}\cdot\text{unit}\) for a
uniformizer \(s\) of \(D_0\), while \(dt\) is generically nonzero along the
residue curve. Hence
\[
 \operatorname{ord}_{D_0}(dP\wedge dQ)=e_0-1.
\]
Using the exact Keller identity \(dP\wedge dQ=dx\wedge dy\), the LC
coefficient is therefore
\[
 \boxed{k_{D_0}=e_0-1\in\{0,1,\ldots,\mu-1\}.} \tag{N}
\]
This transfer requires \(P|D_0\) nonconstant and \(Q\) finite. It does not
apply to a \(Q\)-pole or to a vertical divisor with \(P\) constant.

The same argument bounds \(k_D=e_D-1\le\mu-1\) for every other
finite-valued horizontal divisor \(D\). There is a separate infinity-chart
version for a horizontal \(Q\)-pole \(E\). Compactify the target as
\(\overline Y=\mathbb P^1_P\times\mathbb P^1_Q\) and normalize this same
target function field extension in \(L\). Since \(P|_E\) is nonconstant,
the valuation is over the generic point of \(Q=\infty\); therefore
\(q_E=-v_E(Q)\) is its DVR ramification index and \(q_E\le\mu\). In the
local coordinate \(w=1/Q\),
\(dP\wedge dQ=-w^{-2}dP\wedge dw\); the pullback has order
\(-2q_E+(q_E-1)=-(q_E+1)\), exactly the horizontal pole coefficient in
(LC). This cap is for horizontal poles only. A vertical \(Q\)-pole over
\((p,\infty)\) has center a target point, not the generic \(Q=\infty\) DVR,
and is not covered.

For a vertical component \(V\) with
\(P=p\) and \(Q|_V\) finite and nonconstant, its valuation also lies over
the finite target curve \(P=p\). If \(m_V=\operatorname{ord}_V(P-p)\),
then \(\operatorname{ord}_V(dx\wedge dy)=m_V-1\) and
\(\operatorname{ord}_V(dP)=m_V-1\); consequently its relative coefficient
is \(c_V=0\). This last statement does not cover a vertical divisor
contracted to a finite target point or lying over \((p,\infty)\).

## Complete BTR ledger and signed aggregate on every affine component

For an arbitrary \(A\in\mathcal A_p\), let \(\widetilde A\) be its smooth
projective normalization, \(q_A=Q|_{\widetilde A}\), and \(g_A\) its
genus. For every point \(z\in\widetilde A\), retain the complete
branchwise identity
\[
\begin{aligned}
 \rho_A(z)={}&k_{D_0}I_z(D_0,A)
 +\sum_{D\ne D_0}k_DI_z(D,A)
 -\sum_E(q_E+1)I_z(E,A)\\
 &+\sum_{V\in\mathcal V_p}c_VI_z(V,A)
 -\sum_{C\in\mathcal A_p\sqcup\mathcal V_p,\ C\ne A}
      m_CI_z(C,A),
\end{aligned} \tag{BTR}
\]
where \(m_C=1\) for affine components and is the actual fibre multiplicity
for vertical components. Thus
\[
 \Gamma_A(z)=\sum_{D\ne D_0}k_DI_z(D,A)
 -\sum_E(q_E+1)I_z(E,A)
 +\sum_Vc_VI_z(V,A)
 -\sum_{C\ne A}m_CI_z(C,A)
\]
still contains every other finite horizontal divisor, every horizontal
\(Q\)-pole, every vertical coefficient, and every other affine/vertical
fibre intersection. At \(A\cap V\), the net displayed contribution remains
\((c_V-m_V)I_z(V,A)\), with all other terms present.

The closure of \(A\) in \(X_N\) is a component of the finite fiber over
\(P=p\), so the finite map gives \(d_A=\deg(q_A)\le\mu\). On the affine
part of \(A\), Keller nonvanishing gives \(dq_A\ne0\), so
\(\rho_A\) is supported on the complete boundary \(\partial\widetilde A\).
Write \(d_A=\deg(q_A)\), let \(r_A\) be its number of distinct poles, and
let \(n_z\) be the pole order at a pole. The reviewed RH-p identity and the
complete pole divisor give
\[
 \sum_{q_A(z)\ne\infty}(e_z^Q-1)=d_A+r_A+2g_A-2,
 \qquad
 \sum_{q_A(z)=\infty}(n_z+1)=d_A+r_A.
\]
Subtracting these two complete ledgers (so no pole or other branch is
discarded) yields
\[
 \sum_{z\in\partial\widetilde A}\rho_A(z)=2g_A-2.
\]
Set \(N_A=D_0\cdot A=\sum_z I_z(D_0,A)\), with every normalized
intersection branch counted. Summing BTR over the whole normalized boundary
therefore gives the exact complete-residual formula
\[
 \boxed{\Gamma_A^{\mathrm{tot}}:=\sum_{z\in\partial\widetilde A}\Gamma_A(z)
       =2g_A-2-k_{D_0}N_A.} \tag{R-A}
\]
The same complete sum can be read directly from every BTR term:
\[
 \Gamma_A^{\mathrm{tot}}=
 \sum_{D\ne D_0}k_D(D\cdot A)
 -\sum_E(q_E+1)(E\cdot A)
 +\sum_{V\in\mathcal V_p}c_V(V\cdot A)+A^2. \tag{R-A-full}
\]
Here the final \(+A^2\) is exactly
\(-\sum_{C\ne A}m_C(C\cdot A)\), using the complete relation
\(F_p\cdot A=0\); it does not discard the other affine components or any
vertical multiplicity. The coefficient caps above leave the incidence
numbers and the vertical components over target points as genuine terms.
Together with (N), this is a genuine source-level signed bound:
\[
 \boxed{2g_A-2-(\mu-1)N_A\le\Gamma_A^{\mathrm{tot}}\le2g_A-2.} \tag{B-A}
\]
It applies separately to **every** affine component \(A\in\mathcal A_p\),
not only the component selected in the earlier adapter. It is an aggregate
bound on the complete \(\Gamma_A\), not a pointwise bound on \(\Gamma_A(z)\)
or a sign assertion.

## All-component contact ledger, including vertical-only branches

For each normalized branch \(b\) of \(D_0\) over \(p\), retain the full
fibre equation
\[
 e_b=\sum_{A\in\mathcal A_p}\iota_b(A)
       +\sum_{V\in\mathcal V_p}m_V\iota_b(V).
 \tag{C}
\]
Let \(d_0=\deg(P|_{\widetilde D_0})\),
\(N_A=D_0\cdot A\), and \(M_V=D_0\cdot V=\sum_{b\mapsto p}\iota_b(V)\).
The finite map \(P|_{\widetilde D_0}:\widetilde D_0\to\mathbb P^1\) gives
\(\sum_{b\mapsto p}e_b=d_0\). Consequently
\[
 \boxed{\sum_{A\in\mathcal A_p}N_A+
        \sum_{V\in\mathcal V_p}m_VM_V=d_0.} \tag{I}
\]
In particular every affine or vertical contact is bounded by this same
source invariant, and the entire \(D_0\)-coefficient contribution to the
vertical component equations is bounded by
\[
 0\le k_{D_0}\sum_Vm_VM_V\le(\mu-1)d_0.
\]
This controls the marked contact budget on all components at once. It does
not assign a vertical-only branch to an affine \(q_A\) ramification point.

The full vertical equation remains, for each \(V\in\mathcal V_p\),
\[
 k_{D_0}M_V+\sum_{D\ne D_0}k_D(D\cdot V)
 -\sum_E(q_E+1)(E\cdot V)
 +\sum_{W\in\mathcal V_p}c_W(W\cdot V)
 =2p_a(V)-2-V^2, \tag{VS-V}
\]
and the complete fibre relation remains
\[
 m_VV^2=-\sum_{W\ne V}m_W(W\cdot V)
         -\sum_{A\in\mathcal A_p}(A\cdot V). \tag{FR-V}
\]
Thus the same coefficient cap bounds the \(D_0\)-contact term on each
vertical component, while the complete vertical residual, self-intersection,
pole terms, and exceptional \(c_W\) terms remain visible and uncontrolled.

## Exact limit on stronger bounds

The existing scalar controls (RH-p, the multiplicity-weighted sum, and
rational linear elimination of the \(c_V\)) do not give (N): (N) uses the
valuation center on the actual finite normalizer and the degree \(\mu\).
The closest hostile full-J family has \(k_{D_0}=n-1\) and \(\mu=n\), so it
is numerically consistent with this cap; it is rational with poles on the
affine source and does not have the required polynomial source open in the
full normalizer. The present result does not treat that rational family as a
source counterexample.

The marked intersection \(N_A\) and its all-component distribution cannot be
replaced in this derivation by the field degree alone: the only immediate
contact cap is \(N_A\le d_0\), and the premises give no bound for \(d_0\) in
terms of \(\mu\). Here is a source-compatible falsifier of a proposed
\(\mu\)-only cap on the **total** contact budget. Starting with any actual
source and marked \(D_0\) satisfying the hypotheses, if \(Q|_{D_0}\) is
nonconstant replace the target coordinates by
\((P_N,Q_N)=(P+Q^N,Q)\); if \(Q|_{D_0}\) is constant, use
\((P_N,Q_N)=(Q+P^N,-P)\). Each is a determinant-one polynomial target
automorphism. It preserves the same source \(\mathbb C[x,y]\), the same
field extension and \(\mu\), the same full normalizer, the same finite-valued
boundary valuation, and \(k_{D_0}\). The new first coordinate remains
nonconstant on \(D_0\), and its degree there grows without bound with \(N\).
For degree greater than one it has finite critical values in characteristic
zero. Thus the complete contact budget \(d_0=\sum_A N_A+\sum_Vm_VM_V\) is
not bounded by \(\mu\) across the target-automorphism orbit of one
hypothetical actual source with this boundary. This does not prove that a
particular \(N_A\) is unbounded, refute (R-A), or construct a noninvertible
Keller pair; it shows why the marked intersection and its all-component
incidence split (I) must remain explicit.

The smallest further source data needed to turn this aggregate into a
branchwise estimate are the marked numbers \(N_A,M_V\) and the assignment
\(\iota_b(C)\) for every branch and every fibre component. A bound on the
remaining vertical residual additionally needs control of the relative
canonical coefficients on vertical divisors mapping to target codimension-two
points (including \((p,\infty)\)) and their incidence/self-intersection
data. The finite normalizer only identifies codimension-one valuations over
target curves; it gives no such bound on divisors contracted to points.

## Scope, falsifier, and next test

- **Exact source and claim:** one original polynomial Keller pair as above;
  bound the complete signed residual on each affine component after separating
  the fixed \(D_0\), and account for the full contact budget on every affine
  and vertical component over the same critical value.
- **First remaining gap:** no pointwise or sign control for \(\Gamma_A(z)\),
  no bound on the vertical residual in (VS-V), and no branch assignment beyond
  the exact all-component equation (C).
- **Cheap decisive check:** for an explicit polynomial Keller pair with such
  a \(D_0\), identify its prime in the full normalizer and compute its
  ramification index \(e_0\); verify \(\operatorname{ord}_{D_0}(dx\wedge dy)
  =e_0-1\le\mu-1\). On every affine component, independently sum all LC/BTR
  terms, including every \(E,V,C\), and check (R-A). A single failure
  falsifies this adapter. The target-shear construction above exactly
  falsifies any claimed replacement of \(N_A\) by \(\mu\) alone.
- **Next test:** for one actual source and one finite critical \(p\), freeze
  one selector and tabulate every normalized branch of \(D_0\), every affine
  component, every vertical component, all pole points, all intersections,
  and every \(c_V\). Check (C), (I), (R-A), (VS-V), and (FR-V) on that same
  resolution; then seek a new source theorem for the codimension-two vertical
  discrepancy.
- **Nonclaims:** no pointwise bound on \(\Gamma_A\), no sign exclusion, no
  source-uniform bound independent of \(g_A,N_A,d_0\), no control of the
  exceptional vertical discrepancy from \(\mu\), no positive-order source
  example, and no JC2 conclusion.
- **Disposition:** PROVED CHECKPOINT WITH SCOPE for (N), (R-A), (B-A), and
  the all-component contact accounting; UFC_SIGN remains OPEN.
- **Sharpness / wall:** before L3; after L3. The result supplies a new finite
  coefficient range but does not make the full residual finite or rigid.
  Wall remains unknown.
- **Owned output:** only
  `research/coord-20260924/queue/ufc/global-residual-bound/`. No PLAN, proof
  graph, route ledger, or other worker path is edited; no commit or push.

## Provenance and review status

The exact base commit and hashes of the cited source, reviewed adapter,
hostile control, this result, and the independent subclaim audit are recorded
in `freeze.json`. The independent Luna audit covered the finite horizontal
and horizontal-pole caps, the finite/nonconstant vertical adapter,
componentwise BTR including (R-A-full), the signed aggregates (R-A)/(B-A),
all-component contact identity (I), and the determinant-one target-shear
no-go, conditional on the cited actual-source open immersion and reviewed
LC/BTR/RH-p inputs. It did not re-review those upstream packages or UFC_SIGN
or JC2 as a whole. It certifies no pointwise residual bound, sign, or JC2
conclusion. No status is promoted.
