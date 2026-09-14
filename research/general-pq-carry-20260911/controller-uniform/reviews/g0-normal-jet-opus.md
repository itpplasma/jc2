# Review: g0-keller-normal-jet-obstruction.md (G0 backup lane)

Reviewer: Claude Opus, independent, 14 Sep 2026. Worktree g0, note at
research/general-pq-carry-20260911/g0-keller-normal-jet-obstruction.md,
checker check_g0_normal_jet_obstruction.py (rerun: PASS, 216 assertions, 1 s).
Oracle: coord/reviews/oracle_g0_normal_jet_opus.py (repository copy) (PASS, 74 assertions, 1 s), computed from
the definitions D_B=(-f d_z+h d_t)/c, f=A_t, g=B_t, h=A_z, k=B_z, c=hg-fk.

VERDICT: CONDITIONAL-PASS (hypotheses: (H1) section 5 is integrated with the
reviewer's proof below, or is relabeled CONDITIONAL until the author writes
one: the note asserts the D_B-thickening certificate "PROVED HERE" with no
argument, and its checker tests only d_t-derivatives of f^r, never
D_B-derivatives; (H2) the last sentence of section 8 ("Requiring lift
independence through all normal derivatives ... forces the functional to be
zero by the unit certificate") is demoted to OPEN or given a precise
statement and proof; (H3) section 9's "Abhyankar weight-(1,0)" control is
relabeled: it tests the automorphism P=x+y^3, Q=y+P^2, not Abhyankar's
C=x^2y(y+1)^3, D=xy(y+1); the actual pair is recorded as "hypothesis c in
R^x fails visibly (J=C depends on t; D_B f has a t-denominator)"; (H4) the
section 1 labels "QUOTED-CHECKED" on items taken from the two Astra notes
are replaced by "AUTHOR PROOF (quoted)"; only full-carry-residue-pairing.md
is PROVED HERE (audited). The terminal statement "this lane does not close
G0; the first G0 gap is unchanged" is correct at its stated scope.)

FIRST GAP: section 5, "For every r>=1, (f^r, D_B(f^r), ..., D_B^(ar)(f^r)) =
R[t]." No proof is written (only the sharpness family). The section 4
induction does not transfer: D_B v_j = (h/c) v_(j+1) - (f/c) d_z v_j has f,
not f^r, in the second term, so (f^r, D_B f^r, ..) is not obviously
(f^r, d_t f^r, ..). The checker's 'sharp thickening' loop differentiates
f^r with d_t only. The statement is TRUE; reviewer's proof: (i) over
K[t], K=C(z): D_B and D_A each lower the vanishing order at every root
rho of f by at most one (the f d_z term gains e>=1), and D_B lowers it by
exactly one since the (t-rho)^(nu-1) coefficient is u(rho) nu w(rho) with
u=h/c, h(rho)g(rho)=c!=0; hence (f^r, .., D_B^j f^r) = (f^r, .., d_t^j f^r)
= (prod (t-rho_i)^max(r e_i - j, 0)) for every j, unit exactly from j=er.
(ii) Over R[t]=C[z,1/z][t] with lc_t f a unit: at a closed point p=(z0,t0),
z0!=0, J=c!=0 so (alpha,beta)=(A-A(p),B-B(p)) are formal coordinates,
D_B=d_beta on C[[alpha,beta]], and f=A_t=-c z_beta. So ord_beta f(0,beta)
= ord_beta(z-z0)|_{A=A(p)} - 1 = mult_(t0) A(z0,t) - A(p) - 1 =
mult_(t0) f(z0,t) =: eps_p <= a; hence D_B^(r eps_p)(f^r)(p) != 0, so no
maximal ideal contains (f^r, .., D_B^(ar) f^r); Nullstellensatz. Sharp
index over R is r * max_p eps_p (collided roots), which can exceed er:
oracle O2, f=4t^3+4zt+1, e=1, R-index 2r. (The a! lc_t(f) unit hypothesis
is what excludes (z-z0) | f; it holds in the normalized source setup when P
is monic in y, which the note does not state.)

SUB-RESULTS:
1. Sec.2 Keller frame: D_A, D_B with D_A A=1, D_A B=0, D_B A=0, D_B B=1,
   [D_A,D_B]=0, Bezout (f,g)=S. Scope: c in R^x. PROVED-HERE (elementary;
   [D_A,D_B]=0 uses only that Frac S is algebraic over C(A,B), char 0).
2. Sec.3 conormal leakage theta = f_t/g mod f != 0, image f_t(S/(f)),
   cokernel of dimension deg gcd(f,f_t) over C(z); "D_B descends to
   C(z)[t]/(A_t)" is FALSE. Scope: a=deg_t f>=1, c in R^x. PROVED-HERE
   (the content is f_t not in (f) in char 0; oracle O3 confirms theta).
3. Sec.4 (f,D_B f,..,D_B^j f)=(f,f_t,..,d_t^j f) in R[t] for all j, unit
   from j=a when lc_t f in R^x. PROVED-HERE (the induction in the note is
   complete; the proviso is needed only for the unit conclusion). Oracle
   O1/O2 r=1 confirms, incl. the R-index (2 for f=4t^3+4zt+1 where the
   K-index is 1).
4. Sec.5 thickening certificate, every r, index ar over R[t], sharp index
   er over C(z)[t]; module consequence. TRUE; not proved in the note.
   Status: CONDITIONAL on (H1); PROVED by the reviewer's argument above
   (oracle O1/O2: K-index = er exactly for r=1,2,3; R-index <= ar and equal
   to the d_t index). Module consequence follows (annihilator D_B-stable).
5. Sec.6 effective-root extension S'=S[Y]/(Y^d-A), D_B Y=0, unit
   certificates persist on S', on each block S Y^i, and after
   localization. PROVED-HERE (trivial: an identity 1=sum c_j D_B^j f^r in S
   holds in every S-algebra; D_B(Y^d-A)=0). Depends on 4.
6. Sec.7 Leibniz carry Dtilde(uv)-Dtilde(u)v-uDtilde(v) = -theta C_f(u,v)
   mod f; Dtilde is not a derivation (witness u=t^(a-1), v=t, C_f=1/lc,
   defect -theta/lc != 0). PROVED-HERE; oracle O3 from definitions.
7. Sec.7 Weyl correction [E,M_t]=I-F'(t)(x)ell_top, rank 1, trace a,
   tr[E,M_t]=0, with E(u)=rem_f(g D_B r(u)). PROVED-HERE. Reviewer's
   one-line proof: d_t = f D_A + g D_B (chain rule), so E = d_t on
   representatives of degree < a; then t r(u) = r(tu) + u_(a-1) F gives the
   formula. Oracle O3 computes E from its definition (the checker defines
   E as d_t directly).
8. Sec.8 one-derivative lift dependence L_f(D_B(h+fv))-L_f(D_B h)=L_f(theta v);
   lift-independent w have dimension deg gcd(f,f_t), zero if squarefree.
   PROVED-HERE (L_f perfect on K[t]/(f); w theta = 0 mod f iff
   f/gcd(f,f_t) | w).
9. Sec.8 last sentence (all normal derivatives => functional zero by the
   unit certificate). UNSUPPORTED as stated: D_B^j(fv) mod f =
   sum_i C(j,i) D_B^i(f) D_B^(j-i)(v) involves D_B^(j-i)(v), so the
   condition is not "w D_B^i f = 0 mod f for i<=a"; no definition of the
   functional class is given. Demote (H2).
10. Sec.1 reconstruction of the first G0 gap: I_actual + (kappa nu - 1) =>
   S_1=..=S_(n-2)=0 (equivalently d_t T = 0). Correctly matches the records
   (see CITATIONS). Status: QUOTED from AUTHOR-PROOF notes, not
   QUOTED-CHECKED (H4). G0 remains OPEN; the note claims nothing else.
11. Sec.9 controls: finite instances only; all pass in the checker; the
   "Abhyankar" entry is misattributed (H3). Not load-bearing.
12. Terminal: "no nonzero module annihilated by f^r carries a compatible
   action of the full D_B"; "remainder projection is not a derivation";
   "uncorrected Weyl trace gives no contradiction". PROVED-HERE at scope
   c in R^x, lc_t f in R^x (item 12 via 4 after (H1)). Note: no existing G0
   record used the refuted mechanism (grep: none of the three cited notes
   claims D_B descends to Qcrit); the obstruction is against a not-yet-
   attempted route, so its value is as a blacklist entry, not a reduction.

CITATIONS:
- First G0 gap "I_actual + (kappa*nu-1) => S_1=...=S_(n-2)=0, equivalently
  partial_t T=0": OK. effective-root-characters-and-forcing-multiplier.md,
  summary item 3 and "First unsupported inference" (lines 30-35, 55-57);
  g0-explicit-source-ideals-and-containment.md, lines 426 (I_actual =
  I_raw + (kappa*nu-1)) and 437. Both sources are AUTHOR PROOF (Astra,
  audit pending), so the note's label QUOTED-CHECKED overstates (H4).
- Forcing identity T=n(N sigma - rem_f(A B_t)): OK, g0-explicit-source-
  ideals-and-containment.md line 203, identity (R), with proof sketch at
  line 205. AUTHOR PROOF source.
- H = Q_f * Mult_(B_t) invertible incl. repeated roots: OK, full-carry-
  residue-pairing.md (PROVED HERE, audited; lines 103-143), and
  effective-root-...md line 623. Label OK for this one.
- "Complete normalized Magnus window", "scalar multiplier boundary lemma
  as consumer": OK as descriptions of effective-root-...md item 3 (AUTHOR
  PROOF). Not load-bearing for sections 2-8.
- Abhyankar 1994 Lemma 3.5 Remark 1: WRONG attribution in section 9 and in
  the checker's abhyankar_control(): the pair tested is P=x+y^3, Q=y+P^2
  (Jacobian 1), i.e. the AGENTS.md automorphism control. The oracle checks
  the real pair: dC^dD = C dx^dy holds; c=C is not in R^x.
- Provenance list (finite-magnus-transverse-packet.md etc.): not consumed
  by any displayed proof; not checked further.

CONTROLS:
- Abhyankar C=x^2y(y+1)^3, D=xy(y+1): hypothesis c in R^x fails visibly
  (J=C has t; D_B f acquires a t-denominator, oracle O4). Sections 2-8 do
  not apply; nothing in the note infers a "perfect power" step, so the
  control does not refute anything. It does expose that the note's section
  9 never tested it.
- Completion control f+alpha*w and max's finite-row family: both fail
  base-field flux (c has t or descent fails); the local identities hold
  where c is a unit (checker), which is consistent: the note claims no
  descent statement.
- Automorphisms A=z+t^n, B=t+A^2 and (t^2+z)^2+t, t^2+z: the theorems hold
  and give unit certificates, no contradiction (as they must). The
  nonlinear one is the informative case: e=1 but roots collide at
  z^3=-27/64, so the R[t] index is 2r > er; the note's ar bound covers it.
- Zero-J compositions: D_B undefined (c=0); the note applies nothing.
- (32,48) near-Keller and extreme-row controls: not applicable, the note
  makes no row-system claim.
- "All n, all m, all d, all j" claims: the displayed proofs of sections
  3, 4, 6, 7 are uniform algebraic arguments, not finite enumeration;
  section 5 is uniform only after (H1); section 9 is finite evidence only.

ORACLE (coord/reviews/oracle_g0_normal_jet_opus.py (repository copy), 74 assertions, all from definitions):
- O1: (f^r, D_B f^r, .., D_B^j f^r) = (f^r, d_t f^r, .., d_t^j f^r) over
  Q(z)[t] for every j <= ar, r=1,2 (r=1,2,3 on the sharpness family), on
  three Keller pairs; first unit index exactly er (2r, r, 2r resp.).
- O2: over Q[z,1/z][t] via Groebner bases with z*zi-1: first unit index
  <= ar and equal to the d_t index; = 2r for f=4t^3+4zt+1 (collision).
- O3: E(u)=rem_f(g D_B r(u)) computed from the definition equals d_t on
  representatives; [E,M_t] = I - F'(t)(x)ell_top, trace 0; Leibniz defect
  for (t^(a-1), t) equals -theta C_f and is nonzero; theta = f_t/g mod f.
- O4: Abhyankar pair: J=C exactly; c not a unit; D_B f has t-denominator;
  the note's "Abhyankar" control has Jacobian 1.

ESCALATION HINT: Write the section 5 proof (etale coordinates at each
closed point, D_B = d_beta, f = -c z_beta, eps_p <= a) or copy the
reviewer's; state lc_t f in R^x as a hypothesis of the source setup.
Drop or make precise the "all normal derivatives" sentence; test the real
Abhyankar pair; relabel AUTHOR-PROOF citations. Then integrate as an
obstruction record (blacklist entry), not as a G0 reduction.
