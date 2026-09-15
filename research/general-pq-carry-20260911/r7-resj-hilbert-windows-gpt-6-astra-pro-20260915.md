# R7 Hilbert-window continuation: exact rank bounds, socles and d=8

**AUTHOR PROOF**, unreviewed. This continuation supersedes the earlier
Hilbert-Betti checkpoint's modular-only labels exactly at the scopes
proved below. Uniform finite colength is OPEN. No JC2 status is changed.
Branch: `worker/r7-resj-hilbert-betti-gpt-6-astra-pro-20260915`.
Initial base 6227898; reconciled main 5d318ba, with earlier T9 data at
bc99dc6. The controller ingested checkpoints through a6c13fe; this
continuation is on the recreated worker branch, not main or max.

    TERMINAL CLAIM: prove a structural finite-colength mechanism, or
      decisive refutations and a proved viable replacement structure.
    ESTABLISHED: exact R5 rows; T9 full modular Hilbert tables and
      characteristic-zero spanning windows; our exact d=4 full
      resolution; the new high-coordinate section theorem.
    FIRST GAP: an all-d bound on the low-coefficient annihilator of
      the ten-generator relative module, not a missing d=4 type test.
    FALSIFIER: zero prescribed cofactor determinant, failure of the
      Koszul window lemma, or a failed exact quotient-rank sandwich.
    FORBIDDEN: modular deficiency as characteristic-zero deficiency;
      top Hilbert coefficient as full type; finite patterns as proofs;
      the d=3 origin-only claim; full-A invariants from a section.
    CHECK: exact core checker; generator-minor checker; bounded
      modular homogeneous-profile checker plus the rank upper bounds
      proved here; exact symbolic high-section checker.

## 1. A short Koszul-window lemma

Let R be a positively graded polynomial ring over a characteristic-zero
field, with a variable x of weight one. Let f0,...,fm have increasing
weights e0<e1<...<em. Write delta_i for their Koszul differentials.

**Lemma 1.** Suppose delta_1 is injective in weight G. Then it is
injective in every weight <=G, and delta_2 is injective in every
weight T<=G+e1. If also T<e0+e1+e2, then

    dim(R/(f))_T >= [t^T] prod_i(1-t^e_i)/prod_j(1-t^w_j).   (1)

Proof. Multiplying a lower-weight nonzero cofactor syzygy by a power of
x gives a nonzero one of weight G, a contradiction. For a cycle z of
delta_2 at weight T, its i-th component equation is a syzygy of the
f_j of weight T-e_i. For every i>=1 this is <=G, so all entries in
that component vanish. Every pair {i,j} has at least one index >=1;
hence every coefficient of z is zero. Thus delta_2 is injective.
Below e0+e1+e2 the third Koszul module is zero. Since
im(delta_2) is contained in ker(delta_1), rank(delta_1)<=dim C1-dim C2.
Subtracting from dim C0 gives (1). This is an actual characteristic-zero
rank bound, not a general weighted Froberg theorem. QED.

More generally the same component proof gives injectivity of delta_p
through T<=G+e1+...+e_(p-1): every p-index set has a (p-1)-subset of
weight at least e1+...+e_(p-1). This does not assert higher Koszul
exactness outside that injectivity window, or an all-d Hilbert formula.

For I_d, e_i=2d+i, x=q1, and the first third-Koszul weight is 6d+3.
A single small cofactor minor therefore supplies many exact rank upper
bounds on MUCH larger Macaulay matrices. If a modular quotient dimension
matches (1), the two inequalities

    lower_bound <= HF_K(T) <= HF_p(T)

coincide, proving the characteristic-zero Hilbert value at both roots.
No rational nullspace reconstruction is needed for this conclusion.

## 2. Exact nonzero cofactor determinants, d=4,...,10

The checker `check_r7_resj_generator_minors.py` orders all monomials by
weighted degree with reverse-lex ties, and ALL cofactors by generator
weight followed by exponent tuple. The matrix of cofactor images has
these dimensions and prescribed nonzero determinant residues:

| d | G | ambient monomials | cofactor columns | w mod 30071 | determinant |
|---|---:|---:|---:|---:|---:|
|4|12|16|10|14122|6295|
|5|20|91|77|3131|16931|
|6|24|297|176|715|29868|
|7|28|845|360|10153|29147|
|8|32|2229|692|7815|14609|
|9|32|3130|452|8888|142|
|10|36|7306|825|14494|9025|

For d<=9, a deterministic modular elimination selects coordinate rows;
a separate determinant implementation rechecks that square minor.
For d=10, compose with the checker's explicitly specified integer
projection onto 825 coordinates. Its square determinant is nonzero,
so the original map is injective as well. The projection uses the LCG
constants 1664525,1013904223, modulus 2^32 and seed 20260915, assigning
one bucket and a nonzero scalar per ambient coordinate. Its definition
is exact and reproducible, not an unrecorded random choice.

