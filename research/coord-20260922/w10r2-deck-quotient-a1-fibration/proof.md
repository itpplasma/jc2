# Lemma V exclusion via A1-fibrations: refuted at the canonical-class step by an explicit order-two Danielewski model (w10r2, checkpoint 1)

- CLAIM: (M) For every prime p, U = {x^2 z = y^p - 1} with sigma(x,y,z) = (zeta x, zeta y, zeta^-2 z) satisfies every surface hypothesis of Lemma V: smooth affine, simply connected, sigma free and omega-preserving,
  X = A2 open with U\X = p-1 disjoint A1s, chi(U) = p = 1+u. V = U/sigma is a smooth affine Q-homology plane: kappa-bar = -oo, K_V = 0, pi_1 = Z/p, and V -> A1 is an A1-fibration with one fibre of multiplicity p.
  So "A1-fibration over A1 + K_V trivial => pi_1(V) = 1" is FALSE. (E) In this model, "V etale over C2" <=> there are f,g in O(U)^sigma with {f,g}_omega = 1 <=> (f,g)|X is a NON-INVERTIBLE Keller map. So Lemma V is not decided here and is JC2-hard;
  any exclusion must use the target plane. (C) Canonical step (AP): Pic(V)_tors = Hom(Z/p, C*), [K_V] = character of sigma on omega, and it is independent of the base weight. S-swap fails exactly here.
- STATUS: (M) REFUTED (the suggested step-(3) implication) by an explicit model, EXACT-COMPUTATION-SCOPED for p = 2, 3, 5 (check_counter_model.py sha256 74e19d4cc258759e -> run_counter_model.txt, 36 checks ALL PASS, exit 0; two oracles).
  All p: AUTHOR-PROOF (hand, s.2). (E), (C): AUTHOR-PROOF. Lemma V itself: OPEN. Row 8c: OPEN.
- BASE: 5b5f2f8626559ad1eae09829916000134e4ea021 (dirty shared tree; origin/main has 42eb6f73 on top, a review-allocation note). Writes only this directory.
- DEPENDS-ON: w10r1 Lemma V (AP); w9r3 Lemma K (AP) only for the model's role; Miyanishi-Sugie-Fujita and Kambayashi-Miyanishi A1-bundle triviality (RECALLED, not quote-checked; not needed for (M): s.2 gives an explicit A2 chart);
  orbifold pi_1 of A1-fibrations (RECALLED, QC owed; used only in s.3 as a reading).
- CONTROLS (failing line): S-swap P1xP1\Diag = {xz = y^2-1} (n = 1): chi(sigma on omega) = -1, K_V of order 2 (s.3 (C3)). Its n = 2 twist is the model M, where the character becomes trivial.
  S-cubic: kappa-bar = 0, no A1-fibration (s.3 step (1)). C*xC: pi_1(U) = Z, and V has base C* with pi_1 infinite (s.3 step (2)). Platonic A2\0/mu_p: chi(U) = 0 != 1+u; no A1-ruling; Hartogs gives no etale map to C2 (s.4).
  RK G1: fixed point, so V is singular (freeness hypothesis). Danielewski A2 -> Y_(l+1): deck group trivial, vacuous (w10r1). Its free diagonal actions have n = 1 and are non-symplectic (s.3 (C3)).
  C3 control: Aut = 1, vacuous; the 2D-only step is "kappa-bar = -oo => A1-ruling" (s.3 (1)). Briancon: no mate. Henon: mu = 1, vacuous.
- FIRST GAP: decide whether V = U/sigma can be etale over C2 using target data (the line at infinity, Kaliman u, budget cells). Surface data (K_V, pi_1, kappa-bar, chi, A1-fibration, A2 chart) provably cannot decide it (model M).

## 1. Setting and verdict

