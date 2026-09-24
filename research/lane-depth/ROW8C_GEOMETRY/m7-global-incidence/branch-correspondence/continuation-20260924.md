# Branch correspondence for the m=7 line scheme

**Disposition: NARROWED; exact source-side incidence relation, unresolved
actual branch table.** On the frozen actual carrier, every B-line point has
an exact multibranch label in a common resolution: it is incident to the
completed affine-fibre branches through that same normalizer point, with its
remaining multiplicity recorded on vertical missing and exceptional
components. Roots of \(R(Q_B)\) off the line have no affine-fibre branch
incidence. The 4k family shows that such roots can exhaust the equation-level
root set, but is not an actual normalizer. Thus the symbolic correspondence is
source-valid; its source-specific branch labels and correction values remain
unknown.

## Carrier and root sets

Fix one actual m=7 split-chart Keller pair, its actual finite normalizer
\(\pi:Y\to\mathbb A^2_{P,Q}\), the retained source open set
\(X=\mathbb A^2_{x,y}\subset Y\), its two marked primes and cubics, the
actual third component \(\Gamma_3\), and each actual prime \(B\to\Gamma_3\).
Keep the common frame and \(g_1-g_0=c(P-x_*)\), \(c\ne0\), with
\(R(Y)=g_0(x_*,Y)=g_1(x_*,Y)\). On \(\widetilde B\), put
\[
\Delta_B=P_B-x_*,\qquad h_i=g_i(P_B,Q_B),\qquad
D_{*,B}=\operatorname{div}_0(\Delta_B),\quad
D_{R,B}=\operatorname{div}_0(R(Q_B)).
\]
Write the root divisor of R as \(\sum_\omega\mu_\omega[\omega]\), where
\(\sum_\omega\mu_\omega=2\), allowing one double root. Then every actual
root of \(R(Q_B)\) belongs to exactly one of
\[
Z_{R,B}^{\rm off}=\{b:R(Q_B)(b)=0,\ \Delta_B(b)\ne0\},\qquad
Z_{R,B}^{\rm line}=\{b:R(Q_B)(b)=0,\ \Delta_B(b)=0\}.
\]
Only \(Z_{R,B}^{\rm line}\) can correspond to the affine fibre. The reviewed
ideal identity gives the exact common scheme
\[
G_B=D_{*,B}\wedge D_{R,B}=D_{*,B}\wedge D_{0,B}
 =D_{*,B}\wedge D_{1,B}=D_{0,B}\wedge D_{1,B}.
\tag{1}
\]
Every line point outside \(Z_{R,B}^{\rm line}\) has both cubic restrictions
nonzero. At an off-line root of R, the point is not in the fibre \(P=x_*\);
the resultant says only that the two cubic restrictions cannot both vanish
there.

## Actual normalization map and branch labels

On each component \(C_j\) of the actual affine fibre \(P=x_*\), the
restriction \(Q_j=Q|_{C_j}\) is étale and nonconstant. Let \(\bar C_j\) be
its smooth projective completion and \(\bar Q_j:\bar C_j\to\mathbb P^1\)
its extension. For a boundary point \(\gamma\in\bar C_j\) with finite
value \(\bar Q_j(\gamma)=\omega\), properness of the finite map \(Y\to
\mathbb A^2_{P,Q}\) gives its actual image \(y_{j,\gamma}\in Y\) over
\((x_*,\omega)\). Several \((j,\gamma)\) may have the same target value;
all are retained as separate labels.

Take a common embedded resolution \(\rho:\mathcal X\to Y\) of the
normalizer boundary, \(P-x_*\), both cubics, and the closures of all \(C_j\).
It separates local analytic branches. Write \(\widehat B\),
\(\widehat C_{j,\gamma}\) for the strict transforms. For every closed
\(b\in\widetilde B\) with \(\Delta_B(b)=0\), let \(\hat b\in\widehat B\)
be its point on the resolved strict transform. Define its actual branch
correspondence by
\[
\mathcal C_B(b)=\{(j,\gamma):\hat b\in\widehat C_{j,\gamma},\quad
     \bar Q_j(\gamma)=Q_B(b),\quad
     \rho(\hat b)=y_{j,\gamma}\}.
\tag{2}
\]
This is a relation, not a claimed bijection: it allows no fibre branch, one
branch, or several source components/branches at the same point. It gives a
branch label only when the actual strict transforms meet at the same point
of the common normalizer resolution. Equality of their target values alone
does not put them at that same normalizer point.

Let \(V\) run over all nonexceptional missing components of the full
transform of \(P-x_*\) and \(E\) over every exceptional component, with
actual coefficients \(m_V=\operatorname{ord}_V(P-x_*)\) and
\(e_E=\operatorname{ord}_E(P-x_*)\). Define
\[
\kappa_{B,b}=\sum_Vm_V I_{\hat b}(\widehat B,\widehat V)
          +\sum_Ee_E I_{\hat b}(\widehat B,E)\ge0.
\]
Every intersection at \(\hat b\) is retained. Each strict affine-fibre
component has coefficient one because \(P=x_*\) is smooth on X. Hence the
complete pointwise branch formula is
\[
\boxed{\operatorname{ord}_b(\Delta_B)=
 \sum_{(j,\gamma)\in\mathcal C_B(b)}
       I_{\hat b}(\widehat B,\widehat C_{j,\gamma})
       +\kappa_{B,b}.}
\tag{3}
\]
The formula is exhaustive even when \(\mathcal C_B(b)=\varnothing\): then
the entire line multiplicity is carried by actual vertical-missing and/or
exceptional terms. Summing (3) over \(b\) recovers the full degree
\(\deg D_{*,B}=2n\delta_B\). This is the most precise correspondence
available without an actual incidence table for the hypothetical source.