Every scalar inverse in the defining R5 recurrence is explicitly
checked modulo the prime. Thus the matrices are defined reductions
of characteristic-zero matrices. A nonzero reduced determinant proves
that the original determinant is nonzero. Q(sqrt(3d)) is a field for
every listed d, so a nonzero element stays nonzero at BOTH complex
embeddings. This is exact confirmation by a nonzero-minor certificate,
not an inference from a modular deficiency.

**Corollary 2.** All 2d-3 displayed rows are minimal generators of I_d
for every d=4,...,10, with precisely one generator of each weight
2d,...,4d-4. Indeed G>=4d-4. A redundant row would give a nonzero
homogeneous syzygy of weight <=G, contradicting injectivity.
Since the ambient dimension is d-1 and 2d-3>d, these ideals cannot be
complete or almost complete intersections, even without presupposing
their heights. The tests include d=7 and the higher d=8,9,10.

Failure retained: the initial d=4 test at G=16 is FALSE, since its
first syzygies occur in weight 15. The checker originally shipped with
that mistaken optional test, while default d=5 passed. It is corrected
to the valid G=12. Several sparse-projection probes also failed from
coordinate collisions; full-coordinate minors, not those deficient
projections, certify d<=9. Nothing is inferred from the failed projections.

## 3. Exact Hilbert functions and finite colength through d=8

Apply Lemma 1 with the G table. The resulting lower-bound windows
extend through weights 21,31,37,43,49 for d=4,5,6,7,8 respectively,
all before the first third-Koszul weight. T9's FULL modular Hilbert
functions match the product coefficients at every weight up to the
last positive coefficient. Thus the complete characteristic-zero
Hilbert functions below are exact at both roots:

    d=4: 1 1 2 2 4 4 6 6 8 7 8 6 6 3 2
    d=5: 1 1 2 3 4 6 8 10 13 16 19 22 25 27 29 30 29 28 25 20 14 6
    d=6: 1 1 2 3 5 6 10 12 17 21 28 33 43 49 60 68 80 87 100
         105 115 118 124 120 121 109 100 80 61 29 1
    d=7: 1 1 2 3 5 7 10 14 19 25 33 42 54 67 83 101 122 145 171
         199 230 262 296 330 365 399 431 460 485 504 516 519 512
         493 460 413 349 269 170 54
    d=8: 1 1 2 3 5 7 11 14 21 27 37 47 63 78 101 124 156 188
         232 275 333 390 462 534 624 710 816 917 1037 1150 1282
         1400 1537 1655 1786 1893 2009 2089 2174 2214 2249 2230
         2198 2099 1981 1786 1560 1251 906 468.

Each list is indexed from zero. Its generating polynomial IS the
Hilbert series; every later coefficient is zero. The lengths/top weights
are respectively (66,14),(338,21),(1709,30),(8621,39),(43133,49).

The stopping statements are separate from the lower-bound lemma.
For d<=7 they are T9's proven full-rank windows, independently replayed
at d=4 by the exact core. For d=8 use the new high-section note:
C_8=A_8/(q1,q2,q3,q4) has exact top weight 20, and T9's committed
full-rank weights 50,51,52,53 suffice for propagation by q1,...,q4.
Hence every component >=50 is zero in characteristic zero. This avoids
waiting for the four additional large matrices at weights 54,...,57.

Sources: `t9-resj-module-membership-20260915.md` and
`t9-resj-variable-powers-20260915.md` at bc99dc6, especially the latter's
sections 7,9 and the committed `t9-vp-d8full-21750755.run.txt`.
No claim is made to have rerun the controller's large d=8 systems here.
The newly integrated apolarity worker at 5d318ba independently proves
the d<=6 Hilbert/socle rank sandwiches by explicit Koszul columns;
those results agree. Lemma 1 avoids constructing those columns and
extends the exact window to the d=7,8 tables.

For d=9, Lemma 1 reaches weight 51, but the pinned T9 data only supplies
modular HF through weight 45. Therefore exact HF is certified through
45, NOT the predicted full series. For d=10 the cofactor minor proves
exact HF through 36 by column independence. Full lengths/top weights
at d=9,10 are not established in this delivery.

## 4. Full socles, multiplication maps and homological diagnostics

Once the quotient dimensions are exact, construct multiplication by
all variables from the quotient bases. For the stacked map

    A_T -> direct_sum_i A_(T+w_i),

the rank is at most min(H_T,sum_i H_(T+w_i)) in characteristic zero.
At d=4,...,7 the modular matrices attain this bound at every weight,
so their nonzero minors prove the exact rank. Its kernel is the FULL
socle, giving

| d | exact socle series | type |
|---|---|---:|
|4|t^12+t^13+2t^14|4|
|5|8t^20+6t^21|14|
|6|31t^28+28t^29+t^30|60|
|7|45t^37+116t^38+54t^39|215|

The independent d<=6 inverse-system construction on current main gives
the same results. For d=7, multiplication by q1 is injective through
weight30 (the early free-ring range is immediate, the remaining degrees
were checked). Stacked maps have zero kernel at 31,...,36; the last
kernels have dimensions 45,116,54. The homogeneous-profile checker
replays individual degrees under a 55-second cap and can cache spaces.