Lemma V (w10r1 s.4) asks to exclude: a smooth simply connected U with a free Z/p action sigma, sigma^*omega = omega for a nowhere-zero 2-form, an open X = A2 with U\X = u disjoint curves (A1 or A1 minus points),
chi(U) = 1+u, and V = U/sigma etale over C2. The suggested route drops "etale over C2" in steps (1)-(3) and hopes that K_V = 0 forces reduced fibres. Model M shows that it does not.
Every hypothesis except "etale over C2" holds in M, and in M that remaining hypothesis is equivalent to a Keller counterexample of a specific shape (s.5).

## 2. (M) The model (AP for all p; ECS for p = 2, 3, 5)

G := x^2 z - y^p + 1, U := {G = 0} ⊂ A3, Q(y) := (y^p - 1)/(y - 1) = 1 + y + ... + y^(p-1), zeta a primitive p-th root of unity.
(M1) Smooth: grad G = (2xz, -p y^(p-1), x^2) vanishes only at x = y = 0, where G = 1. (A1)
(M2) sigma(x,y,z) = (zeta x, zeta y, zeta^-2 z) preserves G, since x^2 z and y^p are invariant. (A2) sigma^k is free for 0 < k < p: a fixed point has x = y = 0, but G(0,0,z) = 1. (A3)
(M3) omega := dx∧dy/x^2 = dz∧dx/(-p y^(p-1)) = dy∧dz/(2xz) is the residue form Omega_A3/dG, nowhere zero on smooth U. sigma^*omega = (zeta·zeta/zeta^2) omega = omega. (A4, two charts)
(M4) Chart. psi(x,w) := (x, 1+x^2 w, w Q(1+x^2 w)) lands in U, because (y-1)Q(y) = y^p - 1 (A5). Its inverse on U' := U \ {x = 0, Q(y) = 0} is w = (y-1)/x^2 = z/Q(y) (A5b: (y-1)Q - x^2 z = -G),
  regular on U' because Q(1) = p != 0. So U' ≅ A2 =: X, with psi^*omega = dx∧dw (A5c). U\X = {x = 0, y = zeta^k, z ∈ A1}, k = 1..p-1: u = p-1 disjoint lines ≅ A1. (A6)
(M5) Topology. pi_1(U) = 1, since X = A2 is dense with analytic complement, so pi_1(X) -> pi_1(U) is onto (as in w9r3 K.1). chi(U) = chi(C*)·1 + p·1 = p = 1+u (fibration x: A1 fibres over x != 0,
  p lines over x = 0). V := U/sigma is smooth affine with pi_1(V) = Z/p and chi(V) = 1. So b_1 = b_2 = 0: V is a Q-homology plane with H_1 = Z/p.
(M6) omega descends, so K_V = 0. kappa-bar(V) = kappa-bar(U) (etale, Iitaka RECALLED) <= kappa-bar(X) = -oo.
  The invariant t := x^p gives V -> A1, with fibres A1 over t != 0 and one fibre over 0 equal to p·C. Here C ≅ A1 is the image of the p lines {x = 0, y^p = 1}, which sigma permutes cyclically (y -> zeta y).
(M7) Deck map on X (Oracle B, exact points, independent of the A3 Groebner oracle): phi := psi^-1 sigma psi = (zeta x, zeta^-1 w + (zeta - 1) zeta^-2 x^-2).
  Jac phi = 1 (B3), phi^p = id (B2), and E = {x = 0} ∩ X = the line y = 1, sent to the missing line y = zeta. This is the w9r3 R.2-R.4 shape: 1x1 order matrix N = (1), since x∘phi = zeta x.
(M8) The Hamiltonian field of x is theta = -x^2 ∂_y - p y^(p-1) ∂_z, i.e. -∂_w on X. It is tangent to U and nowhere zero on the lines x = 0 (B4), so the x-fibration of U is reduced.
Verdict at checkpoint: an A1-fibration over A1 with K_V trivial does NOT force pi_1(V) = 1. The implication is REFUTED.

