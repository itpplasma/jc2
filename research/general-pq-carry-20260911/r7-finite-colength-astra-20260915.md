# R7-1: false d=3 origin-only target; a three-row certificate at d=4

**AUTHOR PROOF**, unreviewed, of the counterexample, the complete d=3
zero-locus calculation, and the fixed-d=4 three-row regular sequence below.
The literal R7-1 terminal claim is **REFUTED**, not proved. This does NOT
refute (Res_j), (C_d), B16 or JC2. The stronger origin-only assertion for
every d >= 4 remains **OPEN** here.

Branch: `worker/r7-finite-colength-astra-20260915`.
Initial base: `97193c23f83783e4d8905b27a8456b67fd128b71`.
Reconciled main at checkpoint 2: `ecf2aa06272226f14f6a73a983c074ea07058f12`.
Only this note and its new checker are worker-owned; no dashboard is edited.

    TERMINAL CLAIM: R7-1 literally asks V(I_d) = {0} for all d >= 3,
      at both roots, for the exact miner's presentation.
    ESTABLISHED: miner sections 1-3 and 8 and review r53;
      dictionary (9),(11); T9 module-membership sections 2-4;
      Route A Theorem 2 and Controls; uniform-fable torus grading;
      docs/b16-proof/b16-proof.md sections 1 and 4.
    FIRST GAP: the proposed replacement of b = 0 by all variables = 0
      is false at (d,x) = (3,1/5), not merely unproved there.
    FALSIFIER: the original-square error or an initial condition nonzero
      on the explicit family; a zero prescribed minor in section 4.
    FORBIDDEN INFERENCES: finite colength at d >= 4 as a statement at d=3;
      b=0 as q_i=c=0; deleting a coordinate-zero stratum; fixed exponents;
      modular rank deficiency as a characteristic-zero upper rank bound.
    CHECK: check_r7_finite_colength_astra.py; no repository imports;
      original-square solves; all rows and both mu3 strata; 58-second cap.

## 1. An actual counterexample, not a failed certificate

Use the dictionary's corrected square equation, with c = mu3, b = mu2:

    6(A-q^2/4+cq/4-by/6)^2
      = 4yAA' + 6(cq/4-by/6)^2 - byq^2 + 3mu1 y^2q - 6mu0 y^3.   (1)

At d=3 the c4 roots are x=1/5 and x=2/5. The miner's root map gives
lambda=-1/4 and lambda=1/12, respectively. Take the FIRST root and put

    q = y^3+c,        A = -(y^3+c)^2/4,
    b = mu1 = mu0 = 0,        c arbitrary in C.                    (2)

**Proposition 1.** Every member of (2) satisfies (1) and every required
initial condition. Hence (q1,c)=(0,c) belongs to V(I_3) for every c.

