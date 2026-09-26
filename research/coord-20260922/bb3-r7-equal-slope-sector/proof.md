# R7 after T*: the equal-slope sector cannot be separated by shears; (0.1) survives equal slope; Theorem S needs no coprimality

| Card | |
|---|---|
| Claim | (N) **No-go.** Take two polynomial curves of reduced types (a_i,b_i), a_i >= 2, a_i not dividing b_i, sharing [0:1:0] with equal slope lambda = b_i/a_i. No composition of translations, triangular shears (x,y+f(x)) and the swap separates their leading slopes. This retires the "second-order flattening" mechanism named for attack 4. (E) **Lemma E.** The translation step T*.1-T*.3 holds VERBATIM at equal slope whenever every pair of conjugate branches diverges at an exponent e* > max(0, lambda-1). This includes every distinct-kappa pair (e* = lambda), in particular (2,3) vs (4,6). (G) **Lemma G.** Step 1 of Theorem S does not need gcd(r',s') = 1. So Theorem S, and with it T*, holds for a steeper component of ANY type (r',s'), provided sigma < s'/r' strictly. This closes the non-coprime half of sector (ii). (R) The equal-slope half reduces EXACTLY to a product theorem "S=" for (N)-position pairs with (E*). |
| Status | (N), (E), (G): AUTHOR-PROOF, not reviewed. (0.1) data, and the product fingerprint at the checkpoint: EXACT-COMPUTATION-SCOPED (census.log, run.log; two projections; both ZvK conventions). S=: OPEN. |
| Base | 3a495f80 (clean at start). No git writes. Only this directory is written. |
| Cell | FA/10 s.3 RED R7 (ii) and (iv); s.5 attack 4. |
| Mechanism | (N) Puiseux leading terms at a non-integral common slope are invariant under shears. (E) Translation perturbs the D-branch at exponent <= max(0, lambda-1), so a divergence above that keeps deg h_w and lc(h_w) fixed. (G) The limit crossings of D_v with the tube around {eta=0} are s' DISJOINT graphs over eta, even when they cluster g at a time. Distinct xi_k was never needed. |
| Depends on | T* (IPWS bb2 review-opus), Theorem S (IPWS bb1), Lemma T/T.1-T.3 and Theorem P (IPWS), S1/S3 and (B1) (AP), G0 (A1-normalized components, IPWS), and the quoted equisingular-triviality input (as in T*). R_k (IPWS, registry l.139) is used only in the S= sketch of s.4. |
| Control C*xC (z^2,w^2) | The topology holds (lines). Fails at T*.4 = P.4, since chi(source)=0 (unchanged). |
| Control Danielewski A^2->Y_(l+1) | Target Y is not C^2: there is no (x,y), no Puiseux at [0:1:0] and no (0.1). Fails at the hypothesis line of (E) and (G) (review-luna scope). |
| Control fold cusp W=(z^3+wz,w) | W is irreducible, so W' is empty. (E), (G) and T* are vacuous. |
| Control Briancon | No mate and no rho, so T*.1 is vacuous. |
| Control 3D (control-normalization.md) | The discriminant is irreducible and is not a plane curve. Fails at the hypothesis W' != empty and at (0.1). |
| Control RK maps | Source != A2. Fails at P.1 (S1/S3 needs Theorem A). |
| Control parallel parabolas / equal kappa | y=x^2 vs y=x^2+1: lambda=2, e*=0 <= max(0,lambda-1). (E*) fails, and G=F_2 is not a product. Instance k=1, ee=1 below: e*=1/4 < 1/2 and deg h_w drops 12 -> 8 with lc -3w1 (census.log): (E) fails at its hypothesis line, exactly as predicted. |
| First gap | S=: pi_1(C^2 \ C u D_w) = G_C x G_D for equal-slope (N)-pairs with (E*). The satellite reduction in s.4 reduces it to R_k plus the generation input (Gen). Unconditionally open: equal slope with e* <= max(0, lambda-1). |

## 1. (N) Shears cannot separate a non-integral common slope