## Branch multiplicities and both cubic ledgers

For \((j,\gamma)\in\mathcal C_B(b)\), put
\[
e_{j,\gamma}=\operatorname{ord}_\gamma(\bar Q_j-Q_B(b)),\qquad
\mu_b=\operatorname{ord}_{Q_B(b)}R.
\]
The complete fibre-branch intersection with each marked cubic is exactly
\[
I_\gamma(C_j,\,g_i^{-1}(0))
 =\operatorname{ord}_\gamma(R(\bar Q_j))
 =\mu_b e_{j,\gamma},\qquad i=0,1.
\tag{4}
\]
For an affine retained point, \(e_{j,\gamma}=1\); at a boundary point it
may be greater than one. The fibre Riemann--Hurwitz ledger retains these
boundary ramification indices. Neither \(e_{j,\gamma}\) nor the B/fibre
contact \(I_{\hat b}(\widehat B,\widehat C_{j,\gamma})\) is identified
with the other or with the B-order of \(R(Q_B)\).

If \(Q_B(b)=\omega\) is a root of R, put
\(r_b=\operatorname{ord}_bR(Q_B)=\mu_b\operatorname{ord}_b(Q_B-\omega)\)
and \(s_b=\operatorname{ord}_b\Delta_B\). The actual-prime scheme identity
gives \(\operatorname{mult}_bG_B=\min(r_b,s_b)\). If \(b\) is a line
point with R nonzero, this minimum is zero. The full cubic pullbacks still
have, separately for both \(i\),
\[
\operatorname{ord}_b h_i=3I_b(\widehat B,\widehat M_i)
 +\tau_{i,B,b},\qquad
\delta_Bd_i=3I_{iB}+T_{iB},\qquad
T_{iB}=\sum_b\tau_{i,B,b}\ge0.
\tag{5}
\]
Each \(\tau\) retains every other retained-source, missing, and exceptional
intersection, including exceptional terms created at \(M_i\). Equation (4)
computes the restriction to the fibre branch; it does not replace (5) or
determine the B intersections with other cubic components. The existing
degree cap \(T_{iB}\le(6n-1)\delta_B-3I_{iB}\) still scales with \(\delta_B\).
Keep the exact signed CAP sector
\[
C(P)\ge4+2n\sum_{B\to\Gamma_3,\ a_B>0}a_B\delta_B,
\]
and retain all \(a_B\le0\) primes in (3) and (5); this does not bound them.

## Equation-level falsifier and source boundary

The reviewed fixed frame has \(R(Y)=Y^2+1/27\),
\((p,q)=(z^2,z^3+z)\), and the finite cover \(z=t^k\). It gives
\[
P_{B_k}=t^{2k},\quad Q_{B_k}=t^{3k}+t^k,\quad
\Delta_k=t^{2k}+1/3.
\]
At every root of \(\Delta_k\), \(R(Q_{B_k})=-1/9\), so the line/common
scheme is empty. Further, if \(R(Q_{B_k})=0\) and \(t^{2k}=-1/3\), then
\(Q_{B_k}^2=-4/27\), which contradicts \(Q_{B_k}^2=-1/27\); hence every
root of \(R(Q_{B_k})\) is off the line. Its degree is \(6k\), while
\(\delta_{B_k}=k\), with no actual Keller source or normalizer prime in
this construction. This rules out deriving a map for all R-roots from the
common-frame equations and finite-cover data alone. It does not refute the
actual-source relation (2)--(3).

**First remaining source gap:** the exact sets \(\mathcal C_B(b)\), the
vertical coefficients, and the exceptional intersections in (3) depend on
the same actual normalizer and are not specified by the equation-level
carrier, by Riemann--Hurwitz on \(C_j\), or by the ideal identity. The
intersection-excess continuation computes their exact formal corrections
but likewise has no source table to evaluate them. No source-valid numerical
correction, uniform bound for \(T_{iB}\), or actual-source counterexample is
obtained.

**Disposition:** exact branch-labelled correspondence and complete correction
formula, narrowed at the missing actual incidence table. **Falsifier of a
stronger claim** that all line roots arise from affine-fibre branches: one
actual B point with \(\mathcal C_B(b)=\varnothing\) and \(\kappa_{B,b}>0\).
**Reopening condition:** supply the actual common-resolution incidence table
for every B, every line point and every branch/component above it, then use
those exact multiplicities in both cubic ledgers without dropping any signed
\(a_B\). No m=9, unrestricted row-8c, or JC2 conclusion follows.

## Provenance

The exact input hashes, including the reviewed degree-4k family and both
independent reviews, are in the adjacent `freeze-20260924.json`. This dated
continuation does not modify the earlier `result.md`, review, or freeze.
