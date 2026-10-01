# Stafford transfer: status, diagnosis and the most promising blocker

30 September 2026. Advisory for the controller; no mathematical promotion and
no change to `docs/proof-graph.yaml`, `docs/lane-queue.yaml` or `PLAN.md`.
Read base: `main@aed527c`. Comparison repositories: `itpplasma/stafford38@1c9bef8`,
`itpplasma/global-stafford@d559ad4`, `itpplasma/symplectic-stafford@b80d925`.

**Recommendation in one paragraph.** Stop the W16 profile machine. It is in
the same phase that Stafford38 was in from 16 to 28 August, a chart-by-chart
search for a witness over parameters that stay unbounded. Name one uniform
statement and attack it with a loaded induction. The nearest statement of
that kind is already in the repository and has no live consumer. It is
B2/(Res_j), the nonexistence of polynomial solutions of GGV's B=16 ODE with
mu0 != 0, uniformly in the degree. Every fixed degree up to d=8 is decided.
Proving it gives B != 16, hence B > 20 by the GGV dichotomy, which would be
the project's first unconditional theorem beyond the literature. It is also
the smallest instance of the uniform corner statement H10. By
`docs/jc2-assembly.md`, H10 together with H9 implies JC2. This is the path
by which all three Stafford projects escaped: prove a banked base case
uniformly, then universalize the same mechanism.

## 1. JC2 status, measured

| Quantity | Value | Source |
|---|---|---|
| Terminal | `JC2_RESOLUTION` OPEN; `INVERSE_THEOREM`, `EXACT_COUNTEREXAMPLE` OPEN | proof graph |
| Nodes | 243: 198 INDEPENDENT-PASS-WITH-SCOPE, 40 OPEN, 3 CONDITIONAL, 2 REFUTED | proof graph |
| Candidate routes to the inverse theorem | W16, UFC, B0, COVERING_GLOBAL, KALIMAN; none has a proved consumer and producer | `routes` |
| Consumers with a leverage prior | 26; allocation 7 leads x 7 workers | `lane-queue.yaml`, `status` |
| U1/U2/U3 | all OPEN; 19 runnable jobs, 39 held profile jobs | `status` |

The recent W16 results are all scoped. Examples:

- The R/B reduction leaves R and B "with unbounded output degrees and delay".
- The extremal-gcd exclusion removes one arithmetic family (q=2d, r=3d, e=d+1).
- Monomial descent gives finiteness producers for normal degree <= 2 only.
- The source-flow lemma adds "no integrality producer".

The 30 September conductor-amplification theorem states that a bound depending
only on mu "would itself imply JC2", and adds "conversely JC2 gives the zero
bound". That is a restatement of JC2, not a reduction of it.

## 2. What the Stafford repositories teach

This summary comes from the git histories, decision logs, archived PLANs and
proof notes of all three repositories.

| Repository | Stuck phase | Decisive move | Trigger |
|---|---|---|---|
| stafford38 | About 2 weeks of source compression: PACK, Schreyer towers, gauge shears, Katz cutoffs, selector classes. About 50 "retire X" entries on 30 Aug alone. | 28 Aug, SOURCE-XN: fix the cofactor in advance (F=x^N from the Bernstein degree). "Stop searching for the source; prove the identity." Then show the canonical quotient `A/(dA+x^N dA)` vanishes by Gabber involutivity and noncharacteristic inverse image. | A scoped FAIL review. The repair was to use the canonical quotient itself, not an arbitrary simple quotient. |
| global-stafford | About 16 h of descent no-gos: pole removal, openness, scalar clearing, coherent detectors. | Source-changing descent `F_N=B+f^(N-l-M)T_N`, with M and l fixed before N and a central parameter t. | A control audit proved what would suffice: "a single fixed finite cofactor window ... WOULD force generic success". That fixed the quantifier order. |
| symplectic-stafford | Singularity catalogues (cusp25/E8, 18409 checks), then structural obstructions. | A loaded induction P_h, quantified over every divisor, affine source space and finite test list. The recursive index drops even though auxiliary degrees grow. | An explicit stop order: "Do not return to a catalogue of new singularity families." |

