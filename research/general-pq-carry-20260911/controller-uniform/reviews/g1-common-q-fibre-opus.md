# Review: g1-common-q-fibre-trace-factorization-20260914.md (Opus, independent, 14 Sep 2026)

Reviewer: Claude Opus (adversarial referee, own oracle `oracle_g1_common_q_fibre_opus.py (repository copy)`, 35 assertions, all PASS).
Note reviewed at worktree commit caf1452. Terminal claim of the note: a scoped Outcome C
(three ordinary global mechanisms produce no affine Kummer regularity of the detector); G1
and JC2 stay OPEN. Only the scoped statements are judged.

VERDICT: CONDITIONAL-PASS (hypotheses: (H1) the two arrow labels "FALSE-AS-STATED" are
downgraded to UNSUPPORTED / mechanism-unavailable, exactly the (GAP) status of the audited
source `escaping-divisor-kummer-specialization-obstruction.md` lines 145-153 and of the
integrated node obstruction-g1-character-localization; (H2) the local model A=C[[Y,t]],
E=(t), F=(Y) is used at its source scope, i.e. conditional on the Nguyen adapter and the
full residual hypotheses (T3, same note lines 6-7, 26, 120-124), not unconditionally as the
note states it; (H3) the order/residue-trace relations are recorded as QUOTED-CHECKED
(standard: Serre, Algebraic Groups and Class Fields II.12; Stichtenoth 3.4/4.3), not
PROVED HERE; (H4) the discriminator arrow is recorded as a separation of a control that
violates the cubic hypotheses by construction (Q0 not in C[x,y], not in C[r,w]), conditional
on `cubic-actual-field-trace-polynomial.md` sections 2 and 4, and load-bearing for nothing.)
With H1-H4 every positive PROVED-HERE statement of the arrow audit is correct at its scope;
none of them constrains the packet coefficients, and the note says so.

FIRST GAP: "Therefore ordinary local specialization does not exist. The implication
boundary regularity => affine Kummer regularity is **FALSE-AS-STATED**." (section "Exact
old gap"). Hom_A(H_E, M_F)=0 is correct (H_E is t-torsion, M_F is a free C[[t]]-module on
Y^-1, Y^-2, ...; hand-verified), but it only shows that no A-linear specialization map
exists. The implication itself is, for the detector h (order zero at every extension of E by
the audited generic-fibre lemma, regular at F iff h=0 by (21) of
`finite-magnus-transverse-packet.md`), equivalent to "every residual packet has h=0", i.e. to
the open G1 conclusion. Falsity would need a nonzero detector satisfying the full residual
hypotheses; the only exhibited object is the rational control, whose Q0 is not polynomial.
The audited source records the same arrow as (GAP) "its existence or impossibility is not
proved here" (line 153). The upgrade to FALSE-AS-STATED is therefore UNSUPPORTED. Same
objection, weaker, to "selected escaping terms -> complete fibre terms: FALSE-AS-STATED":
the control shows the affine sheets are present (6 of 8), so dropping them is unjustified;
"false" is proved only for that control. Nothing downstream in the note depends on either
label; the positive scoped results stand.

SUB-RESULTS:
1. Hom_A(H_E, M_F)=0 for A=C[[Y,t]], H_E=A[t^-1]/A, M_F=A[Y^-1]/A. Scope: the local model
   (T3), conditional on the Nguyen adapter and the residual hypotheses. Status: PROVED-HERE
   (restates item 3 of the audited escaping-divisor note without citing it); CONDITIONAL as
   to the existence of the local model.
2. Common curve C': for a Keller pair, k=C(z), z=Q, s=P-a, Y^p=s: [L(Y):L]=p (P-a reduced
   because J=kappa; Eisenstein at a simple prime, which meets the generic Q-fibre because Q is
   nonconstant on every component, again by J=kappa), L and k(Y) linearly disjoint over k(s),
   [L(Y):k(Y)]=[L:k(s)]=mu, deg(pi)=mu. Scope: every Keller pair, every a in C. Status:
   PROVED-HERE (elementary; the reducedness lemma is used but not written; oracle section 5-6
   confirms the degree count on the control and the reducedness of P0-a).
