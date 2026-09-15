# R7: the uniform length-43 current section, including all graded Betti numbers

**AUTHOR PROOF, independent review pending.** Every theorem below holds
for EVERY integer d>=16 and BOTH leading roots, including rational split
components. All invariants are those of the FIVE-VARIABLE SECTION, not
of the full A_d. No full finite-colength or B16 claim is made.

Intended branch: `worker/r7-resj-hilbert-betti-gpt-6-astra-pro-20260915`.
Companion theorem: `r7-resj-euler-current-structure-gpt-6-astra-pro-20260915.md`.
No existing repository note, checker, PLAN, graph, main or max is edited.
Local commits are delivery checkpoints only; no GitHub write action was
exposed in this session, and no remote push is asserted.

    TERMINAL CLAIM: structural explanation of full finite colength.
    ESTABLISHED: companion Theorem 1, the exact Euler-current ideal.
    FIRST GAP: non-origin support in the omitted low-coordinate base.
    FALSIFIER: a vanishing certified minor at either root, incorrect
      generic rank, false staircase, or failed original-square oracle.
    FORBIDDEN: infer Betti numbers from Hilbert numerator alone;
      infer actual powers from initial monomials; section = full A_d.
    CHECK: check_r7_resj_current_five.py (separate bounded modes),
      check_r7_resj_euler_current.py (independent defining-equation oracle).

## 1. Exact algebra and complete Hilbert series

Put

    C=C_(d,5)=A_d/(q_1,...,q_(d-6)),
    U=u_0+u_2*y^2+u_3*y^3+u_4*y^4+u_5*y^5,
    V=(D-kappa)^(-1)(D-2nu)(U^2)/2,
    C=K[u_0,u_2,u_3,u_4,u_5]/(u_0^2,F_4,...,F_15),
    F_e=[y^e](UV), kappa=2w-2d, nu=5d-4w+3, w^2=3d.

The diagonal change from the original x_i=q_(d-i), c to these variables
is in the companion note. Natural weight is d-i; ordinary degree is
one; defect is i. This presentation is EXACT even at the colliding
first case d=16, not just when its cubic and quartic blocks are disjoint.

**Theorem 1.** C has ordinary Hilbert function (1,5,14,18,5), length 43,
and the following complete bigraded Hilbert table. Each entry e(n)
means dimension n in (ordinary degree k, defect e); omitted n means 1.

    k=0: 0
    k=1: 0,2,3,4,5
    k=2: 2,3,4(2),5(2),6(2),7(2),8(2),9,10
    k=3: 6(2),7(2),8(3),9(3),10(3),11(2),12(2),13
    k=4: 11,12(2),13,14
    k>=5: none.

Replace each entry e(n) in row k by n*t^(kd-e) and sum: this is the
COMPLETE naturally weighted Hilbert series. Its top weight is 4d-11.
This prescription automatically adds coincident weights at a fixed d.

Its full socle has dimension one at (3,6), and all five top-degree
classes at (4,11),(4,12),(4,12),(4,13),(4,14). Hence

    H_Soc(t)=t^(3d-6)+t^(4d-11)+2t^(4d-12)
                                      +t^(4d-13)+t^(4d-14).

The type is 6. C is neither level nor Gorenstein, either in ordinary
or in natural grading. It has dimension/depth zero and is Cohen-Macaulay.
Its ideal has thirteen minimal generators (one quadratic and twelve
cubics), height five, and is neither CI nor ACI. A regular sequence
CONTAINED in the ideal is not ruled out.

## 2. Complete minimal graded Betti numbers

**Theorem 2.** Over S=K[u_0,u_2,u_3,u_4,u_5], the ordinary-graded free
modules in a minimal resolution are

    F0=S,
    F1=S(-2) + S(-3)^12,
    F2=S(-4)^10 + S(-5)^40,
    F3=S(-5) + S(-6)^65,
    F4=S(-7)^26 + S(-8)^8,
    F5=S(-8) + S(-9)^5.

The total Betti numbers are (1,13,50,66,34,6); projective dimension 5.
These specify the free modules and shifts, NOT explicit polynomial
matrices for the minimal differentials.

