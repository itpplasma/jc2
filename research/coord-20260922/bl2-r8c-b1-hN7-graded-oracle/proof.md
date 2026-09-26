# Row 8c (b1), (N) leaf, h_N=7: the off-chart minimal (2:3)-proportional datum, and why its graded Jacobian must vanish (bl2)

- CLAIM. At the (N) leaf (o,k,c)=(3,7,4), the smallest (2:3)-proportional off-chart datum h_N=7,
  (p_N,q_N)=(14,21): exactly two combinatorial data (m1,m2,m3) in N^3 satisfy Theorem TD(iii)'s twig
  recursion, both with m1=0; for each, the leading forms forced by TD(iii) (in_N P=c m^2, in_N Q=c' m^3)
  have IDENTICALLY VANISHING graded Jacobian, for ANY common generator m(f,u) — this is a chain-rule fact,
  not specific to h_N=7. The Keller constant-Jacobian condition can only be met by a sub-leading
  (non-weight-homogeneous) correction; this computation does not locate that correction.
- STATUS: EXACT-COMPUTATION-SCOPED (check_hn7.py/.log, exit 0). No review. The Jacobian-vanishing fact
  (Part D) is an elementary AUTHOR-PROOF-level algebraic identity, verified symbolically here, not merely
  numerically for h_N=7; the two-datum enumeration (Part A) and vertex table (Part C) are h_N=7-specific.
- BASE: 0e45682c (HEAD at writing; only this directory written).
- CELL: FA/08 row 8c, (N) leaf (3,7,4), AM-stuck (b1): first off-chart (2:3)-proportional instance,
  h_N=7, per bl1-r8c-b1-valuative-adjacency Theorem TD(iii) and NQ(ii) (max(p_N,q_N)>=19).
- MECHANISM: (1) solve the twig pole recursion p_2=2+z1 etc. with z=2m, z'=3m (TD(iii)) for p_N=14
  as a Diophantine constraint on m, two independent ways (recursion; linear inversion of the twig
  intersection equations). (2) test whether the TD(iii)-forced common-generator shape in_N P=c m^2,
  in_N Q=c' m^3 can carry a nonzero Jacobian: it cannot, by the chain rule, for any m — confirmed
  both abstractly and for the explicit weight-(-7) monomial generator m=f^3 u of v_N=(4,-19).
- DEPENDS-ON: bl1-r8c-b1-valuative-adjacency Theorem TD (i)-(iii) (AUTHOR-PROOF on IPWS inputs; the
  pole recursion, z=2m/z'=3m, and in_N P=c m^2/in_N Q=c' m^3 are TD(iii), reused, not re-derived from
  scratch); bb4-r8c-am-reduction-twig Theorem AM1(b)-(c) (leading forms are proper powers; AM-stuck
  (a,c)=(2,3) at N is exactly this shape); bb3-r8c-keller-leading-forms Theorem NQ(ii) (max(p_N,q_N)>=19,
  giving h_N>=7) and the twig a-values a(Mbar)=3, re-derived here independently (Part B) rather than
  imported from cr1-valuative-tree-jacobian, and confirmed equal: (2,-1,-4,-15).
- CONTROLS (line where each fails, reused from bl1/cr1, re-examined at h_N=7):
  - Graded C x C* pair P0=u^2, Q0=u^3+lam f/u (check_td.py Part B): has no twig/no Mbar, so it never
    enters this h_N-indexed enumeration at all (fails at the s.1 anchor, as in bl1). It is not a control
    for Part D either: its own v_c-extension sits at a single monomial line (f,u)-weight (-4,-1), off
    the graded-N-Jacobian question addressed here.
  - Morrow P=g^2, Q=g^3: this IS an instance of the Part D common-generator shape with m=g literally
    (any h_D), and J(g^2,g^3)=0 identically, matching Part D exactly. It fails Step 2-3 of TD (F_*w is
    not a valuation of C(P,Q) since J=0 globally, not just at N), so it is not Keller; it realises the
    Part D obstruction rather than escaping it.
  - Danielewski A^2->Y_(l+1) (review-luna): no target (P,Q), void at the s.1 anchor; irrelevant to the
    N-local Jacobian question.
  - Fold cusp W=(z^3+wz,w): JF=3z^2+w is not constant at infinity; fails the Keller premise before any
    N-datum exists.
  - Briancon, RK, C*xC pairs: no A^2 source / no mate, so no twig and no v_N (Step 1 of TD); void here.
  - 3D control (docs/control-normalization.md): no twig, no N vertex; void here.
- FIRST GAP: Part D shows the graded (leading-order) Jacobian vanishes identically for BOTH surviving
  h_N=7 data, and in fact for every h_D at every AM-stuck (a,c)=(2,3) vertex, by the chain-rule argument
  alone (it never used h_N=7, p_N=14, or the specific datum). So a Keller pair realising either datum, if
  it exists, must have its constant Jacobian generated entirely by terms of in_N P, in_N Q strictly below
  the leading weight (-14,-21) — i.e. by a genuine deformation of the common-generator shape, not visible
  at the graded/leading level. Locating the order of that correction (the analogue of the graded C x C*
  control's single (f,u)-monomial extension point, found in bl1 Part B at weight -5 exactly) is OPEN: it
  would require expanding P, Q to the NEXT weight below N and checking the Jacobian of the two-term
  truncation, which this task did not reach (see below).
- NON-CLAIMS: no exclusion of h_N=7, no exclusion of the (N) leaf, no JC2 statement. Part D's vanishing
  is a NECESSARY-condition computation (it rules out the naive graded ansatz), not a proof that no Keller
  pair realises either datum — a subleading correction could in principle still supply a nonzero constant
  Jacobian. The vertex table (Part C) reports the TD strict-inequality bound "w(P^3-lam Q^2) > 3 w(P)" as
  a bound, not an exact value; no edge (interior of [E1,N]) data are computed beyond the vertices, since
  TD's Step 1-3 (already AUTHOR-PROOF, not re-derived here) already show no edge point can have delta=0.

## 1. Setup and the h_N=7 target
NQ(ii): max(p_N,q_N)>=19. With (p_N,q_N)=h_N(2,3) (TD(iii)), h_N=6 gives max=18<19 (excluded);
h_N=7 gives max=21>=19, the smallest admissible value: (p_N,q_N)=(14,21).

## 2. Part A/A2: the two independent pole computations (checkpoint)
Recursion (from bl1 s.1, reused): p_2=2+z1, p_3=2p_2-2+z2, p_N=4p_3-p_2+z3, with z=2m, z'=3m
(m=(m1,m2,m3) in N^3, TD(iii)). Setting p_N=14 gives, after substitution,
  p_N = 6 + 14 m1 + 8 m2 + 2 m3 = 14  <=>  7 m1 + 4 m2 + m3 = 4.
The SAME substitution into the q-recursion (q_N=9+21m1+12m2+3m3=21) gives the identical constraint
7m1+4m2+m3=4 -- confirmed by direct brute-force scan of m in {0..5}^3 (check_hn7.py Part A), not
assumed: this is the internal p/q-recursion cross-check baked into TD(iii)'s z=2m/z'=3m ansatz.
Independently, check_hn7.py Part A2 sets up the three intersection equations (D.E_i)=0 for i=1,2,3
(self-intersections -1,-2,-4, boundary Mbar-value 0) as a linear system in (p2,p3,pN) over (z1,z2,z3)
and solves it by sympy's linear solver (matrix inversion route, not the recursion route): the solution
p2=z1+2, p3=2z1+z2+2, pN=7z1+4z2+z3+6 agrees termwise with the recursion. Both routes, run
independently in the script, exit 0.
Brute-force enumeration over m1,m2,m3 in {0,...,5} finds EXACTLY two solutions:
  **Datum A: m=(0,0,4)**, i.e. z=(0,0,8), z'=(0,0,12): (p1,p2,p3,pN)=(2,2,2,14), (q1,q2,q3,qN)=(3,3,3,21).
  **Datum B: m=(0,1,0)**, i.e. z=(0,2,0), z'=(0,3,0): (p1,p2,p3,pN)=(2,2,4,14), (q1,q2,q3,qN)=(3,3,6,21).
No solution has m1>=1 (7m1<=4 forces m1=0). This is the complete list at h_N=7 (search range {0..5}^3
comfortably covers the constraint's bounded solutions, since 4m2<=4 and m3<=4 already bound the search).
**FIRST CHECKPOINT MET**: both pole computations agree, exit 0 (check_hn7.log).

## 3. Part B: a-values, re-derived independently
Re-run adjunction from a(Mbar)=3 (cr1's (T), reused as an input per the task's READ list) without
importing cr1's script: a(E1)=a(Mbar)-1=2 (the twig's own boundary-valence-2 identity, as stated in
bl1 s.1), then a(E_{i+1})=k_i a(E_i)-a(E_{i-1}) for k=(1,2,4) at E2,E3,N. Result: (a_E1,a_E2,a_E3,a_N)
=(2,-1,-4,-15), matching cr1 exactly (independent re-derivation, not a copy).

## 4. Part C: vertex table for both data
delta(D):=a(D)-w(P)-w(D)=a_D+p_D+q_D (w(P)=-p_D, w(Q)=-q_D). TD bound: w(P^3-lam Q^2) > 3w(P)=-3p_D.

Datum A (m=(0,0,4)):
| D  | p_D | q_D | a_D | delta_D | TD bound on w(P^3-lam Q^2) |
|----|-----|-----|-----|---------|------------------------------|
| E1 | 2   | 3   | 2   | 7       | > -6  |
| E2 | 2   | 3   | -1  | 4       | > -6  |
| E3 | 2   | 3   | -4  | 1       | > -6  |
| N  | 14  | 21  | -15 | 20      | > -42 |

Datum B (m=(0,1,0)):
| D  | p_D | q_D | a_D | delta_D | TD bound on w(P^3-lam Q^2) |
|----|-----|-----|-----|---------|------------------------------|
| E1 | 2   | 3   | 2   | 7       | > -6  |
| E2 | 2   | 3   | -1  | 4       | > -6  |
| E3 | 4   | 6   | -4  | 6       | > -12 |
| N  | 14  | 21  | -15 | 20      | > -42 |

3p_D=2q_D holds at every vertex for both data (checked), confirming the (2:3) ratio built into z=2m,
z'=3m propagates correctly through the recursion. No vertex has delta=0 (the unique delta=0 vertex
found by bl1's full TD scan was N at z=0 with (p_N,q_N)=(6,9), already excluded by NQ(ii); this datum's
(14,21) is a different point of the same ratio-2:3 line, also not on v_c, consistent with TD(i)).

## 5. Part D: the graded Jacobian test
TD(iii) already forces in_N P=c m^2, in_N Q=c' m^3 for a COMMON m (any h_N, via unique factorization of
in_N P^3=lambda in_N Q^2 in the N-graded ring, a UFD). Testing whether J(in_N P,in_N Q) can be a nonzero
constant "in the graded ring": for ANY function m(f,u), d(c m^2)=2cm dm and d(c' m^3)=3c'm^2 dm are both
proportional to the SAME 1-form dm, so their wedge is 0. Sympy confirms this abstractly (treating m_f,
m_u as free symbols standing for partial derivatives of an arbitrary m) and concretely for the explicit
smallest nonnegative-exponent weight-(-7) generator of v_N=(4,-19), namely m=f^3 u (4*3-19*1=-7, so
m^2, m^3 land exactly at v_N-weight -14, -21 = -(p_N,q_N)): in_N P=c f^6 u^2, in_N Q=c' f^9 u^3, and
J(in_N P, in_N Q)=0 by direct computation (the exponent vectors (6,2) and (9,3) are proportional, 1.5x).
The constraint c^3=lambda c'^2 is recovered independently from in_N(P^3-lambda Q^2) cancelling at the
top weight (6*3=18=2*9), so lambda=c^3/c'^2 as required by TD(iii).
**Conclusion**: the graded/leading-order Jacobian test FAILS to produce a nonzero constant for h_N=7
(both data), and this failure is structural (holds for every m, every h_N with the (2,3)-proportional
shape), not a numeric accident of h_N=7. Any Keller realisation of either datum needs its Jacobian
constant supplied by the first NON-leading term of P, Q at N -- i.e. by a genuine perturbation of the
common-generator ansatz. This is the same phenomenon flagged qualitatively in bl1's FIRST GAP
("the residual is exactly the (2:3)-proportional, Morrow-shaped N-data"): Part D makes precise WHY that
shape is an obstruction (chain rule), for the first off-chart instance.

## 6. What this hands to the consumer (bl2-r8c-b1-target-keyroot-descent)
Two level-2 data (A, B above) with full (p_D,q_D,a_D,delta_D) tables and TD bounds; the graded-Jacobian
no-go at N, which the consumer's key-root descent must route around by tracking the first sub-leading
term (order p_N-1 or below) rather than the leading form alone.
