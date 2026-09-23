# U1*: the orbifold group Gamma is small; a (d+1)-strand model over the complementary coordinate

- Claim: (a) Lemma H: after a triangular change of the coordinate h complementing c = g, Gamma has a presentation on z (L-meridian) and only d involutions x_1..x_d. Here d = deg(h|R') is a proper divisor of km, and d = 1 exactly when m = 1. The relations come in three local types: d-1 tree identifications, one commutation [z,x*] = 1 and N tacnode relations [z, x_j z x_j] = 1. (b) d = 1 gives Gamma abelian, uniformly. (c) (6,9) replay: in the 4-strand model (d = 3) Gamma^ab = Z x Z/2 and the index-2 kernel is Z, matching zvk69.log. (d) U1* for d >= 3 (every residual member, m >= 5) is still OPEN.
- Status: (a),(b) AUTHOR-PROOF. AMS and the Abhyankar-Moh degree-divisibility for a line are QUOTED at theorem level. (c) EXACT-COMPUTATION-SCOPED: sirocco braid monodromy over a new projection, then my own ZvK assembly and GAP. (d) OPEN. No new class is excluded, because (b) recovers only the known m = 1 case.
- Base commit: e2358d0f (task base); checkout HEAD 7e9f1db6, and the inputs used here are unchanged. No git writes.
- Depends on: w7r2 Lemma R (AP; root pattern, C_1 = {g(x,y^2)=0}); w7r1 Theorem 1' (IPWS, review-opus); AMS (QC).
- Control contact 3 (L = {y'=x^3}): the tacnode type (iii) becomes an A_5 contact, with braid sigma^6 and relation (zx)^3 = (xz)^3. There is no simple point a, so type (ii) is missing. Lemma H fails at its root-pattern input (Step 2).
- Control f = Q^2 (no simple root): type (ii) is absent and C_1 is reducible, so H_1 is Z^2 and Gamma is not Z x Z/2. The abelian conclusion needs (ii) (Step 3, line "type (ii)").
- Control C* x C pairs: Gamma may well be abelian, but the (B) line mu-1 = sum m_i nu_i fails (Theorem 1' Step 1), so there is no kill.
- Control RK tau_2 o (x+y^2,y) o tau_2: no Theorem A, hence no (B); it fails at Theorem 1' Step 1 before Lemma H is used.
- Control C3 (docs/control-normalization.md): there is no plane curve L and no AMS in C^3. It fails at Lemma H Step 1 (the coordinates (c,h) with L = {c=0}).
- Control Briancon: no mate, no finite normalizer, no rho (Theorem 1' Step 0). Control Henon: S_F is empty, so the statement is vacuous.
- Control Danielewski etale A^2 -> Y_(l+1): the target is not A^2, so neither AMS nor (B) is available. It fails at Step 1.
- Control knotted topological line: there is no polynomial parametrization, so the divisibility d | km and properness over h fail (Step 1). This is where algebraicity enters.
- First gap: for d >= 3, the (d-1) identifications and the N tacnode relations carry arc meridians conjugated by words in z. No argument yet shows that they force [z,x] = 1. A uniform proof must control these arcs, i.e. the Hurwitz system over the h-line.

## 1. Lemma H (reduction to d+1 strands)

Setting: g is a variable of C[x,y'], g(x,0) = c0(x-a)Q(x)^2, Q is squarefree of degree N, Q(a) != 0 and km = 2N+1.
L = {g=0}, R' = {y'=0}, Gamma = pi_1(C^2 \ (L u R'))/<<r^2>>.

Step 1 (coordinates). Complete c := g to coordinates (c,h). R' ~ A^1 is parametrized by x as
(c,h) = (p(x), H(x)), where p(x) = g(x,0) has degree km and H(x) = h(x,0). R' is a line in
C^2, so by Abhyankar-Moh (for an embedded line the degree of one coordinate divides the degree of
the other; QC) either deg H < km with deg H | km, or km | deg H. In the second case, replacing h
by h - lambda c^(deg H/km) lowers deg H without changing c. So we may take d := deg H with d | km
and d < km. H is not constant because deg p = km >= 3. The projection R' -> h-line is x -> H(x):
proper of degree d, so R' = {F(c,h)=0} with F monic of degree d in c. L = {c=0} is a section.

Step 2 (special fibres of the projection to h). The fibre over h0 is the c-plane punctured at 0
(L, meridian z) and at the d points p(x), x in H^{-1}(h0) (R', meridians x_i). The R'-points
never collide with each other except at the critical values of H (R' is embedded). R' is proper
over the h-line, so there are no vertical asymptotes. The special fibres are:
 (i) critical values of H. The local braid is a (conjugated) cycle of half twists, and the
     relation identifies the arc meridians of the merging strands. The strand graph (sheets
     joined by these arcs) is a Hurwitz tree on d vertices.
 (ii) h = H(a). The L u R' germ at (0,H(a)) consists of two transverse smooth branches, whose
     local group is Z^2. For H'(a) != 0 the braid is the full twist of z with one strand, giving
     [z, x*] = 1 for the arc meridian x*. For H'(a) = 0 the same holds, together with an
     identification.
 (iii) h = H(q_j), j = 1..N. At the point (0, H(q_j)), dc|R' = p'(q_j)dx = 0, so H'(q_j) != 0.
     R' is the graph c = u (h - H(q_j))^2, so the point winds twice around 0, the braid is
     sigma^4, and (z x_j)^2 = (x_j z)^2. With x_j^2 = 1 this reads [z, x_j z x_j] = 1.
The values H(a), H(q_j) are pairwise distinct because the N+1 points of L n R' are distinct and L
is parametrized by h. A value of type (i) may coincide with one of type (ii) or (iii). Its braid
is then a product of commuting local braids on disjoint disks, and the relations are the union.
Zariski-van Kampen (proper projection, no fibre removed) gives
  Gamma = < z, x_1..x_d | x_i^2, (i): d-1 identifications, (ii): [z,x*], (iii): N relations >.
Setting z = 1 recovers pi_1^orb(C^2, R'(2)) = Z/2, consistent with (i) being a tree.

Step 3 (d = 1 gives abelian). If d = 1, the fibre orbifold group is <z,x | x^2>, B_2 = <sigma> is
abelian, and type (ii) gives exactly sigma^2. sigma^2 acts as conjugation by zx, so the relation
is z = (zx) z (zx)^{-1}, i.e. [z,x] = 1: Gamma = Z x Z/2 and pi_1(C^2\C_1) = Z. (The line "type (ii)"
is where the simple root a is used.)

Step 4 (d = 1 iff m = 1, so no new exclusion). d = 1 means R' = {c = f(h)} in coordinates (c,h),
so y' = alpha(g - f(h)) with (y',h) coordinates, h = beta x + phi(y'). If phi is constant, L is the
graph alpha y' = -f(beta x + phi), so deg x|L = 1 = m. If deg phi >= 1, then deg x|L = deg phi * km,
which is >= km > m since k >= 3. Lemma R needs deg x|L = m >= 3
in the residual. Hence d = 1 is exactly the m = 1 case already recorded in w7r2 s.3, and d >= 3
(d | km, km odd) on the whole residual. For the two-step class g = x - B(y' - A(x)), deg A = k,
deg B = m (this includes (6,9)), take h = y' - A(x): H = -A(x) and d = k.

## 2. Second presentation (projection to y; the path structure)

Use the projection to y'. L is a km-sheeted multisection with y'|L = psi(s) = sH(s)^2, which has
the same shape as p: N double roots and one simple root. Presentation of pi_1(C^2\C_1) (the
index-2 kernel, projection to y):
  K = < l_0, a_j, b_j (j=1..N) | [a_j,b_j] = 1, R_i, sigma(R_i) (i=1..N) >,
where the R_i are the arc identifications at the critical values e_i of psi on the extra critical
points, and sigma swaps a_j <-> b_j (it is the half-twist monodromy at y' = 0, and r^2 = 1 turns
its square into [a_j,b_j] = 1). For simple extra critical points, the M0 matching {a_j,b_j}
together with the M1 matching from the e_i forms a Hurwitz tree with maximum degree 2, hence an
alternating PATH starting at l_0. Sufficient combinatorial criterion (AP): if in some geometric
basis every R_i identifies two standard generators without conjugation ("straight arcs"), then
walking along the path gives l_0 = a_1 = b_1 = a_2 = ... (use R_i and sigma(R_i) alternately), so
K = Z. The criterion fails exactly when the arcs wind, and nothing proved here excludes winding.

## 3. Exact replay on (6,9) (d = 3, 4 strands)

hfib69.sage builds the curve c*Y(c,h) in coordinates (h,c) = (u,G) from w7r2 and computes the
sirocco braid monodromy over the h-line (the u-line). This is not the projection of zvk69;
oracleB69 (vertical=True) may use the same one, so it counts as independent only in the assembly. It then does its own ZvK assembly (beta(w) w^-1 for every generator), adds x_i^2 on
the R' strands, and computes the GAP index-2 kernel. The run takes under 120 s; hfib69.log:
- deg_c Y = 3, monic (lc 4): d = 3 = k, as predicted by Step 4.
- 7 braids with exponent sums 1,4,4,2,4,4,1, i.e. 2 of type (i) (d-1 = 2), 1 of type (ii) and
  4 = N of type (iii): exactly the census of Step 2.
- pi_1(C^2\(L u R')) has abelian invariants (0,0) and 3 generators after simplification. Gamma has
  abelian invariants [0,2]. The index-2 kernel has 1 generator and no relators: pi_1(C^2\C_1) = Z,
  matching zvk69.log (Z) and oracleB69.log (Z). The ZvK assembly, the orbifold step and the
  projection are independent of those routes. The braid computation is sirocco again (shared code).

## 4. First gap and next decisive test

For d >= 3 the finite criterion is: in the (d+1)-strand Hurwitz system (B_{d+1}, types (i)-(iii),
product = the braid at infinity of L u R' over the h-line), Gamma must be abelian. Next step: for
k = 3 (d = 3, B_4), either prove abelianness from the local types plus the infinity braid, or
enumerate Hurwitz-admissible systems with N = 7 and test Gamma with GAP. The enumeration may
produce a non-abelian datum, which would be a counterexample-side candidate for a
realizability test. Building an exact (10,15) member is also still open. In the two-step ansatz,
x - B(-A(x)) = c(x-a)Q^2 with deg A = 3, deg B = 5 imposes 7 conditions on 6 effective
parameters (naive count), so it is overdetermined by 1. Not attempted here.

## 5. Non-claims

- No exclusion beyond what was known: (b) covers only m = 1. U1* for m >= 3 is unproved; the
  (6,9) result is one member (ECS).
- AMS and the AM divisibility theorem are quoted, not reproved. The local braid types in Step 2
  are standard local computations and were checked only by the exponent census on (6,9).
- The path structure of s.2 assumes simple extra critical points of psi. Otherwise the strand
  graph is a general Hurwitz tree.
