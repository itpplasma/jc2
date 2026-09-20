# T3 made explicit: the end of X_(H,R) is a filled Seifert cover of the torus-knot exterior, and Z_can = S^3 forces genus zero and at most two exceptional fibres

Author: coordinator (Fable 5.1), 21 September 2026. AUTHOR-PROOF plus exact computation (`t3_seifert.g`, `t3_lowindex.g`); not Luna-reviewed. Consumer: notes 11, 12; PLAN lane C.

**Integration scope notice (21 September).** Independent review
`../../frontier-global-20260920/C/58-luna-review-seifert-source.md`
returns FAIL WITH SCOPE for the source-to-filling inference below.
One place at infinity does not establish smooth disc caps, zero framing,
or the use of every meridian-fixed sheet as retained. The arithmetic and
group computations remain conditional on those missing source inputs.
The historical author derivation is preserved below; no reported filling
is yet identified with the actual canonical source boundary by this note.

## 1. The end at infinity

Let h be a dual-of-graph curve of type (k-1, k) (one place at infinity, Puiseux type (k-1, k)), so its link at infinity K = h cap S^3_R is the torus knot T(k-1, k), and E_K = S^3_R minus N(K) is Seifert fibred over the disc with two cone points of orders k-1 and k, with regular fibre h_K = (k-1)k mu_K + lambda_K in the basis (meridian, 0-framed longitude) of the boundary torus. By the affine Lefschetz theorem (A^2 minus h is Stein, the distance function has critical points of index at most 2, so the part outside a large ball carries pi_1 onto the whole), pi_1(E_K) -> pi_1(A^2 minus h) = B_k is onto; the meridian mu_K maps to a half-twist sigma and the fibre h_K to the full twist Delta^2 (the weighted C^*-action on the (a_1, a_0)-plane with weights (k-1, k) is the scaling of the roots). For k = 4 the cores of the two exceptional fibres map to x = sigma_1 sigma_2 sigma_3 sigma_1 (x^3 = Delta^2, the Z/3-symmetric polynomials x^4 + a_1 x) and y = sigma_1 sigma_2 sigma_3 (y^4 = Delta^2, the polynomials x^4 + a_0).

Let rho: B_k -> Sym(Omega) be transitive of degree mu, with retained set R = Fix(rho(sigma)) (the maximal choice; a smaller Gamma-invariant R only removes retained fillings). Let Sbar = F^-1(S^3_R) in the normalization Ybar_H, the mu-fold cover of S^3_R branched along K, and M~ the unbranched mu-fold cover of E_K with monodromy rho restricted to pi_1(E_K). M~ is Seifert fibred over the orbifold cover B~ of D^2(k-1, k): fibre degree N = the order of rho(Delta^2) (a central element of a transitive group has all cycles of the same length), base degree D = mu/N; the base sheets are the <Delta^2>-orbits, on which x, y, sigma induce permutations xbar, ybar, sigmabar with xbar^(k-1) = ybar^k = 1. The boundary tori of M~ are the <sigma, Delta^2>-orbits on Omega, i.e. the <sigmabar>-orbits on the base sheets, tbar of them; the preimages of the cone points are the <xbar>- and <ybar>-orbits, n_(k-1) and n_k of them, an orbit of length l giving a cone point of order (k-1)/l resp. k/l. Riemann-Hurwitz for the underlying surface: chi(B~) = n_(k-1) + n_k - D.

## 2. The fillings

The compact core of X_(H,R) is Ybar cap F^-1(B^4) minus the neighbourhoods of the missing components; its boundary Z_can is M~ with every boundary torus filled or glued: (i) a retained torus T_O (sigma fixes the sheets of O, |O| = N) is filled by the solid torus that is the neighbourhood of the retained circle over K; the filling slope is the lifted meridian mu~. On T_O the stabilizer lattice is Z + NZ, the lifted fibre is N h_K = ((k-1)kN, N), and mu~ = (1, 0): intersection number -1, so a retained filling produces a regular fibre, never an exceptional one. (ii) A missing torus T_O (sigma moves the sheets of O) belongs to a missing component E_j; if E_j has one place at infinity (E_j cap B^4 is a disc D_j), the neighbourhood of D_j is a solid torus glued along T_O with meridian the boundary of D_j, i.e. the longitude of the circle L~_O = E_j cap Sbar framed by D_j; since F(D_j) = h cap B^4 is a disc bounded by K in B^4, that framing is the lift of the 0-framed longitude of K, so the filling slope is the lift c_l lambda_K with c_l the order of rho(lambda_K) = rho(Delta^2 sigma^(-(k-1)k)) on O. With c_f the order of rho(Delta^2) on O, the exceptional order of the filled fibre is

    q_O = det( c_f((k-1)k, 1), (0, c_l) ) / |O| = (k-1) k c_f c_l / |O|.

