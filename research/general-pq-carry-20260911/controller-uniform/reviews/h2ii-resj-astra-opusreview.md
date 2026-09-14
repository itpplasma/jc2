# Opus adversarial review: h2ii-family-resj-astra-20260914.md (worktree resj-astra, HEAD 34f05c2 on base b1fe632)

Reviewer: Claude Opus, independent, read-only in the worktree. Oracle scripts under
`scratchpad/opusreview-resj/oracle.py` (27 checks, 0 failures, 8 s). Note checker
`check_h2ii_family_resj_astra.py`: default 55 checks, 0 failures, 4.1 s; `--full` 71 checks,
0 failures, 14.6 s (j = 4 construction only, no (Res_4) decision, as the note says).

VERDICT: CONDITIONAL-PASS (hypotheses: (Piv_j) for every j >= 2 at both roots as reviewed on
main (chris-wave-independent-reviews, Fable entry, node direct-h2ii-family-pivots-uniform);
r-collapse and the audited chart inputs for the chart implication only; and the note's own
hypothesis (C_d), which by the note's Theorem (14) is not a weaker or independently attackable
statement but a verbatim restatement of the open (Res_(d-1)) in GGV coordinates. The
AUTHOR PROOF of (14), Lemma 1, Lemma 2, (11), (13) and the j = 2, 3 certificates hold at the
scope claimed; nothing here decides (Res_j) for any j >= 4, and the note does not claim to.)

FIRST GAP: none inside the note's AUTHOR PROOF scope. The one under-cited step is in section 4,
converse direction: "The high-row lemma gives G=sum c_k[F^(k/m)]_+ with constant modes" is
cited without a note or section, and the audited high-row normal form
(uniform-chart-reduction-and-n5-witness.md sec. 2) is stated in the (r,w) chart with top form
(-r w^3)^m, not in the (s,z) pencil chart used here. The (s,z) statement is elementary and I
verified it: expand G uniquely in the monic triangular basis [F^(k/m)]_+ with c_k in C[z]; then
J_(s,z)(F,G) = sum_k c_k'(z) F_s [F^(k/m)]_+ + (terms of s-degree <= m-2, since
J(F,F^(k/m)) = 0 formally, [F^(k/m)]_- = O(s^-1), and deg_s F_z = j+1 <= m-2 for j >= 2); the
top nonzero c_K' would give s-degree m-1+K >= m-1 > 1 = deg_s J, so every c_k is constant
(the k = 0 and k = m terms are the two lawful normalizations the note names). The step is
therefore supported, but the note should state it with the j >= 2 degree condition instead of
citing an (r,w)-chart lemma by name. Everything else in sections 1-5 is either proved in the
note or correctly cited; see CITATIONS. The CONDITIONAL status is honest: the note's terminal
hypothesis "(C_d), precisely A'(0)=0 for every polynomial solution of (9) with (11), d>=5" is,
by (14), exactly (Res_(d-1)); the note reformulates the gap, it does not narrow it.

CITATIONS:
- finite-moment-coordinates-all-m.md sec. 2 (rows (3)-(5), divergence identity (5) of the
  note, unit-triangular residue pairing): OK. The pairing statement "j-th pairing is the
  coefficient of s^(j-1) plus strictly higher coefficients, diagonal one" is exactly what
  Lemma 1's degree descents use.
- h2ii-general-m-endgame-opus-20260914.md secs 3-6 (rows (3.1)-(3.2), exact right-hand-side
  orders, valuation Lemma 4.2, integrality bridge, Theorem 6.2: theta = 0, tie {1, j+1},
  lambda = 1/j, x a root of c_4 = b_4(nu)): OK; sec. 10 for the upstream hostile controls: OK.
- h2ii-family-equality-endgame-opus-20260914.md secs 1-4 with both review corrections
  (third exceptional source term -alpha kappa/2 at [v^-2] I_1; (Res_j) over every surviving
  post-pivot constraint), Lemma 2.1 (D_i in C[1/v]), the bounds (B), the pencil pole caps,
  the constant translation d_(0,0) = 0, Theorem 4.3: OK. The relaxation-system caveat there
  ("emptiness of the relaxation implies emptiness of the residual system") is respected: (14)
  is a statement about the relaxation's free-mode chart, which is where (Res_j) is defined.
