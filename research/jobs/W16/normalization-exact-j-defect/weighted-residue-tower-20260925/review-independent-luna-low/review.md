# Independent proof audit: weighted exact-J residue tower

VERDICT: **PASS**

REVIEWED SCOPE: The frozen conditional claim for one fixed source pair and its actual finite normalization: (W1)–(W7), all actual missing primes and boundary exceptional components, the selected (q=1,e=2,\beta=w) chart, and redundancy of the (g=P,Q) residue rows once the full same-source exact-J and source-membership conditions are imposed. This review makes no source-existence or JC2 claim.

FIRST BAD BRIDGE: none in the stated scope.

## Reconstruction

Let (J=J_{x,y}(P,Q)). Since ((H_g)_x=g(P,Q)),
\[
 d\bigl(U_g(P,Q)dQ-\kappa H_gdy\bigr)
 =g(P,Q)(J-\kappa)dx\wedge dy.
\]
Thus at (J=\kappa), the source-polynomial one-form \(\alpha_g\) is closed. Polynomial integration on \(\mathbb A^2\) gives the displayed primitive (T_gin S); differentiating the candidate formula in the packet verifies both its (dx) and (dy) components. This proves (W1).

On the normalization resolution, (U_g(P,Q)dQ) is regular because (P,Q\in A). The pullback of (T_g) is rational with poles supported on the full boundary. Modulo regular forms, (W1) gives (W2). At a generic transverse parameter (t), a Laurent term (a(z)t^m) in (T_g) contributes (m a(z)t^{m-1}dt), never a (t^{-1}dt) term. Therefore the normal residue of (H_gdy) vanishes on every strict transform and every boundary exceptional component. This uses one source primitive and does not select or identify boundary primes.

For each per-prime chart, differentiating (y=u^n(c-\sum_j b_j u^{-j})) gives
\[
 dy=u^n dc+\left(ncu^{n-1}-\sum_j b_j(n-j)u^{n-j-1}\right)du.
\]
Multiplication by (H_g=\sum_m h_{g,m}(c)u^m) shows that the (u^{-1}du) coefficient is exactly (W7). For (g=1), (H_1=x=u^{-q}), so only (j=e) contributes and the coefficient is (-q b_e). This recovers the cited beta-residue result at each actual prime. The (q>1) calculation is a pullback to the chart extension; zero residue remains zero there, and no inclusion (u\in K_{source}) is asserted. The global identity remains over (K_{source}). The cited volume-boundary result supplies the complete boundary/resolution scope; its independent review passes with that scope.

In the selected chart, (dx\wedge dy=-u\,du\wedge dc) and the chart Jacobian is \(\mathcal J=J_{u,c}(A,B)=-\kappa u\). Substitution into the closure-defect identity gives (W4), including its sign. Also (dy=u^3dc+(3cu^2-2u)du), so the normal residue of (h_gdy) is (3c h_{g,-3}-2h_{g,-2}), proving (W5). Substituting each source monomial into
\[
 H_P=\sum_{a,b}\frac{p_{ab}}{a+1}x^{a+1}y^b
\]
uses (y=u^2(uc-1)); equating powers gives exactly the two denominators and indices in (W6). The same calculation applies to (Q).

## Redundancy claim and its scope

The distinction in the candidate is valid: W6 is not implied by the single (g=1) residue alone. But for a same-source coefficient array satisfying the **full** exact-J rows, (W3) makes each α_P and α_Q closed. The stated source membership identifies (A,B) with pullbacks of source polynomials, and the explicit polynomial primitive applies on \(\mathbb A^2\). Pulling that primitive into the selected chart gives a Laurent polynomial primitive; its differential has zero (u^{-1}du) coefficient. Hence (W5)/(W6) follow on every such array. This proves solution-set redundancy, not literal linear combination of raw rows. The author packet states that distinction explicitly, so there is no ambiguity between “not from (g=1) alone” and “redundant modulo the full system.”

The (q=1,e=2) beta review independently establishes (b_2=0); in the normalized selected chart β=w this is already built in. Neither result forces an arbitrary source into that chart. Exceptional components are included in (W2), while (W7) is a formula only for the displayed actual-prime charts.

EVIDENCE: Candidate, patch, and every frozen input hash match the author freeze; `HEAD` equals the frozen base. The cited volume-boundary-residue and beta-residue result/review pairs were read and their hashes rechecked. The q-one admission result/review were also checked for the selected chart predicates.

REPLACEMENT ARGUMENT: none needed.

CONDITIONAL SUFFIX THAT SURVIVES: All identities and residue formulas remain conditional on the reviewed actual-source normalization/chart hypotheses. The complete-boundary residue compatibility is established, but it is not a contradiction.

UNNECESSARY DEPENDENCIES: The resolution and finite-normalization machinery are needed for the all-prime/exceptional-component statement, but not for the selected-chart redundancy: that follows directly from the source closure defect, polynomial exactness, and the chart substitution.

NON-CLAIMS: No actual nontrivial Keller pair is constructed or excluded; no universal selected-chart entrance, literal target-ring integrality, or JC2 conclusion follows. No new global restriction on joint principal parts across actual primes is obtained.

REOPENING CONDITION: A stronger source-side conclusion needs an independent theorem restricting the joint source-ring principal-part/valuation data on the complete actual boundary, including exceptional corrections, beyond the exact-J rows and scalar (g=1) residue.
