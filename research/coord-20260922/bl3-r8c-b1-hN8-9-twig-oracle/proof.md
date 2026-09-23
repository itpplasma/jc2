# Row 8c (b1), twig data at h_N=8,9: both escaping-shape data are infeasible (bl3, independent oracle)

- METHOD: enumerate TD(iii)+NQ twig data m=(m1,m2,m3) satisfying 7m1+4m2+m3=h_N-3 (two independent
  routes: bounded brute force, sympy-based integer scan, and a generating-function coefficient check);
  for each datum test (Q1) constancy on L0={f=0} via the E3 pole bound (NQ Q2), then test whether the
  TD(iii)-forced leading form in_N P=c*m_gen^2 (m_gen homogeneous of weight -h_N on the (4,-19) grading)
  can even satisfy the E3 pole bound v_E3(in_N P)>=-p_3, using two independent derivations of the minimal
  weight-(-h_N) monomial (direct search; closed-form extended-Euclid family).
- RESULT: h_N=7 reproduces the known calibration exactly (2 data; one excluded by (Q1), one survives to
  K7/Lemma L0 scope). At h_N=8 and h_N=9, BOTH twig data are infeasible: the m2=0 datum fails (Q1) as
  before, and the m2=1 datum (the only shape that ever survives (Q1)) now fails already at the E3 leading
  form stage: v_E3(in_N P)=-6 < -p_3=-4, so no leading form exists. Zero escaping data at h=8 and h=9.
- STATUS: EXACT-COMPUTATION-SCOPED. check_part1/2/3 logs, all exit 0, two independent methods agree at
  every step. No review.
- BASE: 6f745727 (origin/main). Only this directory written.
- CELL: FA/08 row 8c, (N) leaf (3,7,4), AM-stuck (b1) NQ/TD contract; h_N=8,9 in the residual left OPEN
  by bl2's K7 (h_N=7 excluded).
- INPUTS: TD(iii) (z=2m, z'=3m, in_N P=c m^2, in_N Q=c' m^3), NQ(i)-(iii) (v_N=(4,-19), v_E3=(1,-5)
  monomial on C[f,u], twig pole recursion p_2=2+z1, p_3=2p_2-2+z2, p_N=4p_3-p_2+z3 and its q-analogue,
  quasi-finiteness (Q1) on L0), K7's Lemma L0 statement (for the window comparison only, not imported as
  code). Read for definitions only, per the independence instruction; no code imported.
- CALIBRATION: h_N=7 data = {(0,0,4) excluded by (Q1), (0,1,0) survives with P const, deg Q=1 on L0} —
  EXACT MATCH to the task's stated calibration, no disagreement to report.
