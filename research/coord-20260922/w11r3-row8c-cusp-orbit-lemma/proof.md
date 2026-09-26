# Local cusp-orbit lemma (LC): smooth Y forces e = 2a at every simple cusp; the (1,9) mu=27 survivor dies for smooth Y (w11r3, checkpoint 1)

- CLAIM: (LC) q in M_j (f_j=1) over a simple cusp p of D, meridian type (e,1^a), n=e+a, c = order of the central class Delta^2 on the orbit. (LC-normal, any normal Y) c | gcd(e,a) and
  5a = e + c(6 - 3eps2' - 4eps3' - 12g'), so 5a <= e + 6c. (LC-lens, link a lens space) additionally g'=0 and eps2'+eps3'+[c>1] <= 2. (LC-smooth, Y smooth at q) e = 2a exactly,
  and every e=2a is realised by the smooth germ W(z, s^a - 3z^2). Tangency: a_q = 0 at every point where the image branch of M_j is smooth (Theorem L (L1)+(L3); this includes the
  tangencies that w11r2 left free). (b) e=18, a=5 is impossible for every normal Y (z(s1) <= 4 < 6). At e=18: normal {1,2,3,4,6,9}, lens {4,6,9}, smooth {9}.
  (c) (1,9) at mu=27: with LC-smooth, 0 of the 60 configurations survive. With LC-normal or LC-lens and the tangency rule, 30 survive: both C_i cuspidal, a=(1,4), all 30 partitions
  of i_p. Their cusp points have lens links with |H_1| = 2 and 11, so Y is singular at both points (R5 territory, B >= #Sing(Y) >= 2).
- STATUS: AUTHOR-PROOF (s.1-4) + EXACT-COMPUTATION-SCOPED (lc_oracle.py, exhaustive n<=9: cellular H_1 of the branched cover, 0 FAILS; check_composite.py; check_system_lc.py). Unreviewed.
- BASE: 15837cbd7ba5d3fab714bdf1a3cc8b463457a1e5 (only this directory written).
- DEPENDS-ON: Theorem A (IPWS, disjoint A1 missing curves); excess-cost Theorem L (L1),(L2),(L3 topological directions) (AP); w11r2 (I1'),(E1'),s.4 (AP+ECS); standard Seifert facts
  (pi_1(M) ->> pi_1^orb(base); |H_1| = |e|*prod alpha_i over S^2; e scales by d_B/d_F under fibre-preserving covers; Jankins-Neumann, Scott), cross-checked by the oracle.
- CONTROLS: fold cusp W (e=2,a=1): SATISFIES LC-smooth (s.3 list, oracle row (3,2,1) H_1=0). It dies only at (E1') "1+" (budget (B), chi(C x C^*)=0). S_3 discriminant map:
  meridian (2,2,2), outside hypothesis H2 (s.1). C*xC/PP: D smooth, LC vacuous. Danielewski: no plane target, so (E1') has no "1+". Both fail at w11r2 s.2 "1+", not at LC.
  C3: the branch locus is a surface and pi_1 of its complement is not B_3, so H1 fails (s.1). Briancon: no mate, no F^ (s.1 setting). Henon: D empty, vacuous. RK factory: no Theorem A, so H2 is unavailable (s.1).
- FIRST GAP: the survivors need a singular Y (lens points of order 2 and 11), so row 8c (1,9) now depends on R5 (positive-loss singular Y). The realizability of a transitive B_3 action
  with meridian (18,1^4) on 22 points is not decided (LC is only necessary). The uniform o=1 lemma for row 8c is not addressed beyond this leaf.

## 1. Setting and hypotheses
F: X=C^2 -> A^2 is etale, Y the normalisation, Z = Y - X = disjoint M_j = A^1 (Theorem A). Fix q in M_j with f_j=1 and F^(q) = p, where p is a simple (2,3) cusp of C_i and no other branch of D passes through p.
U_q is the component of F^{-1}(B_p) containing q, n = deg(U_q -> B_p) = e_j + a_q (w11r2 s.2).
H1 (Theorem L (L1)): U_q - M_j lies in X, where F is etale, so U_q -> B_p is a connected cover branched only along the cusp germ. Its monodromy rho is a transitive action of
  K = pi_1(S^3 - T(2,3)) = <x,y | x^2 = y^3> = B_3 (x = s1 s2 s1, y = s1 s2, meridian s1 = y^{-1} x), on n points.
H2 (Theorem L (L2)): M_j -> C_i is birational (f_j=1) and M_j = A^1 maps to the normalisation C_i^nu = A^1, so r=1. M_j is the only missing curve through q (disjointness), so s1 has cycle type (e,1^a).
The link of (Y,q) is the Fox completion M_q of the cover of the trefoil exterior E.
Outside scope (controls): three ramification curves through q (S_3 discriminant, meridian (2,2,2)) violates H2; a surface branch locus (C3) violates H1; an RK source without Theorem A violates H2.

## 2. Group theory: LC-normal (valid for every normal Y)
h = x^2 = y^3 = Delta^2 is central in K. rho(h) centralises a transitive group, so it is semiregular: all its cycles have one length c. c=1 is the trivial-centre case.
(i) s1 fixes each of its a fixed points, and h commutes with s1, so h permutes Fix(s1) in orbits of length c: c | a. If e >= 2, the e-cycle of s1 is unique, so h preserves it.
  The centraliser of an e-cycle within that cycle is the cyclic group it generates, so h acts on it as s1^t, and c | e. Hence c | gcd(e,a). For prime n, or whenever gcd(e,a)=1, c=1.
(ii) The h-orbits are blocks, and K/<h> = Z2*Z3 acts transitively on the n' = n/c blocks. On blocks s1 has type (e/c, 1^{a/c}): the e-cycle splits into e/c blocks permuted cyclically,
  and each fixed point spans a fixed block. The triangle relation (y^{-1}) x (s1^{-1}) = 1 and Riemann-Hurwitz give 2 - 2g' = z(x) + z(y) + z(s1) - n', with z(x) = (n'+eps2')/2,
  z(y) = (n'+2 eps3')/3, z(s1) = 1 + a/c. Here eps2' and eps3' are the numbers of blocks fixed by x and y, so eps2' = n' mod 2 and eps3' = n' mod 3. Multiplying by 6c:
      5a = e + c(6 - 3 eps2' - 4 eps3' - 12 g'),   hence 5a <= e + 6c <= e + 6 gcd(e,a).        (LC-normal)
(b) e=18, a=5: gcd = 1, so c=1 and n=23. eps2' is odd, so z(x) >= 12. eps3' = 2 mod 3, so z(y) >= 9. Then z(s1) <= n+2-z(x)-z(y) <= 4 < 6 = 1+a. This is impossible for EVERY normal Y.
  Allowed a <= 17 at e=18 (check_system_lc.log): c=1 gives a in {1,2,3,4}, c=2 gives {2,6}, c=3 gives 3, c=6 gives 6, c=9 gives 9. Union {1,2,3,4,6,9}.

## 3. Seifert step: LC-lens and LC-smooth
E is Seifert fibred over D^2(2,3) with regular fibre h. On the boundary torus the meridian meets h once (the trefoil is a regular fibre of S^3 -> S^2(2,3)).
(iii) The lifts of the boundary torus are the orbits of <m,h> = Z^2, with lattice Lambda. On an s1-fixed orbit, Lambda = <m, h^c>. The filling curve is m, and Delta(m, h^c) = c*1/c = 1: no cone point.
  On the e-cycle orbit, Lambda = {m^i h^j : i + t j = 0 mod e}. The filling curve is m^e and the lifted fibre is h^c, so Delta = e*c/e = c: ONE cone point of order c, and none when c=1.
  This corrects the sketch's "no cone points" for c > 1. So M_q is Seifert over the closed orbifold S_{g'}(2^{eps2'}, 3^{eps3'}, c), with rational Euler number
  e(M_q) = e(S^3 -> S^2(2,3)) * d_B/d_F = (1/6) n'/c. The covering is fibre-preserving and honest on E, and the fillings are lifts of fillings, so the scaling applies.
(iv) Since pi_1(M_q) ->> pi_1^orb(base), a lens space or S^3 forces g'=0 (else the group surjects onto pi_1(Sigma_g'), which is not cyclic) and at most 2 cone points
  (the orbifold group of S^2 with >= 3 cone points is not cyclic). This is LC-lens. With g'=0, |H_1(M_q)| = |e| prod alpha_i = n' 2^{eps2'} 3^{eps3'} / 6.
  Y smooth at q: M_q = S^3, so the cones are pairwise coprime and n' 2^{eps2'} 3^{eps3'} = 6. By the parity rules the only solutions are n'=3 with eps'=(1,0), where the block type is (2,1)
  and the cones {2,c} need c odd, and n'=6 with eps'=(0,0), where the block type is (4,2) and the cone is {c}. In both cases e = 2a.   (LC-smooth: e_j = 2 a_q, n = 3a.)
  Realisation (check_composite.py, exact): F_a(z,s) = W(z, s^a - 3z^2) has Jac = a s^{2a-1}. Its critical curve s=0 maps onto the cusp 27u^2 + 4v^3 = 0,
  the degree is 3a, and the fibre over a cusp point is s^{2a} (s^a - const). So the meridian is (2a, 1^a) with a smooth source. W is F_1, so the fold-cusp control PASSES LC.
  The sketch's formula 5a = e + 6 - 3eps2 - 4eps3 is the c=1 part of the RH identity. Adding the H_1 condition cuts it to (e,a) in {(2,1),(4,2)}.
(v) Oracle (lc_oracle.py, exhaustive over all transitive actions with n <= 9, 20 s). It uses the presentation complex of <x,y|x^2y^-3> (homotopy equivalent to E), lifted to n sheets,
  with one 2-cell per lifted meridian m^k, and takes the Smith normal form. It checks (P1) LC-normal, (P2) |H_1| = n' 2^eps2' 3^eps3'/6 when g'=0 and infinite otherwise,
  and (P3) H_1 = 0 iff e = 2a. Realised types: (3,2,1) H=0; (4,3,1) |H|=2; (6,4,2) H=0; (6,5,1) 4; (7,6,1) 7; (8,7,1) 12; (9,6,3) with c=3, H=0; (9,7,2) 3; (9,8,1) 12. 0 FAILS (lc_oracle_n9.log).
  This oracle computes H_1 cellularly and does not use the Euler-number formula, so it is independent of (iii)-(iv).

## 4. Tangency rule and the row-8c (1,9) mu=27 check
Tangency rule (AP, from Theorem L). Let q be in M_j over p, and let the image branch C_x of the M_j-germ at q be smooth. This covers transverse points, nodes AND tangencies of C_1 with C_2.
Every other branch of D at p pulls back into X near q (no other missing curve passes through q), where F is etale. So rho_x factors through pi_1(B_p - C_x) = Z (L1).
The image is then cyclic, generated by the meridian acting as an n-cycle, so a_q = 0 (L3 (d)=>(a)=>(b)=>(c), the topological directions; Lemma 5.2 is not used).
w11r2's check_system.py let a_q range over [0,delta] at tangencies. That was weaker than necessary. Hence sum_q a_q runs over the cusp points only.
Corollary (smooth Y at the cusp points): (E1') becomes delta = 1 + sum over cusps p and missing M_j over the cusp branch of e_j/2. Every such e_j is even.
(c) check_system_lc.py is check_system.py verbatim (it reproduces 120 tried, 60 feasible, 0 path-B mismatches) plus an appended section. The section re-enumerates ALL a-vectors
  for each of the 60 configurations: cusp slots a in LC-allowed cap [1, min(e-1,d)], tangency slots in [0,delta] (w11r2 mode) or {0} (tangency rule), sum = delta-1 = 5,
  and cusp load sum <= d_i. The allowed sets are computed from the formulas in s.2-3, not hard-coded, and it asserts LC-smooth == {e/2} for e <= 40. Results (check_system_lc.log):
    LC none:   60/60 (both tangency modes)     LC normal: 59/60 (w11r2 mode), 30/60 (tangency rule)
    LC lens:   59/60, 30/60                     LC smooth: 0/60 and 0/60
  The dead configurations for Y smooth: C_2 must be cuspidal (w11r2 s.4, 2*9 < 27), and e=18 forces a=9 > 5 = delta-1. (C_1 cuspidal is impossible anyway, since e=3 is odd.)
  Exact survivors (normal/lens, tangency rule): s1 = s2 = cusp, a(C_1 cusp, e=3) = 1, a(C_2 cusp, e=18) = 4, i_p any of the 30 partitions of 9. Then n_p = delta = 6 at all points,
  I_Z = 0, and n_cusp = 23 and 5. The earlier explicit survivor (C_1 nodal, a=5 at C_2) is DEAD for every Y, by (b).
  Local type of the survivors: e=3, a=1 gives c=1, eps=(0,1), and M_q is Seifert over S^2(3) with |H_1| = 2 (the oracle row (4,3,1) confirms 2 exhaustively).
  e=18, a=4 gives c=1, eps=(0,1), and |H_1| = 22*3/6 = 11 (formula; beyond oracle range). Neither link is S^3, so Y has two singular points over D and B >= #Sing(Y) >= 2
  (A1 cyclic-chart surplus, IPWS, frontier-index). The (1,9) leaf at mu=27 therefore leaves the smooth-Y cells and becomes an R5 instance.

## 5. Controls, with the failing line
- Fold cusp W (e=2, a=1, n=3): H1 and H2 hold (critical curve smooth, unique). c=1 and eps=(1,0) satisfy s.2, and s.3 (iv) lists it (n'=3), so LC is SATISFIED. The oracle gives H_1=0.
  It dies only at w11r2 s.2 "(E1') delta = 1 + sum a_q", through the budget (B), since its global source has chi(C x C^*) = 0 (excess-cost calibration).
- S_3 discriminant C^2 -> C^2/S_3: the meridian acts as (2,2,2) on the regular orbit, because three reflection lines meet at 0. H2 fails (s.1). Disjointness (Theorem A) excludes this.
- C*xC (PP) pairs: D is smooth, so there are no cusps and LC is vacuous. Every local germ they have satisfies LC. Their exclusion is w11r2 s.2 "1+": chi(source) = 0 gives delta = sum a.
  Danielewski: no plane target, so neither L nor (E1') is defined (w11r2 s.1 (a)). LC is local and passes.
- C3 control (docs/control-normalization.md): the branch locus in C^3 is a surface. The local complement group is not the trefoil group, and there is no B_3 action, so H1 fails (s.1). This is step (i).
- Briancon: no Keller mate, so there is no F^, Y or D. s.1 "Setting" fails. Henon: invertible, D empty, so there is no cusp point and s.1 is vacuous.
- RK factory (unconventional/ideas.md s.3): Omega is not C^2 and G does not extend, so Theorem A (disjoint A1 missing curves) is unavailable (registry, as in w11r2). H2 (meridian (e,1^a)) is not guaranteed,
  and budget (B) fails. LC is not claimed for RK, and the D_4 example is not a cusp orbit of the required type.

## 6. Non-claims and first gap
No review; no graph change. JC2, row 8c, R6 depth>=2 and R7 separated sole-active stay OPEN. Claimed exclusion (AP+ECS): the (1,9) mu=27 leaf with Y smooth at the two cusp points.
The corollary e_j = 2a_q applies to any smooth-Y cusp point in any row-8c configuration.
LC is necessary only. Existence of a transitive action with meridian (18,1^4) on 22 points is undecided, and so is whether its link is exactly a lens space realisable on Y.
Scope caveats: the cusp must be simple ((2,3)), lie on no other branch of D, and carry missing curves with f_j = 1. The Euler-number scaling (s.3 (iii)) is quoted, and the oracle confirms it only for n <= 9.
Next decisive test: rerun the w9r3/w11r2 row-8c census with "sum a over cusps only, e_j = 2a_q (smooth Y)". Any surviving leaf then needs even e over every cusp.
