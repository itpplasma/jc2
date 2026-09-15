# R7 Hilbert/Betti completion: exact ghost shifts and all-degree low jets

**AUTHOR PROOF, independent review pending.** The fixed-degree computations
below are over characteristic zero at BOTH leading roots. The terminal
alternative delivered is decisive refutation of proposed structures, with
an exact next mechanism identified; uniform finite colength remains OPEN.

Branch: `worker/r7-resj-hilbert-betti-gpt-6-astra-pro-20260915`.
Continuation of `r7-resj-hilbert-betti-gpt-6-astra-pro-20260915.md`.
Read snapshots: main 1910a598bc8958cb9edd6c4c0e58aab9cd73dca2, then
4a7add6104d021c2f2f3b0e903f66d15096b56c9 (PLAN H2/prefix status unchanged).
The finite-colength worker's 18f01d4 prefix/model results were inspected;
this note does NOT duplicate its contained regular-sequence argument.
No main/max, PLAN, graph, or pre-existing note/checker was changed here.

    TERMINAL CLAIM: exact structure of the FULL residual algebra;
      an all-d finite-colength theorem or decisive candidate refutations.
    ESTABLISHED: R5 miner sections 1-3,8; T9 residual-module note;
      prior R7 exact d4 result and modular d5 predictions; R6 support note.
    FIRST GAP: uniform height of the actual residual prefix (or an
      alternative complete support theorem), not construction of its rows.
    FALSIFIER: failed original-equation reconstruction, ideal-slice rank,
      stopping window, Koszul rank, or independent staircase/Jordan check.
    FORBIDDEN INFERENCES: modular rank deficiency as a char-0 result;
      Hilbert numerator as the whole Betti table; socle growth as b-power
      nonmembership; fixed-degree maximal rank as a uniform theorem.
    CHECK: check_r7_resj_hilbert_completion.py with
      check_r7_resj_exact_gmp.cpp; all-d check_r7_resj_low_jet.py.

## 1. Exact object and frozen predictions

Use the R5/T9 equations literally, including all zero strata:

    K=Q(w), w^2=3d, lambda=(3+2w)/(12-16d), k=6-8d,
    q=y^d+q1*y^(d-1)+...+q_(d-2)*y^2+c,
    A(0)=-c^2/4, b=A'(0), a=A''(0)/2,
    mu1=-ca/3, mu0=ba/3,
    I_d=(R_(2d),...,R_(4d-4)), R_e=[y^(4d-e)]E.

The R5 descending unit recurrence constructs A and b; wt(q_i)=i,
wt(c)=d and wt(b)=2d-1. The entire polynomial E is reconstructed from
its ORIGINAL square expression, separately from that recurrence. Here
3d is nonsquare at d=4,5. Every exact field computation therefore holds
at both embeddings, not only at a chosen numerical root.

Predictions, frozen in the previous note and completion runner before
computation: reproduce exact d4 in two orders; test the modular d5 socle
8t^20+6t^21 and Betti (1,7,30,38,14), especially the simultaneous degree-26
shifts. Outcome: all confirmed exactly. The extra all-powers maximal-rank
property at d5 was not assumed to construct any ideal or Koszul rank.

## 2. Exact d5 Hilbert series, socle and minimal resolution ranks

**Theorem 1 (fixed d=5, characteristic zero, both roots).** For
R=K[q1,q2,q3,c], weights (1,2,3,5), and A=R/I_5, write
H_A(t)=sum h_T*t^T. Its complete coefficient list, T=0,...,21, is

    1,1,2,3,4,6,8,10,13,16,19,22,25,27,29,30,29,28,25,20,14,6.

All later coefficients vanish. Thus length(A)=338 and its top weight is
21. Its FULL socle Hilbert series is 8t^20+6t^21, so its type is 14,
not the top Hilbert coefficient 6. The minimal graded resolution has

    F0 = R,
    F1 = sum_(e=10)^16 R(-e),
    F2 = R(-21) + R(-22)^5 + R(-23)^12 + R(-24)^10
         + R(-25) + R(-26),
    F3 = R(-26)^8 + R(-27)^10 + R(-28)^11 + R(-29)^9,
    F4 = R(-31)^8 + R(-32)^6.

These specify its free modules/graded Betti numbers, not explicit
polynomial matrices for the minimal differentials. The Betti totals are
(1,7,30,38,14), projective dimension 4, depth 0, dimension 0. The algebra
is Cohen-Macaulay but not Gorenstein or weighted-level. I_5 has height 4
and seven minimal generators, so is neither CI nor ACI.

The overlap beta_(2,26)=1, beta_(3,26)=8 is genuine. The Euler numerator
has coefficient -7 there, not enough to recover the separate ranks 1,8.
Thus a no-common-shift/natural-resolution assertion is FALSE for the
actual residual algebra in characteristic zero. The earlier modular
signal has now become an exact fixed-degree counterexample.

