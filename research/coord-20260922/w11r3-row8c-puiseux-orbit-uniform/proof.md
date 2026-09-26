# Row 8c local Puiseux orbit (LC for every (P,Q)) and its consumer: smooth-Y LC kills the (N)/(1,9) leaf at mu=27 (w11r3, checkpoint 1)

- CLAIM: (LC_PQ) at a Z-point q over a unibranch (P,Q) point p of D (m of type (e,1^a), central h=x^P of order c, N=(e+a)/c):
  a(P+Q) = e(PQ-P-Q) + cPQ(1-Delta), Delta = sum over short x/y-cycles of (1-1/alpha); cones = short cycles plus c (if c>1), at most 2 in total.
  (Eu) |H_1(link_q)| = N * prod(cones)/(cPQ). Y smooth at q (S^3): cones pairwise coprime and N*prod = cPQ; for the trefoil this forces e = 2a exactly.
  (G) a_q = 0 at every point of D with >=2 branches whose branch through q is smooth (tangencies included; w11r2 allowed a>0 there).
  (X27) With Y smooth at the cusp Z-points, all 60 w11r2 configurations of the (N) leaf with partner (1,9) at mu=27 DIE. Lens links allowed: exactly one survives.
- STATUS: AUTHOR-PROOF (s.1-3, unreviewed) + EXACT-COMPUTATION-SCOPED (check_orbit.py: 136 genus-0 reps, 2 paths, 0 mismatches; check_cases.py; check_consumer.py).
  (X27) inherits the w11r2 structural list (AP+ECS). mu>=54 NOT done. Uniform k=2 statement REFUTED at integer level (s.4).
- BASE: 15837cbd7ba5d3fab714bdf1a3cc8b463457a1e5 (tree dirty only in other research dirs; only this directory written).
- DEPENDS-ON: w11r2 (I1'),(E1'), n_p formulas, structural list (check_system.log l.2); Theorem A (disjoint A1 missing curves, IPWS); Seifert fibrations of S^3 and
  lens spaces over S^2 with <=2 cones (standard); orbifold Riemann-Hurwitz (standard); Milnor-fibre bound chi = n - P(e-1) <= 1 (w11r2 s.2, P=2 there).