Transferable rules:

1. Replace "find a witness" with "a canonical object vanishes", and fix the
   witness in advance wherever a bound exists.
2. Read every no-go for the quantifier order it implies, and fix bounds
   before the growth parameter.
3. Load the induction hypothesis with everything the recursive calls need.
   Use an index that drops even when degrees grow.
4. Let the construction abandon earlier data (source-changing), while keeping
   earlier successes protected.
5. Prove a base case uniformly and reuse it as a black box through an exact
   transfer.
6. Once reviews show no new mechanism, issue a written stop order for the
   catalogue.

The process wins were short. Global-stafford's whole decision log is 143
lines, and each winning day consisted of one reformulation, one proof and
one review. Lean formalization found gaps that refereeing missed (Stafford38
Lemma 6.1; symplectic Part I.3-I.5).

## 3. Diagnosis of JC2 against these rules

- **Witness search.** U1 asks, for every actual ramified chart, for an
  obstruction or a lawful reduction. The parameters (q, e, beta, delay, h, k,
  normal degree) are unbounded, and every job closes a profile. This is the
  stafford38 source-compression phase.
- **Unfixed quantifier order.** No W16 statement fixes a bound before its
  growth parameter. The amplification theorem makes the node count grow with
  N and asks for a bound in mu alone. That bound is equivalent to JC2, and
  nothing in the construction produces it.
- **Ignored self-diagnosis.** The 18 September critical review said: "The
  mathematics that actually moved the project - the residue mechanism - is
  the only mechanism that ever closed a sector." It asked for a mechanism with
  "unboundedly many independent constraints or a strictly decreasing
  polynomial invariant". W16 then rebuilt the same unbounded-parameter
  problem in valuation charts.
- **Process mass.** There are 26 consumers, a 4097-line graph and 7x7
  workers. This mass rewards scoped, reviewable lemmas, and there is no
  stage at which a single reformulation is chosen.
- **A dropped near-uniform statement.** On 14 September the B16 package was
  one uniform lemma away from a theorem. (Piv_j) was proved for all j,
  (Res_j) was proved for j=2,3, j=4,5 were char-0 unit ideals, and the
  Route-B sector c=0 with gcd(g,K)=1 was excluded for all d. The route then
  left the queue. Today no live consumer references it.

## 4. The blocker to attack: B2/(Res_j), uniformly

### 4.1 Statement, as frozen in `docs/b16-proof/b16-proof.md` section 3

The inputs are polynomials q1 (monic, degree d >= 2) and A in C[y], and
constants mu0..mu3, with

    A*M = V,   M = 4yA' - 6A + L,   L = 3q1^2 - 3mu3 q1 + 2mu2 y,
    V = 3/8 q1^4 - 3/4 mu3 q1^3 + 3/2 mu2 y q1^2 - 3mu1 y^2 q1 + 6mu0 y^3,
    q1(0)=mu3, q1'(0)=0, A(0)=-mu3^2/4, A'(0)=mu2, mu3 A''(0)=-6mu1.

**B2.** Every such solution has mu0=0. The repository's finer target is
mu2=b=0. By B1 (GGV 1310.8249v3, Theorems 1-2, QUOTED-CHECKED), B=16 yields a
solution with mu0 != 0. B2 then gives B != 16, and GGV Cor. 7.12 gives
B > 20. The reviewed dictionary identifies (Res_j) with (C_(j+1)), and
(C_d) implies mu0=0 at degree d.

Known: fixed degrees d <= 8 (with the certificate caveats in b16-proof
section 3.2(d)); the separated sector (c=0, gcd(g,K)=1) for all d >= 3;
formal solutions at y=0 with mu0 != 0 exist for every d. So no argument
local at the origin can succeed. The open sectors are bc != 0 for all d,
and c=0 with a shared root of g and K.

### 4.2 Three exact reformulations (checked by `verify_identities.py`)

**(F1) Low-degree form.** Put T = (q1^2 - mu3 q1)/4 + mu2 y/6. Then (3.8)
is exactly

    6(A - T)^2 - 4y A A' = R,
    R = 6(mu3 q1/4 - mu2 y/6)^2 - mu2 y q1^2 + 3mu1 y^2 q1 - 6mu0 y^3,

