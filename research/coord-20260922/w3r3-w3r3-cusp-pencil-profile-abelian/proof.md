# One T(d,d+1) cusp plus d ordinary nodes on a (d+1,d+2) polynomial curve: abelian complement

Card (Opus author, 23 Sep 2026, base fbd3f786; writes only this directory)
- Claim: Theorem. Let Gamma = (p,q)(C) be a polynomial curve with deg p = d+1, deg q = d+2 and d >= 2, whose affine singularities are exactly one T(d,d+1) cusp and d ordinary nodes. Then pi_1(C^2 \ Gamma) = Z. Section 0 corrects the normal form: there are TWO families, P_{a,b} = (t^d(t+a), t^{d+1}(t+b)) and one extra curve Q_d = (t^(d+1), t^d(t^2+1)). Q_d has cusp + d ordinary nodes for d=2..7 (mod-p census).
- Status: the Theorem, all d, is AUTHOR-PROOF by route A (section 2). Its inputs are Lemma S and Lemma L (vertical form), both IPWS-scope; the generic-direction form (note 28 section 2(b), note 40 corollary), which is AUTHOR; and Hattori (classical). Route B (pencil through the cusp, section 1) gives an AUTHOR reduction, G abelian <= G_0 abelian, plus EXACT-COMPUTATION-SCOPED G_0 = Z^2 for P_{2,1} at d=2..7 and P_{-3,5/2} at d=3,5. General-d route B is OPEN (first gap). Not reviewed.
- Depends on: torsion notes 25-28 (Lemma S, Lemma L: review-foundation-a IPWS-scope; the false non-birational clause is not used, since gcd(d+1,d+2)=1), note 40 (AUTHOR), Hattori.
- Controls (failing line):
  - (i) a=b=0, i.e. (t^(d+1),t^(d+2)): fails at section 1, line S0. The multiplicity is deg-1, so Gamma~ is a section and there are no branch fibres. Direct ZvK has epimorphisms onto S3 (d=2) and S5 (d=3).
  - (ii) b = d(d+2)a/(d+1)^2: fails at section 1, line S2. A branch fibre carries an A_2 cusp, so the relation is sigma^3 (a braid relation). G has epimorphisms onto S3 (d=2) and S5 (d=3). It also fails at section 2, line L3: the member is on Sigma.
  - Fold cusp W: fails at section 4 (Keller consequence (4.2)/(B); chi(source)=0).
  - RK G1: S_G is smooth and not of this shape, so hypothesis H fails.
  - C3: no plane pencil, so there is no analogue of section 1, line S0.
  - Briancon: no mate. PP C*xC: fails (B)/Theorem A in section 4. Henon: S_F is empty.
- First gap: route B for general d. The special fibres and local braid types are proved (section 1), but the conjugating arcs are not derived by hand. Equivalently, show that the pencil's monodromy group in Art(B_2) = pi_1(UConf_2(C^*)) has F_3-coinvariants Z^2. Route B is also not done for Q_d.

## 0. Normal form (correction to the task's step (0))

Put the cusp at t=0 and at (0,0). Then p = t^d(alpha t + beta) and q = t^d(gamma t^2 + delta t + eps), with alpha, gamma != 0. The allowed automorphisms are x -> c1 x + c0 and y -> c2 y + c3 x + c4, plus t -> kappa t. Degrees forbid y -> y + x^k with k >= 2.
- If beta != 0: kill eps with y -> y - (eps/beta) x. The Puiseux type T(d,d+1) forces the t^(d+1) coefficient of q to be nonzero (otherwise the type is (d; d+2, ...)). Rescaling gives P_{a,b}, with a, b != 0. The ratio b = a puts the point t = -a on the cusp, so it is excluded.
- If beta = 0: p = alpha t^(d+1), and multiplicity d forces eps != 0. Kill delta with y -> y - c x and rescale to get Q_d = (t^(d+1), t^d(t^2+1)): a single curve, whose cusp tangent is the line x = 0. It is the limit a -> 0, b -> infinity with ab fixed.
Census (check_sing.sage, GF(1000003), check_sing.log): P_{2,1} and Q_d at d=2..7, and P_{-6,5} (same ratio as P_{-3,5/2}) at d=3,5, have d+1 singular points, and every off-origin point has nondegenerate Hessian. So they have exactly the cusp plus d ordinary nodes. The graph-dual ratio has one non-A_1 off-origin point, as predicted: the A_2 cusp at t0 = -da/(d+1).

## 1. Route B: the pencil of lines through the cusp (Gamma = P_{a,b})