Let Gamma_0, Gamma_1 share [0:1:0], with branch expansions y = c_i x^lambda + (exponents < lambda) at |x| -> oo, c_i != 0 for every conjugate, and lambda = b/a not an integer (reduced type: if a | b, one elementary shear lowers the degree, and a = 1 is a coordinate line).
(i) A translation (x,y) -> (x+w1, y+w2) changes the expansion by terms of exponent <= max(0, lambda-1) < lambda. So the leading term c_i x^lambda is unchanged.
(ii) A shear y -> y + f(x) with d = deg f. If d < lambda, the leading terms are unchanged. If d > lambda, both branches get the SAME leading term lc(f) x^d: equal slope, and now equal kappa too, which is worse. d = lambda is impossible.
(iii) The swap moves both branches to [1:0:0], with expansions x = c_i^(-1/lambda) y^(1/lambda) + ..., again equal and non-integral. Shears x -> x + g(y) then act as in (ii) with deg g >= 1 > 1/lambda. Both branches get lc(g) y^deg g: equal slope, equal leading coefficient, and non-reduced types (b, b deg g).
By induction over any word in these generators, the two branches keep equal leading exponents in every chart where they share a point at infinity. They never land at different points, because each generator sends a shared point to a shared point. So no such coordinate change yields sigma < s'/r'. Scope: the three generator types named. For all of Aut(C^2) (Jung-van der Kulk), linear maps x -> x + c y still need an inductive bookkeeping of the "first divergence exponent"; this is expected but NOT written here.
Consequence: attack 4's first mechanism is retired at this scope. The slopes cannot be separated, so the equal-slope sector must be treated at equal slope. Sections 2 and 4 do that.

## 2. (E) The translation step survives equal slope

Setting of T*: F_C is monic in y of degree n, with Puiseux roots y_j(x) of leading exponents sigma_j <= lambda := s'/r'. D = (p,q) is the A1-normalization (a birational parametrization, by G0). For t -> oo, write y_D(x) for the conjugate of D's expansion that satisfies q(t) = y_D(p(t)). Let e*_j := ord_x(y_D - y_j) (the divergence exponent; e*_j = lambda if sigma_j < lambda or if the kappa differ).
(E*) e*_j > max(0, sigma_j - 1) for all j and all conjugates of y_D.
**Lemma E.** Under (E*), h_w(t) := F_C(p+w1, q+w2) has a degree and a leading coefficient that are independent of w in C^2.
Proof. h_w = lc(F_C) prod_j [ (q(t) - y_j(p(t))) + (w2 - (y_j(p+w1) - y_j(p))) ]. The first bracket has order |x|^(e*_j) at x = p(t). The second has order <= |x|^max(0, sigma_j - 1), because y_j(x+w1) - y_j(x) = w1 y_j'(x) + ... So each factor's leading t-term is the leading term of q - y_j(p), which does not depend on w. QED.
With Lemma E, T*.2 goes through word for word. The affine count C.D_w is constant, since the parametrization is birational. Bezout fixes the total at [0:1:0]. Semicontinuity makes each branch-pair multiplicity constant, and Zariski's criterion gives equisingularity. Phi(c,d) = c-d has finite fibres, because h_w is never 0 (so C contains no translate of D). A generic small w gives (N). T*.1 and T*.3 are unchanged, since they are local. So in the equal-slope sector, T* reduces to T*.4 alone: the product for C u D_w.
Exact check (census_all.py, census.log). C = (t^2,t^3) and D_w = (t^4+w1, k t^qd + t^ee + w2), lambda = 3/2:
- k=2 (distinct kappa), for ee = 1, 3, 5: deg 12, lc 3.
- k=1 (equal kappa), ee=5 (e* = 5/4 > 1/2): deg 11, lc 2, stable as predicted.
- k=1, ee=1 (e* = 1/4 < 1/2): deg 8, lc -3 w1, which drops.
- (4,10) with ee=1: deg 20, lc 1.
At the fixed w = (2/7+3i/11, -5/13+i/3), every h is squarefree. It avoids C's cusp and every singular parameter of D. This is (N).

## 3. (G) Theorem S Step 1 without gcd(r',s') = 1

