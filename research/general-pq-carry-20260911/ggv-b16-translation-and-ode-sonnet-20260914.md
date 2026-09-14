# GGV's B=16 normal form: translation into the chart, and a direct attack on (3.8)

14 September 2026 (Sonnet worker, packet GGV, H2(iii)). Reviewed 14 September
(GPT Luna, log `controller-uniform/reviews/ggv-sonnet.md`): FAIL; Finding 2
("the restriction does not transfer") is wrong as a status claim, the all-j
claim was finite (repair: 3m-2n=1), and the section 3.4 square condition is
tautological as printed; the degree table and the GGV quotations are OK.
Superseded by `ggv-family-literal-chart-opus-20260914.md` (Part A) and
`ggv-b16-ode-opus-20260914.md` (Part B). Status: **OPEN**, first
gap named below. Nothing here promotes any repository status; Part A is
arithmetic (PROVED HERE) plus one unresolved bridge (OPEN); Part B is
QUOTED-CHECKED plus an independently-run, bounded, honestly-reported
computation, not a proof either way.

```
TERMINAL CLAIM: (A) match GGV's B=16 normal form (Pro Mathematica 27 (2013)
  = arXiv:1310.8249, Theorem 1 = GGV 2017 Thm 8.10) against the repository's
  d=4 literal chart (A_0=(4,12), leading forms H^m,H^n); (B) decide whether
  their equation (3.8) has a polynomial solution with mu0 != 0.
ESTABLISHED: only what is verified below against the primary sources and
  research/general-pq-carry-20260911/ggv-normalization-dictionary.md,
  ggv-literal-chart-corner-theorem.md, ggv-corner-tables-beyond-table-two.md,
  chart-system-m3-reduction.md, m3-weighted-collapse-and-pole-endgame.md
  (read for status only, not re-derived).
FIRST GAP: (A) GGV's constraint (m,n)=(3j+1,2j+1) on an actual B=16
  counterexample is derived, in arXiv:1401.1784, through the same
  Corollary 5.21 / Proposition 4.7 normalization that
  ggv-normalization-dictionary.md already found REFUTED-AS-STATED for
  Corollary 7.13 (the existential source automorphism phi need not preserve
  the repository's literal-chart Newton data). This constraint is therefore
  NOT YET transferable to the repository's (m,n) search, and R5 must keep
  "every coprime (m,n)" as its scope. (B) GGV's own reduction (mu3=mu1=0,
  mu2 arbitrary) stops at: is S - mu2 y/6 a perfect square in K[y], for
  S := q1^2/4 + mu2 y/6? They report they could neither exhibit nor exclude
  one. No repository tool applied here (residue identity, parity, pole
  bookkeeping, Tschirnhausen) gets past this named point.
FALSIFIER: an actual polynomial solution of (3.8)+(2) with mu0 != 0
  (SymPy search below); a transformation of GGV's existential phi into an
  explicit map fixing the repository's literal-chart Newton polygon (would
  close gap A).
FORBIDDEN INFERENCES: literature theorem != verified applicability (used
  against Theorem 1's (m,n) restriction, gap A); B=16 exclusion != B>20
  (Part A's table is silent on j>=3; no B>20 claim is made); no claim about
  the repository's r,w chart from (3.8) without the Part A translation
  (Part B never invokes the repository's residue identity on (3.8) itself,
  only discusses whether the repository's *tools* have an analogue there).
CHECK: check_ggv-b16-translation-and-ode.py, same directory. Part A: exact
  integer arithmetic, cross-checked against GGHV 2022's own table. Part B:
  independent re-derivation of two of GGV's own examples from (3.8)
  (transcribed from the PDF, not from this note's restatement), plus one
  timed, bounded search attempt. Runs in about 20 seconds, PASS/FAIL/TIMEOUT
  per line, exit 0.
```

## Part A: the degree/corner dictionary

### A.1 GGV's own statement (QUOTED, verbatim from arXiv:1310.8249v3, read in full)