S0 (setup). Gamma-bar has degree d+2 and O = (0,0) has multiplicity d = deg - 2. Line y = lambda x: q - lambda p = t^d (t^2 + (b-lambda) t - lambda a), so each line meets Gamma in 2 further points. Blow up O to get the Hirzebruch surface Sigma_1, with exceptional section E (E.E = -1), the section L~_inf (+1, disjoint from E) and the bisection Gamma~. Then C^2 \ Gamma = Sigma_1 \ (Gamma~ u E u L~_inf), and the generic fibre is P^1 minus {E, L_inf, p1, p2}, i.e. F_3.
Parametrise the bisection by t: lambda(t) = t(t+b)/(t+a), with deck involution t' = -a(t+b)/(t+a). In the chart (x, lambda), y = lambda x, which is an isomorphism on {x != 0}, the fibre is C_x \ {0, x1, x2} with x_i = t_i^d(t_i + a). The chart curve E u Gamma~ = {x R(lambda,x) = 0} is monic of degree 3 in x. So ZvK gives G_0 := pi_1(C^2 \ (Gamma u V)) with V = {x=0}, and G = G_0 / <<m_V>>.
Special fibres (the complete list, generic member):

| fibre | event | local braid / relation |
|---|---|---|
| S1: lambda = 0 (tangent cone y=0) | the point t=0 meets E; Gamma~ is smooth there, x ~ c lambda^d | (full twist of {E,p})^d: [(e g)^d, e] = 1 |
| S2: lambda_+-, the roots of lambda^2 + (4a-2b) lambda + b^2 (distinct iff a != b) | simple critical points of lambda(t), t^2 + 2at + ab = 0; Gamma smooth there iff b != d(d+2)a/(d+1)^2 | half twist: g' = g'' |
| S3: d node values | x(t) = x(t'), t != t' | full twist: [g', g''] = 1 |
| S4: lambda = inf (the fibre V, deleted in the chart) | t=-a gives x2 ~ c/lambda -> E; t -> inf gives x1 ~ lambda^(d+1) -> L_inf (contact d+2) | killed by m_V |

Nothing else is special: E and L~_inf are disjoint; Gamma-bar meets L_inf only at P_inf = [0:1:0], which lies on V; and Gamma~ meets E only in the tangent-cone direction.
Hurwitz check. Monodromy lies in Art(B_2) = B_2(C^*) (strand E fixed). Abelianise as (sigma-exponent, winding about E). The finite fibres sum to 2*1 + 2d = 2d+2 and d. The infinity braid from the asymptotics, Delta^(2(d+1)) Delta_{E,x2}^(-2(d+2)), gives (2d+2, 2(d+1) - (d+2)) = (2d+2, d). They agree.
Reduction lemma (AUTHOR). H_1(G_0) = Z^2 is spanned by [Gamma] and [V], and m_V maps to [V]: it links V once and Gamma zero times. Hence if G_0 is abelian, then G = Z^2/<[V]> = Z.
Exact evidence (g0_pencil.sage, g0_pencil.log). Sage ZvK on x R(lambda,x) gives G_0 = <x0,x1 | [x0,x1]> = Z^2 for (a,b) = (2,1) at d = 2,3,4,5,6,7, and for (-3,5/2) at d = 3,5. These seeds are ordinary members (census above). This computation is independent of section 2. It uses 3 strands for every d, so it is cheap. General d is the first gap. Note: for Q_d the tangent cone is V itself, so S1 and S4 merge. Then e is related only through m_V, and the reduction lemma is not available in this chart.
Controls. At (ii) (a,b) = ((d+1)^2, d(d+2)), S2 fails: the fibre through the A_2 cusp is transverse to its tangent, so the local braid is sigma^3 and gives a braid relation. G_0 is then nonabelian at d=2,3, because its quotient G is (direct_g.log). At (i) a=b=0, S0 fails: the quadratic becomes t(t - lambda), multiplicity d+1.

## 2. Route A: the fixed-p stratum (all d; the Theorem)

L1 (stratum). Fix p = t^d(t+a) with a != 0, and let L_a = {q = t^(d+2) + delta t^(d+1) + v}. Every member with delta != 0 has the T(d,d+1) cusp at t = 0. P_{a,b} is the member delta = b of the (u,v)-slice. Put Y = {(delta,u,v) : Res_t(p - u, q_delta - v) != 0}. It is monic in v over the simply connected base (delta,u), with coprime type (d+1,d+2), so Lemma S applies (IPWS-scope).
L2 (slice). Fix a generic u, with roots xi_0..xi_d of p = u. The delta-slice is the (delta,v)-plane minus the lines v = xi_j^(d+2) + delta xi_j^(d+1). Their dual points are (X_j,Y_j) = (xi_j^(d+1), xi_j^(d+2)). Using xi^(d+1) = u - a xi^d, we get X = u - a xi^d and Y = u xi - a u + a^2 xi^d. The u-dependent affine map (X,Y) -> ((u-X)/a, Y + a u + a(X-u)) sends them to (xi_j^d, u xi_j).
General position, uniformly in d. As u -> inf, xi_j = omega^j U + O(1), with U^(d+1) = u and omega = exp(2 pi i/(d+1)). After rescaling the axes by U^d and U^(d+2), the points tend to (omega^(-j), omega^j). These are d+1 distinct points on the hyperbola XY = 1, so their first coordinates are distinct and no three are collinear (a line meets a conic in at most 2 points). Both conditions are open, so for |u| >> 0 the lines have distinct slopes and no three are concurrent. By Hattori the slice group is Z^(d+1), and by Lemma S pi_1(Y) is abelian.
(routeA_slice.log is a 200-bit numerical sanity check, not a proof: at u = 3+i, d = 2..9, the minimum triple determinant is >= 0.45.)
L3 (member). Suppose Gamma = P_{a,b} has exactly the cusp plus d ordinary nodes. Then it has the maximal number d+1 of singular points allowed by delta = d(d+1)/2, since every extra point has delta >= 1. This is an open condition on delta in L_a, so the generic member has the same data. The note 40 corollary (generic-direction Lemma L; AUTHOR) then gives pi_1(C^2 \ Gamma) = pi_1(Y). This group is abelian, so it equals H_1 = Z. If the vertical projection already has the generic number d+2 of distinct singular fibres, the IPWS vertical Lemma L (28 section 2(a)) suffices.
Q_d. Take p = t^(d+1) and L' = {t^(d+2) + c t^d + v}. Every member with c != 0 is equivalent to Q_d. The c-slice lines v = xi_j^(d+2) + c xi_j^d have dual points (omega^(-j) U^d, omega^j U^(d+2)), which lie on XY = U^(2d+2). This is exact, not asymptotic. By Hattori and Lemma S, pi_1(Y_{L'}) is abelian, and Lemma L for the generic member Q_d gives Z. This agrees with direct ZvK for Q_2 and Q_3 (1 generator).
Control (ii) in route A. At the graph-dual delta, the extra A_2 cusp raises sum(a_tau - 1) by 1, so N(h) drops and the member lies on Sigma. Lemma L fails at L3 (a B_(r+1)-type phenomenon, note 29 section 2).
Independent oracle (direct_g.sage; Sage ZvK on the implicit equation, sheared): P_{2,1} at d = 2,3 and Q_2, Q_3 simplify to 1 generator, i.e. Z. At d=4 the result is 3 generators with abelian invariants (0) and no epimorphism onto S3, S4 or S5. That is inconclusive on its own, but it is covered by G_0 = Z^2.