- h2ii-family-uniform-fable-20260914.md secs 2-4 for (Piv_j): OK as cited. "now reviewed on
  main" is true of origin/main (CONDITIONAL-PASS, (Piv_j) PROVED HERE for every j), not of
  the frozen base b1fe632, where it is AUTHOR PROOF; harmless. The "legal late pivot
  [z]I_(k+j+1) with coefficient -k" is Fable's Remark (ii), C(n-e, i_2) = -(n-e) != 0: OK.
- ggv-b16-ode-opus-20260914.md secs 0-2 for the corrected normalized (3.8) with the five
  conditions q1(0) = mu3, q1'(0) = 0, A(0) = -mu3^2/4, A'(0) = mu2, mu3 A''(0) = -6 mu1, and
  the residue identity mu0 = mu2 A''(0)/6: OK. My oracle reproduces (3.8) term by term from
  the B16 note's transcription and the y^3 and y^2 coefficients of (9) with generic low jets.
  The note's remark "It proves that (C_d) implies Route B's mu0=0; it does not prove the
  reverse implication" is the correct reading of E4 (mu3 = 0 != mu2 leaves a_2 free there).
- "B16 audit A.4, 8" for the upstream exclusions of the completion, finite-row, (32,48),
  extreme-row and automorphism controls: consistent with general-m note sec. 10; not
  re-audited beyond that (not load-bearing for (14)).
- "the reviewed source kappa/3" ([v^-3] I_1 = kappa/3): OK (equality note sec. 3, checker
  exceptional row P1 - kappa/3).

CONTROLS:
- Abhyankar C = x^2 y (y+1)^3, D = x y (y+1), J(C,D) = C (my oracle and the checker): the
  note's new steps are residue degree descents, one polynomial identity, and an invertible
  polynomial change of variables; no "leading coefficient is a perfect power" inference occurs,
  so the control has nothing to refute here. The only power-type steps remain upstream
  (Lemma 4.4 inside the Key Lemma, using J = -kappa(r+w), F_m = M^m, gcd(m,n) = 1 visibly).
- Both roots: the affine map x = ((4d-3) lambda + 3(2d+1)/4)/(3(2d-1)) is a bijection between
  the two lambda branches of (64d-48) lambda^2 + 24 lambda - 3 = 0 (discriminant 768 d > 0) and
  the two roots of b_4(nu; x) (my oracle: b_4(nu; x(lambda)) = 0 mod the quadratic, symbolic
  in d), and it is compatible with the forward direction: lambda(x) = (x^2 nu - x b_2)/tau + 3/4
  returns lambda (my oracle, symbolic in d). Neither root is dropped.
- Modes and constants: forward, every c_k (k < n, m not | k), every a_i, H and alpha are
  present in the checker's construction (I read its Pencil class: all d_(i,q) within the
  caps, both descent rows, the three exceptional rows kept as non-pivots). Converse, both
  integration constants C_q, C_p and the [y]p2 gauge are retained and my oracle shows on the
  d = 3 GGV family that they are exactly c_j (C_q -> c_2 = -7 C_q = -nu * (5 C_q), the constant
  translation), c_0 and c_m: the two normalizations are the lawful ones and nothing else is
  quotiented.