Keep the bb1 notation: v = V^s', x = V^r' xi, y = V^s' eta, t = V tau, and D_v = (a tau^r', 1 + b tau^s') + O(1/V), which is C^1 on compacta. The only use of coprimality was the claim that "xi_k = a tau_k^r' are distinct". Replace it as follows. Let g = gcd(r',s').
(G1) D_v n (D_Xi x D_rho) is the image of s' small tau-discs around the roots tau_k of b tau^s' = -1. For |a tau^r'| <= Xi, the parameter tau stays in a compact set, where |1 + b tau^s'| < rho only near the tau_k. At tau_k, d eta/d tau = s' b tau_k^(s'-1) != 0, so each piece is a graph xi = f_k(eta) over D_rho, with |f_k'| bounded uniformly in V.
(G2) The s' graphs are pairwise disjoint. Two of them meet only at a double point of D_v. Double points of D_v = D + v sit at the finitely many fixed parameter pairs (t,t') of D's singularities, so tau = t/V -> 0. The tau_k stay away from 0. This holds for any g. When g > 1, the graphs converge in groups of g to the same limit graph, but they stay disjoint for every finite V.
(G3) Isotopy. Replace f_k(eta) by f_k(s eta), s: 1 -> 0. For each s the graphs stay disjoint (at each eta their values are those of the original graphs at s eta). They stay transverse to the C-graphs eta = phi_j(xi), meeting each once, because |phi_j'| = O(delta) and |f_k'| is bounded. They avoid C's critical fibres, since |xi| stays near |xi_k| > 0. At s = 0 they are vertical discs over s' DISTINCT points f_k(0).
(G4) The rest of Theorem S is untouched. Q uses the y-projection: L0 = {eta=0} is a regular fibre of y|D_v (q'(t) != 0 at the s' roots t ~ V tau_k), and Zariski surjectivity from {eta=rho}. P, the amalgam and the Keller corollary do not see gcd.
**Corollary G (T* for any steeper type).** In T*, drop gcd(r',s') = 1 and require D to be A1-normalized (birational parametrization, by G0). T*.2 used coprimality only for birationality, and (0.1) never used it. T*.4 now uses Theorem S via (G1)-(G4). So the sector exclusion (D) of bb2 extends to a steeper component of non-coprime type in every coordinate system, e.g. (4,6), (4,10), provided the slopes differ strictly.
Exact check (run.log, words_x_410.g): cusp (2,3) u D=(t^4+w1, t^10+t+w2), type (4,10) = 2(2,5), sigma = 3/2 < 5/2, 31 critical values: H1 = Z^2, 0/24 noncommuting, low-index 1,3,5,9,7 = T(2,3) x Z, both conventions (G_D = Z here too). Remark: registry l.198 (G0, AUTH) records coprime-type components. If G0 already forces coprime types, this half of sector (ii) was empty. Corollary G closes it without that input.

## 4. The equal-slope half: reduction to S=, and the checkpoint