Proof. Substituting A=-q^2/4 into left minus right of (1), with the three
zero source coefficients, gives the polynomial identity

    E = (q^3/2) * (3(q-c)-yq').                                   (3)

For q=y^3+c the second factor vanishes identically. Moreover
q(0)=c, q'(0)=0, A(0)=-c^2/4, A'(0)=0 and c A''(0)=0=-6mu1.
The polynomial q is monic of degree three, A has degree six and leading
coefficient -1/4, and (-18)(-1/4)^2-3(-1/4)+3/8=0. Thus every defining
hypothesis of the exact descending presentation holds. Since E=0 as a
POLYNOMIAL, all three retained rows R6,R7,R8 vanish, not just a subset.
The descending scalar pivots are units, so its constructed A is this A.
For c=1 this is a concrete non-origin zero. QED.

This family was already retained as a hostile control in
`r3-resj-uniform-gpt-6-astra-pro-A-20260914.md`, Controls and Lemma 3.
The new issue is its incompatibility with R7-1's stronger terminal claim;
no novelty is claimed for the family itself.

## 2. Complete j=2, d=3 classification at both roots

Write u=q1, so q=y^3+u y^2+c and weights are (1,3). At x=1/5, the
original-square descending solve gives

    R6 = -3u^3(1375c+59u^3)/15625,
    R7 = -6u^4(775c+34u^3)/15625,
    R8 = -3u^2(-46875c^2+1000cu^3+147u^6)/781250,
    b  = -3u^2(125c+6u^3)/3125.                                 (4)

If u!=0, weighted scaling sends (u,c) to (1,c/u^3), preserving all
vanishings. The first two primitive equations then have resultant 1025
in c, so have no common root. If u=0, all three rows vanish for every c.
Consequently

    V(I_3 at x=1/5) = {u=0},       radical(I_3) = (u).             (5)

At x=2/5, the first two primitive rows on u=1 are

    49433741312c^2-392411136c-48281373,
    3806398081024c^2-16122815232c-1986398181.

Their resultant is

    7323721655258186443534573944585584640000 != 0.

Thus here too u!=0 is impossible. On u=0, the exact three rows are
(16c^2/25,0,0). Therefore

    V(I_3 at x=2/5) = {(0,0)},     radical(I_3) = (u,c).           (6)

These are exhaustive arguments, including c=0 and c!=0. The checker
reconstructs every coefficient from (1), not from (4), and accounts for
all thirteen coefficients of E. It independently computes the resultants.
The b polynomial vanishes on u=0 at BOTH roots. Accordingly (Res_2)
survives exactly as stated in the reviewed dictionary.

## 3. Consequences for the proposed mechanisms

At x=1/5 the substitution u=0 induces a surjection

    C[u,c]/I_3 -> C[c].                                          (7)

Hence the quotient has infinite colength and c^N is not in I_3 for ANY
positive N. No finite-colength ideal contained in I_3, and hence no
length-two parameter regular sequence forcing the origin, can exist.
This is stronger than the failure of one guessed fixed exponent.

The full-coordinate torus u*c!=0 contains no zero, by section 2, although
V(I_3) contains a nontrivial coordinate-axis component. Thus a tropical
approach must retain every coordinate-support stratum; checking only the
full torus cannot establish an origin-only conclusion. The same warning
applies in higher dimensions, without asserting any higher-d counterexample.

T1's finite-colength/socle table begins at d=4, so its 66/14 calibration
is not contradicted by (5). The miner's c^2 pivot norm has a (d-3) factor;
its vanishing at this particular d=3 root is exactly the exception (2),
not a permissible discarded stratum. The T2 variable-power file returned
404 initially and again at main ecf2aa0; no unprovided data is used.

## 4. j=3, d=4: three explicit rows form a regular sequence

**Proposition 2 (AUTHOR PROOF, fixed d=4 only, both roots).** In
K[q1,q2,c], with K=Q(w), w^2=12 and lambda=-(3+2w)/52, the sequence

    R8, R9, R10                                                 (8)

is regular, and J=(R8,R9,R10) has radical (q1,q2,c). Its quotient has
colength 90 and top weight 20. For the complete I_4=(R8,...,R12), the
colength is 66, the maximal socle weight is 14, and the least positive
N with b^N in I_4 is 3. There is NO claim about (8) at variable d.

Proof by explicit finite minors. Give the variables weights (1,2,4).
For T, form the coefficient matrix of all monomial multiples of the
THREE rows (8) of weight T. Rows are all weight-T monomials, ordered by
increasing exponent tuple. Columns are ordered by increasing generator
weight e, then increasing multiplier exponent tuple. Select these
zero-based inclusive column ranges, retaining EVERY matrix row:

| T | full rows x columns | selected columns |
|---:|:---|:---|
|21|36 x 44|0..27, 32..39|
|22|42 x 52|0..31, 36..45|
|23|42 x 56|0..33, 40..47|
|24|49 x 65|0..38, 45..54|

At p=30071 the two roots of w^2=12 are 14122 and 15949. The selected
square minors have the following EXACT residues:

| T | w=14122 | w=15949 |
|---:|---:|---:|
|21|25960|21536|
|22|20105|5726|
|23|1200|26533|
|24|28026|24893|

The checker independently constructs (1), descends its coefficients,
checks every reduced coefficient denominator is p-invertible, and
computes each prescribed determinant by row elimination, separately
from its column-rank implementation. These are nonzero minors over K:
a zero field element would reduce to zero under any defined reduction.
Since K is a field, nonzero elements stay nonzero under BOTH complex
embeddings. Thus J contains the entire homogeneous components of
weights 21..24 in characteristic zero. Inductively it contains every
component of weight >20: a monomial of weight T>24 is a variable of
weight <=4 times a monomial of smaller weight still >20. In particular
all variables are nilpotent modulo J and radical(J)=(q1,q2,c).

Localize at this homogeneous maximal ideal. The polynomial ring is
Cohen-Macaulay, so the three parameters (8) are a regular sequence
(Stacks Project, Section 10.104, Lemmas 10.104.2 and 10.104.7, tag 00N7).
Regularity holds in the graded ring too: a nonzero graded kernel would
stay nonzero on localization, since a multiplier with nonzero constant
term cannot annihilate its lowest nonzero homogeneous component.
The three multiplication exact sequences therefore give

    H_(K[q1,q2,c]/J)(t)
      = (1-t^8)(1-t^9)(1-t^10)/((1-t)(1-t^2)(1-t^4)).           (9)

This is a polynomial of degree 20 with value 90 at t=1, as independently
checked. This proves the first assertion of Proposition 2.

For I_4, the same original-equation builder gives the following Hilbert
function, for weights 0..18, at both modular embeddings:

    1 1 2 2 4 4 6 6 8 7 8 6 6 3 2 0 0 0 0.                 (10)

At EACH weight the modular matrix has rank equal to the minimum of
its row and column counts. The nonzero-minor lower bound on the
characteristic-zero rank and this trivial upper bound coincide, so
(10) is exact in characteristic zero, not merely an upper bound. The
four zero weights 15..18 imply vanishing at all higher weights by the
same monomial induction. Summing (10) gives 66; its last nonzero weight
14 is annihilated by every positive-weight variable, so the maximal
socle weight is exactly 14. At weight 14 the b^2 matrix is 20x18 with
ranks 18 -> 19 when b^2 is adjoined. The number of columns is an exact
upper bound, so this proves b^2 nonmembership in characteristic zero.
At weight 21 the full I_4 matrix is 36x65 with full row rank; hence b^3
belongs. Weighted homogeneity makes these ideal-level assertions. QED.

This supplies an actual instance of mechanism (a), not just a count of
rows, and reproduces T1 without discarding any zero stratum. It does not
supply a recurrence or positivity formula for arbitrary d. The fixed
three-row certificate is distinct from a uniform fixed power of b.

## 5. Checks and prediction accounting

Final command: `python3 check_r7_finite_colength_astra.py`.
Result: **86 PASS, 0 FAIL, 4.736 seconds** in this container; hard cap 58 s.
No Groebner basis was computed. The d=3 solver expands the original square
with independent unknown coefficients. The separate polynomial-ring
convolution solver handles d=4..6 with every free parameter retained.
An independent SymPy Poly-in-y oracle replays four exact strata at each
of those degrees, including c=0, c!=0, all-zero and the c-axis. At d=4..6
field identities retain both roots; the split d=3 algebra is checked at
each rational root separately. The d=5,6 checks test the construction,
NOT an additional finite-colength or regular-sequence claim.

The literal prompt prediction V(I_3)={0} at x=1/5 is false. The original
cube-family prediction, both d=3 resultant predictions, the T1 d=4
Hilbert/rank predictions, and the new d=4 prefix prediction all matched.
One implementation mismatch occurred: generic `/` in the independent
SymPy Poly oracle changed coefficient domains, so direct object equality
returned false. Replacing those divisions with exact `quo_ground`
restored the common field; the underlying polynomial difference was
checked to be zero. No mathematical identity was changed by that repair.

## First gap

There is no gap in Propositions 1-2 or the finite classification (5)-(6)
at their AUTHOR PROOF scope. The literal all-d>=3 origin-only target is
false. A possible STRONGER replacement starts at d>=4 and handles d=3
by (5)-(6); it would suffice for the original b-rigidity obligation but
is not established here as an equivalent reformulation. The exact B16
obligation remains b in radical(I_d) for every d>=3 at both roots.
A uniform proof for d>=4, or a uniform regular sequence inside I_d,
is missing. Do not mark B16 closed or extrapolate Proposition 2.

## Controls

The counterexample satisfies the ORIGINAL square equation, every initial
condition, the monic leading form and the exact residual window. No free
mode is inverted in either proposition. Both roots and both mu3 strata
are retained. Perturbing u to 1 at c=0 fails a retained d=3 row at both
roots. The Route A cubic control is reproduced rather than excluded.
The d=4 argument uses the unsaturated parameter ring and actual minors,
not a fraction-field rank-two-module solution. No modular deficiency is
promoted without a characteristic-zero upper bound. The completion,
finite-row, (32,48), extreme-row, Abhyankar, composition and triangular
controls are not newly mapped into the normalized pencil here; their
upstream exclusions are inherited, not rerun. There is no perfect-power
or descent inference. No repository-wide gate or independent model
review was run; controller integration and promotion remain separate.