- NON-CLAIMS: this is not a proof of Theorem TD/NQ (imported, unreviewed); it is an independent arithmetic
  oracle for the h_N=8,9 twig-datum enumeration and leading-form feasibility only. It does not itself
  constitute the h_N=8/9 exclusion theorem (that is the parallel Opus author's task); it supplies the
  oracle's cross-check that theorem will need.
- MECHANISM: two filters composed — (Q1)-constancy-on-L0 (from the E3 pole bound forcing deg P(0,u)=
  deg Q(0,u)=0) and E3-feasibility-of-the-leading-form (the minimal weight-(-h_N) monomial on the (4,-19)
  grid, whose v_E3 value is forced by a mod-4 congruence and jumps discontinuously in h_N, so its square's
  v_E3 can undercut the -p_3 pole bound for h_N != 7).
- DEPENDS-ON: bl1 Theorem TD (i)-(iii); bb3 Theorem NQ (i)-(iii); reused as stated inputs, re-derived
  arithmetically here, not re-proved.
- CONTROLS (line where each fails): graded C x C* pair P0=u^2, Q0=u^3+lam*f/u — Q0 has a genuine pole
  at u=0 (verified symbolically, sympy `is_polynomial` False), so (P0,Q0) is not a pair in C[f,u] at all;
  it fails at the s.1 anchor (the twig/monomial-valuation setup requires P,Q in C[f,u]), before any twig
  datum can be formed. This is confirmed here independently of bl1/bl2's citation of the same fact.
  Morrow P=g^2,Q=g^3, Danielewski, fold cusp, Briancon, RK/C*xC, 3D control: not re-examined here (see
  bl1-r8c-b1-valuative-adjacency for their failure lines); out of this task's scope, which is the h_N=8,9
  twig-datum count.
- FIRST GAP: this is an oracle, not a theorem. Turning "0 escaping data at h_N=8,9" into an exclusion
  theorem needs: (a) a proof (not just verification) that (Q1) is a genuine necessary condition (imported
  from NQ, not re-derived here) and (b) a proof that the E3 leading-form infeasibility is airtight, i.e.
  that in_N P really must be the SQUARE of a single homogeneous element (TD(iii)'s UFD argument, imported,
  not re-derived) rather than, say, a non-homogeneous leading form escaping this weight-graded analysis.
  Both are TD/NQ content, already AUTHOR-PROOF per bl1/bb3; this task only re-verifies the arithmetic
  consequence at h_N=8,9.

## 1. Calibration at h_N=7 (Part 1 + Part 2, m1=0 forced since 7*1>4)

Constraint 7m1+4m2+m3=h_N-3=4. Brute force (Method A), sympy scan (Method B), and the generating-function
coefficient of x^4 in 1/((1-x^7)(1-x^4)(1-x)) (Method C) all agree: exactly 2 data, m=(0,0,4) and m=(0,1,0).
This is the EXACT calibration text given in the task ("TD(iii) admits exactly two twig data, m=(0,0,4) and
(0,1,0); NQ(ii) leaves one datum, z=(0,2,0),z'=(0,3,0), P constant, deg Q=1 on L0"). No disagreement.
(0,0,4): p3=2,q3=3, both P,Q forced constant on L0 (5*0=0<=2, 5*0=0<=3, but any d>=1 needs 5d<=p3 which
fails for d=1) -> violates (Q1) -> excluded. (0,1,0): p3=4,q3=6, P constant (d<=0), Q deg<=1, and since
q3=6>=5*1, deg Q=1 is admissible and forced nonzero by (Q1) (b!=0) -> survives to K7's further analysis
(Lemma L0), which the K7 card (not re-derived here) shows excludes it too.

## 2. h_N=8 and h_N=9 (Part 1 + Part 2)

Constraint gives RHS=5 (h=8) and RHS=6 (h=9); again m1=0 forced (7>5,6). Data:
h=8: m=(0,0,5) and m=(0,1,1). h=9: m=(0,0,6) and m=(0,1,2).
For BOTH h, the (m2=0) datum has (p3,q3)=(2,3) -> both P,Q constant on L0 -> (Q1) excludes it, exactly as
at h=7's (0,0,4) (m3 does not affect p3,q3, so this exclusion is m3-independent and h-independent whenever
m1=m2=0).
For BOTH h, the (m2=1) datum has (p3,q3)=(4,6), IDENTICAL to h=7's surviving shape, so it also passes (Q1)
(P const, deg Q=1, b!=0) - here the calibration-matching mechanism alone is NOT enough to exclude, exactly
mirroring h=7's structure. The NEW test (not needed at h=7, since it was automatically satisfied there) is
E3-feasibility of the leading form: in_N P=c*m_gen^2 needs a homogeneous weight-(-h_N) polynomial m_gen on
C[f,u] whose square already respects the E3 pole bound v_E3>=-p_3=-4. The minimal such monomial (verified
by two independent methods: direct bounded search, and the extended-Euclid particular-solution family
i=-5h+19s,j=-h+4s) is f^3u at h=7 (v_E3=-2, squared -4, EXACTLY the bound, the boundary case that let K7's
argument go through with K=0), but jumps to f^17u^4 at h=8 (v_E3=-3, squared -6 < -4: INFEASIBLE) and
f^12u^3 at h=9 (v_E3=-3, squared -6 < -4: INFEASIBLE, and this m is besides a proper power (f^4u)^3, k=3).
Since v_E3 of the family only decreases (gets more negative) along the t=f^19u^4-shift direction, this
minimal term is the best available, so no nonzero in_N P exists at all satisfying the E3 bound: the
(m2=1) datum is infeasible at the leading-form stage for BOTH h=8 and h=9, independent of (and prior to)
any (Q1) or Lemma-L0-style argument.
**Zero escaping data at h_N=8 and h_N=9.**

## 3. Which route reaches which datum (task item 4), and the CONTROL

K7's window (Lemma L0, 19D>5h on D=deg_u R(0,u)=2, no cancellation since dP=0<dQ=1): holds for h<=7 only
(19*2=38 vs 5h: 38>35 at h=7, but 38<=40 at h=8, 38<=45 at h=9 -- verified in check_part3, Part 3b). So
K7's own target-key-root mechanism structurally cannot reach h_N=8 or 9 on this branch: its hypothesis
19D>5h fails there. The exclusion at h=8,9 found here instead comes from a DIFFERENT, earlier obstruction
(E3-feasibility of the leading form itself), so no proper-power rerun or successor key polynomial is
needed for this branch at h=8,9 -- the datum never gets far enough to need them. (h=9's m2=0-analogue base
monomial IS a proper power, (f^4u)^3, but that datum is already excluded by (Q1) before the power question
matters.)
CONTROL: graded C x C* pair P0=u^2, Q0=u^3+lam*f/u. Verified symbolically (sympy) that Q0 is NOT a
polynomial in (f,u) (it has a genuine pole lam*f/u at u=0), even though the formal Jacobian P0_f Q0_u -
P0_u Q0_f = -2*lam matches the cited constant. So this pair is not an element of C[f,u]^2 at all: the
entire (f,u)-affine / monomial-valuation twig setup this oracle depends on (v_N=(4,-19), v_E3=(1,-5),
NQ(i)) never applies, and the control produces NO twig, NO z/z', and hence NO N-datum -- confirming, by an
independent symbolic check, the control-failure line already cited in bl1/bl2's control tables.

## 4. Ten-line summary

h_N=7: 2 data (brute force = sympy scan = GF coeff, all agree); 1 excluded by (Q1), 1 survives to Lemma
L0 scope (matches calibration exactly, no disagreement).
h_N=8: 2 data; BOTH excluded (Q1) and (E3 leading-form infeasibility respectively). 0 escaping.
h_N=9: 2 data; BOTH excluded (Q1) and (E3 leading-form infeasibility, base monomial also a proper power
k=3). 0 escaping.
Escaping data at h=8,9: NONE.
K7's Lemma L0 window (19D>5h) only reaches h<=7 on this branch; h=8,9 are excluded by a different,
earlier E3-feasibility obstruction found here, not by the successor-key-polynomial route.
Control (graded C x C*): Q0 has a genuine pole in u, is not in C[f,u], produces no N-datum -- confirmed
symbolically, independent of bl1/bl2's citation.
Both enumeration methods (brute force / sympy scan / generating function) and both leading-form-monomial
derivations (direct search / extended-Euclid closed form) agree at every h in {7,8,9}, exit 0.
