# Literature verdict: the gradient route is Oka 1983, and its producer was answered in 1985

10 September 2026. Controller integration of the literature lane
(research/counterexample-target-20260910/literature/report.md, ~1030 lines).
This RETIRES the proposal made earlier today. Sources and access status are as
the lane recorded them.

## 1. The route is 43 years old and its key question is already answered

Q1, structure of critical-point-free f in C[x,y]: DUPLICATED, and no
classification exists. Le-Weber, *A geometrical approach to the Jacobian
conjecture for n=2*, Kodai Math. J. 17 (1994) 374-381, read in full, makes "f
has no critical point" the STANDING HYPOTHESIS of the whole plane programme.
Suzuki's formula rank H_1 = mu+lambda quantifies it (Durfee, alg-geom/9702019).
The rational case is closed by Neumann-Norbury, Bull. Austral. Math. Soc. 58
(1998) 501-503, Theorem 2. Artal Bartolo, Cassou-Nogues and Luengo, Cours Inst.
Fourier S24 (1993) 11-23, read in full, construct INFINITE families in degrees
10, 16 and 6n+4, refute Vistoli's conjecture, and state that the set is hard to
describe. There is no Newton-polygon classification.

Q2, the gradient as a support constraint: DUPLICATED. M. Oka, *On the boundary
obstructions to the Jacobian problem*, Kodai Math. J. 6 (1983) 419-433, read in
full. Remark (6.4) on p. 431 IS the critical-point filter. Corollary (6.2) on
p. 430 IS a support constraint, and the lane reports it kills BOTH branches of
interior-collapse.md Section 5 outright. Section 1 of that paper already
observes that the boundary data leaves the interior free, which is the same
conclusion the two boundary lanes reached here independently today. Worst of
all, the paper's CLOSING QUESTION on p. 432 is verbatim the PROPOSED PRODUCER
of critical-point-filter.md Section 4, and Briancon (1985) answered it
AFFIRMATIVELY: such polynomials exist. The lane verified explicitly that
Briancon's polynomial and two Artal Bartolo-Cassou-Nogues-Luengo polynomials
satisfy EVERY support condition of interior-collapse.md Section 1 — rectangle,
unit corner, both pure extreme rows, signed strip — with (P_x,P_y) the unit
ideal, at alpha*p=4, in sectors (2,3,2) and (1,3,4).

CONSEQUENCE. The gradient route is retired. It is not new, its central question
was settled against the direction this repository hoped for, and explicit
witnesses satisfy the full sector shape. The only caveat is that all known
witnesses have p in {2,4}, which the arithmetic filters exclude, so they do not
by themselves decide the (72,108) sector.

Q3, the statement that (y+x^a F(y))^p+x with deg F>=2 always has a critical
point: PLAUSIBLY NEW as a statement, with Oka Remark (6.4) the nearest prior
art — same shape, monomial inner object, opposite conclusion. The Artal
Bartolo-Cassou-Nogues-Luengo splice-diagram and Suzuki mu-computation already
decide such families, so it is at best a small independent rederivation.

## 2. Corrections to this repository, from the same lane

- PLAN.md's "(72,108) sector" is slightly STRONGER than its source. Guccione,
  Guccione, Horruitiner and Valqui, arXiv:2204.14178, Theorem 2.1, leaves one
  CONFIGURATION at (72,108) with maximum below 125, not the degree pair as
  such. TARGET.md must be re-read against this.
- Moskowicz Theorems 2.6 and 2.7 are faithfully rendered here, but Section 4 of
  that paper repeats a claim related to one WITHDRAWN elsewhere: the gcd 16->25
  claim of arXiv:1708.09367v1 was withdrawn in v2. Any use of Moskowicz Section 4
  must be quarantined. The constraints this controller used to derive (72,108)
  came from Theorems 2.6/2.7, not Section 4, but that must be stated explicitly
  rather than assumed.
- Heitmann and Moh were NOT accessed. Moh's degree-100 proof is on record as
  incomplete for several cases, so the "degree >= 100" heritage is weaker than
  this repository has been treating it.
- There is no Heitmann paper titled "Newton polygons of Jacobian pairs"; that
  is Jeffrey Lang, J. Pure Appl. Algebra 72 and 74 (1991). notes/literature.md
  and any note repeating that attribution must be fixed.
- A nowhere-vanishing gradient does NOT force Res_y(P_x,P_y) to be constant.
  Briancon's polynomial has resultant 36x^22 with the unit ideal. This
  controller had already caught the resultant test failing by degeneration at
  x=0; the correct reason is this one.
- Real-case prior art must be cited where relevant: Gwozdziewicz
  arXiv:1505.04967 Corollary 1, and Braun, Fernandes, Gwozdziewicz and
  Orefice-Okamoto arXiv:2605.12302 Corollary 2.8.

## 3. Assessment

Three separate things this controller proposed today as new turn out to be
recorded in a 1983 paper: the filter, the support constraint, and the
observation that the boundary leaves the interior free. The proposed producer
is that paper's closing question, resolved in the unhelpful direction two years
later. This is the clearest demonstration in the session of why the literature
check belongs BEFORE the derivation, not after it: the work of the last several
hours would have been redirected by reading one 1983 paper.

The Newton-polygon trichotomy of newton-trichotomy.md is not thereby refuted,
but it must now be re-audited against Oka Corollary (6.2), which the lane
reports is stronger than the trichotomy's cases (1) and (2), and against the
Briancon and ACL witnesses.
