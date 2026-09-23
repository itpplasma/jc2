# G44 bracket-x homogeneous descent: levels 1-2 only, not decisive

CLAIM: for the row-8c G44 polynomial reduction (deg A=22, deg B=33,
J(A,B)=-kappa x, A_22=F^2, B_33=F^3, F=y^3(y-x)^8), the level-1 correction
space is 22-dimensional (of 55 unknowns), and level 2 imposes 18 nonzero
quadratic obstructions on those 22 parameters that are provably NOT jointly
inconsistent (projective-dimension argument: 18 hypersurfaces in P^21 always
intersect). So this depth-2 computation gives NO exclusion of G44.
STATUS: EXACT-COMPUTATION-SCOPED (two independent engines, sympy + Singular,
agree on levels 1-2; depths 3-4 and the GGHV hypothesis test NOT reached).
BASE: main@cb36594a. CELL: row 8c, G44, d=22, (88,132).
MECHANISM: weighted-Wronskian identity for homogeneous forms via u=x/y.
DEPENDS-ON: research/autonomous-20260923/row8c-g44-polynomial-consumer-low/
proof.md (the A,B reduction itself; not independently re-verified here).
CONTROLS: the F=y (degree-1) analogue is realised exactly and closed at low
depth by A=y^2-2x, B=y^3-3xy, J=6x (checked, sympy) -- the class is not
vacuous. FIRST GAP: depth-2 quadric variety not parametrised; depths 3-4 and
the GGHV22 calibration/hypothesis checks not attempted (time budget).

## 1. Setup: the weighted-Wronskian reduction

For a homogeneous form p of degree m and q of degree n in x,y, write
p = y^m P(u), q = y^n Q(u) with u = x/y. A direct computation gives the
exact identity

    J(p,q) = p_x q_y - p_y q_x = y^{m+n-2} ( n P'(u) Q(u) - m P(u) Q'(u) ).

This reduces the whole two-variable homogeneous-component bookkeeping to
**univariate** polynomial algebra in u, which is what makes an exact
depth-by-depth solve tractable within the time budget. Writing
A = F^2 + sum_{t>=1} A_{22-t}, B = F^3 + sum_{t>=1} B_{33-t}, with
A_{22-t} = y^{22-t} a_t(u) (deg a_t <= 22-t) and B_{33-t} = y^{33-t} b_t(u)
(deg b_t <= 33-t), a_0(u) = (1-u)^16, b_0(u) = (1-u)^24 (this is F^2, F^3
with alpha=1), the condition "component of J(A,B) of total degree 53-k
vanishes" becomes, for each k >= 1 and D=53-k >= 2:

    sum_{t_A+t_B=k} [ (33-t_B) a_{t_A}'(u) b_{t_B}(u) - (22-t_A) a_{t_A}(u) b_{t_B}'(u) ] = 0   (identically in u).

At k=1 only (1,0),(0,1) contribute: LINEAR, HOMOGENEOUS in the new unknowns
a_1 (22 coeffs), b_1 (33 coeffs) -- new unknowns enter linearly, via the
tops, as specified. At k=2 the pair (1,1) also contributes: an
INHOMOGENEOUS linear system in new unknowns a_2,b_2 whose RHS is the
bilinear cross-term in the (22-parameter) level-1 data -- earlier unknowns
enter nonlinearly (quadratically), as specified.

## 2. Depth t=1

Matrix M1 (48 x 55) for [a1_0..a1_21, b1_0..b1_32], target degree-52
component = 0.

  - sympy: `Matrix.rank(M1) = 33`, `nullspace dim = 22`.
  - Singular (`rank(M)` over Q, same 48x55 matrix exported verbatim):
    `33`. **Matches.**

Solution set at depth 1: a 22-dimensional C-linear subspace of the 55-dim
coefficient space of (a_1,b_1); no inconsistency, as expected (the equation
is homogeneous, 0 is always in the solution set, and the two engines agree
the space is exactly 22-dimensional, i.e. strictly larger than the trivial
kernel). No parametrization beyond "any vector in this 22-dim nullspace" was
extracted in closed form (a symbolic basis was computed and stored, but not
written out here for space; see `level1.py`, `level2.py` in this directory).

## 3. Depth t=2

New unknowns a_2 (21 coeffs, deg<=20), b_2 (32 coeffs, deg<=31). Target:
degree-51 component = 0, i.e.

    33 a_2' b_0 - 20 a_2 b_0' + 32 a_1' b_1 - 21 a_1 b_1' + 31 a_0' b_2 - 22 a_0 b_2' = 0,

