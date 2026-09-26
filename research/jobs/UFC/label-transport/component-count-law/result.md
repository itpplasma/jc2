# Componentwise law for unramified affine restrictions

**Disposition: exact narrowing; no component-label transport across critical values.**

Fix an actual polynomial Keller pair \(F=(P,Q):\mathbb A^2\to\mathbb A^2\),
\(dP\wedge dQ=dx\wedge dy\ne0\), and a finite value \(p\) of \(P\). Write
\(P^{-1}(p)\cap\mathbb A^2=\coprod_{i=1}^{r_p} C_{p,i}\) for its irreducible
affine components. Each \(C_{p,i}\) is a smooth connected affine curve:
\(dP\ne0\) on the source, and distinct irreducible components of a smooth
curve cannot meet. The tangent direction to \(C_{p,i}\) is annihilated by
\(dP\); the Keller identity therefore makes \(dQ|_{C_{p,i}}\) nowhere zero.
Consequently \(q_{p,i}=Q|_{C_{p,i}}:C_{p,i}\to\mathbb A^1\) is nonconstant
and unramified. It need not be proper or surjective.

Let \(\widetilde C_{p,i}\) be its smooth projective completion,
\(g_{p,i}\) its genus, and extend \(q_{p,i}\) to the finite map
\(\bar q_{p,i}:\widetilde C_{p,i}\to\mathbb P^1\). Set
\(d_{p,i}=\deg\bar q_{p,i}\), and let
\(S_{p,i}=\widetilde C_{p,i}\setminus C_{p,i}\) be the full set of omitted
boundary points. For \(z\in S_{p,i}\), let \(e_z\) be its ramification index
for \(\bar q_{p,i}\). Separate
\(S_{p,i}^{\rm fin}=\{z:q(z)\ne\infty\}\) and
\(S_{p,i}^{\infty}=\{z:q(z)=\infty\}\), and put
\(s_{p,i}=|S_{p,i}^{\infty}|\). Riemann–Hurwitz and affine unramifiedness give
the exact component law
\[
 \boxed{\sum_{z\in S_{p,i}^{\rm fin}}(e_z-1)
       = d_{p,i}+s_{p,i}+2g_{p,i}-2.} \tag{CL}
\]
Indeed all ramification is at \(S_{p,i}\); the contribution at infinity is
\(\sum_{S^{\infty}}(e_z-1)=d_{p,i}-s_{p,i}\), since the pole divisor has
degree \(d_{p,i}\). Substitution into total ramification
\(2g_{p,i}-2+2d_{p,i}\) gives (CL). In particular
\(d_{p,i}+s_{p,i}+2g_{p,i}-2\ge0\). Every finite omitted point is retained,
including points where the map fails to be proper over a finite value. Such
points can carry ramification although \(q_{p,i}\) is unramified on the
affine curve itself.

Summing (CL) over the components gives the exact aggregate
\[
 \sum_{i=1}^{r_p}\sum_{z\in S_{p,i}^{\rm fin}}(e_z-1)
 =\sum_{i=1}^{r_p}(d_{p,i}+s_{p,i}+2g_{p,i}-2). \tag{CL-p}
\]
This is the source-valid restriction on the affine component count and genera
available from \(dQ\ne0\) along the affine fibre. It permits a split or
merger in \(r_p\): the terms \(-2\) occur once for each normalized affine
component, and the boundary/contact data can change with \(p\). Neither
\(r_p\) nor the multiset of genera is thereby constant across critical values.
No label on one component at one value canonically continues to a component
at another value from (CL) alone.

The related complete-fibre formula in vertical-specialization is
\(\sum_{z\in S_{p,i},\ q(z)\ne\infty}(e_z-1)=d_{p,i}+s_{p,i}+2g_{p,i}-2\)
for every affine component. Its complete divisor intersection equations
retain all horizontal finite-valued divisors, horizontal poles, vertical
coefficients, and affine/vertical incidence. Weighted summation cancels
vertical coefficients and recovers generic RH; the special-fibre residual
does not bound a selected \(k_{D_0}\) without further source information.
Likewise branchwise contact identities allocate each \(D_0\) branch among
every affine component and every vertical component. A vertical-only branch
cannot be assigned to an affine point, and contacts at \(A\cap V\) retain
both incidences.

This narrows the falsifier “\(r_p\) unconstrained by both outputs”: the
component number and genera satisfy (CL-p), so they are not wholly
unconstrained. It does **not** provide a transport rule through critical
values, a bound on the finite-boundary sum from \(r_p\) alone, or a uniform
sign. Nonproper restrictions are essential: discarding finite omitted
points would erase the left side of (CL) and produce a false genus/degree
constraint. Smoothness-only or abstract curve controls are not asserted to be
actual Keller examples.

Keep the two terminal obligations separate. This component law establishes
neither T1 (the universal divisorwise sign) nor T2 (signs imply degree one).
Even a transport result for component/genus data would need a separate
argument to give T1, and would not by itself supply T2. The rho=1 caveat in
the consumer architecture is unaffected: no omitted identity-automorphism
control or all-completion-DVR membership test is introduced here.

**Exact gap:** derive from the original polynomial source additional control
that identifies affine component and boundary-branch labels over distinct
critical values, or state a narrower invariant that survives their splitting.
Without it (CL-p) is an identity within each fibre, not cross-fibre transport.

Package inputs read: `research/jobs/UFC/pointwise-gamma/component-selection/result.md`, `research/jobs/UFC/nonlinear-branch-coupling/two-fibre-comparison/result.md`, `research/jobs/UFC/nonlinear-branch-coupling/finite-source-units/result.md`, and `research/jobs/UFC/nonlinear-branch-coupling/nonlinear-certificate/result.md`. Supporting reviewed branchwise-contact and complete special-fibre identities were consulted for (CL). Also read `research/coord-20260926/proof-paths/ufc-sign-path.md`, sections A–B. No shared state or other capsule was edited.

## Cross-critical source-transport test

The polynomial-source hypothesis does not add a proved matching in the
available identities. It gives `dP ∧ dQ ≠ 0`, hence every affine
`P`-fibre is smooth and `Q` is unramified on each of its components; this
is exactly the input used in (CL), and it is fibrewise. On a fixed proper
model, Stein factorization labels connected components of complete fibres.
At a branch value its special connected fibre may be reducible, so this label
can contain several irreducible components; after removing the boundary those
pieces may be distinct affine components. Normalized points of a fixed
horizontal divisor persist, but their fibre-component incidence can be
many-to-many, and finite target coordinates do not prove source-affine
membership. Thus neither carrier identifies a component or its genus across
the critical value.

This is a precise block on the requested source transport, not an actual
Keller counterexample: the polynomial submersion controls sometimes used to
show that smooth fibres alone do not prevent component changes need not admit
a polynomial `Q` with constant nonzero Jacobian. No such example is used
here. To prove constancy for actual Keller pairs one still needs an additional
source theorem showing that `Q` and the full polynomial source rule out
splits/mergers and boundary genus changes (or a strictly narrower invariant
that survives them). The recorded equations supply no such theorem. In
particular, no cross-critical constancy of `r_p` or the multiset
\(\{g_{p,i}\}\) is established.
