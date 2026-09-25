# Independent review: M7 actual-incidence audit

**Status: INDEPENDENT-PASS-WITH-SCOPE for the exact relation and correction formula; OPEN for an evaluated actual-source table and complete \(T_{iB}\).** The first unsupported bridge is correctly identified as evaluation of the common-resolution incidence data on an actual Keller normalizer. The finite double-cover calculation is internally consistent and is expressly not used as a Keller source or counterexample.

## Freeze and scope

Verified the frozen checkout head `286aa91d74e69f8725c4f5f8ad7f40e85d690210`, assigned base `6394badb430c8f11807453686d1e1b80dbb5bf05`, and that the base is an ancestor of the checkout. The result hash is `a9c9b36a21b185fe9ebce824f598b06323217ba7e152dbb66b6aa14af34f51ce`; the candidate patch hash is `ca084552f20dbda6e3d1ef80fa0cf5646546b3c98b9a1fb05518a3a478e285c8`. All 15 entries in `freeze.json`'s `input_sha256` map match the current files. No freeze mismatch was found.

The review concerns the packet's stated carrier and identities. It does not claim a Keller-source computation, resolve unrestricted row-8c, or promote any graph/queue theorem status.

## Mathematical reconstruction

For an actual normalized prime \(B\), let \(\Delta\) be the pullback of \(P-x_*\). On a common resolution, its divisor is the sum of the strict transforms of all retained affine-fibre components, all nonexceptional missing components with their actual multiplicities, and all exceptional components with their actual multiplicities. Intersecting with the strict transform of \(B\), point by point, gives

\[
s_b=\sum_{(j,\gamma)\in\mathcal C_B(b)}I_b(\widehat B,\widehat C_{j,\gamma})
+\sum_V\nu_VI_b(\widehat B,\widehat V)
+\sum_E\epsilon_EI_b(\widehat B,E).
\]

Thus the displayed \(\kappa\) correction is exhaustive and nonnegative, including when several components pass through the same resolved point. Summing over \(b\) gives \(2n\delta_B=\sum_j(\widehat B\cdot\widehat C_j)+K_B\). The formula requires the actual common resolution to identify labels and contacts; target-value equality by itself is insufficient.

The cubic assertions also follow from the stated identities. Since \(h_i=R(Q_B)+\Delta_B k_i\), the line ideal on the normalized curve is \((\Delta_B,h_i)=(\Delta_B,R(Q_B))\). In its DVR, the common-scheme multiplicity is \(\min(s_b,r_b)\). If \(r_b<s_b\), both \(h_i\) have order \(r_b\); if \(r_b\ge s_b\), both orders are at least \(s_b\) and their minimum is \(s_b\). At a root \(\omega\) of multiplicity \(\mu\), \(r_b=\mu\,\operatorname{ord}_b(Q_B-\omega)\). The fibre-side cubic order \(\mu e\) is a separate order on the fibre branch and is not identified with the B/fibre contact. The stated per-cubic divisor ledger retains the marked component with coefficient 3 and all other retained, missing, and exceptional terms; it does not yield a uniform \(T_{iB}\) bound independent of \(\delta\) or evaluate the off-line residual.

## Finite double-cover control

Exact rational calculations confirm the control identities. With \(P=-1/3+w(w-1)\), \(Q=z\), the given implicit polynomial pulls back to

\[
-27(z-w^3-w)(z-((1-w)^3+(1-w))),
\]

so the two stated graph branches are precisely the two components of the pullback. The parametrizations have the common target \(p=t^2-t-1/3, q=t^3+t\). The line divisor on either branch is \(t(t-1)\): the four rows have \(s_b=1\), with one retained contact and one vertical-only correction per prime. The values are \(Q=0,2\), where \(R(Q)=1/27,109/27\), so the cubic restrictions are units at these line points. Substitution gives the two displayed quintics, each of degree 5, with resultant \(981/1024\ne0\); their endpoints \(t=0,1\) are nonzero. These checks support the formal incidence/ledger example as stated.

The cover Jacobian is \(2w-1\), not a Keller Jacobian. Its open étale locus is not the original affine plane, and the packet explicitly disclaims a realization of the original marked multiplicity-three source factorization. Accordingly this control demonstrates that the displayed carrier identities alone do not evaluate incidence; it neither supplies nor refutes an actual Keller-source incidence vector.

## First unsupported bridge and disposition

The first unsupported step is exactly the move from the valid symbolic relation to actual values of the branch labels, B-to-fibre intersection lengths, vertical coefficients/contacts, and exceptional coefficients/contacts for every actual \(B,b\). None of the ideal identity, common-scheme minimum, fibre Riemann--Hurwitz aggregate, or formal control provides this source-global table. Computing complete \(T_{iB}\) additionally requires the separate census of all cubic zeros, including those away from \(P=x_*\), and retention of every signed \(a_B\) sector.

I found no theorem-validity error in the stated relation/correction formula, and no overclaim that the control is an actual source. The narrowed disposition and proposed next test on one already admitted original Keller pair are appropriate. No change to the result is required.
