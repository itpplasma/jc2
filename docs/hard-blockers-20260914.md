# Hard blockers toward JC2, controller assessment of 14 September 2026 (03:10)

Companion to `PLAN.md` sections 1 to 3. States, for every blocker on the
corner-machine route R1 to R6, what is proved, what the expected mechanism
is, what was tried, and an honest estimate of whether it can be closed with
the present methods. Evidence classes as in `AGENTS.md`. JC2 is OPEN.

## 0. Where the route stands

- R1 front end, R2 GGV starting corner, R3 adapted chart and R6 coverage at
  d=4 are PROVED HERE (audited; R6 conditional on universal d=4 emptiness,
  with the Makar-Limanov active-gcd input quoted).
- R4 root-projection normal form: PROVED HERE (audited) for every m.
- R5 residual emptiness at d=4: m=2, every odd n, PROVED HERE (audited,
  14 September); (3,4) and (3,5) PROVED HERE (audited 04:30, conditional on
  the descended form, the high-row normal form and the P11 numerator
  system); the uniform endgame under r-collapse for every n coprime to 3
  at m=3 and the all-m integrability and triple root PROVED HERE
  (audited); the controller's independent reduction
  (`s-coordinate-reduction.md`) agrees and its msolve computations find the
  collapsed (3,4) and (3,5) systems empty.
- First milestone B>20 = R5 for ALL coprime (m,n) at d=4 plus R6. It is
  blocked by H2 alone.

## 1. H2, residual emptiness for every m at d=4 (blocks B>20)

Statement. For every coprime (m,n), n>m>=2, the finite d=4 literal-chart
system (F,G in C[r,w], degrees 4m, 4n, top forms H^m, H^n with
H=r(r-lambda w)^3, descent, J(F,G)=-kappa w) has no solution with kappa!=0.

Structure now understood (both agents independently): (i) r-collapse,
deg_r F=m in the shifted chart w_old=w+r; (ii) the endgame, which under
(i) is the s-coordinate reduction: G is a polynomial in s=Mr+T_0 over
C(w), the residual system is exactly m-1 first-order equations in w, the
row 1 forces M=-(w-alpha)^3 by residues, and a pole-order cascade at the
triple root ends in kappa=0.

- (ii) is PROVED HERE for m=2 and for m=3 (uniform in n, audited), with
  the all-m integrability and triple root PROVED HERE (audited). For
  general m the cascade should be the same: at leading order the
  completion ties the D_j to powers of phi=F_{m-1}/(mM^{m-1}) (at m=3 the
  local polynomial is the cusp (s-phi)^2(s+2phi)), the tied tail
  coefficients are hypergeometric-type numbers that are nonzero in every
  case checked, and the no-gap Wronskian lemma finishes. I rate (ii) as
  closable with the present methods; the remaining work is a careful
  general-m write-up plus review.
- (i) is the hard half. Proved for m=2 by Lemma S (faces are squares) at
  twelve weights and Lemma T at (3,2), (2,1), (3,1); proved for m=3 at
  n=4,5 (audited) by a 21-weight table with a two-digit principal-pole
  lemma. The
  route for all n and all m is visible: the face cuts are n-independent
  (gcd(m,n)=1 forces the face of F to be an m-th power, and beyond the
  digit budgets the top-weight coefficient of J(F,G) is a nonzero multiple
  of a square of one coefficient, e.g. -44 v11^2 at weight (6,5) for
  (3,4)); at the three Lemma-T weights the leading cubic of the
  approximate root is -v^3+e, -v^3+bv, -v^3+f for EVERY m, because A's
  shape is fixed by descent, and the principal-pole lemma reduces, at each
  root of the squarefree cubic, to the no-gap lemma for the local
  polynomial z^m + b_2 z^{m-2} + ... + b_m built from the digits' values;
  its conclusion (all digit values vanish at all three roots, impossible
  for digit faces of degree below three) is m-independent. What is NOT
  done: the weight bookkeeping that identifies, for m digits and general
  n, which tail terms dominate at each weight and shows no cancellation
  across weights (the "divide by the complete A" issue). This is finite
  combinatorics, not new theory. I rate H2(i) for all m as closable, but
  not in this session; it is the first thing to do next, starting with
  m=3 for all n (T10 supplies the data) and then m=4.
- Dead ends recorded: SymPy Groebner on the 84-equation (3,4) system
  (hours, no result); factor branch-and-reduce (15 open leaves); msolve on
  the same system needs more than 90 minutes and 45 GB even mod p; the
  square-root-normal-form shape "W constant and E_1=0" (half wrong). None
  of these is needed anymore: the collapsed systems are tiny.

