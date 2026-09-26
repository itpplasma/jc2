# Central deck maps of a Keller cover: RK structure, the Keller character, and the tau(X)=X gap (w9r3, checkpoint 1)

- CLAIM: For a Keller map F of degree mu>=2, each nontrivial deck automorphism tau of Y/C^2 (Y = normalization of C^2 in C(x,y), X = A^2 ⊂ Y) gives (Lemma R) a birational phi = tau|_X
  with F∘phi = F, Jac phi = 1, defined exactly on A^2\E (E = X ∩ tau^-1(Y\X)), phi: A^2\E ≅ A^2\E_- and a unimodular integer order matrix N (R.4). (Lemma K) tau acts freely on the simply connected
  etale locus U and preserves the nowhere-zero Keller form omega; V = U/<tau> has pi_1 = Z/o and trivial K_V. Consequence: the w9r2 s.2 free-swap model is NOT a model of the gap (its phi has Jac -1).
  tau(X)=X (equivalently E = empty) is NOT proved, not even in the sole-active weak form.
- STATUS: Lemmas R, K, Prop. S (tau(X)=X => tau=id), Cor. K2: AUTHOR-PROOF. G1 and swap-model checks: EXACT-COMPUTATION-SCOPED (scripts below, ALL PASS, exit 0). Main claim tau(X)=X: OPEN.
- BASE: deb9326fae4f321d5126ba6948b0780395bc4ffd (dirty shared tree; only the task's files read). Writes only this directory.
- DEPENDS-ON: ZMT; purity of branch locus; Theorem A (A) (registry l.202; missing curves disjoint, homeomorphic to A^1) only for R.3; w9r2 Lemma 1.2-1.3 and Theorem O (b) for the sole-active reading;
  Smith theory for Z/p on acyclic spaces; Cartan linearization of finite-order holomorphic germs. Campbell's Galois theorem is used only in the C3 control line and is RECALLED, not QUOTED-CHECKED.
- LITERATURE: Zotero (~/Zotero/zotero.sqlite, 8884 items): Campbell 1973, Razar 1979, Wright 1981, Bass-Connell-Wright 1982: NOT FOUND (only plasma-physics homonyms). No Zotero entry on
  Aut(C(x,y)/C(F)) or deck groups of Keller maps: NOT FOUND. Repo mentions only Campbell's expositions arXiv:math/9812032, 1202.2949 (literature/report.md:526), not the Galois theorem.
- CONTROLS (line where each fails):
  RK G1: phi = -id exactly (s.2); E = empty, tau(Omega) = Omega, Lemmas R,K hold; fails at Prop. S step (S1): Omega = A^2\{x(4x^4+y^2)=0} is not acyclic (chi = 0); unique fixed point (0,0) lies in D.
  PP C*xC, (z,w)->(z^m,w): phi = (zeta x, zeta^-1 y) in symplectic coords, free, E = empty; fails at (S1) (chi(C*xC)=0), and U = C*xC is not simply connected (fails K.1).
  Danielewski A^2 -> Y_(l+1): target not A^2, no finite normalization over a plane with ZvK rho; fails at the setup of s.1. w9r2 free-swap model: fails Lemma K (Jac phi = -1, check_swap_model_character.py).
  C3 control: Lemma R, K and Prop. S are dimension-free; its monodromy must be S_3 (a Z/3 = Galois cover would be invertible by Campbell, recalled), so Aut = 1 and the claim is vacuous there.
  Hence the dimension-two input must sit in E = empty, i.e. exactly in the gap. Briancon: no mate, no F. Henon: mu = 1, Aut(Y/C^2) = 1, vacuous.
- FIRST GAP: exclude a free, omega-preserving Z/p action (p | o) on the simply connected surface U that does not preserve X, i.e. E != empty with E a union of retained curves over the inactive C_i
  sent to inactive missing primes (R.3). Missing polynomiality input: the boundary data of an equivariant compactification (normal eigenvalues and self-intersections of tau-fixed curves over infinity
  and of the B-missing M_j) needed for a holomorphic Lefschetz count; Euler/Pic data (w9r2 s.2) and the order matrix N (R.4) do not suffice by themselves.

## 1. Setup

F=(P,Q), Jac F = c != 0, deg F = mu >= 2. B' = integral closure of C[P,Q] in C(x,y), Y = Spec B', pi: Y -> C^2 finite, X = A^2 ⊂ Y open (ZMT). Z = Y\X, pure of codimension one
(complement of a dense affine open in a normal separated surface: Hartogs). Aut(Y/C^2) = Aut(C(x,y)/C(P,Q)) ≅ centralizer of rho(pi_1(C^2\S_F)) in S_mu (normalization is functorial).
U = etale locus of pi; U ⊃ X, and U\X = the points of missing primes where pi is etale (purity of the branch locus: pi is non-etale exactly along ramified primes and at points with d_x > 1).

## 2. Lemma R (RK structure; AP) and the G1 calibration (ECS)

Let tau != id in Aut(Y/C^2), E := X ∩ tau^-1(Z), E_- := X ∩ tau(Z), phi := (tau^*x, tau^*y) ∈ C(x,y)^2.
R.1 F∘phi = F and Jac phi = 1. Proof: pi∘tau = pi gives P∘phi = P, Q∘phi = Q as rational functions; chain rule c = Jac(F∘phi) = (Jac F∘phi)·Jac phi = c·Jac phi.
R.2 The domain of phi as a morphism to A^2 is exactly A^2\E, and phi: A^2\E -> A^2\E_- is an isomorphism with inverse tau^-1|. Proof: on X∩tau^-1(X), tau^*x, tau^*y are regular and tau is
    an isomorphism onto tau(X)∩X = A^2\E_-. Conversely every missing prime M carries a pole of x or y: otherwise C[x,y] ⊂ O_{Y,M}, so the DVR O_{Y,M} has a center on A^2; a curve center would
    make M meet X, and a point center p would give pi(M) = F(p), a point, contradicting pi finite. If x (say) has a pole along M, then x ∉ O_{Y,z} for every z ∈ M (the pole divisor is closed),
    so tau^*x ∉ O_{A^2,e} for every e ∈ E with tau(e) ∈ M. So phi is an RK map with Omega = A^2\E, affine, Jac 1, and it additionally preserves the polynomials P, Q.
R.3 (where E lives) ramification indices are tau-invariant, and e = 1 on X. So each component of E is a retained curve N whose image tau(N) lies in a missing prime with e = 1; F(E) ⊂ pi(Z^{e=1}).
    Its closure tau^-1(M) in U is homeomorphic to A^1 (Theorem A), so each component of E is A^1 minus the finitely many points where tau^-1(M) meets U\X.
    Sole-active reading (w9r2 hypotheses, Theorem O(a) excluded, i.e. all B-missing e_j >= 2): tau fixes each M_j pointwise (w9r2 L.1.3), so F(E) ⊂ union of inactive C_i, as the task states.
R.4 (polynomial order matrix) Write E = ∪_k {g_k = 0}, E_- = ∪_l {g'_l = 0} (irreducible polynomials; every curve in A^2 is principal). g'_l∘phi is a unit on A^2\E, and units of
    C[x,y][1/∏g_k] are C^*·∏ g_k^Z. So g'_l∘phi = c_l ∏_k g_k^{N_lk}, symmetrically for phi^-1; hence #E-components = #E_- -components and N ∈ GL(Z) with
    N_lk = ord_{tau(E_k)}(g'_l): the orders of the retained-curve equations g'_l along the inactive missing primes tau(Ē_k) form a unimodular matrix. (The unit argument itself holds for any RK
    map with factorial Omega; the Keller-specific content is that N records zero/pole orders of polynomials along missing primes of the normalization.)
Calibration on G1 = ((4x^4+y^2)^2/(16x^4), xy/(4x^4+y^2)) (check_g1_central_deck.py, run_g1.txt, exit 0). The minimal polynomial of x over C(s,t), f = (X^2+4st^2)^2 - s, factors over C(x,y) as
    (X-x)(X+x)(2x^2X^2+2x^4+y^2)·const; the quadratic is irreducible (-(2x^4+y^2)/(2x^2) is not a square), so Aut(C(x,y)/C(s,t)) = Z/2 = centre of D_4 (x -> -x, x' -> -x').
    With y = 4tx(x^2+4st^2) (verified identity) the nontrivial deck map is phi(x,y) = (-x,-y). Symbolically G1∘phi = G1 and Jac phi = 1; independent oracle: exact evaluation of G1's own
    formula at (-3/4,-13/12) and (25/4,3/16) and at their phi-images agrees. Exceptional data: phi is a polynomial automorphism, no indeterminacy, E = E_- = empty, phi(D) = D for
    D = {x(4x^4+y^2)=0}; its only fixed point in A^2 is (0,0) ∈ D. On X_G1 = V(f) it fixes Z = {x = 0} pointwise.
    Reading: G1 does not realize E != empty. It separates only the final step (Prop. S, source = A^2), not tau(X) = X.

## 3. Prop. S (AP): tau(X) = X implies tau = id

If tau(X) = X, phi is a finite-order automorphism of A^2 (E = E_- = empty). Take a prime-order power sigma = phi^k != id. (S1) Smith: Z/p acting on the F_p-acyclic finite-dimensional A^2 has a
nonempty fixed set; pick p0. (S2) F∘sigma = F and DF(p0) invertible give D sigma(p0) = I. A finite-order holomorphic germ with identity derivative is the identity (Cartan: it is linearizable).
So sigma = id near p0, hence everywhere, contradiction. So tau = id, and in the sole-active setting o = 1 (this is w9r2 Theorem O(b) with a second proof). Source A^2 enters only at (S1).

## 4. Lemma K (Keller character; AP) and what it removes

omega := pi^*(du∧dv) is a regular 2-form on Y_reg, nowhere zero exactly on U (on X it is c·dx∧dy). K.1 U is simply connected: X ⊂ U has complement a proper analytic subset, so pi_1(X) -> pi_1(U)
is onto and pi_1(A^2) = 1. K.2 Every nontrivial g ∈ Aut(Y/C^2) acts freely on U: at x ∈ U the local branch is one sheet s; g corresponds to c in the centralizer of the transitive rho-image,
and c s = s forces c = 1 (c(hs) = h(cs) = hs). (This extends w9r2 L.1.2(iii) from central elements to the whole deck group.) K.3 tau^*omega = omega (pi∘tau = pi).
Cor. K2. For every prime-order sigma ∈ <tau>, V = U/<sigma> is a smooth surface with pi_1(V) = Z/p, V -> C^2 etale, and the descended omega_V trivializes K_V; in particular c_1(V) = 0 in
H^2(V;Z), while the covering character's Chern class is a nonzero p-torsion class there. Equivalently: the character of <sigma> on the Keller form is trivial.
Test on the w9r2 s.2 model (check_swap_model_character.py, run_swap.txt, exit 0). U = P1xP1\Diag (affine quadric, units = C^*), so every nowhere-zero 2-form is a multiple of
omega0 = dp∧dq/(p-q)^2, and swap^*omega0 = -omega0. In the chart X = A^2, phi = (p+1/w, -w), phi∘phi = id, Jac phi = -1 identically (and at two rational points). So no
swap-invariant nowhere-zero 2-form exists and the model violates R.1/K.3: it is not a model of the sole-active data (its quotient P2\conic has K of order 2, not 0).
Further symplectic tests on Danielewski surfaces xz = y^n - 1, n even (hand check for n = 2, not scripted): the order-2 maps (x,y,z) -> (-z,-y,-x) and (alpha z, -y, alpha^-1 x) preserve omega = dx∧dy/x and each
has exactly two fixed points; the free involution (-x,-y,-z) is anti-symplectic. This suggests (does not prove) that a free symplectic Z/p action on such U is obstructed.

## 5. (c) Verdict: tau(X) = X is not proved; exact first gap

What is proved: tau(X) = X <=> E = empty <=> tau = id (Prop. S); if E != empty then (R.3, R.4, K) E is a nonempty union of retained curves N over inactive C_i, each A^1 minus points, with
tau(N) ⊂ inactive missing primes, the order matrix of R.4 unimodular, and <tau> acts freely and symplectically on the simply connected U (chi(U) = 1+u, Lefschetz tr = -1 on H^2(U) = Z^u for each prime-order power,
w9r2 s.2). None of these is contradictory by itself: Euler, Pic and Lefschetz data are topological and cannot see the sign of the Keller character (the swap is orientation preserving).
FIRST GAP (exact): show that a prime-order sigma ∈ <tau> acting freely on U with sigma^*omega = omega preserves X. The polynomiality input not yet used is at infinity: omega has order 0 along
every e=1 missing prime and a pole along the curves over the line at infinity whose orders are fixed by deg P, deg Q; a holomorphic Lefschetz formula on an equivariant resolution S of the
normalization of P^2 (or P1xP1) in C(x,y) reads sum over sigma-fixed loci = chi(S, O_S) = 1 (S rational since it contains A^2), and all fixed loci lie over infinity or on the M_j (free on U).
Deciding the sign needs the normal eigenvalues and self-intersections of the fixed boundary curves and of the closures of the B-missing M_j (fixed pointwise, normal eigenvalue a primitive
o-th root of unity by w9r2 L.1.3 and K.3). That boundary computation is the next test; it is where target A^2 (line at infinity, degree data) would enter beyond Step 1's ZvK.

## 6. PLANE, budget, novelty, non-claims

Target A^2: pi finite onto a plane with ZvK-surjective rho (w9r2 Step 1), omega = pi^*(du∧dv) global and nowhere zero on U (K.3); in the next test, the line at infinity. Source A^2: X affine and
factorial (R.4 units, principal curves), simply connected (K.1), acyclic (Prop. S1). Budget (B): only through w9r2's (F_red)/chi(U) = 1+u, unchanged here; no new budget input.
Novelty: registry grep 'Campbell', 'deck', 'centraliz' finds no deck-map lemma (hits are braid centralizers and the deck-even leading obstruction, l.378); route ledger l.783 excludes abelian
monodromy, which is a different statement (it concerns rho, not Aut(Y/C^2)). Row 4 of unconventional/ideas.md restated monodromy; R.4 and K.3 are the added polynomial/Keller constraints.
Non-claims: no exclusion of any R7 cell; o = 1 is proved only under tau(X) = X (w9r2 O(b)); JC2 remains OPEN.
Files: check_g1_central_deck.py (sha256 prefix eae0872265c53e30) -> run_g1.txt; check_swap_model_character.py (995389bfa354b24d) -> run_swap.txt.