### Proof/certificate method, including all stopping bounds

In each weight T the exact column space is I_T. The incremental identity

    I_T = sum_i x_i I_(T-w_i) + span_K{R_T, when supplied}       (1)

is proved by factoring a variable from every positive-degree homogeneous
cofactor. The alternative full-Macaulay mode instead enumerates every
monomial multiple of every original row. All arithmetic is GMP rational
arithmetic in Q(sqrt(3d)); no modular arithmetic enters this proof.

Exact row spaces give the displayed h_T and zero in EVERY weight 22..26.
Every monomial of weight >26 has a variable factor of weight <=5 leaving
weight >21. Induction proves I_T=R_T at every higher weight. This is why
the finite window certifies the entire Hilbert series, rather than just
its initial segment. The analogous d4 stopping window is 15..18.

Nonpivot monomials give quotient bases. Multiplying and reducing constructs
the actual maps by every variable and by b. The kernel of the vertically
stacked variable maps is exactly the socle. Minimal generator numbers are
the rank increments in (1), namely dim(I/mI)_T.

The weighted Koszul complex on the variables computes Tor^R(A,K). Its
chain spaces vanish above 21+(1+2+3+5)=32. In every weight the engine uses

    dim H_i = dim C_i - rank d_i - rank d_(i+1).              (2)

For efficiency the default engine uses the exact identities H_0=K,
H_1=I/mI and H_4=Soc(A)(11) to determine ranks d_1,d_2,d_4. It computes
the remaining d_3 rank by exact elimination, independently in every
weight. Thus the d5 middle Betti numbers are NOT inferred by assigning
signs to the Hilbert numerator. Direct ranking of every differential is
an independent mode, run at d4 as a calibration, not asserted run at d5.

Two d5 runs, with different column orders for exact rank computation,
agree on EVERY invariant; this is a consistency replay, not an external
referee. Euler numerator, socle/top-Tor, the complete monomial staircase,
rank-nullity and Jordan reconstruction are additionally checked in Python.
These finite exhaustive computations establish Theorem 1 at AUTHOR PROOF
scope. Independent mathematical review and the repository gate remain pending.

## 3. Multiplication, all powers, annihilator dimensions and initial ideals

**Theorem 2 (same exact fixed scope).** At d5, for every z among
(q1,q2,q3,c,b), every k>=0 and every T, multiplication

    z^k : A_T -> A_(T+k*wt(z))

has rank min(h_T,h_(T+k*wt(z))). In particular q1 is strong Lefschetz
in this degreewise maximal-rank sense. These are statements about the
specific displayed elements, not a generic linear form in a different grading.

The corresponding single-step total ranks, annihilator dimensions and
least positive powers vanishing in A are

    z                       q1    q2    q3     c     b
    rank multiplication    308   279   250   195   103
    dim ann(z)              30    59    88   143   235
    nilpotence index        22    11     8     5     3.

For all k the complete graded annihilator function is
max(h_T-h_(T+k*wt(z)),0). The retained data give the actual ranks of every
power, all Jordan block multiplicities, and every single-step graded map
rank. They do not give minimal polynomial generators for annihilator ideals.
For b specifically the Jordan partition is 3^7 2^89 1^139.

Proof: compose the exact graded multiplication maps from the quotient
bases, compute ranks, and sum over source weights. The resulting total
rank equals the sum of the degreewise upper bounds for each power; since
no summand can exceed its own bound, each individual map has maximal rank.
After the certified nilpotence index all maps are zero. Jordan multiplicities
are independently reconstructed from r_(k-1)-2r_k+r_(k+1), with r_0=338.

The d4 replay gives nilpotence indices (15,8,4,3) for (q1,q2,c,b), and
b-Jordan partition 3^1 2^17 1^29. Crucially, q1^2 is NOT maximal rank
at d4: A_8 and A_10 have dimension 8, while its factor A_9 has dimension
7. Therefore the d5 all-powers result is NOT a surviving uniform pattern.

Complete minimal generators of the initial ideals are retained as exponent
vectors in `r7-resj-hilbert-betti-exact-d4-d5-20260915.json`:

    d4 weighted reverse lex: 20; d4 weighted lex: 23;
    d5 weighted reverse lex: 81.

Weighted degree is compared first; the ordered variables are q1,q2,...,c.
In each degree, echelon pivots are precisely the possible leading monomials
of the ideal slice. Collecting pivots through top+max(weight) and removing
multiples gives the entire initial ideal: above that bound every monomial
has a proper variable divisor already in I. The independent finite staircase
count reproduces H_A exactly. No Buchberger/Groebner-basis algorithm over Q
is used. The d5 initial ideal contains q1^10,q2^7,q3^6,c^5. Initial-ideal
membership must NOT be confused with actual variable nilpotence: q1^10
is a leading monomial, whereas q1 first vanishes at power 22.