- Zero strata: no division by H, alpha, beta = mu3 anywhere in (8)-(13) (divisions are by
  x, tau, y with vanishing numerators); at beta = 0 the identity mu3 A''(0) = -6 mu1 is
  0 = 0 with mu1 = 0 (my oracle: mu1 = -x beta f'(0) + beta^2 B''(0)/2 as in the note).
- Degree-zero hostile control q = beta, A = -beta^2/4 + mu2 y: solves (9)+(11) with mu2
  arbitrary; it correctly refutes any degree-free "mu2 = 0" mechanism and is outside d >= 3.
- The (5,7), x = 1/5 surviving family c6 = 0, c4 free: my own converse cycle starts from GGV's
  d = 3 family q = y^3 + beta, A = -q^2/4 at lambda = -1/4, maps to x = 1/5, reconstructs
  (P,Q) by (13) with [P,Q] = X^4 y + beta X^3 exactly, builds F = Q(xz,y)/x, G = tau P/x^3,
  and my own triangular solve gives G = sum c_k [F^(k/5)]_+ with every mode constant in z,
  c_7 = 1, c_6 = 0, c_4 = -7 beta/4 (the free mode), and J_(y,z)(F,G) = kappa y z^4 +
  tau beta z^3 with rho = sigma = eta = 0. This is an independent confirmation of the converse
  and of the identification of the GGV family with the reviewed surviving locus.
- Jacobian-zero compositions: kappa = 0 cannot reach the tied configuration (delta forced to
  0 by the degree-0 row), so (14) asserts nothing about them; correct.
- Completion, finite-row, (32,48), extreme-row, automorphisms: excluded before the residual
  system; the pencil never sees them; nothing in the note reintroduces them.
- The j = 3 prediction mismatch: the checker's dense-rank oracle gives (18, 19) at weight 14
  at both roots, so P_1^2 is not in the residue ideal; since the ideal is weighted-homogeneous
  and P_1^2 is homogeneous, no higher multiplier can repair it (graded membership is decided
  degree by degree) -- the inference is correct. The cubic certificate P_1^3 = sum H_e R_e is
  replayed against the original constraints (not the reduced matrix), so (Res_3) is proved
  at both roots, every stratum. The failure only shows that the exponent in the guessed
  pattern (15) is not uniformly 2; the note draws exactly that conclusion and no more.
- Circularity check requested by the controller: the residue identity mu0 = mu2 A''(0)/6 makes
  (C_d) => (mu0 = 0), i.e. (C_d) is at least as strong as Route B's B2. The note does not use
  mu0 = 0 to get mu2 = 0, so there is no circle; the point is rather that (C_d) and (Res_(d-1))
  are the same statement, so "CONDITIONAL on (C_d)" is a change of chart, not a reduction.

ORACLE (scratchpad/opusreview-resj/oracle.py, computed from definitions):
1. Lemma 2 identity (10) with the E_2, E_3 error terms, from the direct Jacobian of actual
   generic polynomials f, B, U, V, W (all coefficients symbolic, T = tau y) at j = 2 and j = 3:
   E = -(3x^2/tau) y^2 (2xy E_0 - B E_1) - (2x^2 y D/tau^2) E_2 - (3B^3/(2tau) - 3xBD/tau^2) E_3
   holds identically; [z^4]J = x tau y. PASS.
2. (9) equals GGV (3.8) as transcribed in the B16 note, term by term. PASS.
3. Bracket dictionary [P,Q]_(X,y) = (x^3/tau) J_(y,z)(F,G)|_(z = X/x) and A of (8) equals
   GGV's y p1 - q1 p2 + 3 q1^2/4 with p2 = xW/tau, p1 = x^2 V/tau. PASS.
4. Reconstruction (13) with generic low jets and symbolic mu's: the y^1 equation of (13a) is
   void exactly when q'(0) = 0; (13b) polynomial by A(0) = -mu3^2/4; (13c) numerator vanishes
   at 0 by A'(0) = mu2; the (13d) constant numerator equals -mu3 A''(0)/6 - mu1 for arbitrary
   q_2, q_3, q_4, a_3, a_4 and gauge. PASS (this is general-d, not d = 3 only).
5. Residue identity from (9): [y^3] = 6 mu0 - 2 mu2 a_2, [y^2] = -mu3 (mu3 a_2 + 3 mu1). PASS.
6. Leading coefficients symbolic in d: b_4(nu; x(lambda)) = 0 on both branches; the p2
   leading coefficient identity x b_2(nu; x) = gamma tau (this one is NOT in the checker's
   symbolic list; it is what makes (6) consistent at the top degree); lambda(x(lambda)) =
   lambda. PASS. x != 0 and tau != 0 on both roots for 7/5 <= nu < 3/2. PASS.
7. Full converse cycle on GGV's d = 3 family (see CONTROLS). PASS.
8. Abhyankar J(C,D) = C. PASS.
Not independently recomputed: the tied-point identities (3) (checker symbolic in nu; only
kappa = x tau is load-bearing, and that follows from the valuation lemma as I argue above), the
j = 2, 3 certificates and the (18, 19) ranks (checker's replay and dense-rank oracle read and
judged sound; not rerun in my own code within the time box), the j = 4 construction.

ESCALATION HINT: (14) is a change of chart; the next attempt must attack (C_d) itself, e.g. the
exact form (A^2/y^3)' = (V - LA)/(2y^4) of the B16 note integrated against the unique formal
solution at infinity, or a closed form of the nonlinear remainders R_e, and must treat the
d = 5 chart q4 != 0 (equivalently (Res_4) at (9,13)) as the first exact test, not as evidence.
