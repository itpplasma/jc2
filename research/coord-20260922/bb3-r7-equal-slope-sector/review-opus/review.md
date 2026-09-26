# Review: R7 equal-slope sector, Lemma E, Lemma G / Corollary G, no-go (N) (bb3-r7-equal-slope-sector)

| Card | |
|---|---|
| Verdict | **INDEPENDENT-PASS-WITH-SCOPE** for Lemma E, Lemma G (Theorem S without gcd(r',s')=1) and Corollary G, and for (R) as a reduction. **(N): the statement holds, but the written proof has a gap.** Its induction invariant is not preserved (s.3). A reviewer repair for all of Aut(C^2) is in s.3; it has not been reviewed. S= stays OPEN. |
| Scope | Same as T*: S1/S3 and (B1) at AP; T.1, Theorem P, Theorem S and T* at IPWS; the quoted equisingular-triviality input; G0 A1-normalization (the registry has AUTH at l.198, PLAN says reviewed). All hypotheses hold in ONE coordinate system. Corollary G needs sigma < s'/r' strictly. |
| Frozen input | Base 3a495f80. sha256 prefixes: proof.md 4a11774f6a80, census_all.py 7edf9dd62dff, census.py 7d6fcbc31e7a, bm.py 00ff451c3dda, zvk.g 12fa27d3126a. |
| Decisive steps | Lemma E: each factor of h_w splits into [q - y_j(p)] of order e*_j plus a w-part of order at most max(0, sigma_j - 1). Lemma G: the s' crossing graphs are disjoint because every double point of D_v has a fixed parameter, so tau = t/V -> 0. Both reconstructed. |
| Oracle (mine) | Singular, not sympy: 12 instances of deg and lc of h_w with w symbolic, including new types and boundary cases. Sage/sirocco ZvK, not bm.py/zvk.g: a non-coprime (4,6) D against C = (t^3,t^4) gives an exact product presentation. Numerical check of (G1)/(G2) for g = 2, 3. |
| Controls | Parallel parabolas: e* = 0, so (E*) fails, and G = F_2. At e* = max(0, sigma-1), lc depends on w (2 - 3w1, 5w1 - 3), so the strict inequality is sharp. 3D, C*xC, Danielewski and Briancon fail at the T* lines already reviewed. |
| Actual-source gap | This review does not decide which types and kappa the mu=6 datum realizes. Equal slope with e* <= max(0, lambda-1), and every S= case, stay open. |
| Flag | progress |

