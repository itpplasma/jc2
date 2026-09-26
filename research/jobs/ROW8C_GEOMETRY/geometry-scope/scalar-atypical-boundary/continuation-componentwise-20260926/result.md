# Componentwise finite discriminant on the frozen m=9 source

26 September 2026. **SCOPED BLOCK WITH EXACT PARTIAL EVALUATION.** This is the
unchanged d=0 hypothetical Keller source and fixed target frame of the capsule.
No m=7 adapter or source replacement is used.

## What the frozen source determines

Write (g(s,V)=V^2-\lambda^2s(s+\rho)^2), with
\(\lambda\rho\ne0\), and \(\kappa=4\lambda^2\rho^3/27\ne0\). The
reviewed no-contact branch supplies two actual image components of the
complete reduced nonproper divisor \(D=A_F\):
\[
 D_0=\{g=0\},\qquad D_\kappa=\{g=\kappa\}.
\]
They are distinct and disjoint in the affine target. Their normalization maps
have constant scalar maps \(h_0=0\) and \(h_\kappa=\kappa\), so neither has
nonconstant critical values. To compute their singular strata, solve
\[
 g_V=2V=0,\qquad g_s=-\lambda^2(s+\rho)(3s+\rho)=0.
\]
The critical points are \((-\rho,0)\) at value 0 and
\((-\rho/3,0)\) at value \(\kappa\). Each is the sole affine singular point
of its corresponding nodal cubic. Since \(g\) has different values on the
two components, their mutual intersection set is empty. Thus the known part
of \(g(\operatorname{Sing}D)\) is exactly \(\{0,\kappa\}\).

For an arbitrary additional actual irreducible component \(D_i\), let its
polynomial normalization be \(\nu_i(z)=(s_i(z),V_i(z))\), and set
\[
 h_i(z)=V_i(z)^2-\lambda^2s_i(z)(s_i(z)+\rho)^2.
\]
If \(h_i\) is nonconstant, its finite critical values are exactly the finite
roots in \(t\) of
\[
 \operatorname{Res}_z(h_i(z)-t,h_i'(z))=0.
\]
If it is constant, rationality of an actual component of \(A_F\) excludes
the smooth genus-one levels; irreducibility of each cubic \(g=c\) then forces
\(c\in\{0,\kappa\}\). This constant-component restriction gives no bound
on the critical values of nonconstant \(h_i\).

For the complete union, every intersection \(D_i\cap D_j\), every singular
point internal to each component, and every resulting singular point of the
reduced union must be evaluated under \(g\). The known pair contributes no
crossings, but an unknown component can meet either known cubic, and unknown
components can meet each other. Their images and any non-special values are
not determined by the two marked primes or the forced active image.

Consequently the complete candidate set has the exact form
\[
 \Delta_D=\{0,\kappa\}\cup g(\operatorname{Sing}D)
       \cup\bigcup_{D_i\text{ nonconstant for }g}
                     \{h_i(a):h_i'(a)=0\},
\]
where only the \(D_0,D_\kappa\) contributions have been evaluated. The
frozen source reduction gives no equations for the other actual \(D_i\),
their normalization polynomials, or their mutual/within-component singular
loci. It also gives no same-source resultant roots or values of \(g\) at
those singularities. Omitting these terms would silently discard actual
components, contrary to the source contract.

## Euler equation and its limit

For \(N=|\Delta_D|\), the reviewed finite-discriminant triviality statement
gives the complete-source identity
\[
 1=(1-N)e+\sum_{c\in\Delta_D}\chi_c(H^{-1}(c)),\qquad
 e=\chi_c(H^{-1}(c_0)),\quad c_0\notin\Delta_D.
\]
This includes every candidate value, whether or not it proves atypical.
Without the missing \(D_i\), singular-image, and critical-value data, neither
\(N\) nor the corresponding Euler summands can be evaluated. Even if every
extra candidate proved locally regular, that fact must be checked on its full
resolved pair before its summand can be replaced by \(e\). Thus this identity
does not permit substituting \(\{0,\kappa\}\) for \(\Delta_D\) or for the
actual atypical set.

## Target-infinity strata and the repaired Jacobian comparison

The author-level target compactification in the capsule has one infinity
section \(I=[0:1:0]\times\mathbb A^1_t\), with local equation
\(w=\lambda^2u(u+\rho w)^2+tw^3\). It is smooth along \(I\), and projection
to \(t\) is a submersion there. The proposed same-field normalization/cover
argument makes the pair a product near \(I_t\) for
\(t\notin\{0,\kappa\}\): nonconstant polynomial \(h_i\) components are
proper over the finite \(t\)-line and do not meet \(I\); the constant known
cubics meet \(I\) only at their own levels. If the local finite-cover lemma
and the factorization through the original field are accepted, no
target-infinity stratum adds a finite candidate outside \(\{0,\kappa\}\).
The strata where the known nodal components meet \(I\), namely \(t=0\) and
\(t=\kappa\), still require their actual normalized-source fiber data to
evaluate Euler contributions. The proof is author-level and pending fresh
independent review; the original frozen prime ledger alone does not contain
these strata.

The earlier local exact-J calculation remains only a necessary coefficient
test. In the constant-boundary expansion, the first candidate coefficient is
\(-(2ra\phi'+ma'\phi)\); the formula \(m=k-r+1\) applies only when this
combined coefficient is generically nonzero. If it cancels, later full-series
terms control the order. Neither case supplies the missing component
polynomials, singular intersections, or Euler summands, so I do not use the
local wedge comparison to fill the discriminant gap.

**Outcome:** the known two components and their singular values are evaluated,
and target infinity is reduced to the two nodal levels conditional on review
of the capsule's new covering argument. The full same-source finite
discriminant and Euler test remains blocked by the exact missing equations
above. No claim about existence or nonexistence of the hypothetical source,
or about m=7 or unrestricted JC2, follows.

## Inputs

- Live job and repaired local comparison: the capsule root and its two Luna
  reviews.
- Finite discriminant/Euler identity: `luna-discriminant-euler/result.md`.
- Same-source finite-normalizer reduction and reviewed scope limits:
  `research/lane-depth/ROW8C_GEOMETRY/strategy-refresh-20260925/children/shortlist-15-infinity-atypical/`.
- Author-level target-infinity covering argument:
  `astra-xhigh-20260926T013522Z/result.md`.