with deg R <= 2d+1, while each term on the left has degree 4d. The equation
is therefore a cancellation of 2d-1 top rows. The leading coefficient
lambda of A satisfies 6(lambda-1/4)^2 = 8d lambda^2, which is the familiar
pair of leading roots; they are rational only when d=3r^2. On the leading
branch, the top part of 6(lambda q1^2 - q1^2/4)^2 - 8lambda^2 y q1^3 q1' is
8lambda^2 q1^3 (d q1 - y q1'). This involves only the Euler defect of q1,
which is why the problem is a two-point connection problem: the Riccati
data at y=infinity are fixed by (d, lambda), and the data at y=0 are fixed
by the initial conditions.

**(F2) Origin of A.** Take the GGV pair P = x^3 y + x^2 p2 + x p1 + p0 and
Q = x^2 y + x q1 + q0, with the four row equations of
J(P,Q) = x^4 y + mu3 x^3 + mu2 x^2 + mu1 x + mu0 printed by the script. In
the chart X = xy + q1/2 one has yQ = X^2 + D0 with D0 = y q0 - q1^2/4, and A
is exactly the X-coefficient of y^2 P. The ODE is the Keller-type
compatibility of a cubic and a quadratic in one chart coordinate. The
elimination from the four rows to (3.8) is GGV's and is quoted; it is not
re-derived here.

**(F3) Exactness on a hyperelliptic pencil.** Put
g = x^5 y/5 + mu3 x^4/4 + mu2 x^3/3 + mu1 x^2/2 + mu0 x, so that g_x is the
right-hand side of the Jacobian equation. Then d(g dy - P dQ) = 0, so
g dy = dH on every fibre Q=c. By (F2) these fibres are the curves
w^2 = Delta_c(y) = cy - D0(y), with x = (w - q1/2)/y. For generic c this is
a linear pencil of hyperelliptic curves of genus about d-1, with three
punctures when mu3 != 0 (one over y=0, two over y=infinity). Only mu0
multiplies x dy, whose residue at the y=0 puncture is -mu3*mu0 at leading
order. B2 therefore says that the odd part w*r_c(y)dy has a vanishing class
in the rank-2d relative H^1 of this pencil, for every c, and that this
forces the coefficient of the x dy direction to vanish. This is the residue
mechanism of R17 and GGV Cor. 1.6. It now carries the full Gauss-Manin
structure of the pencil, not a single branch scalar.

### 4.3 How a good mathematician would attack it

1. **Canonical object (rule 1).** Consider the obstruction class
   Ob(c) in H^1_dR(H_c minus punctures). The dependence on (q1, mu) is
   linear, and the dependence on c is polynomial. Ob is a section of the
   Gauss-Manin (Brieskorn) lattice of the linear pencil Delta_c = cy - D0.
   Picard-Fuchs is explicit because the pencil is linear in c, and its
   singular values are the critical values of D0(y)/y. Prove that a
   polynomial section that vanishes identically has zero component along
   the class of x dy at the y=0 puncture. Candidate tools: regularity at
   c=infinity, and the monodromy of the vanishing cycles at the critical
   values. Use weight/degree arguments only as bookkeeping.
2. **Bounds before the parameter (rule 2).** The data at infinity (lambda,
   and the Euler-defect rows of F1) are fixed by d before the lower
   coefficients of q1 are chosen. State the matching lemma in that order:
   for fixed (d, lambda), the rows between 2d+2 and 4d determine a
   triangular system in the top coefficients of q1. The repository's (Piv_j)
   norm identities are this lemma in the Route A coordinates, so transport
   them rather than re-deriving pivots.
3. **Loaded induction (rule 3).** Do not induct on d. Induct on the order of
   vanishing at the resonance. The recursion at y=0 has a unique resonance:
   the coefficient of the new a_k is (4k-12)a0 when mu3 != 0, and
   (4k-6)mu2 when mu3=0. Carry the complete list of already-imposed
   residue identities in the hypothesis, as P_h carried its finite test list.
4. **Falsify first.** Run every candidate lemma first on three controls: the
   mu=0 solutions q1=y^d, A=lambda y^(2d); the formal solutions at the origin
   with mu0 != 0; and the fixed-degree certificates d <= 8. A lemma that does
   not separate the first two is local and must be discarded.
5. **Then universalize.** Once B2 is proved, the same three ingredients are
   the template for H10: the pencil class, the fixed infinity data and the
   resonance-indexed induction. For every corner, the chart pair is again a
   cubic/quadratic, or more generally an m/n pair in one chart coordinate
   with a monomial-times-polynomial Jacobian.

### 4.4 First steps completed in this session

- The display of (3.8) was checked against A*M=V, the low-degree form F1
  and the row equations F2, symbolically and for general functions A and q1
  (`verify_identities.py`). These are sanity checks, not a proof of B2.
- From the explicit coefficient rows (d=3,4,5): rows y^0 and y^1 vanish
  identically. Row y^2 is mu3(a2 mu3 + 3mu1)=0, and row y^3 is
  a2 mu2 = 3mu0 (a2=[y^2]A). These fix the leading pair of roots of A.
  Row y^3 is exactly the resonant row k=3 of 4.3(3), where the coefficient
  (4k-12)a0 of a3 vanishes. **mu0 enters the recursion only through the
  resonance.** A proof of B2 must therefore explain why the resonant freedom
  a3, propagated to y=infinity, is incompatible with a2 mu2 != 0. That is
  the precise content of the connection problem. Independently, the only
  solution at d=2 is the zero solution.

## 5. Process changes

1. **Stop order.** Issue one for W16 profile work. No new job may close a
   profile of (q, e, beta, delay, h, k, normal degree) unless it proves a
   reduction of every source into that profile. Put the rule in the queue,
   not in prose.
2. **Uniform-statement gate.** Admit a job only if it states one universally
   quantified claim in which a bound precedes its growth parameter, together
   with its what-would-suffice lemma. Equivalences with JC2 (for example "a
   bound in mu alone implies JC2") are recorded as reformulations, never as
   progress.
3. **Capacity.** Give 3 of the 7 leads to B2 (canonical class, matching
   lemma, resonance induction), 1 to the Lean formalization of the B16
   package in `jc2-formal` as a gap detector, 1 to a
   falsification/controls bench, and 2 to the best existing universal
   producer candidates (U3, UFC_SIGN). Raise the leverage prior of a new B2
   consumer to 5 and lower the W16 profile consumers.
4. **Decision cadence.** After each reformulation, do one controller session
   with one proof attempt and one independent review. Measure the number of
   universal statements proved, not nodes.

## 6. What this advisory does not claim

B2, H9, H10 and JC2 remain OPEN. None of the reformulations in section 4.2
has been proved to add constraints beyond the ODE: (F3) is equivalent to the
existence of P, not a new input. The claim that B != 16 would be new is based
only on the repository's literature audit (`docs/state-of-art-and-novelty.md`),
which lists no such proof; it is not a priority search. Statements quoted
from GGV keep their QUOTED-CHECKED status.

## 7. Update: first B2 attack

See `../b2-attack-20260930/result.md`. The matching lemma is proved. So are,
for all d, the parity rigidity of the homogeneous (mu=0) equation, first-order
rigidity above weight d-2, and Theorem Q1: if q1 = y^d + mu3, then
mu2 = mu0 = 0. B2 is thereby reduced to one open lemma, q-rigidity: the
intermediate coefficients of q1 vanish. New exact computations support it
through d=7, and they show that the coupling q1(0)=mu3 is necessary. Second
pass: Theorem C (q-rigidity implies the solution set is trivial or the
d=3 family), with the exact repairs in the fresh Luna MAX branch audit.
In branch mu3=0, B2 is reduced to the open Lemma S, a statement about one
polynomial. The associated spectral conjecture is restricted to nonzero
exceptional p; p=0 is degenerate. The author reports support through degree
5, but the branch contains no tracked elimination certificates. B2 and JC2
remain open.
