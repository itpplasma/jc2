# Conjecture A' on the maximal-cusp strata: the generic member's complement is the group of an explicit hypersurface complement in C^(r+1), with cusps giving braid relations and nodes commutations

Author: coordinator (Fable 5.1), 21 September 2026. AUTHOR derivation (the note-14 slice argument applied inside a stratum) plus an explicit local monodromy computation; not Luna-reviewed. Consumer: note 22 (Conjecture A'), note 23.

**Correction (21 September 2026, after C/88).** The half-twist mechanism of section 3 and its local coefficient are withdrawn (note 25 section 0, items 4-5; C/88 sections 4-5). Note 25 gives the linear-section description of `X_b`, the surjection from every member (Lemma S), and certified `pi_1(X_b) = Z` for `(r,d) = (3,2), (5,2)` and generic `(4,3), (5,3)`. Section 2's generic-member identification remains AUTHOR.

## 1. The stratum and its universal space

Fix coprime r < s and put d = s - r. The maximal-cusp stratum of type (r, s) consists of the polynomial curves with q' = b p' for a polynomial b of degree d (then p' and q' share all r - 1 roots of p': r - 1 ordinary cusps for generic data). For d = 1 this is the dual-of-graph stratum. For fixed b, every such curve is (p, q) = (p, Q_b(p) + v) with Q_b(p) := the primitive of p' b vanishing at 0, so the stratum with this b is parametrized by (p, v) in Poly_r x C, and the curve is the (u, v)-plane slice through (p_0, v_0) of

    X_b := { (p, v) in Poly_r x C : Res_xi( p, Q_b(p) + v ) != 0 },

the complement of the irreducible hypersurface D_b = { (p, v) : some root xi of p has Q_b(p)(xi) = -v } (the image of the incidence variety, irreducible).

## 2. Generic member = pi_1(X_b)

Project X_b to Poly_r (forget v): the fibre over p is C minus the r points v_i = -Q_b(p)(xi_i), xi_i the roots of p; this is a locally trivial fibration with a section (v large) over Poly_r minus the bifurcation set, whose components are Delta_r = { p not squarefree } and the Maxwell set Max_b = { Q_b(p) takes equal values at two distinct roots of p }; D_b contains no fibre line. The slice curve of (p_0, v_0) is the fibre over the u-line { p_0 - u }. The u-lines foliate Poly_r, the u-line of a generic p_0 meets both components (critical values of p_0 give double roots; nodes of the generic curve give Maxwell points), and the argument of note 14 (fibration over the parameters of the u-lines, normality of the image, normal generation of pi_1(Poly_r minus bifurcation) by meridians because Poly_r is simply connected) gives, for generic p_0 and this b,

    pi_1(A^2 minus h) = pi_1(X_b).

So Conjecture A' on the maximal-cusp strata is the statement: pi_1(X_b) is abelian for every b of degree d >= 2, while pi_1(X_b) = B_(r+1) for d = 1 (note 14: X_b is then the discriminant complement of degree-(r+1) polynomials).

## 3. Local monodromies

Zariski-van Kampen over Poly_r: pi_1(X_b) = F_r / << x^-1 (gamma . x) >>, gamma over meridians of Delta_r and of Max_b, x over the r meridians of the fibre punctures. At a generic point of Delta_r, p has a double root xi_0, the two roots xi_i, xi_j = xi_0 +- epsilon swap by a half-twist, and since Q_b' = p' b vanishes at xi_0 with p'(xi) ~ p''(xi_0)(xi - xi_0), the difference Q_b(xi_i) - Q_b(xi_j) = integral from xi_j to xi_i of p' b ~ (p'' b)(xi_0) [ (xi_i - xi_0)^2 - (xi_j - xi_0)^2 ]/2 = 0 at second order, and the third-order term gives Q_b(xi_i) - Q_b(xi_j) ~ c epsilon^3: the two fibre punctures perform three half-twists while the roots perform one. So every Delta_r meridian yields a braid relation between (transported) x_i, x_j: these are the cusps of the slice curve (every double root of p - u is a root of p', hence of the shared factor). At a generic point of Max_b two punctures collide transversally without the roots colliding: a full twist, i.e. a commutation between transported meridians: the nodes. (For the sub-maximal strata q' = w b with w a proper factor of p', the double roots of p at roots of p'/w give a simple collision of the punctures, i.e. an identification x_i = x_j: the vertical tangencies.)

Hence pi_1(X_b) = F_r / << braid relations at the Delta_r-meridians, commutations at the Max_b-meridians >>, with the conjugations given by the transports in the base Poly_r minus (Delta_r cup Max_b). For d = 1 this is the standard presentation of B_(r+1) (adjacent pairs braid, far pairs commute, note 14). For d >= 2 the Maxwell set is larger (the generic curve has (r-1)(r+d-3)/2 nodes against r(r-1)/2 pairs of punctures), and Conjecture A' predicts that the extra commutations force the monodromy group M_b < B_r (the image of pi_1(Poly_r minus bifurcation) in the braid group of the r punctures) to contain a half-twist, after which the meridians are identified and the group is abelian. Whether M_b contains a half-twist for d >= 2 is a finite computation per (r, d) on the braid monodromy of X_b, and it is the exact form of the conjecture on these strata.

## 4. What this gives

A' on the maximal-cusp strata is reduced to a family of explicit hypersurface complements X_b, one per (r, b), with the generic-member identification proved by the note-14 argument. The d = 1 case is the reviewed/author B_(r+1) chain; the d >= 2 cases are exactly where every certified computation returned Z. The sub-maximal strata (fewer shared roots) admit the same description with identification relations at the non-cusp double roots, which only makes the group smaller; so within the cusp strata A' reduces to the maximal ones. Tacnodes, triple points and higher singularities are separate strata with their own universal spaces (note 22 section 3).