## 3. Evidence table

| object | d | result | file |
|---|---|---|---|
| G_0 pencil, P_{2,1} | 2..7 | Z^2 | g0_pencil.log |
| G_0 pencil, P_{-3,5/2} | 3, 5 | Z^2 | g0_pencil.log |
| G direct, P_{2,1}, Q_d | 2, 3 | Z | direct_g.log |
| control (i) torus curve | 2, 3 | epis onto S3 (1), S5 (6) | direct_g.log |
| control (ii) graph dual | 2, 3 | epis onto S3 (1), S5 (1) | direct_g.log |
| census, P and Q, mod 1000003 | 2..7 | cusp + d A_1 | check_sing.log |

## 4. Consequence for the stable-letter / PB lane (consumer; not re-verified here)

Suppose Gamma = S_F for a Keller map with the H0 profile (C/same-tube, w3r1, w3r2). Then rho: pi_1(C^2 \ S_F) -> S_mu has cyclic image. Cyclic image makes every local monodromy abelian, so the excess E = 0. The zero-excess Theorem 1 (zero-excess-orevkov, IPWS given (B), Theorem A and Orevkov 5.2) then excludes it: the plane enters through budget (B) and chi(source) = 1. Note 28 also cites a reviewed abelian-complement exclusion. So every admissible marked action of w1/w2 is vacuous at every d, including the w3r2 PB-passing class d=5, u=1, mu=7. The fold cusp fails here, at (4.2)/(B) with chi(source) = 0. PP fails at Theorem A. Briancon has no rho.

## 5. Novelty and files

A grep for 'pencil through the cusp', 'lines through the cusp' and 'multiplicity deg-2' finds no repository use of this pencil. The only hit is Flenner-Zaidenberg in literature-polynomial-curves/audit.md (a cuspidal classification, read from the abstract only). The pencil method for curves with a point of multiplicity deg-2 is probably classical; no citation is claimed or checked. Route A reuses the note 28 hyperbola witness; the stratum-specific reduction to (xi^d, u xi), the Q_d normal form, and the 3-strand oracle are this packet's additions.
Files: g0_pencil.sage, direct_g.sage, check_sing.sage, routeA_slice.sage and their .log files. Extension (every one-place curve with a point of multiplicity deg-2): not attempted.
