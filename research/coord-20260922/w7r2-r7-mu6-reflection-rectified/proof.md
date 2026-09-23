# RED-mu6 residual: rectification of the joint-reflection curve and pi_1 of the (6,9) member

- Claim: (a) Lemma R: every C_1 of the joint-reflection class is C_1 = {g(x,y^2)=0}, g a variable of C[x,y'], g(x,0) = c(x-a)Q(x)^2, Q squarefree of degree N, Q(a) != 0; f_1 = g(x,y^2) fibres C^2\C_1 over C* in genus-N curves with one place at infinity. (b) On the (6,9) calibration member, pi_1(C^2\C_1) = Z (so the member is also killed by Theorem 1', abelian case). (d) Evidence supports U1; the uniform statement is OPEN.
- Status: Lemma R AUTHOR-PROOF (from reviewed nodal data + AMS, QUOTED at theorem level). (6,9) group: EXACT-COMPUTATION-SCOPED (two sirocco/GAP routes on different curves). Uniform U1 for m>=5: OPEN (no m>=5 member built).
- Base commit: 337af69e. No git writes.
- Depends on: joint quadratic reflection (C_20260922_MU6_JOINT_QUADRATIC_REFLECTION, IPWS: x|C_1 = P(t^2), y|C_1 = tH(t^2), degrees (2m,km), C_1 nodal with delta = N = (km-1)/2); RED-mu6 section 2 (rho onto S_6 by transpositions, IPWS); w7r1 Theorem 1' (IPWS); Abhyankar-Moh-Suzuki (QC, theorem level).
- Control Briancon: no mate, no finite normalizer, no rho: fails at the hypothesis (Theorem 1' Step 0), before Lemma R is used.
- Control punctured plane (C* x C pairs): Lemma R and pi_1 = Z may hold, but budget (B) reads mu = sum m_i + E; Theorem 1' Step 1 fails, so no kill.
- Control C3 (docs/control-normalization.md): no plane-curve complement and no AMS for a surface in C^3: fails at Lemma R step 3 (AMS).
- Control Henon: S_F empty, no C_1: statement vacuous (fails at Step 0 of the setting).
- Control RK tau_2 o (x+y^2,y) o tau_2: no Theorem A, hence no (B): fails at Theorem 1' Step 1; Lemma R is never reached.
- Control knotted topological line: AMS fails (nonabelian complement); Lemma R step 3 is exactly where algebraicity is used.
- Control contact 3 (L = {y' = x^3}): Phi^{-1}(L) is the cusp y^2 = x^3, pi_1 = B_3 nonabelian: the root pattern (contact <= 2) is load-bearing.
- First gap: uniform U1: pi_1(C^2 \ {g(x,y^2)=0}) = Z (equivalently: the orbifold group Gamma below is abelian) for every variable g with the root pattern and deg g(x,0) = km, m>=5; no proof, and no exact m>=5 member exists yet.
- Files: proof.md, rectify69.py/.log, critvals69.py/.log, zvk69.sage/.log, oracleB69.sage/.log.

## 1. Lemma R (structural lemma; AUTHOR-PROOF)

Setting (reviewed): C_1 is the image of t -> (P(t^2), tH(t^2)), deg P = m, deg H = N = (km-1)/2,
C_1 nodal with exactly N nodes (total delta N = conductor/2 of S(C_1) = <2,km>). Phi(x,y) = (x,y^2),
L = image of s -> (P(s), sH(s)^2), R' = {y' = 0}.

Step 1 (C_1 = Phi^{-1}(L)). (x,y) in Phi^{-1}(L) iff x = P(s), y^2 = sH(s)^2 for some s, iff
(x,y) = (P(t^2), +-tH(t^2)) with t^2 = s; replacing t by -t gives the minus sign. So equality as sets.

Step 2 (nodes and immersion). Each nonzero root s_j of H of multiplicity e gives the point
(P(s_j),0) with branches t = +-sqrt(s_j); they are exchanged by sigma(x,y) = (x,-y). Their
tangents are (2t_0P'(s_j), y_t) and (-2t_0P'(s_j), y_t) (y_t is even in t), and the local
intersection number is >= e. If H(0) = 0, t = 0 is a non-immersed point (x_t(0) = 0 always and
y_t(0) = H(0)). Since C_1 is nodal with total delta N = deg H: H(0) != 0, H squarefree, and at
each root P'(s_j) != 0, H'(s_j) != 0 (distinct tangents). These N pairs {t,-t} give N nodes,
so by the delta count they are ALL nodes of C_1: every double point pair {t,t'} has t' = -t.
Step 3 (L embedded, AMS). If s != s' have the same image in L, lift to t, t' with t^2 = s, t'^2 = s';
then y(t) = +-y(t'), so {t,t'} or {t,-t'} is a double point of C_1 with t' != +-t: impossible.
So s -> L is injective. Immersion: at s != 0, if P'(s) = 0 then (sH^2)' = H(H + 2sH') with
H + 2sH' = y_t != 0 (C_1 immersed) and H(s) != 0 (else P'(s_j) = 0, excluded in Step 2);
at s = 0, (sH^2)' = H(0)^2 != 0. So L is a smooth closed curve with bijective polynomial
normalization, L ≅ A^1. AMS (Abhyankar-Moh 1975, Suzuki 1974; QC): L = {g = 0}, g a variable
of C[x,y']. Since dg != 0 everywhere and Phi is etale off R', g(x,y^2) is reduced: C_1 = {g(x,y^2)=0}.

Step 4 (root pattern). L ∩ R' = {s : sH(s)^2 = 0} = {0} ∪ {s_j}: N+1 distinct points (L injective),
local intersection numbers ord_s(sH^2) = 1 and 2. As (g) is the ideal of L, i(L,R';p) = ord_x g(x,0).
So g(x,0) = c(x - P(0)) prod_j (x - P(s_j))^2, degree 2N+1 = km, Q(a) != 0.

Step 5 (fibration). For every c, {g = c} ≅ A^1 (g a variable) and deg (y'|_{g=c}) = #({g=c} ∩ R')
= deg_x(g(x,0) - c) = km, so in coordinates (g,h) completing g, y' = Y(g,h) has constant leading
coefficient in h. Hence C^2 ≅ {(g,h,w): w^2 = Y(g,h)} (w = y), C_1 = {g = 0}, and
f_1: C^2 \ C_1 -> C* has fibres w^2 = Y_c(h), odd degree km: irreducible, genus N, one place at
infinity, uniform at infinity. Singular fibres: c = critical value of g(x,0); 0 is not one
(a double root is not triple, a is simple), so they are the N (with multiplicity) values c_i != 0.
C_1 = f_1^{-1}(0) carries N vanishing cycles (its nodes), the c_i the other N: 2N = rank H_1(F).

Orbifold form. With r a meridian of R', Gamma := pi_1(C^2\(L ∪ R'))/<<r^2>>; pi_1(C^2\C_1) is the
kernel of Gamma -> Z/2 (r -> 1, L-meridian -> 0). Since H_1(Gamma) = Z x Z/2, pi_1(C^2\C_1) = Z
iff Gamma is abelian. Local groups: transverse point Z^2; tacnodes <r,z | (rz)^2 = (zr)^2>
(nonabelian, dihedral quotients), which the double cover turns into the nodes of C_1.

## 2. Exact calibration: the (6,9) member (m = k = 3, N = 4)

p = t^6 - 2t^2, v = q - p = t(2t^8 - 6t^4 + 3), P(s) = s^3 - 2s, H(s) = 2s^4 - 6s^2 + 3.
Rectification (rectify69.log, sympy exact): g(x,y') = x - P(y' - 4x^3 + 4x); g(P(s), sH(s)^2) = 0
identically; (G,u) -> (x = G + P(u), y' = u + 4x^3 - 4x) inverts (x,y') -> (g, u = y' - 4x^3 + 4x)
exactly, so g is a variable (AM reduction: y' - 4x^3 lowers degree 9 -> 3 on L, then x - P(u)).
g(x,0) = x(8x^4 - 12x^2 + 3)^2 and res_s(H, x - P(s)) = 8x^4 - 12x^2 + 3: the root pattern of
Step 4 holds exactly. C_1 = {x - P(y^2 - 4x^3 + 4x) = 0}, degrees (9 in x, 6 in y), parametrization
check 0. Extra critical points: 24x^4 - 20x^2 + 1 (simple); critical values roots of
19683c^4 - 110080c^2 + 131072 (squarefree, c = 0 not a root): 4 Lefschetz fibres (critvals69.log).

pi_1 (two routes, each under 120 s):
- Oracle A (zvk69.log; Sage 10.9 zariski_vankampen/sirocco on C_1 itself, projection to x, and
  again with x,y swapped in oracleB69.log): pi_1(C^2\C_1) = <x0 | > = Z both times.
- Oracle B (oracleB69.log; different curve, different coordinates): fundamental_group_arrangement of
  R' ∪ L in the rectified plane (G,u), R' = {u + 4X^3 - 4X = 0}, X = G + P(u), L = {G = 0}
  (vertical=True). Result: 3 generators (x0,x1 meridians of R', x2 of L), abelianization Z^2,
  NONABELIAN (tacnode relations). Add x0^2, take the kernel of x0,x1 -> 1, x2 -> 0 in GAP
  (index 2 checked), SimplifiedFpGroup: 1 generator, no relators: Z.
Conclusion (ECS): pi_1(C^2\C_1) = Z; no transitive transposition rho to S_6 exists; this member is
excluded by Theorem 1' (abelian case) independently of the reviewed bitangent kill (consistent).
Note: w7r1 found NN d = -1 for this member; (T) is only sufficient, so no conflict.

## 3. Status of (c) and the uniform statement (d)

(c) not done. The symmetric ansatz that produced (6,9) (P, A odd, g = x - P(y' - A(x))) cannot
give odd N: g(x,0) = xR(x^2) and R(x^2) = Q(x)^2 with deg Q = N odd forces Q(0) = 0, a triple root.
(5,3) has N = 7, so it needs a non-symmetric variable; (5,5) (N = 12) allows the ansatz but is
overdetermined by 2 in naive count. Existence of m>=5 members is the degree-realizability question.

(d) Evidence supports U1 (calibration: 1 meridian suffices), NOT U2 or U3. Exact uniform statement
left OPEN (conjecture U1*): for every variable g of C[x,y'] with g(x,0) = c(x-a)Q(x)^2, Q
squarefree, Q(a) != 0, deg g(x,0) = km odd, the orbifold group Gamma of section 1 is abelian,
hence pi_1(C^2 \ {g(x,y^2)=0}) = Z. U1* implies the whole E=0 RED-mu6 residual is excluded by
Theorem 1' (the reflection class is exactly this class by Lemma R).
Checked special case: m = 1 (L a graph y' = f(x), C_1 = {y^2 = f(x)}): the simple root of f gives a
vertical-tangency relation identifying the two sheet meridians: pi_1 = Z for all k. The simple root
a is load-bearing in general: without it (f = Q^2) C_1 is reducible.
Why U1* is not yet proved: in the fibration presentation pi_1 = <F_2N, z | delta_i, z g z^-1 =
T_0(g)> (T_0 = multitwist about the N node cycles eps_j) one must show F_2N = <<delta_i, T_0^n
delta_i>>; homology gives this for free (the eps_j are primitive isotropic), the free group does
not. In Gamma: involutions x_1..x_km, N identifications along the c_i-arcs, and z acting by N
commuting half twists; the transverse point gives [z, x_a] = 1 only for the unpaired sheet.
Degeneration (Zariski) goes the wrong way: pi_1 of the nodal fibre surjects onto that of the
smooth fibres, not conversely.

## 4. Non-claims

- No claim for m >= 5: no member was built; U1* is a conjecture supported by one exact member.
- AMS is quoted at theorem level, not reproved; the nodal/delta data are the reviewed ones.
- Both pi_1 routes use sirocco; they differ in curve (C_1 vs R' ∪ L), coordinates, and the
  GAP Reidemeister-Schreier step. No hand verification of the braid monodromy.
- Nothing for E >= 1, tangential mutual points, or C_2 (invisible to rho by RED section 2).
