# Independent review: M7 first-coefficient source-bound audit

**VERDICT: PASS (with scope).** The frozen local Wronskian and finite-point
resolution identities are valid for each actual prime in the stated m=7
finite-normalizer carrier. The base-change and global-invariant discussion
correctly identifies identities that fail to produce an individual-prime
upper bound. The target-curve control refutes only equation-level assignment;
it is not an actual-source counterexample. No source-level upper bound for the
complete transverse-coefficient divisor or every (T_{iB}) is established.

## Freeze verification

The candidate SHA-256 is
`e1a9a1ee1765e28012e49d1db5e7ef0279ee73e13c8a84d7bdb02c7f0d6f2a99` and the
patch SHA-256 is
`6987f13625b0811222728182cf089fb5eeca98d752cfeb8acb82945adc7f2d85`, both
matching `freeze.json`. The patch creates exactly the candidate file: its
Git blob id matches the patch's new-file index. The frozen base commit exists;
the checkout HEAD matches the pinned checkout HEAD. All eight `inputs_at_base`
hashes match bytes read from the pinned base commit, and all 20
`working_tree_inputs` hashes match current bytes. No freeze mismatch found.

## Wronskian and pointwise formula

At the generic point of (B), (H=u^{\rho_B}C) and the residue parameter
pulls back to a separating parameter on (B). Differentiating
(dH\wedge d\xi) gives exact order \(\rho_B-1\); the target coordinate
change has unit Jacobian there. Since (J(P,Q)=1),

\[
 (\partial_u x)d_By-(\partial_u y)d_Bx
 = (\partial_uP)d_BQ-(\partial_uQ)d_BP.
\]

Substitution (x=u^mX, y=u^nY), with (X,Y) units and no sign restriction
on (a_B=m+n), factors this as (u^{a_B-1}\mathcal L_B), where
\(\mathcal L_B\) has regular formal coefficients. Its first nonzero index is
therefore \(\rho_B-a_B\ge0\). This proves the signed order statement but
does not bound that index. In particular, when (a_B\le0), regularity forces
the intervening coefficients to cancel; no positive-sign capacity controls
those primes.

On a resolved target/source chart, factoring the complete pullback of (H=0)
shows that the restriction of the residual factor along \(\widehat B\) has
order \(\chi_{B,b}^{\Gamma_3}\), including every other component and source
exceptional divisor. Differentiating contributes respectively this order,
the curve-map term \(s_b-1\), and the target-resolution Jacobian order
\(s_b\nu_{\xi_b}\). Thus

\[
\operatorname{ord}_b\Lambda_B=\chi_{B,b}^{\Gamma_3}+s_b-1+s_b\nu_{\xi_b}.
\]

The separate composition orders for \(dQ_B\) and \(P_B-x_*\) are also
correct. None supplies a bound for \(q'_B\) at line roots absent a bound on
\(\Lambda_B\) and the complete correction terms.

## Base change, ledgers, and scope

For a finite flat normalizer, \(\operatorname{Hom}_R(A,R)\) commutes with
arbitrary base change because (A) is finite projective over (R). The
Kähler differential module and its Fitting different also base-change as
stated. These are whole-fiber statements. The component adjunction formula
requires the good Gorenstein/Cartier locus; the displayed correction terms
and omissions at bad points and infinity prevent reading it as a complete
normalized-component divisor bound. The m=7 ledger, total degree identity,
positive-(a_B) capacity, Picard calculation on \(\mathbb P^1\), and
Riemann–Hurwitz equality are consistent with their stated scopes; their
right sides or residual terms remain uncontrolled for the desired bound.

Eliminating (Y) from the two monic quadratics gives resultant
\(c^2(X-x_*)^2\), so common zeros are confined to the line. This only fixes
the common scheme there. In the stated curve family
\(p=z^2,q=z^3+z\), replacing (z) by (t^k) gives degree (4k) for each
cubic restriction, while at each root of (p-x_*=0) both restrictions
equal \(-1/9\). Thus individual off-line zero counts are unbounded in this
target-equation family, and those zeros are not assigned by the line scheme.
The family has no original Keller pair or actual normalizer prime, so it
does not refute a stronger source-derived estimate.

**First remaining gap:** a source-derived complete componentwise restriction
and bound for the different/incidence divisor, including singular and
conductor defects, all finite and exceptional contributions, infinity, and
the individual cubic incidences. The scoped narrowed disposition is supported;
there is no m=7 carrier exclusion or unrestricted row-8c/JC2 conclusion.