(iii) If E_j has p_j >= 2 places at infinity, the neighbourhood boundary of E_j cap B^4 is a Seifert piece over a p_j-punctured sphere glued along p_j tori, and Z_can is a graph manifold; this case is not treated here beyond the remark that S^3 contains no incompressible torus.

## 3. Criterion

Theorem 3.1 (all missing components with one place at infinity). If Z_can = S^3 then the closed Seifert manifold obtained from M~ by the fillings of section 2 is S^3, hence: (a) the filled base has genus 0, i.e. n_(k-1) + n_k - D + tbar = 2; (b) the exceptional fibres, namely the cone points of order > 1 (xbar-orbits of length < k-1, ybar-orbits of length < k) and the missing fillings with q_O > 1, number at most two; (c) if two, their orders are coprime (and the Euler number is +-1/(pq), not checked here). Each quantity is computed from rho alone (`t3_seifert.g`).

Proof. Z_can is the closed Seifert manifold described (fillings along non-fibre slopes keep the Seifert structure, adding an exceptional fibre of order |slope . fibre|); S^3 is Seifert fibred only over S^2 with at most two exceptional fibres, of coprime orders. QED.

## 4. Results

| cover | mu | N | genus of filled base | exceptional fibres | S^3-compatible |
|---|---|---|---|---|---|
| standard B_4 -> S_4 | 4 | 1 | 0 | cone 3, missing filling 6 | no (3, 6 not coprime) |
| Burau mod 7, degree 342 (passes T1) | 342 | 3 | 8 | 1 cone of order 2, 17 missing fillings of orders 6..18 | no |
| all 28 covers of B_4 of index <= 10 with a fixed sheet (`t3_lowindex_10.log`) | | | | | none compatible |

So T3, in this explicit form, independently excludes every small cover and the T1-surviving Burau cover; it is the third leg of note 11 made computable, for the irreducible braid family under the one-place hypothesis on the missing components. That hypothesis is itself computable (the number of <sigma, lambda_K>-orbits inside each missing peripheral orbit) and should be added to the script; when it fails, the graph-manifold case (iii) applies.

## 5. What T3 forces, and the corrected picture (k = 4)

Write fbar for the number of base sheets fixed by sigmabar, s for the number of its other cycles, a_1 = #Fix(xbar), b_1 = #Fix(ybar), b_2 = number of ybar-orbits of length 2. Since Delta^2 acts on Omega with all cycles of length N, every <sigma, Delta^2>-orbit O has |O| = N e' with e' the length of the corresponding sigmabar-cycle, and c_f = N, so the missing filling order is q_O = 12 c_l / e'. Hence q_O = 1 forces e' = 12 c_l: every missing cycle of sigmabar has length 1 or a multiple of 12 with at most two exceptions (each exception is an exceptional fibre). Counting orbits, n_3 = D/3 + 2a_1/3 and n_4 = D/4 + 3b_1/4 + b_2/2, and D >= fbar + 12 s. The genus condition then gives

    (11/12) fbar >= D/3 + 2 - (2a_1/3 + 3b_1/4 + b_2/2 + epsilon),  epsilon = number of exceptional missing fillings,

with the bracket at most 3/2 (at most two exceptional fibres in all), so fbar >= (4D + 6)/11: the meridian must fix more than a third of the base sheets, and its other cycles must be long. T3 therefore points in the same direction as T2 (many retained sheets), not against it; both are in tension with T1, which in every known case (Burau covers) holds only when the meridian fixes about a seventh of the sheets. The universal statement for the family is thus: no transitive B_k-action with pi(H) = S_k in which the half-twist fixes at least a third of the sheets (T2, or T3) can have H normally generated by its half-twists (T1). Notes 08-09 record all evidence for it; the finite-image classification (Astra) is the current route to a proof.