> **Theorem 1** ([1, Theorem 8.10]). If B = 16, then there exist mu0,mu1,mu2,mu3
> in K with mu0 != 0 and P,Q in L := K[x,y] such that P,Q in L,
> l_{1,-1}(P) = x^3 y + mu3 x^2, l_{1,-1}(Q) = x^2 y + mu3 x and
> [P,Q] = x^4 y + mu0 + mu1 x + mu2 x^2 + mu3 x^3. Moreover, there exists
> j in N such that (j,1) in Dir(P) cap Dir(Q), st_{j,1}(P) = (3,1),
> st_{j,1}(Q) = (2,1), en_{j,1}(P) = (0,m) and en_{j,1}(Q) = (0,n), where
> m = 3j+1 and n = 2j+1.
>
> [...] **SIXTH STEP** [...] If P5, Q5 in L, then we have a counterexample
> to JC, since [P5,Q5] = 1, deg(P) = 16m and deg(Q) = 16n with m nmid n and
> n nmid m.

So in GGV's own convention m attaches to P (deg P = 16m), n to Q
(deg Q = 16n), and for j>=1, m = 3j+1 > n = 2j+1: **GGV's own P is always
the higher-degree polynomial in this family.**

### A.2 The repository's dictionary (from `ggv-normalization-dictionary.md`, PROVED HERE arithmetic)

