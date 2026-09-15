# R7 residual ideal: graded structure and hostile Betti tests

**AUTHOR PROOF**, unreviewed, of the exact d=4 invariants and structural
refutations below. Uniform finite colength remains **OPEN**.
Branch: `worker/r7-resj-hilbert-betti-gpt-6-astra-pro-20260915`.
Base: `62278980268ee769e6295d32f57037064457132f`.
Checker: `check_r7_resj_hilbert_betti.py`, exact default run 2.81 seconds.

    TERMINAL CLAIM: a structural finite-colength theorem for the exact
      I_d, d>=4, both roots, or decisive candidate refutations with a
      precise surviving mechanism.
    ESTABLISHED: R5 miner sections 1-3,8; T9 residual-module note;
      current PLAN H2; R6 miner origin-support note at 9feb6ed;
      R7 finite-colength branch at 09237c9.
    FIRST GAP: control of graded syzygies uniformly in d, not the
      already-refuted claim that the full algebra is a complete
      intersection, almost complete intersection, level or Gorenstein.
    FALSIFIER: a failed exact row reduction, original-square oracle,
      Koszul differential or socle comparison in this checker.
    FORBIDDEN INFERENCES: modular deficiency as characteristic-zero rank;
      top Hilbert coefficient as total socle type; finite tables as
      induction; d=3 origin-only assertion; a fixed b-power extrapolation.
    CHECK: original-square reconstruction, exact K-linear Macaulay
      spaces, variable Koszul homology, independent stacked socle maps,
      Euler numerator, and two complete weighted initial ideals.

## 1. Coordination, definitions and predictions

Read AGENTS.md, PLAN.md, the common preamble, R5 exact presentation, T9
module-membership and R6 miner origin-support notes. Inspected the active
R7 finite-colength branch and its note at 09237c9. It owns the d=3
exception and d=4 three-row regular sequence; this branch does not repeat
those proofs. It studies the FULL residual algebra and its resolution.

Use R5 equations (1)-(9) literally: k=6-8d, k*lambda^2-3lambda+3/8=0,
q=y^d+q1*y^(d-1)+...+q_(d-2)*y^2+c, A descending from its leading
coefficient lambda, b=A'(0), a=A''(0)/2, mu1=-ca/3, mu0=ba/3.
I_d consists of EVERY R_e=[y^(4d-e)]E, e=2d,...,4d-4. The checker
independently expands the ORIGINAL square equation, not merely those rows.
For d=4 use K=Q(w), w^2=12, lambda=(3+2w)/(12-16d).
This is a field. Every exact identity and nonzero field minor therefore
holds at BOTH embeddings; no numerical root is selected.

Frozen predictions before computations:
P1 test the positive-truncated product Hilbert series; after reading the
R6 origin-support note, its d=4..7 fingerprint and d=8,9 predictions are
recognized as PRIOR work, not a new discovery of this branch.
P2 test whether all 2d-3 rows are minimal generators.
P3 test CI, ACI, Gorenstein and level structures by full socles/resolutions.
P4 any surviving uniform pattern must include d=7 and a higher d; there
is no uniform b^3 prediction. The d=3 origin-only target is not adopted.

## 2. Exact d=4 result: four candidate structures are false

**Theorem 1 (AUTHOR PROOF, d=4, characteristic zero, both roots).**
Let R=K[q1,q2,c], weights (1,2,4), and A=R/I_4. Its Hilbert series is

    H_A(t)=1+t+2t^2+2t^3+4t^4+4t^5+6t^6+6t^7
           +8t^8+7t^9+8t^10+6t^11+6t^12+3t^13+2t^14.       (1)

It has colength 66 and top weight 14. Its FULL socle series is

    H_Soc(A)(t)=t^12+t^13+2t^14.                            (2)

The minimal graded free resolution has the following modules:

    F0 = R,
    F1 = R(-8)+R(-9)+R(-10)+R(-11)+R(-12),
    F2 = R(-15)^2+R(-16)^2+R(-17)^3+R(-18),
    F3 = R(-19)+R(-20)+R(-21)^2.                            (3)

Thus the total Betti ranks are (1,5,8,4), depth=0, dimension=0,
projective dimension=3, and Cohen-Macaulay type=4. The algebra is
Cohen-Macaulay (dimension zero), but it is NOT Gorenstein and NOT level.
The ideal is neither a complete intersection nor an almost complete
intersection: its height is 3 and its minimal generator count is 5,
not 3 or 4. No presentation-invariant all-d claim of those four types
can hold for the full I_d. This does not refute a regular sequence
CONTAINED IN I_d, which the other worker studies.

Proof by exact finite linear algebra, with explicit stopping bound.
For each T=0,...,18, enumerate all exponent tuples of weight T. The
columns of the Macaulay matrix are ALL monomial multiples of the five
rows of weights 8,...,12, with multiplier weight T-e. Exact echelon
reduction over K gives the dimensions (1) and zero in weights 15,...,18.
These spaces are exactly I_T, by homogeneous decomposition of arbitrary
ideal cofactors. Every monomial of weight >18 has a variable factor of
weight <=4 leaving weight >14. Induction proves all higher components
zero: there is no unproved truncation.