## 3. Steps (1)-(3) of the suggested line, and the canonical-class computation

(1) Affineness. In M, V is affine, since it is a finite quotient of an affine surface. So even the affine branch of step (1) fails to exclude.
  The 2D-only input is MSF (RECALLED): smooth affine with kappa-bar = -oo implies an A1-fibration. It holds in M. The C3 control has no analogue of this step, but it is vacuous anyway (Aut = 1).
(2) Base. Let f: V -> B be an A1-fibration. pi_1(V) -> pi_1^orb(B; gcd multiplicities) is onto (connected general fibre), so pi_1^orb(B) is cyclic of order 1 or p.
  If pi_1(V) = pi_1^orb(B) (RECALLED, QC owed), then B = A1 with one fibre of gcd multiplicity p, or B = P1 with two such fibres. M realizes the first case.
  Step (2) is where C*xC fails: base C*, pi_1 infinite. S-cubic fails already at step (1), since it has no A1-fibration.
  Lift: Stein-factorize U -> V -> B as U -> B~ -> B, with B~ -> B cyclic of degree p branched at the multiple fibre. Then B~ = A1, s is a coordinate, and sigma^*s = zeta^a s with a != 0 mod p.
  sigma permutes the components over s = 0 freely, since a finite-order automorphism of A1 or P1 has a fixed point. In M: s = x, a = 1, and there are p components.
(3) Canonical class (AP). Let chi be the character with sigma^*omega = chi·omega, and theta_U the Hamiltonian field of s (iota_theta omega = ds).
  Then iota_{sigma^*theta}(chi omega) = zeta^a ds, so (C1) sigma^*theta_U = chi^-1 zeta^a theta_U.
  If the fibres of U over B~ are reduced, theta_U trivializes the fibre tangent bundle T_F. On V, (C2) K_V = sum_i (m_i - 1) C_i - [T_F] in Pic(V). This holds because df vanishes to order m_i - 1 on C_i,
  so N_F^vee = O(sum (m_i-1) C_i) and K_V = N_F^vee ⊗ T_F^vee. (C3) The torsion part of Pic(V) is Hom(pi_1 V, C*) = Hom(Z/p, C*). The class [K_V] is the character chi, whatever a is.
  The base weight a (multiplicity) and the form character chi are independent parameters. The family x^n z = y^p - 1 with (zeta^a x, zeta^c y, zeta^(-na) z) is free iff a, c != 0 mod p,
  and it has chi = zeta^(c + a(1-n)). For n = 1 (Danielewski xz = y^p - 1, and S-swap = the case p = 2), chi = zeta^c != 1 is forced.
  This is the S-swap failure: K_V has order 2, and P2\conic with the pencil <Q, 2L> has K_V = (2-1)L = L != 0 by (C2) with [T_F] = 0 (theta invariant: chi = -1 = zeta^a).
  For n = 2 and c = a, chi = 1. That is model M. So K_V = 0 does NOT force reduced fibres, and step (3) cannot close.

## 4. Controls

- S-swap: fails at (C3), with chi = -1 (anti-symplectic, w9r3 check_swap_model_character.py) and K_V = L of order 2. Model M is its n = 2 twist and passes (C3).
- Platonic A2\0/mu_p, action (zeta, zeta^-1) (AP): pi_1 = Z/p, K trivial, kappa-bar = -oo, and it is C*-fibred rather than A1-ruled.
  It fails chi(U) = 1+u (chi(A2\0) = 0) and "U ⊃ A2 with A1 complement".
  It has no etale map to C2: O(A2\0) = C[x,y] (Hartogs), invariants have no linear terms, and a Jacobian that is a nonzero constant on A2\0 would be constant on A2 but vanish at 0.