with a_1,b_1 the (parametrized) depth-1 solution (22 free parameters p_0..p_21).
Move the (a_1,b_1) cross-term to the right: this gives a linear system
M2 x = R2(p) in the 53 new unknowns x=(a_2,b_2), with R2 quadratic in p.

  - M2 is 50 x 53. sympy rank = 32; Singular rank (same matrix, exported
    verbatim) = **32. Matches.**
  - Left nullspace of M2 (obstruction functionals): dimension 18 (sympy
    `M2.T.nullspace()`).
  - Each of the 18 obstruction functionals v_i . R2(p) was expanded exactly
    (sympy): all 18 are **nonzero** quadratic forms in the 22 parameters
    p_0..p_21 (3 of them are short, 2-4 terms; the rest have the generic
    253 = C(22,2)+22 terms of a dense quadratic form in 22 variables).

So depth 2 is NOT unconditionally consistent for every depth-1 solution:
continuation to depth 2 requires the 22 depth-1 parameters to lie on the
projective variety V(Q_1,...,Q_18) subset P^21 cut by these 18 quadrics.

**This variety is provably nonempty.** Over C, intersecting a hypersurface
with any projective variety of dimension >=1 never empties it (this is the
standard fact used for Krull's principal ideal theorem in the projective
setting); starting from P^21 (dim 21) and cutting 18 hypersurfaces one at a
time therefore leaves a nonempty variety of dimension >= 21-18 = 3 at every
step (each intermediate dimension 21,20,...,4 is >=1 before the next cut).
Hence depth 2 imposes a real, nontrivial constraint (the free depth-1 family
drops from a 22-dim linear space to an at-least-4-dimensional affine cone)
but is **not an exclusion**: nonzero solutions with p != 0 continuing to
depth 2 are guaranteed to exist by this dimension count alone, independent
of which specific quadrics arose. (p=0 itself, i.e. A=F^2, B=F^3 exactly, is
also always on the variety, but is the degenerate kappa=0 non-solution and
carries no information either way.)

No attempt was made to exhibit an explicit nonzero point of this variety or
to solve depth 3-4 on it (needs symbolic parametrization of a genuine
quadric variety, not just linear algebra; out of scope for 30 minutes).

## 4. Control and explicit gaps

Control: to rule out a wholesale sign/formula error, the same top-form
pattern with the trivial approximate root F=y (A_top=y^2, B_top=y^3) was
checked against an explicit closed pair A=y^2-2x, B=y^3-3xy, giving
J(A,B)=6x exactly (sympy, verified). This confirms the qualitative pattern
(J prop. to x, tops F^2/F^3) is achievable and terminates at low depth in
the trivial-F case; it is not informative about G44's own depth 3-4 (F has
degree 11 there, not 1).

Gaps, not attempted (time budget): depths t=3,4 of the actual G44 descent
(needs an explicit parametrization of the 18-quadric variety, a materially
larger computation than linear algebra); the SECOND GOAL GGHV22 Thm 5.1
hypothesis test (shear y->y+x, x-degree bound, a1 vanishing) on a genuine
point of the depth-2 locus; the FIRST CHECKPOINT calibration against
GGHV22 Prop 4.2's G33 case (no PDF was read). The task's stated checkpoint
(t=1..4 plus the calibration oracle) is therefore only half reached, and
the decisive question (inconsistency at a finite depth) stays open past
depth 2.

## Card

CLAIM: the G44 (row 8c, d=22, degrees (88,132), J=-kappa x, tops F^2/F^3,
F=y^3(y-x)^8) homogeneous descent is consistent (not excluded) at depths
t=1 and t=2: depth 1 gives a 22-dim linear correction space (of 55
unknowns), depth 2 cuts it, via 18 nonzero quadratic obstructions, to an
at-least-4-dimensional affine variety, proven nonempty by a projective
dimension count, not to the empty set.
STATUS: EXACT-COMPUTATION-SCOPED.
BASE: main@cb36594a.
CELL: row 8c, G44, d=22, degrees (88,132), twig (11,33) reduction.
MECHANISM: weighted-Wronskian identity J(y^mP(u),y^nQ(u)) = y^{m+n-2}(nP'Q-mPQ'),
u=x/y; level-by-level linear/quadratic solve; nonemptiness of successive
hypersurface sections of a positive-dimensional projective variety.
DEPENDS-ON: research/autonomous-20260923/row8c-g44-polynomial-consumer-low/
proof.md (the reduction to A,B; not re-derived or re-reviewed here).
CONTROLS: F=y toy case realised exactly (A=y^2-2x, B=y^3-3xy, J=6x, sympy);
fails to be informative about F=y^3(y-x)^8 depth 3-4 (not run).
FIRST GAP: depth 3 (t=3) of the actual G44 descent was not computed; the
depth-2 solution variety was not parametrized explicitly; the GGHV22
calibration case and the SECOND GOAL hypothesis test were not attempted.
NON-CLAIMS: this is NOT an exclusion of G44 (no inconsistency was found at
any finite depth actually reached); it is NOT a verification of the GGHV22
Thm 5.1 hypotheses; the underlying A,B reduction itself is taken as given,
not re-reviewed.