For the repository's literal cubic chart, top(P)=(x^alpha y^beta)^p,
top(Q)=(x^alpha y^beta)^q, gcd(alpha,beta)=1, d=gcd(p,q), m_repo=p/d,
n_repo=q/d. For (alpha,beta)=(1,3), d=4: A_0=(4,12), p=4m_repo, q=4n_repo,
deg P = 16 m_repo, deg Q = 16 n_repo -- the **same formula shape** as GGV's
Theorem 1 (deg P=16m, deg Q=16n), with the repository's own convention (used
throughout PLAN.md section 3, e.g. "m=2, all odd n", "(3,4), (3,5)") always
listing the **smaller** index first, i.e. m_repo <= n_repo, unlike GGV's
m > n for j>=1. Exchanging which polynomial is called P and which Q, together
with kappa -> -kappa, is already a legitimate move inside the repository's own
corner theorem ("If eta is initially a direction only of Q, exchange P,Q and
m,n for this upper-face argument", `ggv-literal-chart-corner-theorem.md:527`);
GGV's construction is symmetric in the same way (P and Q play symmetric roles
in Corollary 7.13's R_0^m, R_0^n). So the translation is: **relabel GGV's
(m,n) as an unordered pair and read off the repository's (m_repo,n_repo) as
its sorted form.**

### A.3 The table

| j | GGV (m,n) | repo (m,n) | deg P,deg Q (repo) | max deg | status, source |
|---|---|---|---|---|---|
| 1 | (4,3) | (3,4) | 48, 64 | 64 | audited HERE (`m3-weighted-collapse-and-pole-endgame.md`, conditional); **also** GGHV 2022 (arXiv:2204.14178) table, row A_0=(4,12),(m,n)=(3,4), max 64, citing "[4, section 3.5]"=this same 1310.8249 paper's deg(q1)<=4 hand computation, plus Moh and Heitmann -- **unconditional** in the literature |
| 2 | (7,5) | (5,7) | 80, 112 | 112 | **not** repo-audited (repo's own m=2,3 work does not reach m=5); GGHV 2022 table, row A_0=(4,12),(m,n)=(5,7), max 112, citing "[4, section 3.5]" -- unconditional in the literature |
| 3 | (10,7) | (7,10) | 112, 160 | 160 | OPEN both ways: max=160 > 125, so GGHV 2022 Theorem 2.1 (max{deg P,deg Q}>=125 or (72,108)) says nothing (it constrains only pairs with max<125); repo does not reach m=7 |
| 4 | (13,9) | (9,13) | 144, 208 | 208 | OPEN, same reason |
| 5 | (16,11) | (11,16) | 176, 256 | 256 | OPEN, same reason |

Verified by the checker (`check_ggv-b16-translation-and-ode.py`, checks A1-A4):
gcd(m_GGV,n_GGV)=1 for all j (since gcd(2j+1,j)=gcd(1,j)=1); the j=1,2 rows
match GGHV 2022's table exactly (read from the PDF, Section 2, page 3: rows
"(4,12) (3,4) 64 [4, section 3.5],[10],[7]" and "(4,12) (5,7) 112
[4, section 3.5]"); and **(3,5) is not of the form {2j+1,3j+1} for any
integer j**, checked for j up to 10^4.

### A.4 Two findings

**Finding 1 (arithmetic, unconditional).** The repository's own audited
(3,4) exclusion (`m3-weighted-collapse-and-pole-endgame.md`) has *identical
degree data* (48,64) to a case the literature already discards
unconditionally via a completely different route: GGHV 2022's Theorem 2.1
(itself built on GGV Pro Mathematica 2013 Section 3.5's deg(q1)<=4 hand
computation of (3.8), plus Moh and Heitmann). This closes the "single
highest-value follow-up" flagged in the prior-art scan
(`/tmp/.../prior-art-chart-endgame-20260914.md` section 6): the two data
sets are the same numbers, confirmed by direct table lookup, not by
identifying the two mathematical objects (see Finding 2). The repository's
own (3,4) result therefore adds independent value only insofar as it is a
*different proof* of an *already-known-true* statement, not new territory;
the un-literature-covered case at this corner is j>=3 (max deg >= 125,
GGHV's own theorem is silent there), where the repository's chart route (m=3
all n, then m>=4) is still the only route in play.

**Finding 2 (the actual first gap of Part A).** GGV's Theorem 1 restricts an
*actual* B=16 pair's (m,n) at this corner to the family (2j+1,3j+1). If this
restriction transferred to the repository's chart, R5 would only need to be
proved for that one-parameter family at d=4, not "every coprime (m,n)" as
PLAN.md section 1 currently states -- a large narrowing (it would make the
repository's (3,5) exclusion, which is not a family member, irrelevant to
the gcd=16 milestone, though still needed for the repository's stronger
uniform-corner goal). **This restriction does not transfer as things
stand.** Theorem 1 is proved in arXiv:1401.1784 from the pair supplied by
Corollary 5.21, via the same existential source automorphism phi in Aut(L)
of Proposition 4.7 that `ggv-normalization-dictionary.md` already examined
for Corollary 7.13 and found REFUTED-AS-STATED: phi is existential, need not
preserve the literal chart's Newton polygon or coefficients, and the
dictionary note exhibits an explicit shear
(x^p(y^3+y+1)+x^{p-1}y under y -> y+x) that changes both. Theorem 1 sits
downstream of the *same* Corollary 5.21 normalization (both are corollaries
built on it), so the same gap blocks it. **First unsupported inference
(named exactly): "the repository's literal-chart pair at (m,n)=(k,l)
satisfies GGV's Corollary 5.21 normalization" is asserted nowhere and used
implicitly whenever a repository (m,n) is matched against GGV's family.**
Until that is proved (or the phi of Proposition 4.7 is shown to be
choosable as a y-translation only, tracked), the repository's "every
coprime (m,n)" scope for R5 stands as stated in PLAN.md, and the two
findings above stay independent: Finding 1 is a numeric coincidence,
checked, not (yet) a proof that the two computations are the same
computation.

## Part B: the direct attack on GGV's equation (3.8)

### B.1 QUOTED-CHECKED: Theorem 2, the ODE, and the initial conditions

Read in full from the PDF (arXiv:1310.8249v3, pp. 2, 6-7; independently
re-fetched and read this session, not taken from any repository note).

> **Theorem 2.** B = 16 if and only if there exist A, q1 in K[y] and
> mu0,mu1,mu2,mu3 in K with mu0 != 0,
>
>     A(0) = -(1/4) mu3^2,  A'(0) = mu2,  mu3 A''(0) = -6 mu1 - 2 mu3 q1''(0),   (2)
>
> such that
>
>     6(A - q1^2/4 + (mu3/4)q1 - (mu2/6)y)^2
>       = 4yAA' + 6((mu3/4)q1 - (mu2/6)y)^2 - mu2 y q1^2 + 3 mu1 y^2 q1 - 6 mu0 y^3.   (3.8)

This matches the packet's transcription exactly (checked term by term); the
initial conditions are labelled (2) inside Theorem 2's statement and
re-derived as (3.9) in the body from A(0), A'(0), A''(0) and the requirement
that q0'(y), p0'(y) (their (3.5), (3.6)) be polynomials. **deg(A) = 2
deg(q1)** is stated (Section 3.5) as a derived fact, not an extra
hypothesis. The relation mu1 = mu3(2b_{0,1}-a_{1,1}) (from (3.4)) shows
mu3=0 forces mu1=0 as part of the *original* four-equation system, before
(3.8) is reached -- this is not an extra assumption either.

### B.2 What GGV proved by hand, and where it stops (QUOTED, verified against the PDF)

- **deg(q1) = 2,3,4** (q1 monic, all coefficients of A,q1 and mu0..mu3 as
  unknowns): the only solutions of (3.8)+(2) with mu0 != 0 are none; the
  only solutions found at all (besides the homogeneous ones) are the
  mu2=mu1=mu0=0 family (Section 3.5's explicit deg=3 example, independently
  re-verified below, B1 in the checker).
- **deg(q1) = 5**: "after an hour the PC hadn't solved the resulting
  system" (verbatim, Section 3.5) -- an unfinished 2013 CAS run, not a
  result.
- **mu3=mu2=mu1=mu0=0** (Section 3.2, "the case ... homogeneous
  solutions"): a parity-of-multiplicity argument -- "any irreducible factor
  of A must be y, since any other linear factor of A would have
  multiplicity 2t on the left hand side and 2k-1 on the right hand side" --
  forces A = y^k, giving only (rho,sigma)-homogeneous solutions for
  (rho,sigma)=(j,1) with mu0=0 throughout (consistent: not a counterexample
  route).
- **mu3=mu1=0, mu2 arbitrary** (Section 3.4): the substitution
  S := q1^2/4 + mu2 y/6 reduces (3.8) to
  3(A-S)^2 = 2yAA' - 2 mu2 y S + (5/12) mu2^2 y^2 - 3 mu0 y^3, and GGV
  report, verbatim: "We couldn't find solutions with mu0 != 0 such that
  S - mu2 y/6 is a square." **This is the exact point named as the first
  gap above: it is a stand-alone deciding condition on ONE polynomial being
  a perfect square, for a hypothesis strictly more general than
  Section 3.2's, and it is the closest GGV get to extending the parity
  trick to mu2 != 0. Neither GGV nor this session resolves it.**
- **A general but unproved-in-source claim** (end of Section 3.5,
  verbatim): "We also were able to show that in the case mu1=0=mu2 (and q1
  with arbitrary degree), any solution of (3.8) satisfying (3.9) must have
  mu0=0." No derivation of this claim is shown in the paper; it is used
  here as QUOTED, not QUOTED-CHECKED, since no proof is visible to check.

### B.3 Independent verification (this session, from the definitions)

Two of GGV's own explicit examples were independently reconstructed and
substituted into (3.8) (transcribed above, not taken from the note's own
restatement) and into (2). Results (checker checks B1, B2; predictions
stated before running, per the working method):

- **Section 3.5's deg(q1)=3 example** (A = -y^6/4 - mu3 y^3/2 - mu3^2/4,
  q1 = y^3+mu3, mu0=mu1=mu2=0): predicted PASS on both (3.8) and (2) for
  every mu3. **Actual: PASS**, exactly, symbolically in mu3.
- **Section 3.1's illustrative "solution without (3.9)" example**
  (A = 1-y^3-y^6/4, q1 = y^3+2, mu0=1, mu1=mu2=0, mu3=2), which GGV state
  satisfies (3.8): predicted PASS. **Actual: FAIL.** The residual
  LHS-RHS = -6y^3 exactly (checked twice, independently, by hand and by
  SymPy). This is a genuine, exact prediction-vs-result mismatch against
  the source, reported per the evidence-discipline rule rather than
  suppressed. It does not touch Theorem 2 or any repository result: this
  example is explicitly non-theorem (illustrating that (3.8) alone, without
  (3.9), has solutions that fail to reconstruct to a genuine polynomial
  pair -- their own p1 has a 2/y pole), and the theorem-relevant deg=3
  example (B1) passed exactly. Not pursued further under the time box; a
  plausible cause is that the equivalence of (3.8) with the original
  four-equation system of Section 3 is derived assuming p1 polynomial, and
  this example deliberately has a pole in p1, so (3.8) may need a
  correction term exactly where polynomiality fails -- this is a
  **QUOTED-source** issue, not a repository or checker error, and is not
  load-bearing for the packet's terminal claim.

**Ramirez-Valqui 2025 (arXiv:2506.05697) checked and found not applicable.**
Read the introduction and Section 2 in full: it computes a Groebner basis
for a *different* system, S(n,m,(nu_i),F_{1-n}) with C = x + C_{-1}x^{-1}
+ ... in K[y]((x^{-1})), P=C^n, Q = sum nu_i C^{m-i} + F (the "approximate
root" normal form of arXiv:1401.1784 Theorem 1.9, restricted there to n=3),
not (3.8) and not the A,q1 variables of Theorem 2. It neither touches nor
extends the deg(q1)<=4 result. **Literature theorem != verified
applicability**, recorded rather than assumed.

### B.4 The bounded search (FALSIFIER)

Prediction: a fresh, from-scratch general polynomial solve of the
mu1=mu2=0 reduced system (q1 monic degree d, A free of degree 2d, mu0,mu3
free, both initial conditions imposed) should be at least as hard as GGV's
own 2013 by-hand elimination, and might not finish inside a bounded CAS
run even at the smallest nontrivial degree.

**Actual result: TIMEOUT at d=2** (20-second budget, SymPy `solve` on 3
initial-condition equations plus 6 coefficient-of-y equations in 9
unknowns). No solution was found or excluded; no Groebner basis over Q was
computed to completion (the run was killed before any basis could be
produced) and none is used anywhere in this note to certify emptiness. This
independently corroborates, on a from-scratch attempt bound by exactly the
repository's own no-heavy-CAS discipline, why GGV's 2013 computation (a
much larger d=5 system, on 2013 hardware, over an hour) did not finish
either, and why closing deg(q1)>=5 is not a routine bounded computation.

## First gap

Two, exactly as named above and not repeated:

1. **Part A.** GGV Theorem 1's constraint (m,n)=(2j+1,3j+1) on the
   repository's literal-chart (m,n) is unproved: it rests on the same
   existential Proposition 4.7 automorphism that
   `ggv-normalization-dictionary.md` already found does not visibly
   preserve the repository's chart data for the related Corollary 7.13. No
   choice theorem for phi (or an alternative proof that the repository's
   literal pair already satisfies Corollary 5.21's normalization) is
   supplied by GGV v3 or found elsewhere in this session.
2. **Part B.** For mu3=mu1=0, mu2 arbitrary, GGV's own reduction leaves
   exactly one polynomial-square condition (S - mu2 y/6 a perfect square,
   S=q1^2/4+mu2y/6) undecided; for mu1=mu2=0 and deg(q1)>=5 in general,
   nothing beyond GGV's unfinished 2013 run and this session's own
   20-second timeout at d=2 is known. Neither the residue identity, nor
   Tschirnhausen completion, nor pole/degree bookkeeping was found, within
   the time box, to reduce either of these to a decided statement: this
   note does not claim to have applied them successfully, only that no
   application found here closes the gap.

## Controls

- **Abhyankar weight-(1,0) control** (C=x^2y(y+1)^3, D=xy(y+1),
  dC^dD=Cdx^dy, C not a monomial in new variables). Relevant exactly where
  an argument claims "a leading coefficient/factor is forced to be a
  power" without using J=-kappa w, the top forms, and gcd(m,n)=1 in the
  *repository's own* variables. This note makes no such claim: GGV's own
  parity argument (Section 3.2) is reported strictly within its stated
  hypotheses (mu1=mu2=mu3=mu0=0) and is never extended here to mu2 or mu1
  nonzero, nor transferred into the repository's r,w chart -- Part A's
  Finding 2 explicitly blocks any such transfer. The control is therefore
  satisfied by abstention, not by refutation of an argument that isn't
  made.
- **Finite computation != universal proof.** B.3's two example checks and
  B.4's timeout are regressions/falsifier attempts at fixed instances, not
  a proof of Theorem 2 or of its negation; they are reported so that a
  reviewer can rerun them.
- **Literature theorem != verified applicability.** Applied twice: to
  Theorem 1's (m,n) restriction (Part A, Finding 2) and to Ramirez-Valqui
  2025 (checked and found to be a different system, B.3).
- **B=16 exclusion != B>20.** No claim of B>20, or of any exclusion beyond
  j=1,2 (already literature-covered, Finding 1), is made. j>=3 remains open
  by both the literature (GGHV 2022's degree bound does not reach it) and
  this note.
