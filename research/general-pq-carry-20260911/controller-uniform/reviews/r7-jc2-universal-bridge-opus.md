# Opus adversarial review: R7 JC2 universal bridge (docs/jc2-universal-bridge.md, CP, TP)

Reviewer: Claude Opus (independent, read-only on worktree r7 at 06596db).
Checker `check_r7_jc2_universal_bridge.py` SHA256
a94ee82b82fa3eaa0a2f790e7ff56ac64661d876f3917392df493806274b42cd:
PASS 3669 checks, 13.2 s (it tests membership of T_k/N_k in the kernels,
transport, characters, K1/K2; it does NOT test completeness of the
projections, which is cited from U1). My own oracle, from definitions
(direct substitution, direct Jacobians, binomial series for roots, modular
rank of the low-row map): `oracle_r7_jc2_bridge_opus.py (repository copy)`, log `(log not kept)`,
predictions in its docstring before the first run; results under ORACLE.

VERDICT: CONDITIONAL-PASS (hypotheses: (H1) H6 section 1 at its reviewed
scope supplies, for the B-attaining standard witness, the rectangle
[0,rU]x[0,rV], the nonzero top vertex, the strict successor inequality
j - s i <= r(V - sU) with s > 1, and the actual starting face
in_(rho,-h) P_r = a_r R^r with rho > h >= 1, r0 > s0 >= 0; (H2) U1
sections 2, 3 and 5 at their reviewed scope (high-row completeness for
Laurent F over C(u), low-row completeness for a nonzero A_- including the
constant case D_- = a, and the residue/moment pairing); (H3) the YAML
entries `general-H9-source-and-cone-inputs` and
`general-H10-top-moment-inputs` are hypothesis matching only: H9
Theorem 1-2 hypotheses (A nonconstant, S > 0, J = -h kappa t^(rho-h-1),
T = rho-h > 0) are met and checked here; H10 sections 0-3 were not
re-audited here and stay at H10's own scope; (H4) integration wording:
the translated two-projection form SUPERSEDES U1's corner-only form in a
different chart; it is not a proof of that form in U1's original chart,
which remains CONDITIONAL (the note says so in section 6 of TP and
section 0 of the bridge). Under H1-H4 every new step is PROVED HERE at
the scope stated below. Nothing in the three notes was contradicted.)

