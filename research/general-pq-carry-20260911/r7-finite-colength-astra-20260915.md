# R7-1: the proposed origin-only theorem is false at d = 3

**AUTHOR PROOF**, unreviewed, of the counterexample and the complete d = 3
zero-locus calculation below. The literal R7-1 terminal claim is **REFUTED**,
not proved. This does NOT refute (Res_j), (C_d), B16 or JC2. The stronger
origin-only assertion for every d >= 4 remains **OPEN** here.

Branch: `worker/r7-finite-colength-astra-20260915`.
Base read from main: `97193c23f83783e4d8905b27a8456b67fd128b71`.
Only this note and its new checker are worker-owned; no dashboard is edited.

    TERMINAL CLAIM: R7-1 literally asks V(I_d) = {0} for all d >= 3,
      at both roots, for the exact miner's presentation.
    ESTABLISHED: miner sections 1-3 and 8 and review r53;
      dictionary (9),(11); T9 module-membership sections 2-4;
      Route A Theorem 2 and Controls; uniform-fable torus grading.
    FIRST GAP: the proposed replacement of b = 0 by all variables = 0
      is false at (d,x) = (3,1/5), not merely unproved there.
    FALSIFIER: the original-square error or an initial condition nonzero
      on the explicit family below; the checker evaluates both directly.
    FORBIDDEN INFERENCES: finite colength at d >= 4 as a statement at d=3;
      b=0 as q_i=c=0; deleting a coordinate-zero stratum; fixed exponents.
    CHECK: check_r7_finite_colength_astra.py, independent original-square
      solve at d=3, both roots, all rows and both mu3 strata.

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
404 at the first read in this session; none of its unprovided data is used.

## First gap

There is no gap in Proposition 1 or in the finite classification (5)-(6).
The literal all-d>=3 origin-only target is false. A possible stronger
replacement starts at d>=4 and handles d=3 by (5)-(6), while the exact B16
obligation remains b in radical(I_d) for every d>=3 at both roots. Neither
all-d statement is proved by this counterexample. Do not mark B16 closed.

## Controls

The counterexample satisfies the ORIGINAL square equation, every initial
condition, the monic leading form and the exact residual window; no chart
row is truncated and no denominator in a free mode is inverted. Both roots
and both mu3 strata are evaluated. Perturbing u to 1 at c=0 fails a retained
row at both roots, so the oracle is not accepting arbitrary completions.
The Route A cubic control is reproduced rather than excluded. The
completion, finite-row, (32,48), extreme-row, Abhyankar, composition and
triangular-automorphism controls are not newly mapped into the normalized
pencil here. Their upstream exclusions are inherited, not rerun or used to
claim applicability. There is no perfect-power or descent inference.