## 1. Lemma E (reconstructed)
Take |x| large, F_C = lc * prod_j (y - y_j(x)), where j runs over all conjugate Puiseux roots (a Galois-stable set). Choose x^(1/r') = a^(1/r') t (1 + ...)^(1/r') so that q(t) = y_D(p(t)) identically. Then q + w2 - y_j(p+w1) = [q - y_j(p)] + [w2 - (y_j(p+w1) - y_j(p))]. The first bracket is nonzero because there is no common component. Its t-order is r' e*_j. The second bracket is O(|x|^max(0, sigma_j - 1)) by expanding y_j termwise. Under (E*), each factor's leading t-term does not depend on w, so the product (the polynomial h_w) has constant degree and constant lc. **Holds.** Only one conjugate of y_D is needed; the others give the same multiset, by Galois symmetry.
T*.2 at equal slope: the affine count is deg h_w, because D is birational (A1-normalized). The Bezout total at [0:1:0] is constant, since D_w meets L_inf only there. Each branch pair is upper semicontinuous with a constant sum, so each is constant. Zariski's criterion then gives equisingularity, and roots of h_{tw} stay bounded. h_w is never 0, so Phi(c,d) = c - d has finite fibres, and a generic w gives (N). T*.1 and T*.3 are local. The distinct-slope argument of T* is used only through this semicontinuity, and the T* review already accepted it. **Holds.** (R) is then immediate: T*.4 needs exactly the product, and Theorem S no longer supplies it.
Oracle (lemmaE.sing/.log). Prediction: deg = r' * sum_j e*_j, stable exactly under (E*).
- (2,3) against (4,6): k=2 gives 12/3. ee=5 gives 11/2. ee=3 gives 9/2 (new; e* = 3/4). The boundary ee=2+t gives 8 with lc 2 - 3w1. ee=1 gives 8 with lc -3w1.
- Swapped roles (C of type (4,6), D the cusp): 12/9 and 11/-4, stable.
- New types (3,5) against (6,10): ee=5 gives 25/-3, stable. The boundary 4+t gives lc 5w1 - 3. ee=1 gives lc 5w1, dropping 24 -> 21.
- C = (t^3+t, t^5+t^2) gives 26/-5 (e* = 1). A nodal C gives 9/2.
Every degree matches r' * sum e*. All author census values are reproduced.

## 2. Lemma G and Corollary G (reconstructed)
(G1) On |xi| <= Xi, tau lies in a compact set, because the coefficients of p(V tau)/V^r' tend to (a, 0, ..., 0). eta_V -> 1 + b tau^s' in C^1 on compacta. The s' roots tau_k are simple and distinct. So for small rho and large V, eta_V is biholomorphic from a disc U_k onto a set containing D_rho, and xi = f_k(eta) with |f_k'| bounded.
(G2) f_k(eta) = f_l(eta) gives D(t) = D(t') with t != t'. D is birational, so the set of such pairs is finite. Hence tau = t/V -> 0, while |tau_k| = |b|^(-1/s') > 0. This holds for any g.
(G3) f_k(s eta) are disjoint for every s. Uniqueness and transversality of the intersection with eta = phi_j(xi) follow from the contraction eta -> phi_j(f_k(s eta)), with derivative O(delta). At s = 0 the discs are vertical over s' distinct points, which cluster g at a time.
(G4) P, Q, P n Q and the amalgam of Theorem S Step 2 use only the s' distinct discs and circles, never distinct limits xi_k. L0 is a regular fibre of y|D_v for large v (singular parameters are fixed).
Corollary G: T*.2 used coprimality only for birationality. The multiplicities at [0:1:0] for sigma < s'/r' are fixed by the leading exponents, or by the semicontinuity above. **Holds** at T*'s scope.
Oracle:
- g2check.py/.log: for (4,6,1), (4,6,5), (4,10,1), (6,9,1) and (6,9,4) at V = 10 and 40, there are s' distinct xi (minimum gaps 1e-5 to 1e-13, clustered). Double-point parameters satisfy |t| <= 1, so tau -> 0. At (4,10,1) with V = 40 the gap of 2e-15 is at machine precision. The V = 10 row (8e-10) is the evidence there.
- nodal.sing/.log + sage_prod.sage/.log: C = (t^3,t^4) (slope 4/3, G_C = T(3,4)) and D_w = (t^4+1/3, t^6+t-2/7) (type (4,6), non-coprime, slope 3/2). Here deg h = 18 = s'n, h is squarefree, and there is no hit at C's cusp or at D's double points. Sirocco gives 4 generators. The D-meridian x1 commutes with all three C-generators, by explicit relators. H1 = Z^2. So G = (G/<<x1>>) x Z exactly. G/<<x1>> has low-index counts 1,1,2,5,5,25, equal to T(3,4). G has counts 1,3,5,11,10,49, equal to T(3,4) x Z. Over 79 transitive actions of degree <= 6, 0 have noncommuting normal closures.
- Limit: G_D is abelian here too. For 4 small (4,6) curves G_D is abelian (sage_gd.log, sage_scan.log). The scan timed out at its third candidate. No non-coprime D with nonabelian G_D was tested, by the author or by me.

## 3. (N): the statement holds, the written proof has a gap
First bad bridge: "By induction over any word ... the two branches keep equal leading exponents". Steps (ii) and (iii) use a NON-INTEGRAL common slope, which excludes d = lambda. After a shear of degree d > lambda, the common slope d is an integer. A later shear of degree d cancels it, and the invariant "equal leading exponents" says nothing about the next terms. The scope note is also inconsistent. x -> x + cy equals swap o (x, y+cx) o swap, so it lies in the generated group that the proof claims to cover.
Repair (reviewer; covers all of Aut(C^2); needs its own check before the ledger cites it). Take lambda = beta/alpha > 1 with alpha >= 2, and an automorphism (X,Y).
- The (1,lambda)-leading form X_lambda is a monomial. A factor y^alpha - e x^beta would give each curve X = c a place y ~ e^(1/alpha) x^lambda. But X = c is an embedded line, so by the Abhyankar-Moh epimorphism theorem its slope is an integer or the reciprocal of one. The same holds for Y.
- So both branches have growth exponent omega(X) along X, and omega(Y) along Y.
- If omega(X) = omega(Y): J(X,Y) is a nonzero constant. If J(X_lambda, Y_lambda) were nonzero, then omega(X) + omega(Y) = 1 + lambda, which is impossible for monomials when lambda > 1. So J(X_lambda, Y_lambda) = 0. Two dependent monomials of equal weight are equal, so both branches go to the same point [k_X : k_Y : 0].
- Otherwise both branches share [0:1:0] or [1:0:0], with the common slope omega(Y)/omega(X).
So no automorphism separates the points or the slopes. The consequence the author draws, that the equal-slope sector must be treated at equal slope, stands.

## 4. Dependency closure, applicability, novelty
- Consumers. Corollary G yields a Keller exclusion only through T*, Theorem P, S1/S3 and (B1) (AP). So "excluded" means excluded at T*'s scope, not unconditionally.
- G0 (registry l.198) says "coprime-type components". If that holds in the working coordinates, the non-coprime strict-slope cell is empty, and Corollary G is harmless either way. The status mismatch between the registry (AUTH) and PLAN (reviewed) is for the coordinator.
- Dimension two enters only through inherited inputs: ZvK over a proper linear projection, Zariski surjectivity and the plane (0.1) growth bound. The 3D control has no plane curve and W' is empty.
- S= (s.4) is a sketch, correctly labelled. (Gen) and tube containment are unproved.
- The checkpoint fingerprints are consistent with S= but weak: G_D = Z, index <= 5. I did not rerun them.
- Novelty: the registry records Theorem S and T* only for coprime types (l.120, and the T* rows). Neither (E) nor (G) appears in bb1 or bb2.

## 5. Files (review-opus/, every run under timeout 120, each < 10 s)
lemmaE.sing/.log, g2check.py/.log, nodal.sing/.log, sage_prod.sage/.log, sage_gd.sage/.log, sage_scan.sage/.log. No git writes.