By s.2, T* at equal slope with (E*) needs only
**(S=)** C u D_w in (N) position, equal slope, (E*) => pi_1(C^2 \ C u D_w) = G_C x G_D, meridians in their own factors.
Satellite route (sketch, NOT a proof; C of coprime type (r0,s0), D of type g(r0,s0), distinct kappa). Translate D by (V^r' alpha, V^s') and scale. C tends to its cone C_oo = {eta^r0 = kappa_C xi^s0}. D_v tends to the g-fold translated cone K' = {(eta-1)^r0 = kappa_D (xi-alpha)^s0}, and D_v lies in a weighted tube N around K', as a g-cable over K'_reg. C crosses N in r0 s0 normal discs Delta_k (weighted Bezout, for generic alpha). Seifert-van Kampen over N and its complement gives
G = (G_C x L) *_{pi_1(dN \ C)} (G_D *_Phi (Phi x F_{r0 s0})), with L = pi_1(C^2 \ K') = T(r0,s0), [G_C, L] = 1 by R_k (IPWS: C u K' is a same-type distinct-kappa pair), the local relations [c_k, Phi_k] = 1 (Phi_k the g local D-meridians at z_k, and c_k the C-meridian, which maps to (c_k,1) in G_C x L because filling C kills every C-meridian), and G_D = <phi(L), Phi> (Zariski surjectivity from a far horizontal line, whose D-points lie in N).
Then [G_C, G_D] = 1 follows from **(Gen)**: the classes c_k, carried along dN, generate G_C. Equivalently, pi_1(dN \ C) -> pi_1(C^2 \ (C u K')) is onto. (Gen) is unproved. Uniform tube containment near the vertex of K' (where D's singularities concentrate) is also unchecked.
Checkpoint (2,3) vs (4,6): C = (t^2,t^3), D_w = (t^4+w1, k t^6 + t^ee + w2). Braid monodromy by bm.py (exact discriminant, adaptive tracking, a closure check on every lasso), then ZvK and the product test in zvk.g. The test counts transitive actions of degree <= 5 in which the normal closures of the C- and D-meridian images fail to commute.

| instance | kappa | e* | (0.1) | projection | H1 | noncommuting / actions | low-index 1..5 |
|---|---|---|---|---|---|---|---|
| k=2, ee=1 | distinct | 3/2 | stable 12 | x, and x+(3/7+i/5)y (one convention) | Z^2 | 0 / 24 | 1,3,5,9,7 |
| k=2, ee=3 and 5 | distinct | 3/2 | stable 12 | x | Z^2 | 0 / 24 | 1,3,5,9,7 |
| k=1, ee=5 | equal | 5/4 | stable 11 | x (tilted: H1 only) | Z^2 | 0 / 24 | 1,3,5,9,7 |
| k=1, ee=1 | equal | 1/4 | drops to 8 | x | Z^2 | 0 / 24 | 1,3,5,9,7 |

1,3,5,9,7 is the T(2,3) x Z count (it matches bb2 local_groups.log). The G_C counts are 1,1,2,3,2 (B_3). Scope limit: G_D = Z in every instance (counts 1,1,1,1,1). So the test certifies only that the D-meridian is central modulo finite actions of degree <= 5. The instance with k=1, ee=1 is a product at its own w, but (E) fails there, so T* cannot transfer it from w = 0. A (4,6) curve with nonabelian G_D was not found in three tries (ee = 1, 3, 5).

## 5. What moves in the RED set (author's reading; coordinator decides)

- R7 (ii), non-coprime steeper component, strict slope: excluded by Corollary G (AP), at the scope of T* (S1/S3 AP, the quoted input).
- R7 (ii), equal slope: every pair with (E*) reduces to S= (no Keller input is missing beyond S=; T*.1-T*.3 and Theorem P apply verbatim). Pairs with e* <= max(0, lambda-1) (equal kappa, early divergence) are not reached. There the translation family leaves the stratum, and the parallel-parabola control shows that the product itself can fail.
- R7 (iv), the mu=6 datum: the same split. Which (types, kappa) the datum realizes is still unchecked. That is the cheapest next falsifier: if (B1) plus the Euler count force distinct kappa, only S= remains.
- No-go (N) retires "separate the slopes by a translation plus a shear" at the scope of s.1. It does not retire the equal-slope sector itself.

## 6. Files, oracle scope, novelty

- census.py, census_all.py -> census.log: exact (sympy) deg/lc of h_w for symbolic w, and the (N) checks at the fixed rational w.
- bm.py (args: k, tilt a, out, ee, qd): exact discriminant, numerical adaptive strand tracking (step halving until every root moves < 1/4 of the minimal separation), and a closure check (the final fibre is a permutation of the base fibre, to 1e-6). words_*.g hold the braid words and the C/D labels of the base strands.
- zvk.g, run_zvk.sh, run_all.sh -> run.log: ZvK in both action conventions, H1, low-index to 5, and the normal-closure commutation test on every transitive action. Every GAP call runs under timeout 120.
- Independence: the tilted projection x + (3/7+i/5)y (9 strands, different critical set) reproduces the full x-projection fingerprint for k=2 ee=1 (left convention; the right-convention low-index run hit timeout 120). For k=1 ee=5 only H1 = Z^2 finished within 120 s. Scope: these instances, index <= 5, and G_D abelian. Nothing about S= in general.
- Novelty: registry l.120, 139 and 141, and bb1/bb2, record Theorem S and T* for coprime types only. The frontier and FA/10 list the non-coprime steeper component and equal slope as open. (E) and (G) are not in bb1, bb2, w7r1 or r1-r4. No literature priority is claimed.
