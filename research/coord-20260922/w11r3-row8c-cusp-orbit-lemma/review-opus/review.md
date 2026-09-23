# Fresh review: local cusp-orbit lemma (LC), w11r3 row 8c

- VERDICT: INDEPENDENT-PASS-WITH-SCOPE for the local lemma LC (LC-normal, LC-lens, LC-smooth incl. a=0), claim (b), and the tangency rule. CONDITIONAL for (c).
  (c) excludes (1,9) at mu=27 with Y smooth at the cusp points, but only on the unreviewed w11r2 system (60 configurations, (E1') budget sum a_q = delta-1 = 5).
- SCOPE: q in M_j, f_j = 1, disjoint A1 missing curves (Theorem A, IPWS), Y normal, p a simple (2,3) cusp with no other branch of D through p.
- REVIEWED: base 15837cbd. HEAD 7795f65c only adds files and does not touch w11r2 or excess-cost. sha256 prefixes: proof.md bc810cd9, lc_oracle.py 8eeceb86,
  check_system_lc.py 26d2c3c8, check_composite.py 5040c477.
- ORACLE: review-opus/rev_oracle.py uses a different code path. It enumerates by sympy low_index_subgroups of <a,b|aba=bab> (index <= 8, a=0 included), plus random dessins up to n=24.
  It computes H_1 cellularly on the lifted Wirtinger complex with its own integer elimination. The author's check was exhaustive only up to n=9 and skipped a=0.
- RESULTS: 19 exhaustive types plus 26 random types, 0 FAILS for the RH identity, |H_1| = n' 2^eps2' 3^eps3'/6 (infinite if g'>0), and [S^3-like <=> e=2a].
- NEW: a transitive B_3 action with meridian (18,1^4) on 22 points EXISTS, with c=1, g'=0, eps'=(0,1) and cellular |H_1| = 11. This settles the author's open local question.
- DEFECTS (non-fatal, text only): (1) "eps2' = n' mod 2, eps3' = n' mod 3" holds only as a congruence. (2) s.3(iv) misses the solution n'=1, eps'=(1,1) (a=0).
- FIRST GAP: w11r2 (I1'),(E1'),s.4 are unreviewed, and so (c) is conditional. The survivors need a singular Y (lens points of order 2 and 11), which puts them in R5.
- CONTROLS: all fail at stated lines (s.4 below). The fold-cusp W satisfies LC and dies at the budget, as claimed.

## 1. Independent reconstruction of LC
Setting (H1, H2) re-derived without Theorem L. Y is normal and A^2 regular, so purity puts the branch locus of F^ in F^(Z). U_q is normal and connected, so U_q - F^{-1}(D) -> B_p - cusp
is a connected covering, which gives a transitive action of K = pi_1(S^3 - trefoil) = B_3. M_j -> C_i is finite and birational, and M_j = A^1, so M_j -> C_i^nu is an isomorphism and the local degree at q is r=1.
Disjointness gives exactly one e-cycle. The other sheets over generic cusp points lie in X, where F is etale, so they are fixed points. Meridian type (e,1^a): OK.
The link of (Y,q) is the Fox completion of the cover of the trefoil exterior (normal and finite). OK.
LC-normal: h = Delta^2 = x^2 = y^3 is central, so rho(h) is semiregular with cycle length c. h preserves Fix(s1) and the support of the unique e-cycle, so c | gcd(e,a).
The action on blocks (h-orbits) factors through PSL(2,Z). s1 has block type (e/c, 1^{a/c}), which I checked via h|cycle = s1^t. RH for the triple (x, y^{-1}, s1^{-1}), product 1, gives
2-2g' = (n'+eps2')/2 + (n'+2eps3')/3 + 1 + a/c - n'. Multiplying by 6c gives exactly 5a = e + c(6-3eps2'-4eps3'-12g'), with eps' the ACTUAL fixed-block counts. OK.
Defect (1): the counts are not the residues. Oracle rows (6,5,1) eps2'=2, (9,8,1) eps2'=3 and (23,21,2) eps2'=3 have n' odd or even with eps2' > n' mod 2.
  No consequence: check_system_lc.py loops over all eps with (n'-eps2') % 2 = (n'-eps3') % 3 = 0 and g' >= 0, and (b) uses only lower bounds.
  I recomputed the e=18 set by hand for c in {1,2,3,6,9} and got {1,2,3,4,6,9}, which matches the log.
(b) n=23, c=1: eps2' >= 1 gives z(x) >= 12, and eps3' >= 2 gives z(y) >= 9. Then z(s1) <= 25-21 = 4 < 6. Valid for every normal Y. No (23,18,5) turned up in random search (anecdotal).
Seifert step: E is Seifert over D^2(2,3) with fibre h = m^6 l, so Delta(m,h) = 1. On an s1-fixed <m,h>-orbit, Lambda = <m,h^c>, the filling meets the fibre once, and there is no cone.
  On the e-cycle orbit, Delta(m^e, h^c) = c, which gives a cone of order c. The base is S_{g'}(2^{eps2'}, 3^{eps3'}, c).
  |H_1| = |e(M_q)| prod alpha = (n'/6c) 2^{eps2'} 3^{eps3'} c. The Euler scaling is quoted. My cellular oracle confirms the resulting |H_1| formula for all 45 types, including n=22 and 23, with c = 1, 2, 4, 5, 7.
LC-lens: pi_1 surjects onto pi_1^orb(base), so g'=0 and at most 2 cones. OK.
LC-smooth: we need |H_1| = 1, g'=0, and at most 2 coprime cones. Then n' 2^{eps2'} 3^{eps3'} = 6 has four solutions: n'=6 (0,0), n'=3 (1,0), n'=2 (0,1), n'=1 (1,1).
  n'=2 (0,1) violates eps3' = n' mod 3.
  n'=1 (1,1) is defect (2): it has a=0 and e=c=n, the cones are {2,3,c}, and c=1 would force n=1 and e=1, contradicting the singular cusp image of the smooth M_j germ.
  So it is excluded by the cone count the author already states. These are Brieskorn Z-homology spheres Sigma(2,3,c): my oracle realises (5,5,0,c=5) and (7,7,0,c=7) with H_1 = 0. H_1 = 0 alone is NOT enough, and the lens condition is load-bearing.
  The remaining two solutions give block types (2,1) and (4,2), so e = 2a. LC-smooth holds for every a >= 0 (a=0 is impossible for smooth Y).
Realisation: check_composite.log shows that F_a = W(z, s^a - 3z^2) has Jac = a s^{2a-1}, and s=0 maps birationally onto 27u^2+4v^3=0.
  The fibre over the smooth branch point (-2,-3) is s^{2a}(s^a - 9), which gives meridian (2a,1^a). The only preimage of the origin is (0,0), a smooth source. It is a local germ only (not Keller), and it is claimed only as local.

## 2. Tangency rule
Suppose the image branch C_x of the M_j-germ is smooth. The other branches of D at p pull back into U_q inside X minus q, since M_j is the only missing curve through q and M_j maps onto C_x alone.
So U_q - F^{-1}(C_x) -> B_p - C_x is an unramified connected cover of a space with pi_1 = Z. The meridian is then an n-cycle, and a_q = 0.
This is re-derived from normality and finiteness alone. It does not need Orevkov Lemma 5.2. Valid at nodes and tangencies.

## 3. Application (c): dependency closure
check_system_lc.py lines 7-128 equal w11r2 check_system.py lines 7-128 verbatim (diff: docstring only). It reproduces 120/60 and 0 path-B mismatches.
For smooth Y, a slot at a cusp with odd e is empty (C_1, e=3), and e=18 forces a=9 > delta-1 = 5. So 0/60 survive in both tangency modes, and a=0 at cusps is irrelevant since LC-smooth excludes it.
This exclusion inherits everything the 60-configuration list rests on: w11r2 (I1'),(E1'), s.4 forcing (d1,d2)=(24,9), e = 3 and 18, delta = 6, and the rest. These are AP+ECS with NO review directory. So (c) is CONDITIONAL.
The normal/lens counts (30/60) additionally use w11r2's rule a_q in [1, e_j-1] at a cusp. a_q >= 1 is not group-theoretic: my oracle has nonabelian a=0 cusp actions, e.g. (n,e,a)=(4,4,0), c=1, g'=0, eps'=(2,1).
  Per excess-cost (AP), a_q >= 1 rests on Orevkov Lemma 5.2. The 30-survivor count is therefore scoped to that rule. It is not an exclusion claim, so this does not affect the verdict.
Survivor links: RH forces eps'=(0,1) and g'=0 for (e,a) = (3,1) and (18,4). Both links are lens spaces with |H_1| = n/2 = 2 and 11.
  The order 2 is confirmed exhaustively by both oracles. The order 11 is confirmed cellularly by the explicit witness below. So Y is singular at both points.

Witness for (18,1^4) on 22 points (right action, i -> p[i]; seed 1, trial 13; x = s1 s2 s1, y = s1 s2; x^2 = y^3 = 1 on points, so c = 1):
s1 = [6,1,4,0,15,2,20,18,8,3,12,10,17,13,5,9,14,19,16,7,11,21]
s2 = [21,18,10,3,2,7,15,13,6,11,0,8,4,17,1,5,16,14,12,19,20,9]
Consequence: the group theory and the link do not kill the normal-Y (1,9) survivor locally. It needs a global R5 input (e.g. B >= #Sing(Y) >= 2 against the budget).

## 4. Controls (each fails where claimed)
Fold cusp W: (e,a) = (2,1), n'=3, eps'=(1,0), H_1 = 0 (both oracles, row (3,2,1)). It satisfies LC and dies only at (E1') "1+" via chi(C x C^*) = 0. Correct.
S_3 discriminant: the meridian is (2,2,2), so H2 fails. PP / C* x C: D is smooth, so LC is vacuous and they fail at w11r2 "1+". Danielewski: there is no plane target.
C3 control: the branch locus is a surface, there is no B_3, and H1 fails. Briancon: no mate. Henon: D is empty. RK factory: Theorem A (disjoint A1) is unavailable, so H2 fails.
LC is purely local and plane-specific (it uses pi_1 of the ball minus a plane cusp), and none of the controls reaches its conclusion illegitimately.

## 5. Required edits before integration
Replace "eps2' = n' mod 2" by the congruence. Add the n'=1 (a=0) case to s.3(iv), excluded by the cone count.
Change the first gap: the (18,1^4) action exists (witness above), and (c) is conditional on the w11r2 review.
