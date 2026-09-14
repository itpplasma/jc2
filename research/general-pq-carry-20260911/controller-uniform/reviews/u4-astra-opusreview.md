# Opus adversarial review: u4-ode-dense-termination-astra-20260914.md

Reviewer: Claude Opus (independent, read-only). 14 September 2026.
Worktree: scratchpad/ext/u4 at ec9b775. Checker run: 92 checks, 0 FAIL, 8.0 s.
Oracles: scratchpad/opusreview-u4/oracle{1,2,3}.py (74/74 OK, all built from
GGV (3.8) as printed, not from the note's formulas).

VERDICT: PASS (as what it claims to be: an OPEN-status record of author-level
identities and exact non-solution controls for the corrected normalized
system (1). Nothing in it advances the terminal claim, and the note says so.
Nothing here promotes any status; integrate as controls/obstruction record.)

FIRST GAP: none among the claimed results. The only unsupported statement is
the TERMINAL CLAIM itself ("For every d>=2, every polynomial solution of the
corrected GGV-normalized system (1) has mu0=0, including both mu3 branches"),
which the note does not argue and correctly labels OPEN. Its self-declared
gap -- "On the complete high-row/initial-condition matching locus, prove that
the middle residual R of (3) is nonzero whenever bc!=0, uniformly in d" -- is
the correct location: Lemma 1 reduces E=0 on the matching locus to the 2d-4
middle rows y^4..y^(2d-1), Lemma 2 shows Laurent-weighted residues are those
same rows, Theorem 5 shows no equation-level finite-jet first integral can
supply them, and Propositions 3/4 show the high rows plus all corrected IC
are satisfiable with bc!=0 at d=3 and d=4 (both leading roots, the latter on
mu3=0). No step infers all d from finitely many d.

Step-by-step:
- Section 0, system (1), mu1=-mc/3, mu0=bc/3, f_d(a): correctly cited
  (Opus E2/E4/E5, Astra (2)); re-derived in oracle1 (rows 2 and 3 are
  -m(mc+3mu1) and 6mu0-2bc, generic, m symbolic, no division).
- Lemma 1: PROVED IN FULL. Low rows vanish for generic (m,b,c,h,a4,a5,q2,q3,q4)
  including m=0 (oracle1); degree bookkeeping trivial.
- Lemma 2: PROVED IN FULL. (4) is (hF)' having zero residue; verified with
  generic h (oracle1). The "finite parts" remark is trivial and harmless.
- Proposition 3: exact computation, PROVED for this fixed pair. Oracle1 rebuilt
  the d=3 cascade from (3.8) with m,b symbolic: a5..a1 agree with the note's
  A_{>=1}; row 6 has zero a0-coefficient (resonance); A'(0)=b forces
  b=-3m/25-18/3125; row 6 then equals -3(1375m+59)/15625 (affine in m, as the
  note says); the resulting pair gives E=-6y^4(2255y+538)/47265625, all five
  IC hold, mu0=-2436/236328125!=0, a[-1]=-246/859375 (row-5 coefficient -1),
  origin a4 shift 3228/87025 (row-4 coefficient m^2). All exact.
- Proposition 4: exact computation, PROVED for this fixed construction, both
  signs. Oracle2 rebuilt the cascade with s=sqrt3 symbolic reduced mod s^2-3
  (a different representation from the checker's QQ<sqrt3> ring), inverted
  each lambda_j in Q(s) by conjugation, and tested every gcd claim by
  RESULTANTS in Q(s) instead of Bezout: deg p=4, Res(p,v), Res(p,beta*gamma),
  Res(p,r4), Res(p,r7) all nonzero for both signs; rows 0-3 and 9-16 vanish
  identically (not just mod p), row 8 mod p. Additional finding: rows 5 and 6
  are ALSO nonzero at every root of p (the note asserts only 4 and 7); this
  only strengthens the control. No division by m anywhere (m=0 throughout).
- Theorem 5: PROVED IN FULL, and its scope is stated exactly. Oracle3 solved
  (3.8) for A' at a generic point: f is a degree-4 polynomial in q with
  [q^4]f=3/(32yA), parameter-free, and contains no q-derivatives; the
  jet-descent argument is then a rational-function identity in independent
  variables (q free, A(y0) free at yA!=0). It is a narrow statement about the
  UNRESTRICTED local ODE and cannot bear on the global polynomial locus; the
  note says so explicitly and exhibits (13) as the surviving specialized
  integral (oracle3: y^7 I' = -E(A+y^6/4)^2 holds for q=y^3, mu=0).
- (12): PROVED for all n (falling-factorial/Vandermonde step is correct);
  oracle3 checked n=1..8 for both the y-form and the falling-factorial form.
- (14): correct (oracle3 with generic q3,q4,q5 terms: a3, a4 independent of
  them; new-coefficient factors -6b, -10b). Non-blocking wording: these
  divide by b, legitimate on the bc!=0 stratum but the sentence should say
  "nonzero when b!=0"; b=0 is not covered by (14) (it is covered by mu0=bc/3).
- (15): correct on all parameter strata (oracle3, generic m,b,c including the
  leading coefficient 3m^2/8-by).
- Edge cases in Controls: correct ((6-4N)a_N^2 top coefficient, affine A
  survives with mu0=mu1=0, A=0 gives [y^3]E=6mu0).

CITATIONS:
- ggv-b16-ode-opus-20260914.md Sections 1-3 (factorization, corrected IC
  mu3 A''(0)=-6mu1, residue identities mu0=b a2/3 and mu3 mu0=-mu1 mu2,
  cascade alpha_k, f_d(a), only polynomial-window resonance d=3,a=-1/4,k=6):
  OK. Luna review CONDITIONAL-PASS with E1,E2,E4,E5 accepted; the one
  unsupported sentence there (mu3=0!=mu2 recurrence) is NOT used by U4, which
  relies on Astra Lemma 3's m=0 branch instead. OK.
- "reviewed d=3 exclusion" (Opus Section 4, E6: d=3 both a, only the
  homogeneous and the GGV family): OK; Proposition 3 is consistent with it
  (a non-solution).
- ggv-ode-all-d-astra-20260914.md Sections 1-4 (support Lemma 1 incl. gamma!=1,
  full-Laurent resonances at d=3t^2 incl. d=12,27, Lemma 3 formal germs on
  both m branches with h free for m!=0, residue redundancy Section 4): OK.
  "reviewed Astra note, Lemma 3" for "a3 free when m!=0": OK. The earlier
  high-row-only control (8) with b=-393/3125: OK and consistent with oracle1's
  cascade at m=1.
- ggv-b16-ode-certificates-sonnet-20260914.md Sections 2-3: "d=5, [y^4]q!=0
  and two d=6 charts PENDING": OK (Sonnet header and table: d=5 chart0 job
  21750509, d=6 charts 0,1 jobs 2712055/2712054, all PENDING/RUNNING).
- docs/audits/b16-two-route-audit-20260914.md Sections 3 (B.1-B.3) and 8:
  OK; the note obeys every listed prohibition (no mu3 division, no
  y-translation, no printed third IC, no equation-only emptiness, no literal-
  chart transfer, both leading roots, mu3=0 branch retained).
- arXiv:1310.8249v3 (3.8), Sections 3.1/3.5: the equation used is identical
  to the Opus note's TeX-based transcription; GGV 3.5 and 3.1 examples behave
  as claimed (oracle3). Not independently re-read from the source here.

CONTROLS:
- Abhyankar C=x^2 y(y+1)^3, D=xy(y+1), dC^dD=C dx^dy: J=C confirmed
  (oracle3). No "leading coefficient is a perfect power" step exists in the
  note; f_d(a)=0 is a scalar equation. Survives by abstention.
- GGV 3.1 (q=y^3+2, A=1-y^3-y^6/4, mu=(2,0,0,2)): satisfies E=0, violates
  A(0)=-1 (oracle3; with the printed mu0=1 it does NOT satisfy E). The note
  makes no equation-only emptiness claim; Theorem 5 is an equation-level
  NO-GO (negative, hence safe in this direction) and the note states it does
  not transfer to the normalized locus. Survives.
- GGV 3.5 family q=y^3+t, A=-(y^3+t)^2/4, mu=(0,0,0,t): E=0 and all IC
  (oracle3). Lemma 1 gives R=0 (a genuine solution has bc=0, consistent);
  Propositions 3/4 live on charts with v_{d-1}=1, disjoint from it; Theorem 5
  does not apply (q fixed) and (13) is its first integral. Survives.
- Homogeneous family A=a y^{2d}, q=y^d, mu=0: E=f_d(a)y^{4d} with d symbolic
  (oracle3), so it survives for EVERY d and both roots (not only d=2..8).
- mu3=0 branch: Lemma 1 holds with m=0 (oracle1, no division); Section 3 and
  (14) are on m=0; Section 3 divides only by lambda_j in K and by the constant
  slope gamma-1. Never divided away.
- y-translation: not used anywhere; the jet argument of Section 4 evaluates at
  y0!=0 locally without moving the marked point y=0.
- Automorphisms P=x+y^n, Q=y+P^k (J=1) and H^2,H^3 (J=0): confirmed; no map
  into (1) is asserted.
- Completion f+alpha*w, max's finite-row family, (32,48) near-Keller, extreme
  row: chart-system controls; the note asserts no ODE incarnation (abstention,
  same as the reviewed Opus/Astra notes). Propositions 3/4 are the ODE
  analogue of "incomplete rows are not a solution" and are consistent with the
  reviewed d=3 and d=4 exclusions.

ORACLE (independent, from GGV (3.8) as printed; scratchpad/opusreview-u4/):
- oracle1.py (21/21): exact form (2); generic low rows with m,a4,a5,q4
  symbolic; weighted identity (4) with generic h; the entire d=3 control
  re-derived (cascade, resonance, b, m, all of (5), (6), (7), a4 shift).
- oracle2.py (22/22, both leading roots): d=4 mu3=0 cascade with sqrt3
  symbolic; lambda_j formula and nonvanishing; constant nonzero slope of
  a1-b; deg p=4; rows 0-3, 9-16 identically zero, row 8 zero mod p; gcd
  claims via RESULTANTS (v, beta*gamma, r4, r7 nonzero at every root; r5, r6
  also nonzero); corrected IC identically in v.
- oracle3.py (31/31): [q^4]f=3/(32yA) from solving (3.8) for A'; (12) for
  n=1..8 both forms; (13); (14) with generic q3,q4,q5; (15) generic; GGV 3.5,
  3.1; homogeneous family with d symbolic; edge cases; Abhyankar,
  automorphism and composition controls.
Result: every load-bearing identity of the note reproduces exactly.

ESCALATION HINT:
Attack the middle block on the matching locus directly: eliminate b by (7) and a_i by the cascade, write [y^(2d-1)]E and [y^4]E as explicit weighted-homogeneous polynomials in (v_2..v_{d-1}, m), and seek a structural non-vanishing (A|V with the two-end germs of Astra Lemma 3, or a valuation/sign argument), tested first on this note's d=3/d=4 controls and on the d=5 chart [y^4]q!=0.
Do not spend another packet on equation-level no-go theorems or weighted residues: Lemma 2 and Theorem 5 close those routes.
Keep m=0 as a separate case with its own recurrence (b!=0); never divide by b before restricting to bc!=0.