## 4. All-degree theorem and the hostile d7 boundary

The separately committed `r7-resj-low-jet-structure-20260915.md` proves for
EVERY d>=4, including d7 and all larger d, with n the origin maximal ideal,

    dim n/n^2 = d-1,     dim n^2/n^3 = d(d-1)/2-1,
    (I_d+m^3)/m^3 = K*c^2.                                (3)

Proof: weights exclude every linear term and every quadratic except c^2;
the coefficient of c^2 in R_(2d) is R5's proven all-d unit. Its norm is
independently rederived by the original-equation symbolic oracle. Hence
the number of local algebra generators grows with d: no bounded algebra-
generator presentation works uniformly. This DOES NOT refute a bounded-rank
module over a small subalgebra, the two-row companion module, or a regular
sequence contained in I_d. The full tangent-cone ideal is not determined
by (3); only its first quadratic layer is.

The current T9 residual-module note, section 3, separately records EXACT
b^3 not in I_7 and b^4 in I_7, both roots, with the characteristic-zero
kernel certificate of job 21750701 (SHA256
`e6aa40b2dc4f6e7a040fdd52a2c8e2e1a27d97346078b1f2d713859630abfd01`).
This is imported evidence, NOT a certificate rerun here. Thus our d4,d5
b-index 3 is expressly not extrapolated to the required hostile degree.
No new full characteristic-zero Betti/Hilbert tables at d6..10 are claimed.
The symbolic theorem (3), rather than a finite table, covers higher d.

## 5. Reproduction and outcome ledger

Run from this notes directory, with Python/SymPy and C++17/GMP installed:

    python3 check_r7_resj_low_jet.py
    python3 check_r7_resj_hilbert_completion.py --output d4.json
    python3 check_r7_resj_hilbert_completion.py --degree 5 --extended --output d5.json

Default d4 checks both term orders, with the full/direct mode in weighted
lex. The optional d5 replay uses the explicit source transformation in the
runner: columns are sorted by sparsity before exact elimination. A column
permutation cannot change a matrix rank. The transformed source is hashed.
The exact source committed at b91d821 has SHA256
`66ff66577f58db83e99c228634f83acfd88c9e7942db12f4f75bde41371438b4`;
the transformed source has SHA256
`81b2b0ec11e35b849ab7c3fd85ea53b05d9d49df4879c591fcaf47b9e57137c0`.
The retained result file has SHA256
`95b852bb06531b5d4d53fb979c3bff68c60fa976827ae6443231444e3e2397c2`.

Measured runs: d4 engine 0.175 s / full-direct lex 0.774 s, excluding
compilation; d5 sparse exact engine 307.198 s. The initial unpermuted d5
calibration took 626.268 s (exceeded the intended optional ten-minute cap);
it is not the prescribed bounded replay. Its complete output agrees with
the sparse run, excluding elapsed time. The runner enforces a 550 s cap on
the optional d5 engine. Earlier unfinished direct d5 attempts furnish no
additional certificate. No compute process is left running for later delivery.

All d5 modular predictions tested here survived exact confirmation; the
previous exact-timeout gap is closed at d5. New failures identified exactly:
no-overlapping-shift resolution; a constant type-4 extrapolation; any fixed
algebra-generator bound. Previously refuted full-algebra CI/ACI/Gorenstein/
level descriptions remain refuted. Neither the all-d Hilbert fingerprint nor
the all-d maximal-rank hypothesis is promoted by these computations.

## First gap

Uniform finite colength is not proved by this continuation. The next viable
mechanism is a full-length regular sequence CONTAINED in the actual ideal:
for example the current CI_d prefix R_(2d),...,R_(3d-2), whose all-d height
is still unproved, or an equivalent complete support argument for the
companion module. CI_d alone would suffice; maximal-rank statements are
needed only for the finer proposed Hilbert function. A comparison CI is
not the actual prefix, and a fixed-size module is not a small algebra.
This leaves the active prefix/support workers' task intact rather than
repeating their finite-colength computations.

## Controls

Every original equation, c=0, all coordinate-zero strata and both roots
are retained. The d3 exceptional c-axis is not falsely excluded: the
all-d norm calculation retains its d-3 factor. The d7 b^3 failure is
explicitly carried as an imported exact hostile control. No polynomial
descent, perfect-power, corner coverage, or actual Keller-pair conclusion
is inferred, so the Abhyankar/completion/finite-row chart controls are not
new applicability claims here. No independent referee, repository-wide
gate, main/max write, or status promotion is asserted.