## 6. The graph-manifold case: T3 forces every missing component to have one place at infinity

Theorem 6.1. Assume the missing components E_j are smooth affine rational curves (the reduction chain gives rational; smoothness is assumed here). If some E_j has p_j >= 2 places at infinity, then Z_can is not S^3.

Proof. E_j cap B^4 is a sphere with p_j holes, and the boundary of its neighbourhood in Ybar is Z_j = a circle bundle over it (fibre the meridian of E_j), glued to M~_ret (M~ with the retained tori filled) along p_j tori T_1..T_(p_j). If p_j >= 3, each T_i is incompressible in Z_j (a circle bundle over a sphere with at least three holes has incompressible boundary) and incompressible in M~_ret, because M~_ret is a Seifert manifold whose base has at least p_j >= 3 boundary circles, so it is neither a solid torus nor T^2 x I; a torus incompressible on both sides of a decomposition of an irreducible 3-manifold along it is incompressible, and S^3 contains no incompressible torus (Alexander). If p_j = 2, Z_j = T^2 x I and Z_can is M~_ret with two boundary tori identified; the identified torus T is incompressible in M~_ret unless M~_ret is T^2 x I (base an annulus without cone points, in which case Z_can is a torus bundle over S^1, not S^3) or a solid torus (impossible: its base would have at least the two boundary circles glued to Z_j); an incompressible torus in Z_can again excludes S^3. QED.

Hence T3 reduces, for smooth missing components, to the one-place case of Theorem 3.1, and the number of places at infinity of E_j is itself readable from rho: it is the number of <sigma, lambda_K>-orbits inside the sheet set of E_j, the latter being an orbit of the missing peripheral group (for the (3,4) curve, Gamma = <a, c, b a^2 b> from C/21) on the non-fixed sheets. `t3_seifert.g` now reports these counts.

## 7. Places at infinity of the missing components (`t3_places.log`) and a corollary

Standard degree-4 cover: one missing component, one place at infinity. Degree-342 Burau cover: two missing components with 16 and 1 places at infinity, so it fails T3 by Theorem 6.1 independently of the genus count.

Corollary 7.1. Under T3 (and smoothness of the missing components) every missing divisor E_j is an affine rational curve with one place at infinity, i.e. E_j = A^1. Hence the whole line-component machinery of the repository applies to a T3-survivor: in particular the reviewed identity R30_Y2_GLOBAL_MISSING_SHEET_EULER_IDENTITY (disjoint smooth affine lines) and the line-component fibre results. The missing components of a survivor are therefore not arbitrary rational curves but lines, each mapping onto h with its single place at infinity over O.

## 8. The criterion for every irreducible m' = 1 nonproper set of type (r, s)

Nothing in sections 1-3 and 6 used the cusps or the dual-of-graph structure; only the link at infinity, which for any irreducible polynomial curve h of Chau type (r, s), gcd = 1, m' = 1, is the torus knot T(r, s) (one place at infinity with Puiseux type (r, s)). So Theorems 3.1 and 6.1 hold verbatim for every such h, with: cone orders r and s (the cores map to the periodic elements of pi_1(A^2 minus h) with x^r = y^s = the fibre class, the loop of the weighted scaling), regular fibre h_K = rs mu_K + lambda_K, missing filling orders q_O = rs c_f c_l / |O| with c_l the order of rho(h_K mu_K^(-rs)) on O, base Euler characteristic n_r + n_s - D, and the genus condition n_r + n_s - D + tbar = 2. In particular T3 is a universal-scope test on the whole irreducible m' = 1 sector (any singularities), computable from rho restricted to the torus-knot group at infinity, and it forces: every missing component has one place at infinity; the filled base has genus 0; at most two exceptional fibres of coprime orders. For a union of k components all of type (r, s) through O with the same tangent, the link at infinity is a Seifert link (k regular fibres of the (r, s) fibration of S^3), the exterior is Seifert over a sphere with two cone points and k holes, and the same criterion applies with k families of boundary tori; the m' > 1 case has an iterated torus knot at infinity, whose exterior has a JSJ torus, and needs the graph-manifold analysis.