Here is the full refinement to natural shifts. An entry e(n) in a
row (i,k) means S(-(kd-e))^n in F_i.

    (0,0): 0
    (1,2): 0
    (1,3): 4,5,6,7,8,9,10,11,12,13,14,15
    (2,4): 4,5,6,7(2),8,9,17,18,19
    (2,5): 10,11(2),12(3),13(5),14(5),15(6),16(4),17(4),
             18(4),19(3),20(2),21
    (3,5): 7
    (3,6): 11,12(2),13(4),14(4),15(7),16(6),17(8),18(8),
             19(6),20(5),21(4),22(4),23(3),24(2),25
    (4,7): 15(2),16(2),17(3),18(3),19(2),20(4),21(2),
             22(3),23,24,25,26,27
    (4,8): 21,22,23(2),24,25,26,28
    (5,8): 20
    (5,9): 25,26(2),27,28.

This distinguishes the two gradings rather than calling an ordinary
shift collision a naturally weighted collision. At the first allowed
case d=16 there IS a genuine natural collision:

    beta_(3,85)=1,       beta_(4,85)=1,
    85=6*16-11=7*16-27.

Thus a uniform no-common-natural-shift assertion is refuted. In ordinary
grading, shifts 5 and 8 overlap for all d. The true ranks are NOT obtained
by allocating signs in the Hilbert numerator.

## 3. Proof by small rational-function rank certificates

Every matrix is constructed over Q(w), with d=w^2/3, directly from the
coefficient rule

    V_e = (e-2nu)/(2(e-kappa)) * [y^e]U^2.

After removing u_0^2 multiples, each F_e is a single nonzero cubic in
its defect block. The twelve rows F_4,...,F_15 are minimal because
they occupy distinct defects and none vanishes. Their pure coefficient
units are also covered by the minors below.

At ordinary degree k and defect e, enumerate ALL monomial multiples
of these original cubics. Exact matrix elimination over Q(w) proves
the generic rank upper bound: larger minors vanish as rational-function
identities. Independently choose a square minor by exact rational
elimination at w=9, then compute that determinant over Q(w). Every
nonconstant irreducible numerator and denominator factor f has the
following certificate:

    f(z+6) and f(-z-6) have nonzero constant coefficients,
    and all their nonzero coefficients have one sign.

The checker verifies these finite polynomial identities exactly.
Consequently the selected minors never vanish on EITHER |w|>=6 ray,
which contains both roots for every d>=16. No modular arithmetic or
modular rank deficiency enters this proof. Numerical selection at w=9
is only a way to choose coordinates; the determinant is thereafter
proved nonzero uniformly.

There are fifteen degree-four defect blocks and eighteen degree-five
blocks. The former give the five-dimensional last row of the table;
the latter are all full rank. Since the ideal is ordinary-homogeneous,
zero in ordinary degree five proves zero in every higher degree.
The row-space construction supplies exact quotient monomial bases and
all multiplication matrices, not just the dimensions.

The stacked variable multiplications have zero kernel in degree two,
and a one-dimensional kernel in degree three, only at defect six.
There is no socle in degrees zero or one: below degree three the only
relation is u_0^2, and another variable has a nonzero product with each
nonzero linear class. Degree four is wholly socle. The same generic-rank
plus signed-minor argument proves all these assertions at every root.

For Betti numbers use the actual weighted Koszul complex. It splits
by ordinary degree and defect, so its matrices are small. The nontrivial
middle differential total ranks, with exact certificates in EACH block,
are

    ordinary total T     differential i     rank d_i
            5                  3                115
            5                  4                 24
            6                  3                 50
            6                  4                 65
            7                  4                 50.

Lower d_3,d_4 matrices involve only the quotient by u_0^2 and are ranked
directly; all are retained. Rank d_1 follows from H_0=K, rank d_2 from
the independently established minimal generators H_1=I/mI, and rank
d_5 from the independently computed socle. These identities are used
per defect, not only after summing. Finally

    beta_(i,T,e)=dim C_(i,T,e)-rank d_i-rank d_(i+1).

The checker verifies BOTH the ordinary and the bigraded Euler numerator,
and the socle/top-Tor identity. These are independent consistency tests,
not substitutes for the middle differential ranks.

## 4. Multiplication, all powers, and annihilator dimensions

**Theorem 3.** The total ranks of multiplication by each variable power
are as follows. All subsequent powers have rank zero.

    variable    rank(z) rank(z^2) rank(z^3) rank(z^4)  dim Ann(z)  index
       u5          22       7         0         0          21       3
       u4          24      11         3         0          19       4
       u3          24      11         5         1          19       5
       u2          23      10         2         0          20       4
       u0          17       0         0         0          26       2.