FIRST GAP: none inside the AUTHOR PROOF scope. For the stronger reading
in the controller's summary ("removes U1's conditional label and supplies
the E_- datum that H9/H10 lacked") the first step that is not an inference
of the notes but of the summary is: "the translated endpoint datum
E_- = (ell = -h m V, A_- = tau_m, div A_- trivial, ord_t G = -h n V,
marks (4)-(5)) is what H9's consumer needs". The bridge supplies this
datum (proved), but H9's open item is the hypothesis AS(c;E_-)
(H9 note section 6, PLAN H9 status lines), which is a statement about
noncollapsed marked solutions on that endpoint stratum, and the bridge
neither proves nor claims it (bridge section 7: "It does NOT supply ...
a universal H9 Theorem-5 germ/exit graph"). So H9/H10 receive a datum,
not a theorem; the label "U1 conditional removed" is correct only as
"replaced by an unconditional form in the translated chart".

SUB-RESULTS:
1. CP Theorem 1 (constant polar endpoint): for every polynomial pair with
   supp P_r in [0,rU]x[0,rV], [y^(rV)]P_r = tau_r x^(rU) (tau_r != 0), and
   in_(rho,-h) P_r = a_r R^r, the pair F_r = P_r(1+u t^rho, t^-h) has
   deg_t F_r = rW, [t^(rW)]F_r = a_r M^r, ord_t F_r = -h r V,
   [t^(-hrV)]F_r = tau_r, and J(F,G) = -h t^(rho-h-1) J(P,Q)(1+ut^rho,t^-h).
   Scope: all integers rho > 0, h >= 1, all r, any kappa (also kappa = 0);
   the proof is the exponent inequality rho k - h j >= -h r V with
   equality only at (0, rV), plus the chain rule. PROVED-HERE (replayed,
   ORACLE O1 on three charts with random lower terms; O1 Abhyankar).
2. CP section 2 (marks survive): the exact image cone (4) reconstructs
   Ptilde uniquely; (5) c_(i,j) = sum_k (-1)^(k-i) C(k,i) b_(k, rho k - h j)
   is the unimodular inverse binomial transform; converse reconstruction
   of (P,Q) with J = kappa from (3),(4),(5). Scope: all (rho,h), all
   rectangles. PROVED-HERE (elementary; checker P1 covers it).
3. CP section 3 (pure highest-y row from H6's strict successor): at
   j = rV the inequality j - s i <= r(V - sU), s > 1, forces i >= rU.
   PROVED-HERE given H1 (the inequality itself is H6 section 1, reviewed).
4. TP section 2 (two projections on the translated pair): rows >= S-1
   vanish iff G_+ in span_C{T_k = [F^(k/(m gamma))]_+, k <= n gamma};
   rows < -a-1 vanish iff G_- in span_C{N_k = [F^(k/a)]_-, 1 <= k <= b}.
   High half: correctly cited from U1 section 2 (3)-(4), unchanged.
   Low half: U1 section 3 (6) with A_- = tau_m constant, D_- = a,
   delta = 1. CONDITIONAL on H2 (cited); the constant-A_- specialization
   and the placement -a-1 <= e <= S-2 are PROVED-HERE, and the low
   completeness was replayed independently (ORACLE O3: nullity 12 = b on
   a fixture with lower terms, (rho,h) = (3,2)).
5. TP section 3 (deck characters): the raw high root of index k has
   character zeta^(-k h s0/gamma), the raw low root zeta^(-k); the
   cutoffs commute with the diagonal action; invariance of G forces
   c_k = 0 unless (gamma/chi) | k and d_k = 0 unless h | k, with
   chi = gcd(gamma, s0) = gcd(r0, s0, e_i). Scope: all corners with
   gcd(rho,h) = 1, every gamma, chi, including gamma/chi > 1.
   PROVED-HERE (replayed: ORACLE O3 low characters (-1)^k and invariant
   nullity 6 = b/h; O4 high characters (-1)^k on the gamma=2, chi=1
   fixture with random lower terms).
6. TP section 4 (12)-(13): unique representation of G by
   n chi + 1 high and n V low constants, top and bottom constants fixed
   by a_n / a_m^(n/m) and tau_n / tau_m^(n/m) on chosen branches;
   n chi + n V - 1 unfixed endpoint coefficients BEFORE the marks (4)-(6).
   PROVED-HERE given 4 and 5. Not a rank, pivot or dimension statement,
   and the notes do not make one.
7. TP section 5 (14)-(15): the residual Qres = J(F,G) + h kappa t^e is
   supported in [-a-1, S-2] and vanishes iff the moments
   I_j' = h kappa [t^-1](t^e F^(-j/S)), j = -a..S-1, hold (unit-triangular
   pairing with diagonal A_+^(-j/S) over the coefficient-root field).
   Correctly cited from U1 section 5 (reviewed); CONDITIONAL on H2.
8. TP section 6 / bridge section 7 (equivalence chain): witness => actual
   H6 corner => (B1)-(B3) => (B4) => (B5)/(B6) plus marks, equivalent to
   the polynomial Keller system with the original marks. PROVED-HERE for
   the arrows after witness selection given 1-7; the first arrow is
   QUOTED (GGV 4.7, 5.20, 5.21 through H6 section 1, reviewed).
9. Bridge section 2 (common-power deduction A = a_m R^m, B = a_n R^n
   from J(A,B) = 0, weighted degrees mW, nW, gcd(m,n) = 1): standard and
   correct; but the weighted degrees are themselves an H6/GGV input, so
   this paragraph is "for completeness", not an independent derivation.
   PROVED-HERE at that scope.
10. Bridge section 5 (B7) (finite/infinity row-jet transfer has
    determinant (-1)^(N(N+1)/2) for every xi, including xi = 0):
    PROVED-HERE (trivial; ORACLE O5, N = 1..5 with symbolic xi). It carries
    no load beyond "reversal of a polynomial is invertible".
11. Bridge section 6 (K1, K2 controls): old chart bottoms 1 and u^m at
    t^-4m with D_- = 4m and m, J(K^2,K^3) = 0, [Eaux,R0] = R0, translated
    bottoms 1 at t^-12m for both. PROVED-HERE (ORACLE O2). The
    controls confirm that the OLD corner-only opposite type is
    undetermined and that the translated type is forced; they exclude
    nothing (J = 0), as the note says.
12. YAML `general-H9-source-and-cone-inputs`: H9 Theorem 1-2 hypotheses
    are met by the translated pair (A = a_m M^m nonconstant since
    r0 >= 1, S = mW > 0, J = -h kappa t^(rho-h-1), T = rho-h > 0,
    C = h kappa constant). PROVED-HERE as hypothesis matching.
    `general-H10-top-moment-inputs`: CONDITIONAL (H3; not re-audited).
13. Terminal claim "corner-only assumption removed": PROVED-HERE for the
    translated interface (the endpoint type is forced by the rectangle
    and the top vertex, both corner data); the original-chart corner-only
    two-projection form stays CONDITIONAL and is superseded, not proved
    (H4). Universal residual emptiness, adapted collapse, AS(c;E_-), the
    H5 polygon/K_c face and the H9 germ/exit graph are OPEN and are
    correctly labelled OPEN/not supplied by the notes.

CITATIONS:
- H6 section 1 (rectangle [0,mU]x[0,mV], top(P) = x^(mU) y^(mV), strict
  successor of normal (-t,1), t > 1, supporting inequality
  j - t i <= m(V - tU), tracked preparation, freeze the corner): OK;
  h6-astra.md records section 1 PROVED HERE using GGV 4.7/5.20/5.21 as
  premises. CP section 3's derivation of the pure top row uses exactly
  this inequality.
- H6 section 2 (1)-(3) (rho > h >= 1, 0 <= s0 < r0, face (2) with
  distinct nonzero lambda_i, auxiliary (3), W = rho r0 - h s0 > 0): OK.
- H6 section 3 (4)-(7) (chart x = z w^(rho-1), y = w^-h, exact image (5),
  bracket -h kappa w^(rho-h-2), Laurent leading form (7) of degree W):
  OK; the bridge's "in the first chart it is e-1" matches (6).
- U1 section 1 (1)-(2) (x = u t^rho, y = t^-h, J = -h kappa t^(rho-h-1),
  W >= rho hence e <= S-2): OK, replayed.
- U1 section 2 (3)-(5) (high rows >= s-1 iff G_+ in span T_k,
  D = m gamma, v = W/gamma, Miller recurrence): OK, unchanged use.
- U1 section 3 (6) (rows < -a-1 iff G_- in span N_k, k <= floor(b/delta))
  and its K1/K2 controls (D_- = 4m, m): OK; the bridge uses the constant
  A_- case delta = 1 and says so.
- U1 section 5 (residue identity, moments, unit-triangular pairing): OK.
- u1-astra-opusreview.md H2 (the corner-only form CONDITIONAL on an
  opposite-endpoint type per corner): OK; the bridge's claim to replace
  it in a translated chart is consistent with that review's ESCALATION
  HINT ("derive the opposite endpoint ... from actual GGV data"), which
  it does via the rectangle and the top vertex.
- H9 note section 1 (E_- = (ell, A_-, div A_-, bottom of G, negative
  marks)) and section 2 Theorem 1 hypotheses: OK; the translated chart
  meets Theorem 1's hypotheses. H9 section 6 (AS(c;E_-) is the open
  consumer): OK and untouched by the bridge.