- CONTROLS: fold W=(z^3+wz,w): passes (LC) as (e,a,c)=(2,1,1), cone {2}, H_1=0 = S^3 (s.2, check_cases); it fails only budget (B), which enters at (E1') (s.3 l.1).
  C*xC: chi(source)=0 removes the '1+' in (E1') (s.3 l.1). Danielewski A2->Y_(l+1): no plane L=C_1.C_2, (I1') void (s.3 l.2). C3: no curve germ, no knot link: s.1 void.
  Briancon: no mate. Henon: D empty, no Z-point: s.1 vacuous. RK factory: Theorem A and (B) fail, so s.3 inputs (disjoint A1 M_j, E1') fail.
- FIRST GAP: (1,9) for mu>=54 needs the piece enumeration with partner degree 27k (not run); lens-space (singular Y) survivor at mu=27; iterated Puiseux types (s.1(d)).

## 1. The local orbit and its Seifert lift (LC_PQ)
Setting (as in the task): U_q minus F^-1(D) -> B_p minus K is a connected n-sheeted cover, n = e+a, K = T(P,Q), pi_1 = <x,y | x^P = y^Q>, h = x^P central.
(a) h acts semiregularly (it commutes with a transitive group): all h-cycles have length c. Fix(m) (a points) and the e-cycle S are h-invariant, so c | a and c | e;
    on S, h = sigma^k with sigma = m|_S. The cover is Seifert fibred; its base is the N-fold orbifold cover of D^2(P,Q) given by x,y acting on the N h-orbits.
(b) Boundary tori = <m,h>-orbits. In the basis (m,h) of H_1(T) (m.h = 1 for a torus knot), a torus with m-length l and orbit size s has filling meridian m^l
    and lifted fibre h^c, so the core is a fibre of multiplicity alpha = l*c/s. The S-torus: l = s = e, alpha = c. Each retained torus (an h-orbit in Fix m): l=1, s=c,
    alpha = 1, i.e. the lifted meridian meets the lifted fibre once and the filled cusp adds no cone point. There are a/c retained tori.
(c) The Fox completion is the link of Y at q: S^3 (Y smooth) or a lens space (cyclic quotient). Its fibration has orientable base (h lifts coherently), hence base
    S^2 with <=2 cones, pairwise coprime for S^3. Underlying RH on N h-orbits: z_P + z_Q + (1 + a/c) - N = 2, with z_P = N/P + sum_short (1 - l/P). Rearranged:
      a(P+Q) = e(PQ-P-Q) + cPQ(1-Delta),   0 <= Delta < 2, and Delta < 1 when c > 1.                                   (LC_PQ)
    Trefoil, c=1: 5a = e + 6 - 3eps2 - 4eps3 (the parallel author's LC). The meridian-once rule, the semiregular centre and the c-cone are all in (b).
(d) Iterated Puiseux types: the link complement is a graph manifold; each JSJ Seifert piece lifts as above, with its own centre order and base cover, and its filled
    lift must have genus-0 base with <=2 cones in total over the pieces that remain Seifert in S^3/lens. The gluing (which lifted tori stay incompressible) was NOT worked out.
(Eu) Euler lemma: the fibre-preserving map multiplies the rational Euler number by N/c, and e(S^3 -> S^2(P,Q)) = +-1/(PQ), so |H_1(link_q)| = N*prod(alpha)/(cPQ).
    Proof status: AUTHOR-PROOF sketch (pullback along the degree-N base map multiplies e by N; the fibrewise c-fold cover divides it by c). Oracle: path B below.
(G) At p with >=2 branches, the meridians of the branches not carrying M_j act trivially (only M_j is missing in U_q; F is etale on the retained sheets). Killing them
    leaves the group of the knot of the carrying branch. If that branch is smooth, the image is cyclic and transitive, so n = e and a_q = 0 for every Y (no smoothness).

## 2. Checks (two independent paths)
Path A (check_orbit.path_A): h-orbits, cycle counts, genus, cones from (b). Path B (path_B): cellular H_1 of the Fox completion from the cover of the presentation
complex of <x,y | x^P y^-Q> plus one 2-cell per meridian cycle, via Smith normal form. It uses no Seifert input.
Brute force (check_orbit.log): all transitive reps of the 2-bridge groups T(2,3), T(2,5) with a = meridian of type (e,1^a), n <= 7. That is 60 + 88 reps.
The oracle b_1 in {2g, 2g+1} gives 0 violations. Among genus-0 reps, (LC_PQ) holds for 59/59 and 77/77, (Eu) matches the Smith order for 59/59 and 77/77,
and H_1 = 0 forces g = 0. The S^3 cases with <=2 cones are {(e,a)=(2,1),(4,2)} for the trefoil and {(3,2)} for T(2,5).
check_cases.log:
  fold (S_3 on 3): m (2,1), c=1, cones [2], H_1 = 0, so S^3. PASSES (LC); a = 1 = e-1.
  explicit (2,5) orbit: x = (0 2)(1 3), y = (0 1 2 3 4), m = y^-2 x of type (3,1,1), A_5 image, cones [2], H_1 = 0, so S^3: (e,a) = (3,2) satisfies 7a = 3e+5.
  A_4 map (e=3,a=1): cones [3], H_1 = Z/2 (lens, not S^3). 22-dart planar map (e=18,a=4; x = 2^11, y = 3^7 1): cones [3], H_1 = Z/11 (lens).

## 3. Smooth-Y bound A(e, type) and the trefoil identity e = 2a
Trefoil, by hand. The cones lie in {2,3,c}, and S^3 needs N*prod = 6c with coprime cones.
  c=1: no cone gives N=6, and then 5a = e+6 with e+a = 6 gives (e,a) = (4,2). Cone {2} gives N=3 and (2,1), the fold. Cone {3} gives N=2 and e=1, impossible.
  {2,3} gives N=1. {2,2} and {3,3} are not coprime.
  c>1: cone {c} gives N=6, a=2c, e=4c. Cones {2,c} with c odd give N=3, a=c, e=2c. Cones {3,c} give N=2 and a = 2c/3 < c, contradicting c | a.
  Hence Y smooth at a simple-cusp Z-point implies e = 2a (A(e) = e/2, attained only for even e). Lens links (singular Y) allow 5a - e in {6,3,2,0,-1,-2}
  (c=1), or c*{6,3,2}, with c | (e,a).
General (P,Q) (check_consumer.log (1), e <= 40, with the Milnor bound a <= (P-1)(e-1)): every smooth solution satisfies a(P+Q-1) = e(P-1)(Q-1).
  The ratios a/e are 1/2 for (2,3), 2/3 for (2,5), 3/4 for (2,7), 1 for (3,4) and 8/7 for (3,5). The c=1, cone-free case gives e = P+Q-1 and a = (P-1)(Q-1) by hand.
  The general identity is proved only for the trefoil and is otherwise an exact table in the stated range.

## 4. Consumer: (E1') with LC
Budget (B) enters exactly at (E1'): delta - 1 = sum_{q in Z} a_q (w11r2 s.2). By (G) only Z-points over unibranch singular points of D contribute.
In the w11r2 D-model (C_i are polynomial (2,3) curves) these are the simple cusps. There each M_j point has a in LC(e_j), and n_cusp = d_i - sum a >= 0.
Also cl(A_1).cl(A_2) = L delta (I1'), and n_p = delta at every point of C_1 n C_2 (by (G), a = 0 there).
(X27) The (N) leaf with partner (1,9) at mu=27. The structural list (w11r2) is {(24,(3),9,(18)), (8,(3,8,8),9,(18))}. The second has delta = -10 and dies.
  For the first, delta = 6 and sum a = 5 must come from the cusps.
  Smooth LC: an e=3 cusp needs e even, so C_1 cannot be cuspidal. An e=18 cusp needs a = 9, not 5. Node+cusp needs a_2 = 5. FEASIBLE: 0 (path A).
  Lens LC: LC(3) = {1} (cone 3, |H_1| = 2) and LC(18) = {4,6,9}, so node+cusp (a_2 = 5) dies in every scope.
  The unique survivor is cusp-cusp with a = (1,4), n_cusp = (23,5), c = (1,1), cones {3},{3}, links of order 2 and 11 (both orbits realised, s.2).
  Path B: raw (E1) recomputed for every intersection pattern, 0 mismatches.
  Consequence: with Y smooth at the cusp Z-points (e.g. the zero-loss cell, where A1 cyclic-chart surplus forces smooth Y), the (1,9) partner is excluded at mu=27.
  The survivor needs two cyclic-quotient points of Y, of orders 2 and 11, so it moves to positive loss (R5-type).
mu >= 54: NOT decided. It needs the w11r2 piece enumeration re-run with a P_2-cover of degree 54 (one Q-piece of degree 27 or 54 plus further P_1-pieces).
  That code is specific to mu=27 and was not generalised in this budget.
  The consumer rules above (G, LC, E1') apply unchanged to any list that such an enumeration produces.
Uniform k=2 statement: FALSE at the integer level. Search mu = 2..30 in the D-model, with smooth LC, e_j >= 2, (E1'), n >= 0 and node 2d >= mu (check_consumer.log (3), raw (E1) = 1).
  First nodal tuple: mu=5, d=(3,3), e=(2 | 2), both nodal, delta=1, n_node = (1,1).
  First cuspidal tuple: mu=6, d=(4,4), e=(2 | 2), C_1 nodal, C_2 cusp with the fold orbit (e,a) = (2,1), delta=2, n = (2,3).
  These tuples ignore the infinity pieces (RH/L2/L4, o = e/gcd(e,r+s-1)). They show only that (E1') + LC + Bezout cannot close row 8c by themselves.
  They are not counterexample candidates.

## 5. Non-claims and next step
No review. No graph or PLAN change. Row 8c, R6 depth>=2 and R7 multi-active stay OPEN, and JC2 stays OPEN.
(Eu) is an author sketch backed by a 136-rep oracle. It is the load-bearing new input for (X27, smooth) and needs an independent reviewer first.
Next: an independent review of (b), (Eu) and (G). Then generalise check_system.py to mu = 27k with the smooth-LC consumer.
Also decide whether the row-8c cells (R6/R7) may assume smooth Y at cusp Z-points, or whether the lens survivor must be carried into R5.
Novelty: grep of docs/repo-atlas.md and the registry for orbifold RH, Fox completion and Puiseux local orbits found nothing.
