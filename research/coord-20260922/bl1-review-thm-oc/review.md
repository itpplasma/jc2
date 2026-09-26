# Fresh review of bb7 Theorem OC, its Corollary and the (O) re-check (bl1, Opus)

- VERDICT: PASS-WITH-SCOPE for (O)-check and Theorem OC (a)-(c). The Corollary is PASS as a logical statement; its wording "NOT RETIRED:
  the adjacency question" needs one correction (s.5): by OC's own converse, the adjacency statement is equivalent to emptiness of the leaf, so it
  is a reformulation of the RED cell, not a reduction. Section (d) and the "S cannot come from source data alone" paragraph are READINGS, not reviewed.
- SCOPE: every Keller pair (P,Q), JF = k != 0, realising the row-8c (N) leaf (o,k,c)=(3,7,4) in the NQ setting: X=A^2_(f,u) inside Y=X u M,
  M=Mbar-pt, twig Mbar(-1)-E1(-1)-E2(-2)-E3(-4)-N, v_N monomial (4,-19) (NQ s.2(i), IPWS), corner chart (0) of 03-marked-collar-repair with
  (r,s,e,k)=(2,3,3,7), A0(0)!=0 (IPWS inputs through NQ). All z, z', p_N, deg_u P; A0 constant or not. Conclusion: for D in {E1,E2,E3,N},
  F_* ord_D is not a positive multiple of v_c, the (-2,-3)-monomial valuation in (P,Q) (the central (2,3) node of C_1=F(M)).
  (O): in_N P = alpha u^2, in_N Q = beta u^3, v_N(J-k)>0 (completion scope) => o_N = 1, a(N') = -15.
- BASE: dd735ccc (task base; origin/main at review c492bd5b, which touches no input of OC). Author base 68f61227. Inputs read unchanged.
- FIRST BAD BRIDGE: none in (O), OC(a)-(c) or the Corollary's logic. Wording defect (not a proof gap): s.3 "NOT RETIRED" presents the adjacency
  question as an open sub-lemma; by s.3's own "Conversely" it is false on every Keller realisation, hence equivalent to the whole leaf.
- CHECKS RUN: check_o.py seeds 1,2,3,4,5,11,12 and control: exit 0 each, identical value sets, gcd 1 (reproduces check_o.log; seeds 11,12 new).
  check_oc.py (this directory, reviewer's own, independent of both author scripts): exit 0, ALL PASS (check_oc.log).
- NON-CLAIMS: no exclusion of the leaf, no JC2 statement. The review does not validate FA/15 s.3 (b1) "chart universality, equivalently the
  JSJ-adjacency reading": OC gives only adjacency => exclusion. (V) is QUOTED-CHECKED in cr1 (FJ11 (5.2)); I re-derived its d(F,nu)=0 form, did
  not reopen the quote. NQ s.2(i), the bb2 structure lemma and the corner chart are taken at their recorded IPWS status.
- CONTROLS: s.7. DIRECTORY: written to the harness-assigned research/coord-20260922/bl1-review-thm-oc/ (the task text also names
  bb7-valuative-o-followup/review-opus/; the harness rule "write ONLY in your assigned directory" was followed).

## 1. (O)-check, reconstructed
Grading. v_N(f^i u^j) = 4i-19j on C[f^+-,u^+-]; J(f^a u^b, f^c u^d) = (ad-bc) f^(a+c-1) u^(b+d-1), so J maps weights (x,y) to x+y+15 and
v(J(A,B)) >= v(A)+v(B)+15 with equality iff J(in A, in B) != 0. The completion is a valuation ring extension (initial forms multiply in a domain).
Step 1. s = sqrt P = alpha^(1/2) u (1+(P-alpha u^2)/(alpha u^2))^(1/2); each weight level receives finitely many terms, so s is well defined.
J(P,s) = J(s^2,s) = 0, hence J(P,G(s)) = 0 for Laurent G and J(P,R) = k for R = Q - (sum of subtracted gamma_j s^j). Bound: 0 = v(J(P,R)) >= v(R)-23,
so v(R) <= 23 always. If v(R) < 23 the bound is strict, J(alpha u^2, in R) = -2 alpha u d_f(in R) = 0, in R = gamma u^j with -19j < 23, j >= -1,
and in R is removed by gamma alpha^(-j/2) s^j. Starting at v(Q) = -57 the values run through {-57,-38,-19,0,19}, so the process stops at v(R) = 23,
where -2 alpha u d_f(in R) = k forces in R = -(k/2alpha) f/u (weight 4+19 = 23; no u^j has weight 23). R != 0 since J(P,R) = k. Agrees with cr1 s.3.
Step 2. Phi_ev(s) = gamma_0 + gamma_2 P, Phi_od(s) = (gamma_-1 + gamma_1 P + gamma_3 P^2)/s, so Nm = (Q-Phi_ev)^2 - (gamma_-1+gamma_1 P+gamma_3 P^2)^2/P
lies in C[P,P^-1,Q]. Nm = R (R + 2 Phi_od(s)); gamma_3 = beta alpha^(-3/2) != 0, so v(R + 2Phi_od) = -57 and v(Nm) = 23-57 = -34.
Step 3. gcd(38,57,34) = gcd(19,34) = 1, and the value group of v_N on C(f,u) is Z ((4,-19) primitive), so o_N = [Z : Gamma(F_* v_N)] = 1.
(V) with ord_N JF = 0: a(N') = a(N) = 4-19 = -15. The scope note (only in_N P, in_N Q and v(J-k) > 0 enter; z, z', deg_u P never do) is correct.
Verdict on (O): PASS. It is subsumed by OC(c) (p_N = 38 != 6), as the author says.

## 2. OC(a): degrees (2,3) and the central node
Chart (03 eq. (0), IPWS): near Mbar n E1, Mbar = {w=0}, E1 = {u=0}, Q = u^-3, P = u^-2(A0(u) + u^7 w^3), A0(0) != 0. Mbar = P^1 meets the boundary
once (bb4 s.1: M = Mbar - pt), so M = A^1 with one point at infinity, the corner, where u|Mbar is a local coordinate. P, Q are in O(Y), so P|M, Q|M are
polynomials on M, with pole orders at the corner exactly 3 (Q|M = u^-3) and 2 (P|M = A0(u) u^-2, A0(0) != 0). This uses only A0(0) != 0, so the
non-constant A0(u) case is covered. deg(M -> C_1) divides deg P|M = 2 and deg Q|M = 3, so M -> C_1 is birational; being finite from A^1, M is the
normalisation of C_1 and C_1 has one place at infinity. With P|M = t^2 + b: t = P^(1/2)(1-b/P)^(1/2), so Q = q3 P^(3/2) + c P + d' P^(1/2) + ...,
all exponents in (1/2)Z, first and only characteristic exponent 3/2. The associated node at infinity (the rupture valuation, generic coefficient at
the characteristic term) is v_c(h) = ord_(s=inf) h(s^2,(q3+xi)s^3), xi generic, i.e. the monomial valuation of weights (-2,-3) in (P,Q); its
Seifert piece is the (2,3) fibration with exceptional fibres U_P, U_Q (w9r3 s.1). Thinness on the toric model: dP^dQ = PQ dlogP^dlogQ, so
ord(dP^dQ) = -2-3-1 and a(v_c) = -5. (Same formula gives a(N) = 4-19 = -15 in (f,u) and a = -2 for -deg.) PASS.
Consistency route (non-load-bearing). e = P/Q, x = P^3/Q^2 have exponent vectors (1,-1),(3,-2), det 1, so they are coordinates at a general point of
E_c. check_oc.py (3) takes A0 = 1 + (3/7)u - (5/2)u^2 (P|M = t^2+b1 t+b0, Q|M = t^3), h = Res_t: its (2,3)-initial form is P^3 - Q^2, and F^*h has
ord_u 1, ord_w 3, so F^*(e^6 h) has ord_u 7: the author's (1,7) monomial reading at p with thinness -5+7 = 2 = a(E1) holds also for non-constant A0.

## 3. OC(b): E1, E2, E3 are not over v_c
(V) re-derived: for D dominating D' with F^*t' = unit t^o and s'|D non-constant (char 0, separable), F^*(dt'/t' ^ ds') has order exactly -1, so
a(D) + ord_D JF = o a(D'). F_* ord_D = o v_c means the centre of F_* ord_D on a model carrying E_c is E_c, so (V) applies with a(D') = -5 and
ord_D JF = 0 (JF = k constant): a(D) = -5o. (T): toric rays E1 (-1,3), E2 (0,-1), E3 (1,-5), N (4,-19) give a = 2, -1, -4, -15; ray relations
E1+E3 = 2 E2, E2+N = 4 E3; adjunction sum_nbrs a - #nbrs = k a - 2 gives a_E3 = -4, a_E1 = 2, a_Mbar = 3 from (a_N, a_E2) = (-15,-1), and the
Mbar leaf relation checks (check_oc.py (2)). 2, -1, -4 are not in {-5,-10,...}. PASS. (Mbar lies over the affine curve C_1, a = 3 = e_M.)

## 4. OC(c): N is not over v_c
If F_* v_N = o v_c, (V) gives -15 = -5o, so o = 3 and (v_N(P), v_N(Q)) = 3(v_c(P), v_c(Q)) = (-6,-9), p_N+q_N = 15.
Weight-0 part of J. Write P = sum_(a>=-6) P_a, Q = sum_(b>=-9) Q_b (v_N-homogeneous pieces). J(P_a,Q_b) is homogeneous of weight a+b+15 >= 0, with
a+b+15 = 0 only for (a,b) = (-6,-9). So the weight-0 component of J(P,Q) is exactly J(in_N P, in_N Q), and J = k forces J(in_N P, in_N Q) = k.
Constant term. J(f^a u^b, f^c u^d) is constant iff a+c = 1 and b+d = 1. P, Q lie in O(Y), inside C[f,u], so a,b,c,d >= 0 and the pair is
{(1,0),(0,1)} (coefficient +-1) or {(1,1),(0,0)} (coefficient ad-bc = 0). So the constant comes only from the pair {f,u}. The weights of f and u
are 4 and -19, neither -6 nor -9 (all weight -6 monomials are f^(8+19m) u^(2+4m), all weight -9 ones f^(12+19m) u^(3+4m): check_oc.py (1)).
Hence J(in_N P, in_N Q) has no constant term: contradiction. The argument needs only f-exponents >= 0 (with i in {0,1}, 4i-19j is never -6
or -9), so it also holds for u-Laurent pairs such as the graded control. This is NQ(ii) at (6,9). PASS.
Remark. Without (V) one gets only p_N+q_N = 5o >= 15, o >= 3, and o > 3 is the AM-stuck dependent case; (V) is what pins o = 3. So OC(c) is a
genuine use of (V), not a restatement of NQ alone.

## 5. The Corollary, the retirement and "NOT RETIRED"
Logic. Let S = "for every Keller realisation of the leaf, F_* v_N = o v_c" (with or without the hypotheses Lemma P / AM1 twig / bb2, which every
Keller realisation satisfies). OC(c) says the conclusion fails on every Keller realisation, so S holds iff there is none. If "force" is meant for a
wider class of dominant maps with the same source data, S is at least as strong. So "proving S is exactly as hard as closing the (N) leaf" is
correct (as hard as, at least). The 3|p_N filter is subsumed: under S the only admissible p_N is 6, already excluded by NQ.
Retirement. The route "(O) + node-location lemma => 3|p_N => exclude p_N = 38 / all p_N not divisible by 3" is CIRCULAR, not false: its middle
lemma is equivalent to the target conclusion. That is a valid retirement under the ledger rule (equivalence proof for a route).
Correction to "NOT RETIRED". Let A = "the source JSJ piece carrying h~ = 7m - 3nu as regular fibre has its node on the twig". The proof shows
A => (node over v_c on the twig) => (by (b)-(c)) no Keller realisation. Its own "Conversely" sentence shows that in any Keller realisation the node
over v_c is off the twig, i.e. A fails. So A is equivalent to emptiness of the leaf, exactly like S. It may stay listed as the formulation of the
RED cell, but must not be recorded as a sub-lemma or a reduction with independent prospects. A proof of A must itself use J = const (the Morrow /
Ramanujam model shows the source data alone put the degree-3 datum at N with (p_N,q_N) = (6,9), but it is not dominant, so it neither refutes nor
supports A). Checked sub-claims of that paragraph: extensions w of v_c to C(f,u) exist (finite extension C(f,u)/C(P,Q)); w(P) = -2o < 0 with
P in O(Y), so the centre of w is outside Y (boundary of Y, not only of X); by OC it is off the twig.
Unreviewed readings: s.2(d) (placement of N' at 80/19 on the branch towards Gamma; I confirmed only v(Nm) = -34 and v_c-scaled values of P, Q, so
N' dominates 19 v_c in the direction of Gamma), and s.3 "S cannot come from the source data alone". Neither is used by OC or (Cor).

## 6. Oracles
check_o.py (author). Route: random P = alpha u^2 + 6 terms of weight in (-38,30] (u-Laurent allowed), Q solved level by level from J(P,Q) = k +
(positive weight), then the value set of span{P^i Q^j : 2i+3j <= 12} by exact echelon over GF(1000003) with columns totally ordered by weight
(pivot weights = attained values, correct for a monomial valuation). No square root and no norm are built, so it is an independent route for
Steps 1-3; it shares the modelling inputs (v_N weights (4,-19), in_N P = alpha u^2). Rerun: 7 seeds + control, exit 0, value set
{-148,-129,-110,-91,-72,-68,-34} off 19Z, gcd 1. Limits: J checked only to weight 0; GF(p); one box; degree <= 12. EXACT-COMPUTATION-SCOPED.
check_oc.py (reviewer). (1) weight -6/-9 monomial census and a generic J(in P, in Q) with zero constant term; (2) twig thinness, toric
ray relations and adjunction; (3) non-constant A0 corner: C_1 initial form P^3-Q^2 and ord_u F^*(e^6 h) = 7, ord_w = 3 over Q (sympy resultant);
(4) a-values vs -5o. exit 0, ALL PASS. This is a finite sanity oracle, not a proof; OC rests on s.2-4.

## 7. Controls (line of OC where each fails)
- Graded C x C* pair P0 = u^2, Q0 = u^3 + lam f/u (J = -2 lam): no M in the source, no chart (0), so OC(a) is void; OC(c)'s computation still
  applies to (P0,Q0) and its conclusion holds (p_N+q_N = 95 != 15; o_N = 1). It is not a counter-model to OC; it shows the node-location
  conclusion fails without Lemma P, while OC shows it fails with it.
- Danielewski etale A^2 -> Y_(l+1): the target is not A^2, there is no (P,Q) and no (2,3)-monomial v_c; fails at OC(a), first line.
- Fold cusp W = (z^3+wz, w): JF = 3z^2+w is not constant, so ord_D JF != 0 enters (V); fails OC(b) at "ord_D JF = 0". It is also finite, so
  there is no missing curve M and OC(a) is void.
- Briancon: no mate Q, no F; OC(a) void.
- 3D control (docs/control-normalization.md): (V) holds dimension-free, but there is no boundary twig of curves (T is surface adjunction) and
  no 2x2 graded Jacobian J: (x,y) -> x+y+15; fails at OC(b) (a-values) and OC(c). OC is a local no-go, not a universal argument.
- RK maps: source not A^2, no twig, no NQ setting; fails at OC(b) ((T) unavailable).
- Morrow/Ramanujam model P = g^2, Q = g^3 (bb2): (p_N,q_N) = (6,9) but J = 0 and F is not dominant, so F_* v_N is undefined; fails the Keller
  line of OC(c) (J = k).

## 8. Ledger sentence that may be recorded (docs/route-ledger.md, after the node-wise valuative no-go)
- **(O) plus a node-location lemma (N, or any twig divisor E1-E3, over the central (2,3) node v_c of C_1 = F(M)) derived from Lemma P, the AM1
  twig or the bb2 structure lemma gives 3 | p_N and excludes p_N = 38 or every p_N not divisible by 3 on the row-8c (N) leaf (3,7,4):** retired
  as circular (Thm OC, bb7 AUTHOR-PROOF; INDEPENDENT-PASS-WITH-SCOPE, bl1-review-thm-oc). In every Keller realisation in NQ scope, (V) with
  JF = const gives a(D) = -5o for D over v_c; a(E1,E2,E3) = (2,-1,-4) and, at N, o = 3 forces (p_N,q_N) = (6,9), excluded by NQ(ii). So any
  node-location lemma is equivalent to non-existence of the leaf. The JSJ-adjacency reading of w9r3 (S) for the piece carrying h~ is likewise
  equivalent to non-existence; it is the RED cell restated, not a reduction.