- H10 section 0 ("retain U1's actual opposite endpoint (ell, A_-(u))";
  "Where a two-projection normal form is used, its endpoint hypotheses
  are explicit"): OK as far as read; sections 1-3 not re-audited (H3).
- GGV 1401.1784v3 4.7, 5.20, 5.21, 6.1/6.2, 2.6 (bridge section 1):
  checked only against h6-astra.md's citation audit, which confirms 4.7
  (strict successors, subrectangle), 5.20/5.21 (y -> y + lambda,
  Corollary), 6.1 (starting triple, integral endpoints). The bridge
  attributes "rectangular support and strict upper successors" to 4.7
  where H6 attributes the strict condition to 5.21; harmless. Theorem 2.6
  not verified here (not load-bearing).
- Abhyankar 1994 Lemma 3.5 Remark 1 (J(C,D) = C): OK, replayed.
No WRONG citation found.

CONTROLS:
- K1 = R0 + y^4, K2 = R0 + x y^8 (same d=4 face, strip, rectangle): in
  the old chart they have different low types (D_- = 4m vs m), so any
  corner-only endpoint prescription in U1's chart is refuted; in the
  translated chart both have bottom 1 at t^-12m, D_- = 12m, and satisfy
  (B4)-(B6) homogeneously with J = 0. They therefore test (positively)
  the endpoint theorem and prove that the repaired form excludes
  nothing by itself: kappa != 0 at row e is the only exclusion, and the
  notes say so. No bite on the proof; they bite any reading of the
  bridge as an exclusion mechanism.
- Abhyankar C = x^2 y (y+1)^3, D = x y (y+1), dC^dD = C dx^dy: in the
  translated chart J(F,G) = -h t^e F, not a monomial (ORACLE O1). The
  bridge's common-power paragraph uses J(A,B) = 0 (from kappa constant
  and positive face weight), the weighted degrees and gcd(m,n) = 1
  visibly; the CP theorem needs no perfect-power step at all. No bite.