At d=8 the full socle was NOT computed. Nevertheless the exact HF
proves Soc_49 has dimension468 and Soc_48 has dimension AT LEAST
906-468=438: at weight48 only multiplication by q1 can land in a
nonzero component. Thus type(A_8)>=906 and it is not level. In
particular none of A_4,...,A_8 is Gorenstein or level. Their dimensions
and depths are zero, they are Cohen-Macaulay, and their projective
dimensions over their ambient polynomial rings are d-1.

At d=4 the earlier note gives all variable/b maps and annihilator
Hilbert functions. At d=5,6 every single-step map by each q_i,c,b has
rank min(H_T,H_(T+wt(z))) at every T; the modular maxima, now with exact
source/target dimensions, certify the same statement in characteristic
zero. Thus their graded annihilator dimensions are

    dim Ann_A(z)_T = max(H_T-H_(T+wt(z)),0).                  (2)

At d=5 the total image dimensions for q1,q2,q3,c,b are
308,279,250,195,103 and the annihilator dimensions are 30,59,88,143,235.
This is not a theorem about all powers of these elements. The weight-one
strong Lefschetz property fails already at d=4: the map by q1^2 from
weight8 to10 factors through dimensions 8 -> 7 -> 8, so has rank<8.

## 5. Betti numbers: exact claims versus the one unresolved cancellation

The exact d=4 minimal resolution is in the initial Hilbert-Betti note:

    beta0: 0:1
    beta1: 8:1,9:1,10:1,11:1,12:1
    beta2: 15:2,16:2,17:3,18:1
    beta3: 19:1,20:1,21:2.

For d=5 the FULL modular resolution has

    beta1: 10,...,16 each once
    beta2: 21:1,22:5,23:12,24:10,25:1,26:1
    beta3: 26:8,27:10,28:11,29:9
    beta4: 31:8,32:6.

The exact Hilbert function and nonzero-minor semicontinuity on the
variable Koszul complex make every isolated shift exact. They leave
just one possible characteristic-zero cancellation:

    beta_(2,26)=delta,  beta_(3,26)=7+delta,  delta in {0,1}.

Thus the exact total Betti ranks are
(1,7,29+delta,37+delta,14). The modular answer has delta=1; that value
is NOT asserted in characteristic zero. Direct exact full d=5 replays
hit the computation cap. Their failure is retained rather than hidden
behind a modular table. This unresolved pair does not affect the exact
socle or the candidate-structure refutations.

The exact top Betti columns at d=6 and7 are obtained from the socles:

    d=6: beta5 at 44:31,45:28,46:1;
    d=7: beta6 at 59:45,60:116,61:54.

Full middle Betti columns at d>=6 and full resolutions at d=8,9,10
were not computed. Two COMPLETE exact initial ideals at d=4 under
weighted lex and weighted reverse lex, with 23 and20 generators, are
listed in the initial note; they are not extrapolated to higher d.

## 6. Required b^3 hostile test, exact without rational lifting

The d=7 weight39 Macaulay matrix has 2993 ambient monomials and3166
cofactor columns. Exact HF=54 fixes its characteristic-zero rank at
2939. Modulo30071, w=10153, the weighted-revlex reduced class of b^3
is nonzero: its coefficient on basis index4 (zero-based), the monomial
q1^4*q4*q5^2*c^3, is20080. This raises the augmented modular rank to
2940, hence the augmented characteristic-zero rank is at least2940.
Since the ideal rank is exactly2939, b^3 is NOT in I_7 in characteristic
zero, at both roots. But b^4 has weight52>39 and belongs. No cubic
extrapolation survives. The current controller also completed a much
larger independent rational kernel certificate; this is an alternative
short proof, not a claim that its result was previously unknown.

Fresh replay, without a preexisting cached quotient space:

    python3 check_r7_resj_hilbert_profile.py --d 7 --T 39 --mode power --power 3

returned H=54 and coefficient20080 in24.60s. The emitted finite-field
normal form is promoted ONLY using the exact rank bound above.

## 7. Structural verdict and an induction that was actually tested

The full ideals are neither CI nor ACI at every d=4,...,10; the full
algebras are neither level nor Gorenstein at d=4,...,8. Strong
weight-one Lefschetz fails at d=4. A finite flat tower starting
A_4 -> A_5 is impossible because 66 does not divide338.
These are decisive refutations of the named mechanisms, not patterns.

The surviving replacement is PROVED in the separate high-section note:
for every d>=10 the last-three-variable coordinate section is the same
length-ten algebra after rescaling c, with resolution ranks(1,7,9,3).
Accordingly A_d has ten explicit minimal generators over the low-variable
polynomial ring. The induction must control the nonflat relations or
Fitting support of THAT relative module. Its existence is proved;
its origin-only support uniformly in d is not. Uniform maximal-rank
prefixes (the controller's CI_d+MR_d target) are also not established.

The d=7 and higher tests were run, no free-variable stratum is inverted,
and the d=3 exception is retained. No entire-repository gate or independent
review was run here. All new results retain AUTHOR PROOF status. The
terminal alternative delivered is structural refutation plus a proved
viable relative structure, not a proof of full uniform finite colength.