- C*xC with free symplectic Z/p: U not simply connected; base C* in step (2). S-cubic: kappa-bar = 0, fails step (1). RK G1: fixed point (0,0), V singular, fails freeness.
- Danielewski A2 -> Y_(l+1): deck group trivial (w10r1 s.1), vacuous. Its free diagonal actions are n = 1, so chi != 1 (s.3). C3 control: Aut = 1, vacuous; the MSF step (1) is 2D-only.
- Briancon: no mate. Henon: mu = 1, vacuous.

## 5. (E) What "V etale over C2" means in M

Every f ∈ C[x,w] = O(X) with f∘phi = f is regular on U: it is regular on sigma^k(X) for every k, and ∪_k sigma^k(X) = U, since the line y = zeta^k lies in sigma^k(X). So the phi-invariant polynomials are exactly O(V).
Etale V -> C2 with pullback of du∧dv = c·omega_V (the Lemma V setting) <=> f, g ∈ O(V) with {f,g}_omega = c != 0 <=> F = (f,g)|X is a Keller map with F∘phi = F.
Such an F is non-invertible, because U -> C2 would be etale of degree deg F on the strictly larger U ⊃ X. By ZMT, degree one would force U = X, but chi(U) = p.
Conversely, a Keller counterexample whose normalization has this U and phi gives M. So in M, Lemma V's last hypothesis is JC2 itself, restricted to deck-invariant Keller pairs with this chart.
No etale test was run: a finite search for f, g would not decide anything.
The filtration deg(x,y,z) = (1, 2, 2p-2) makes {,}_omega homogeneous of degree -1 on gr U = {x^2 z = y^p}. So the bracket gives the usual leading-form (Jacobian-type) conditions and no parity obstruction.

## 6. Consequence for row 8c, non-claims, next test, novelty

- The route "Lemma V by surface classification" (w10r1 s.5 next test; this task's steps (1)-(3)) is RETIRED. It is not merely unproved: M meets all surface data, including A1-ruling over A1, K_V = 0, pi_1 = Z/p, chi = (1+u)/p, the A2 chart, and freeness plus symplecticity.
  Route (4) (lift to U, rotate the base, AMS on X) is also realized by M: X -> A1 via x is a coordinate fibration (AMS consistent), and the central fibre meets X in exactly one component (y = 1). So route (4) closes nothing.
- The remaining information must come from the target: the line at infinity of C2, the Kaliman u, the degrees of P and Q, or the budget cells of w9r2 (e.g. whether sigma fixes the ramified M_j and where U\X lies relative to the tube of B).
  In M, U\X lies in ONE fibre of the x-fibration, and sigma rotates the base. A concrete next test: in the w9r2 sole-active setting, show that the u-horizontal/vertical dichotomy (w10r1 Lemma H) is incompatible with an x-type fibration whose central fibre holds all of U\X.
  Equivalently: can the Kaliman u of F be phi-invariant with the E-line vertical (Lemma H(b): E would be a whole u-fibre, genus 0)?
- Non-claims: no R6/R7 cell is excluded, no Keller map is produced, and M is not a counterexample candidate: no etale map V -> C2 is known.
  JC2 OPEN. MSF, Kambayashi-Miyanishi and the orbifold pi_1 lemma are RECALLED (M does not use them).
- Novelty: the registry has no Miyanishi/Sugie/Fujita/'A1-fibration'/Platonic entries (the only hits are atlas l.30 and l.249, T3 literature UNREAD, and registry l.207, Ramanujam/Fujita QC for the covering formulation).
  Danielewski surfaces x^n z = P(y) are classical (Danielewski 1989, Fieseler 1994, RECALLED). The repo's only mention is D_n = {x^n z = y^2-1} in SI-stein-trace/02-result.md l.167, for boundary plumbing, with no deck action.
  The n = 2 symplectic free Z/p action as a Lemma V model appears new in the repo; no historical priority is claimed.
- Files: check_counter_model.py (sha256 prefix 74e19d4cc258759e) -> run_counter_model.txt (exit 0, ALL PASS).