The certificates retain EVERY graded source, defect, power, rank and
nonzero minor; in each graded piece, subtract the rank from its source
Hilbert value to obtain the entire graded annihilator function.
They specify annihilator dimensions, not minimal ideal generators.
The exact Jordan partitions, independently checked from second rank
differences, are

    u5: 3^7 2^8 1^6;       u4: 4^3 3^5 2^5 1^6;
    u3: 5^1 4^3 3^2 2^7 1^6;
    u2: 4^2 3^6 2^5 1^7;  u0: 2^17 1^9.

The original x_i and c differ by field units and have the same ranks.
The miner's b is identically zero in this section. Its multiplication
map is zero; this does NOT say b vanishes in the full A_d.

The companion theorem gives U(s)^4=0 for every scalar s. Yet u3^4 is
nonzero here, with rank one. Thus the evaluation curve of fourth-power
nilpotent linear forms does NOT imply fourth-power nilpotence of every
linear form. This is a concrete obstruction to an overly strong
power-ideal interpretation of the current theorem.

## 5. Exact initial ideal and relative module consequence

For degree reverse lexicographic order with variable priority
u0>u2>u3>u4>u5, the exact initial ideal has twenty minimal generators:
one quadratic, twelve cubics and seven quartics. All exponent vectors
are in the retained `r7-current-five-assemble.json`, ordered as
(u5,u4,u3,u2,u0). It contains u0^2 and u2^3,u3^3,u4^3,u5^3.

Proof/certificate: in each homogeneous defect block, echelon pivot
monomials are exactly its possible leading monomials. The uniform
signed pivot minors make this statement valid at both roots. Collect
the pivots through ordinary degree five and remove monomial multiples.
The independent staircase count in the finite box
0<=exp(u2),...,exp(u5)<=2, 0<=exp(u0)<=1 gives exactly the displayed
bigraded Hilbert function. Degree-five vanishing proves no later
minimal leading generator was omitted. No Buchberger computation over
Q is used. In particular u3^3 is INITIAL-ideal membership; it is not
actual u3^3=0 (the actual nilpotence index is five).

Consequently the full A_d, for d>=16, is minimally generated by the
43 standard-monomial lifts as a module over K[q_1,...,q_(d-6)]. This
uses positive natural-weight induction and reduction modulo that base's
homogeneous maximal ideal, not freeness or a support theorem.

## 6. Reproduction, controls, and first gap

Run the following SEPARATE bounded invocations, from this notes directory:

    python3 check_r7_resj_euler_current.py
    python3 check_r7_resj_current_five.py --mode hilbert --out-directory current-five-certificates
    python3 check_r7_resj_current_five.py --mode socle --out-directory current-five-certificates
    python3 check_r7_resj_current_five.py --mode koszul5 --out-directory current-five-certificates
    python3 check_r7_resj_current_five.py --mode koszul6 --out-directory current-five-certificates
    python3 check_r7_resj_current_five.py --mode koszul7 --out-directory current-five-certificates
    python3 check_r7_resj_current_five.py --mode maps --out-directory current-five-certificates
    python3 check_r7_resj_current_five.py --mode assemble --out-directory current-five-certificates

Each invocation has a 55-second alarm. A combined outer-shell batch was
terminated before the last mode finished; that produced no certificate.
The last mode was rerun alone to completion before assembly. Earlier
rational-field coercion bugs were repaired and the independent original-
square suite was rerun. All retained results are from completed runs.

The failed quartic-vanishing prediction is now refuted in characteristic
zero uniformly, rather than by modular evidence only. The guessed
length-175 h7 pattern remains a modular failure, not a theorem here.
No Hilbert table is extrapolated to the full A_d. The full d7 b^3
failure is explicitly retained; no fixed b-power statement is proposed.
No inherited coverage, descent, source-root or Keller-sheet hypotheses
are changed. This is not a new claimed proof of JC2.

**First gap.** The exact current algebra gives 43 generators over a
smaller low-coordinate base than the earlier ten-generator section,
but does not determine that module's annihilator support. The full
A_d has higher ordinary-degree A coefficients missing from (3) of
the companion theorem. A proof controlling those terms, or an independent
full support theorem, is still required. All section claims above are
complete at AUTHOR PROOF scope; independent review and the repository
integration gate remain pending.