3. ord_c(pi^*omega)=e_c ord_b(omega)+e_c-1 and sum_{c|b} Tr_{k(c)/k(b)} Res_c(pi^*omega)
   = mu Res_b(omega). Scope: any finite separable map of complete regular curves over a
   field of characteristic 0. Status: QUOTED-CHECKED (standard), correct; not PROVED HERE.
4. Trace factorization Tr_pi(b pi^*omega)=T_b(Y^p,z) omega with T_b=Tr_{L/C(s,z)}(b).
   Scope: every b in L, every rational omega on P^1_Y, every Keller pair. Status: PROVED-HERE
   (base change of the trace along the linearly disjoint extension k(Y)/k(s); oracle 5).
5. The complete polar tuple of pi^*h has zero class in H^1(C',O), with or without the
   infinity condition. Scope: every h in C[Y,Y^-1] (in fact every rational function on C').
   Status: PROVED-HERE, tautological (the tuple is the principal part of the global function
   pi^*h). Corollary as stated by the note: this mechanism yields no coefficient equation.
   Note also (oracle 7): every surviving exponent of h is negative, so h vanishes at Y=inf
   and its complete polar tuple is exactly the F-tuple; the mechanism is vacuous, not weak.
6. Rational control: J(P0,Q0)=1; generic fibre w^2=2(4r^3+1)(r^6-z); g(C)=4, g(C')=25;
   fibre over a generic escaping value = one point of index 2 plus six affine points, degree
   8=mu; Tr(y^2)=(2s^3+(z-1)^2)/Gamma with Gamma=Res_r(r^4+r-s, r^6-z); the reduced
   denominator of Tr(y^4) is 2(256s^3+27)Gamma^2, and 256s^3+27=0 is the critical-value
   locus of r^4+r, absent from the denominator of Tr(y^2). Scope: this one control. Status:
   PROVED-HERE (all recomputed from definitions, oracle sections 1-4).
7. "In the actual cubic scope the extra finite-target poles are forbidden": Tr(y^k) lies in
   C[P,Q][1/Gamma] there (poles of y only at E, sections 2 and 4 of the cubic note). Scope:
   the reviewed triple-root cubic scope. Status: CONDITIONAL on that note; correct but a
   trivial separation, since the control fails the cubic hypotheses by construction.
8. "boundary regularity => affine Kummer regularity is FALSE-AS-STATED" and "selected
   escaping terms -> complete fibre terms FALSE-AS-STATED". Status: UNSUPPORTED as labels;
   the supported content is "no ordinary local specialization map, no boundary-only residue
   identity", i.e. UNSUPPORTED arrows, as in the audited sources.
9. Terminal claim (Outcome C for the three tested mechanisms; no producer; the missing
   relation must use the attachment to the complete polynomial Q). Status: PROVED-HERE at
   the negative scope, with the honest qualification the note itself gives: it does not show
   that every global mechanism fails, only that these three are vacuous or unavailable.

CITATIONS:
- "finite Magnus packet ... N=floor(q/p)+2, h=D_P^N(V), regularity at one affine Kummer
  divisor kills every noncomposition mode and gives the reviewed scalar contradiction"
  (uncited): OK. Source is `finite-magnus-transverse-packet.md` section 5, (19)-(21) and the
  sigma=0 / (10) contradiction (lines 231-263), reviewed in
  `finite-packet-and-suffix-independent-review.md`. The note should name it.
- "E and F are different valuations ... A=C[[Y,t]], E=(t), F=(Y), Hom_A(H_E,M_F)=0"
  (uncited): OK as mathematics, WRONG as to scope: the source
  `escaping-divisor-kummer-specialization-obstruction.md` (items 1-3, T3 at lines 120-132)
  states the local model as conditional on the Nguyen adapter and the full residual
  hypotheses; the note states it unconditionally. Its conclusion there is (GAP), not FALSE.
- "the existing rational Keller control r=xy^3-y, P0=r^4+r, Q0=r^6-1/(2(4r^3+1)y^2)":
  OK, item 5 (C4) of the same note; J=1 and non-polynomial Q0 confirmed by oracle.
- "the reviewed actual triple-root polynomial cubic scope, the all-y-poles theorem": OK in
  substance, name not used by the source. `cubic-actual-field-trace-polynomial.md` section 2
  ("Both source projections locate every pole of y": every pole of y is on E, v_E(y)=-1)
  and section 4 (all conjugates of y integral away from Gamma, two of valuation -1/2 at
  generic Gamma), reviewed PASS per its header. It gives Tr(y^k) in C[P,Q][1/Gamma], not
  polynomial traces; the note's wording "forbids these extra finite-target poles" is exact.
- Related node obstruction-g1-character-localization / g1-character-derham-global-
  obstruction.md: not present in the worktree (on main only); the note does not cite it and
  does not depend on it. Its recorded outcome ("the old gap ... stands as the exact
  unsupported arrow") contradicts the FALSE-AS-STATED label of the note under review.

CONTROLS:
- Abhyankar C=x^2y(y+1)^3, D=xy(y+1), dC^dD=C dx^dy (oracle 6): C-0 is non-reduced, so the
  Eisenstein step for the Kummer degree visibly needs J=kappa (or a!=0); C-a is reduced for
  generic a. D_P=J(.,D)/C is not a derivation of C[x,y], so the packet and the detector do
  not exist for this pair; the field-theoretic sub-results 2-5 are Keller-independent and
  survive; the control refutes nothing because the note produces nothing.
- Completion control f+alpha*w, finite-row family, (32,48) near-Keller, extreme-row: the note
  never descends, never truncates rows and never uses a leading form; these controls do not
  interact with any step. The note's positive statements are field theory on C'.
- Automorphisms P=x+y^n, Q=y+P^k (mu=1, C'=P^1_Y): the packet V lies in C[P], h=0, and every
  scoped statement is trivially true; consistent, no discrimination.
- Jacobian-zero compositions: excluded by the hypothesis J=kappa!=0 at the reducedness step.
- Rational Keller control (the note's own): it is the only object at which any "FALSE" is
  witnessed, and it violates polynomiality, so it cannot falsify an implication whose
  hypotheses include the residual polynomial packet (this is the FIRST GAP).

ORACLE: /tmp/claude-1000/-home-ert-proj-jc2/fd37809b-fea8-47b9-8afe-fbaefc947c26/scratchpad/coord/reviews/oracle_g1_common_q_fibre_opus.py (repository copy), SymPy only, 35 assertions PASS
(about 40 s). Independent of the note's formulas: J_xy(P0,Q0)=1 from the definitions;
the generic-fibre equation by solving Q0=z for y^2; g(C)=4 and g(C')=25 by Riemann-Hurwitz
from computed ramification (8 simple zeros of r^4+r off w=0, pole order 8 at r=inf); fibre
over a generic escaping value = 1 point of index 2 + 6 affine points (resultant nonzero,
P0'(r0)!=0); Tr_{L/C(s,z)}(y^2) and Tr(y^4) as traces of the multiplication matrix on the
basis 1,r,r^2,r^3 of k(s)[r]/(r^4+r-s) with the inner trace over k(r,w)/k(r), cross-checked
against numerical root sums at random rational (s,z): Tr(y^2) equals the note's formula,
Gamma equals Res_r(r^4+r-s,r^6-z) up to a constant, denom Tr(y^4)=2(256s^3+27)Gamma^2,
256s^3+27=0 is exactly the critical-value locus of r^4+r and does not divide denom Tr(y^2);
Y^4-(r^4+r) irreducible, R and R(r^4+r) squarefree (degree count [L(Y):k(Y)]=8=mu);
Abhyankar J(C,D)=C, C non-reduced at a=0, C-a and P0-a reduced generically; every
surviving detector exponent negative for six (p,q).

ESCALATION HINT: Relabel the two FALSE-AS-STATED arrows as UNSUPPORTED and cite the three
source notes by file and section; integrate sub-results 2, 4, 5, 6 at the scopes above.
A G1 attempt must build the relation between the a_r and Q (complete polar parts of T_b),
not another property of h as a rational function on C', which constrains nothing.