The nonpivot monomials give a basis of each quotient component. Reduce
x*m in the target component to construct multiplication by every
variable. The kernel of the vertically stacked three multiplication
maps is the socle; its dimensions give (2). Independently assemble
ALL differentials of the Koszul complex on q1,q2,c, in every weight up
to 14+1+2+4=21, with entries the signed multiplication matrices.
The rank identity dim H_i = dim C_i-rank d_i-rank d_(i+1) gives (3).
Above weight 21 every Koszul chain space is zero. Koszul homology is
Tor^R(A,K), so these are the minimal graded Betti numbers, not a
nonminimal resolution output. The check also verifies the separate
socle/top-Koszul identity beta_(3,T)=dim Soc(A)_(T-7) and Euler identity

    (1-t)(1-t^2)(1-t^4)H_A(t)
      =1-t^8-t^9-t^10-t^11-t^12+2t^15+2t^16+3t^17+t^18
         -t^19-t^20-2t^21.                                (4)

The exact original-square oracle reconstructs every residual coefficient
and checks all coefficients outside the retained window vanish. No
Groebner basis over Q or K is computed. Commands:

    python3 check_r7_resj_hilbert_betti.py
    python3 check_r7_resj_hilbert_betti.py --order lex

Both commands were run with exact field arithmetic and agree on (1)-(3).
This establishes the stated computational proof, pending independent review.

## 3. Multiplication, annihilators and two exact initial ideals

For z=q1,q2,c,b, of weights w=1,2,4,7, respectively, every single-step
multiplication map A_T -> A_(T+w) has rank min(h_T,h_(T+w)). In particular

    dim_K im(z)  = 57,51,37,19,
    dim_K ann(z) =  9,15,29,47,                              (5)

in that order. The FULL graded annihilator Hilbert function is
max(h_T-h_(T+w),0), with h defined by (1) and zero outside 0..14.
The checker emits every degreewise rank and annihilator dimension.
These do not claim that all POWERS are maximal-rank maps.

Indeed no weight-one strong Lefschetz element exists: A_1=K*q1 and
h_8=h_10=8 but h_9=7. Multiplication by q1^2 from A_8 to A_10 factors
through a seven-dimensional space, so cannot have rank 8. This is an
exact structural refutation, not a failed search for an element.

The term orders compare weighted degree first; ties compare either lex
with q1>q2>c, or reverse lex with the same variable order. The minimal
monomial generators of their initial ideals are listed as exponent
triples (q1,q2,c):

    weighted reverse lex (20):
    (8,0,0) (7,1,0) (6,2,0) (4,3,0) (3,4,0) (1,5,0) (0,6,0)
    (6,1,1) (4,2,1) (3,3,1) (1,4,1) (5,0,2) (0,5,1)
    (4,1,2) (2,2,2) (0,3,2) (3,0,3) (1,1,3) (0,2,3) (0,0,4).

    weighted lex (23):
    (8,0,0) (7,1,0) (6,2,0) (6,0,1) (5,3,0) (5,1,1)
    (4,4,0) (4,2,1) (4,0,2) (2,5,0) (3,3,1) (3,1,2)
    (1,6,0) (2,4,1) (2,2,2) (2,0,3) (0,7,0) (0,5,1)
    (1,3,2) (1,1,3) (0,4,2) (0,2,3) (0,0,4).

Why this is an exact initial ideal: the pivots of the degree-T echelon
space are exactly its possible leading monomials. Record all pivots
through T=18 and discard those divisible by earlier pivots. There are
no new minimal generators above 18, because every monomial there has a
variable factor leaving weight >14, already in the ideal. Both lists
are therefore complete, not finite leading-term samples.

## 4. Higher-degree reconnaissance and next test

At d=5, p=30071, first split embedding, a complete run gives colength
338, socle series 8t^20+6t^21 (type 14), and Betti ranks (1,7,30,38,14).
The detailed MODULAR Betti degrees are

    beta1: 10,11,12,13,14,15,16 (one each),
    beta2: 21:1, 22:5, 23:12, 24:10, 25:1, 26:1,
    beta3: 26:8, 27:10, 28:11, 29:9,
    beta4: 31:8, 32:6.

In particular a natural-resolution/no-overlapping-shifts guess already
has a hostile modular signal at weight 26. This is NOT promoted to
characteristic zero. The direct exact d=5 replay hit the computation
cap and supplies no exact d=5 Betti conclusion. It is recorded, not hidden.
The modular d=5 single-step maps by q1,q2,q3,c,b are all maximal rank.
No new finite-colength theorem at d>=5 is asserted in this checkpoint.

The viable fingerprint is weighted semiregularity/maximal-rank maps,
with nonlevel socles and potentially overlapping Betti shifts, NOT
complete intersection or Gorenstein duality. The R6 miner already made
the Hilbert-series conjecture; the missing step remains actual Koszul
homology control, not multiplication of the formal Euler products.
Higher hostile tests d=7 and d>=8 are still outstanding here.

## First gap

There is no gap in Theorem 1 or its fixed d=4 consequences at AUTHOR
PROOF scope. The uniform finite-colength statement is open. The first
structural gap is an all-d control of the actual residual Koszul
homology/multiplication maps; characteristic-zero higher Betti numbers
have not been inferred from modular ranks.

## Controls and evidence

Every original row, the unsaturated parameter ring, c=0 and both roots
are retained. No perfect-power or polynomial-descent inference is made.
The d=3 exceptional c-axis is not incorrectly excluded. All four
candidate-type predictions in P3 fail already at exact d=4; P2 holds
there. The original-square, Euler and duality checks matched. The
higher exact replay timed out, as stated. The named upstream JC2
controls remain upstream; no new chart-coverage claim is made.
No repository-wide gate or independent referee review was run. No
PLAN, proof-graph, main, max or other worker file is modified.