## 2. H3, the residual theorem for every alpha=1 corner

Statement. Replace H=r(r-lambda w)^3 by the corner data of any GGV starting
corner with alpha=1 (face multiplicity pattern, weights, descent) and prove
R5 for that family.

Assessment. The mechanism is corner-independent: after the shift the top
form is r^a w^b (a monomial), the s-coordinate reduction goes through with
M of degree a+b in the transverse variable and G a polynomial in s over
C(w); the m-1 (or a-1) residual equations carry the same residue
obstruction at the roots of M and the same pole-order cascade. What
changes per corner is the collapse table: the digits' budgets and the
Lemma-T weights, which depend on the polygon. So H3 is H2 repeated for
each corner family with a different table, plus one uniform statement
about the residue step. GGV's corner list for a given B is finite, but B
is unbounded, so the families are infinitely many; H3 must therefore be
proved uniformly in the corner data, not corner by corner. That uniform
statement does not exist yet, and I do not see it from the present
material. This is the central research gap after B>20.

## 3. H4, descent in every adapted chart

At d=4 descent is the audited integrality theorem (g=1) and the Type I pole
exclusion (g=2). For the thirteen Delta=3 types with alpha=1 it is the
mechanical T3. For the uniform statement of H3 one needs descent as a
support condition in the toric chart (the image of C[x,y] is a semigroup
algebra); that is the right formulation and is elementary once the chart
is fixed. Closable; mechanical per chart, uniform version needs H3's
formulation.

## 4. H5, the charts with alpha>1 (Laurent)

Facts. The cyclic cover and the toric chart are Laurent (ord_w F=-3p/2,
d-independent); the first live (3,5) corner is d=6, A_0=(18,30),
R=x^3(xy^2-lambda)^15 (the d=4 corner is excluded by GGV's own
weight-(2,-1) transfer); nothing has been computed at d=6.

Expected mechanism. In the symplectic chart u=xy^2, v=1/y (J_{u,v}=-kappa
constant, original polynomiality is the support condition i>=0, j<=2i on
u^i v^j) the s-coordinate reduction applies verbatim with the top u-row a
power of a Laurent polynomial M(v): G is a polynomial in s over C(v), the
residual system is m-1 equations, the residues at the roots of M force the
same triple-root type degeneration, and the new ingredient is the polar
end v=0, where poles are allowed and the GGV polar face is prescribed. So
H5 = (i) u-collapse in the Laurent chart, (ii) the m-1 equations with a
two-ended pole analysis. Nothing is proved. The finite (2,3) system at
d=6 (original degrees (96,144)) is T4(a). I see no shortcut: the wall is
that the first live case is large and no structural statement is known
until (i) is attempted there. Chance: unknown; it is the same problem as
H2 in a Laurent ring, so if H2(i) is understood uniformly, H5(i) should
follow the same path.

## 5. H6, coverage per chart family

The bridge lemma's argument (GGV degree-gcd-minimal representative, the
polygon supplies every chart input, descent minimality-free) is a template
that needs, per family, the GGV corner data at the level of Corollary
7.13. GGV prove such data only for B=16 (and the list of Remark 7.14 is
unproved). So beyond B=16 the corner data themselves must be proved from
GGV's Theorem 7.6 to 7.11 machinery (T2 extends the tables to coordinate
sum 40, each row with a certificate). Coverage for ALL B needs the uniform
corner theory, which is again H3's gap. Closable per family; the uniform
version is the same research gap.

## 6. What I see no chance of solving with the present methods

- A uniform-in-B theorem (H3+H5+H6 as one toric-Laurent corner theorem).
  Everything proved so far is per corner; JC2 needs all corners at once.
  The mechanism (m-th power faces, collapse, residues at the roots of M,
  pole cascade) is a candidate for that theorem, but no statement uniform
  in the corner data has been formulated, and formulating it is the next
  genuinely hard step after B>20.
- Anything by brute-force elimination on the full chart systems: the
  collapsed systems are the right objects; the full systems are not.

## 7. Immediate next actions (in order)

1. Integrate the Opus review of the two m=3 author proofs; promote or
   repair; record.
2. r-collapse at m=3 for all n (T10 data, then the general-n two-digit
   lemma), then m=4: this closes B>20 when combined with the audited
   bridge lemma and the endgame.
3. T4(a): the d=6 Laurent system, then H5(i).
4. Formulate the uniform corner statement for H3/H5/H6.