- Completion f + alpha w: fails source membership; the bridge keeps
  membership as the equations (4)-(5). No bite.
- Max's finite-row family: violates the leading form, which is an H6
  input here; no row is truncated (TP (14) keeps every row -a-1..S-2).
  No bite.
- (32,48) near-Keller and extreme-row controls: all rows retained;
  no generic minor used. No bite.
- Jacobian-zero compositions (K^m, K^n): lie in the spans of (12) with
  every character allowed; excluded only by kappa != 0; forbid dropping
  any C_j, D_j; none is dropped. No bite.
- Automorphisms P = x + y^n, Q = y + P^k: the chain rule (3) holds
  (checker P3); they do not satisfy CP's pure-top-row/face hypotheses
  with m, n > 1, so they only test the multiplier. No bite.
- Translation-specific controls: the old strip is NOT a support
  inequality after x -> x+1 (checker P2; my O3 fixture likewise has
  (0,rV) populated), and the cutoff does not commute with
  u_old = u + t^-rho; both are stated by the notes and are why the marks
  are carried as (5) instead of as inequalities. A fixture with an
  impure top row (my first O3 draft, [y^4]p = 3x^3 - x^2) gave bottom
  3 - 1 = 2, i.e. the top row evaluated at x = 1: the pure-row
  hypothesis is necessary for a CONSTANT bottom, exactly as CP states,
  and H6's strict successor supplies it.

ORACLE: `oracle_r7_jc2_bridge_opus.py (repository copy)`, 87 checks, all as predicted, FAILS none.
(O1) CP Theorem 1 replayed from definitions on random pairs (m,n)=(2,3)
with random lower-weight interior terms, on (rho,h) = (3,2), (5,3), (4,1)
(the last with the top vertex ON the face, H6's d=4 shape): the
(rho,-h)-face of P(x+1,y) equals that of P; deg_t F_r = rW with top
a_r M^r; ord_t F_r = -h r V with constant bottom tau_r; J(F,G) =
-h t^(rho-h-1) J(P,Q)(1+ut^rho, t^-h) for non-Keller pairs, hence (3).
Abhyankar C, D at (3,2) and (4,1): J(F,G) = -h t^e F, non-monomial.
(O2) K1, K2 at m = 1,2,3: old chart bottoms t^-4m with 1 and u^m,
divisor-based D_- = 4m and m; translated bottoms 1 at t^-12m and tops
(u(u-1)^3)^m at t^4m; J(K^2,K^3) = 0; [Eaux, R0] = R0 by direct bracket.
(O3) Low-block completeness in the translated chart on a fixture
P = 2R + 3x^3y^4 + ..., R = x(x^2y^3-1), (rho,h) = (3,2), a = 8, b = 8:
N_k built by the binomial series of (1+E)^(k/8), each N_k kills all rows
< -a-1 and has character (-1)^k; the exact nullity (rank mod 2^31-1) of
the low-row map on the ambient space of G_- with u-degree <= 6 (four
above the N_k's) is 8 = b, and 4 = b/h on the deck-invariant subspace:
completeness and the character selection, not only membership.
(O4) High block on the gamma = 2, chi = 1 fixture R = x^2y(x^2y^3-1)^2
with random lower terms: T_k = [F^(k/2)]_+ from the binomial series
with B = u(u^2-1), k = 0..3, kills all rows >= S-1 and has character
(-1)^k, so odd raw indices are removed, even ones survive.
(O5) (B7) determinant (-1)^(N(N+1)/2) for N = 1..5, symbolic xi.
A first O3 draft with an impure top row gave bottom 2 = 3 - 1 (the row
at x = 1), confirming that the pure-row hypothesis is what makes the
bottom constant.

ESCALATION HINT: Integrate CP/TP as "translated two-projection interface, PROVED HERE at CP/TP scope; U1's original-chart corner-only form superseded, not proved"; do not word it as an E_- theorem for H9.
The next attempt on H9/H10 must prove AS(c;E_-) or its F+G replacement ON the translated stratum (ell = -hmV, A_- = tau_m), re-deriving every support-dependent estimate from the inverse-binomial marks (5), since the strip and rectangle are no longer support inequalities there.
Test first at d=4 (h = 1, chi = 1, 13n-1 endpoint constants versus n+1 in the audited polynomial chart) that the marks (5) cut the 12n extra low constants back to the audited normal form; that is the cheapest consistency check of the new interface.
