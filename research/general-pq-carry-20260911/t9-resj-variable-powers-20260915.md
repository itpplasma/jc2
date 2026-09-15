# T9: least variable powers in I_d, row supports and socle monomials, d = 4..9

**Scope and hypotheses.** Same objects as
`t9-resj-module-membership-20260915.md` (the corrected normalized GGV
equation (9),(11) of `h2ii-family-resj-astra-20260914.md`, q monic of
degree d = j+1, q'(0) = 0, q(0) = c, deg A = 2d, BOTH leading roots
through K = Q(w), w^2 = 3d; the rows R_e = [y^(4d-e)]E, 2d <= e <= 4d-4,
the unit eta_d, the free rank-two S-module (13) over S = K[q1..q_(d-2)]
of `r5-resj-miner-astra-20260914.md` sections 2-3, 8). The residual
ideal is I_d = (R_(2d), ..., R_(4d-4)) in K[q1..q_(d-2), c]; since
S[c]/(phi) is free over S with basis (1, c) and I_d/(phi) is the module
(13), f in I_d iff f mod phi lies in (13): a K-linear question at one
weight. Everything here is finite computation at fixed d; nothing is
claimed for the uniform statement V(I_d) = {0} (equivalently (Res_j)
through the reviewed zero-locus equivalence) or for any d not listed.

Checker: `check_t9_resj_variable_powers.py` (imports the module-membership
checker for the rows and the module; python-flint 0.9.0; 12 PASS in 40 s:
d = 4, 5, 6 exact, digests in `RECORDED`; the Froberg series against the
Groebner Hilbert functions at d = 4..7). Cluster driver
`t9_resj_vp_cluster_job.py` (section 9).

    TERMINAL CLAIM (uniform, NOT addressed here): V(I_d) = {0} for every
      d >= 4, i.e. I_d contains a power of every variable q_1, ..., q_(d-2), c.
    ESTABLISHED (fixed d): I_d is (q,c)-primary at d = 4..7 with socle
      weights s(d) = 14, 21, 30, 39 (exact), and at d = 8 modulo 30071
      with s(8) = 49 (job 21750702; the upper bound s(8) <= 49 is exact
      once the weights 50..57 are spanned, job 21750755, section 9).
    QUESTION of this note: for every variable v, the least N_v with
      v^(N_v) in I_d; which rows certify it; a basis of the top socle;
      and every pattern holding at all computed d.
    ANSWER (sections 3-6): N_v(d) = floor(s(d)/wt(v)) + 1 for EVERY
      variable at d = 4..8, because I_d contains NO monomial of weight
      <= s(d) (exact at d <= 6, modular at d = 7, 8 and d = 9 up to the
      weight reached) while it contains every element of weight > s(d);
      every minimal row support of v^(N_v) is a full-row-rank spanning
      set; the standard monomials of the top socle are the HF(s) smallest
      monomials of weight s(d) in the weighted degrevlex order at
      d = 4..7 but NOT at d = 8 (an order-dependent pattern that breaks).
    FIRST GAP (for the terminal claim): no mechanism; the exponent of
      every variable is set by the socle weight alone, so a uniform
      certificate v^N in I_d must prove HF(t) = 0 for t > s(d), i.e. the
      Artinian property itself. The monomial dichotomy is a constraint on
      any such proof: nothing below weight s(d)+1 is a monomial. The
      sharpest form found (section 7, P5/C8): HF(S[c]/I_d) is the
      truncated Froberg series of a GENERIC sequence of the row weights
      at every computed weight, d = 4..9; so the statement to prove is
      that the rows form a Froberg (maximal-rank) sequence.
    FALSIFIER of this note's positive statements: a monomial of weight
      <= s(d) in I_d at some computed d (exact certificate: a verified
      cofactor identity), or a row subset containing v^(N_v) without full
      row rank at its weight.
    FORBIDDEN INFERENCES: modular nonmembership as characteristic-zero
      nonmembership (only the exact functionals of section 2 prove it);
      modular membership as characteristic-zero membership; a monomial
      basis of the socle as a canonical object (it depends on the order;
      the order-free invariant is the set of monomials with zero class);
      fixed-d data as a uniform statement.
    CHECK: exact linear algebra at one weight over K (section 2).

## 1. Predictions (written before the computation) and outcomes

P1 N_(q_r)(d) <= floor(s(d)/r) + 1 always (trivial from the socle
   weight), with equality for the top variable r = d-2 and STRICT
   inequality for r = 1 at every d >= 4. OUTCOME: the bound and the
   equality for r = d-2 are TRUE; the strict inequality is FALSE at every
   computed d: q_1^(s(d)) is not in I_d, N_(q_1) = s(d) + 1 (exact at
   d = 4, 5, 6; modular at d = 7, 8).
P2 N_c(d) = floor(s(d)/d) + 1 at every computed d. OUTCOME: TRUE
   (4, 5, 6, 6, 7 at d = 4..8).
P3 Unlike b^3, the minimal supports of q_1^(N) do not have full row rank
   at their weight. OUTCOME: FALSE. Every minimal support found (sections
   5) has full row rank at its weight: the certificates are spanning
   statements, exactly as for b^3.
P4 The weight-s(d) socle is spanned by standard monomials in q_(d-2),
   q_(d-3), c only. OUTCOME: FALSE as stated (q_1 appears already at
   d = 4: q1^2 c^3). What holds at d = 4..7: the standard monomials are
   the HF(s) smallest monomials of weight s(d) in wp(1..d-2, d)
   degrevlex, i.e. the c-richest ones (section 6); this breaks at d = 8
   (two q1-heavy c^4 monomials are leading monomials). What holds at
   every computed d: NO monomial of weight s(d) has zero class
   (section 4).
P5 (formulated at 07:50 on 15 September, after the data of d = 4..8 up to
   weight 47 and d = 9 up to weight 41 were in, BEFORE the remaining
   cells; see section 8, C8). The Hilbert function of S[c]/I_d is the
   truncated Froberg series of a generic sequence of 2d-3 forms of
   weights 2d, ..., 4d-4 in the d-1 variables of weights 1, ..., d-2, d:
       HF_d(z) = | prod_(e=2d)^(4d-4) (1 - z^e) / ((1 - z^d) prod_(r=1)^(d-2) (1 - z^r)) |
   (truncation at the first coefficient <= 0). Predicted, not yet
   computed at formulation time: HF(48) = 906 at d = 8; at d = 9,
   HF(42..61) = 7025 7503 7967 8407 8809 9163 9462 9684 9820 9858 9775
   9560 9200 8672 7963 7064 5949 4613 3044 1228, socle weight s(9) = 61,
   colength 215702 (job 21750703), and HF(62) = 0. OUTCOME: HF(48) = 906
   at d = 8 TRUE (job 21750754, 07:55); at d = 9 TRUE at the weights
   42, 43, 44, 45 reached by job 21750757 by 08:30 (7025 7503 7967 8407);
   s(9) and the rest pending (jobs 21750703, 21750757).

## 2. Method: two pictures of one weight, and what is exact

Two K-linear systems are used at a weight t, both built from my own
rows (the module-membership checker's `build_rows`, `build_module`):

- the MODULE picture: columns = monomial multiples of the 4d-8
  generators of (13), rows = the q-monomials of weight t (first
  component) and c times the q-monomials of weight t-d (second);
- the RING picture: the Macaulay matrix of (R_(2d), ..., R_(4d-4)) in
  K[q,c] at weight t, rows = all monomials of weight t in
  (q1, ..., q_(d-2), c) with wt(q_r) = r, wt(c) = d. This is the picture
  of the Singular/Macaulay2 Groebner bases and of the order
  wp(1, ..., d-2, d) (weighted degree, ties by reverse lexicographic
  order on (q1, ..., q_(d-2), c)).

Both have the same cokernel S[c]/I_d at weight t (the ring rows of
c-degree >= 2 reduce modulo the monic phi). Principles, in addition to
(L1)-(L3) of the module-membership note:

(L1) full row rank modulo a split prime at one embedding: the columns
     span the whole weight-t component over K (EXACT membership of every
     weight-t element, both roots).
(L3') generic exact functional. The pivot structure of the Q-doubled
     system is chosen modulo a 62-bit prime; a random small-integer
     combination of the R2 - rank free rows is solved exactly (flint
     Dixon) into a rational vector y with y*M' = 0, verified in exact
     integer arithmetic. For a ring monomial m = c^k m', reduced modulo
     phi to (s0, s1) (module picture) or taken as a unit vector (ring
     picture), y(m) != 0 or y(w m) != 0 certifies m NOT in I_d, at both
     roots (the doubling keeps both embeddings, as in the module note).
     One functional per weight certifies every monomial in its support;
     a monomial outside the support is undecided by that functional, never
     claimed. In every case computed the support is FULL.
(L4) cofactor reconstruction (multimodular, rational reconstruction) with
     exact verification in K[q,c], including the lift through phi: EXACT
     membership when the row rank is not full. Not needed in the end: every
     membership found is at a weight of full row rank.
(M)  standard monomials and zero-class monomials, MODULAR at one
     embedding: Y = a basis of the left kernel mod p (nullspace of the
     transpose); the standard monomials of the order are the columns of Y,
     taken in ascending monomial order, that are pivot columns of its rref;
     the monomials of zero class are the zero columns of Y. HF_p(t) >=
     HF_K(t) (L2), so a nonzero class mod p is only modular evidence; the
     exact statement is (L3').

Sizes (ring picture rows x columns at the socle weight): d = 4: 20 x 18;
d = 5: 102 x 97; d = 6: 594 x 620; d = 7: 2993 x 3166; d = 8 (weight 49):
section 9; d = 9: section 9.

## 3. Least powers N_v(d): every variable enters at the first weight above the socle

N_v(d) = least N with v^N in I_d; wt(q_r) = r, wt(c) = d; c^N is reduced
modulo phi = c^2 + ell c + h before the test. The membership at N_v is
EXACT by full row rank (L1) at every entry; the nonmembership at N_v - 1
(and at every smaller N) is EXACT where the exact functional of the
weight (N_v - 1) wt(v) exists (section 4), MODULAR otherwise.

| d | s(d) | q1 | q2 | q3 | q4 | q5 | q6 | q7 | c | rule floor(s/wt)+1 | status |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|:--|:--|
| 4 | 14 | 15 | 8 | | | | | | 4 | holds for all v | EXACT (in and out, both roots) |
| 5 | 21 | 22 | 11 | 8 | | | | | 5 | holds | EXACT |
| 6 | 30 | 31 | 16 | 11 | 8 | | | | 6 | holds | EXACT |
| 7 | 39 | 40 | 20 | 14 | 10 | 8 | | | 6 | holds | EXACT (in: weights 40..46 spanned; out: exact functionals at every weight 14..39, job 21750752, section 4) |
| 8 | 49 | 50 | 25 | 17 | 13 | 10 | 9 | | 7 | holds | in: EXACT for q1^50, q2^25, q5^10 (weight 50), q3^17 (51), q4^13 (52) by full row rank (job 21750755); q6^9 (54), c^7 (56) EXACT once job 21750755 reaches those weights (MODULAR meanwhile: the GB mod 30071 has HF(t) = 0 for t > 49); out: MODULAR (jobs 21750753/4, section 4) |
| 9 | >= 58 exact; 61 predicted (P5) | 62 | 31 | 21 | 16 | 13 | 11 | 9 | 7 | predicted from s(9) = 61 and C4, not computed | pending: job 21750757 (modular monomial-freeness, weights 18..60 in order, reached weight 45 at writing); the d = 9 Groebner basis 21750703 gives s(9) |

Reading of the table: for every variable the exponent is the first one
whose weight exceeds s(d); no variable power enters earlier. This is a
computation, not a counting consequence: at d = 4, 5 the module columns
are independent at every weight <= s (HF = rows - cols), at d = 6, 7, 8
they are dependent from weight 27, 31, 35 on (the Koszul syzygies of
section 7), and in both cases the nonmembership of every pure power is
the monomial dichotomy of section 4.

Cross-check with the b-power table of the module note: b has weight
2d-1 and N_b = 3, 3, 3, 4, 4 at d = 4..8 = floor(s(d)/(2d-1)) + 1
(14/7 -> 3, 21/9 -> 3, 30/11 -> 3, 39/13 -> 4 since 39 = s, 49/15 -> 4),
so b behaves exactly like a variable of weight 2d-1: b^N is out at
N(2d-1) <= s(d) and in above (b^3 at d = 7 is the weight-39 case, exact
by the cluster certificate 21750701).

## 4. The monomial dichotomy: a monomial lies in I_d iff its weight exceeds s(d)

For every computed d and every weight t <= s(d), NO monomial of K[q,c]
of weight t lies in I_d (in particular no pure power of any variable and
no c^k times a q-monomial), while every element of weight > s(d) does.

| d | weights tested | ring monomials per weight (first..last) | in I_d | status of "none in I_d" | HF (62-bit prime, embedding +) vs Groebner basis mod 30071 |
|---:|:--|:--|---:|:--|:--|
| 4 | 8..14 (all) | 9..20 | 0 | EXACT: one exact functional per weight, full support (heights 118..615 bits) | equal at every weight |
| 5 | 10..21 (all) | 20..102 | 0 | EXACT (heights 216..3400 bits) | equal |
| 6 | 12..30 (all) | 44..594 | 0 | EXACT (heights 216..17260 bits; weight 30: the socle functional has all 594 monomials in its support) | equal |
| 7 | 14..39 (all) | 83..2993 | 0 | EXACT at every weight: one exact functional per weight with full support (job 21750752; heights 279..99644 bits, sha256 per weight in the transcript) after the modular pre-screen at both embeddings | equal (83 101 122 ... 170 54) |
| 8 | 16..49 (all) | 157..15043 | 0 at every weight (jobs 21750753/4) | MODULAR (62-bit prime, embedding +; weight 49 also at the embedding -, job 21750758) | equal at every weight (full list section 9); HF(45) = 1786 = the module note's value |
| 9 | 18..45 (reached at writing, job 21750757 running to 60) | 277..16507 | 0 at every weight 18..45 | MODULAR | Groebner basis pending (job 21750703); HF = Froberg series at 18..45 (section 7) |

Equivalently: the class of every monomial of weight <= s(d) in
S[c]/I_d is nonzero. This is the order-free content behind "which
monomials span the socle": at weight s(d) EVERY monomial has nonzero
class, and any HF(s) of them in general position form a basis.

Why this is not a counting triviality. At d = 4, 5 the module columns
are independent at every weight <= s (HF = rows - cols in the module
picture, module note section 4), so a monomial in I_d would be an
S-combination of the rows with no freedom; still a computation. At
d = 6, 7, 8 the module columns are dependent from weight 27, 31, 35 on
(the module note's rank deficiencies; in the ring picture the Macaulay
columns are dependent from weight 4d+1 on for the trivial Koszul reason
R_e R_f = R_f R_e, which is why the ring-picture "generic" count is not a
useful baseline) and the ideal still contains no monomial. The pattern is
the same at every d computed; it is NOT proved for any d beyond those
listed.

## 5. Minimal row supports: spanning statements only

Which subsets of the rows {R_e : 2d < e <= N wt(v)} (phi always present)
already contain v^(N_v) in the S-span? MODULAR search at one embedding
(necessary rows first: e is necessary iff the full set without e loses
the target; then all subsets containing the necessary rows by increasing
size, supersets of found minimal sets skipped); each found support is
tested for full row rank at its weight, which makes it EXACT (L1).

| d | v^N (weight) | rows available | necessary | minimal supports | full row rank |
|---:|:--|:--|:--|:--|:--|
| 4 | q1^15 (15) | 9..12 | 9,10,11 | {9,10,11} | all |
| 4 | q2^8 (16), c^4 (16) | 9..12 | 9,10 | {9,10,11}, {9,10,12} | all |
| 5 | q1^22, q2^11 (22) | 11..16 | all six | {11..16} | all |
| 5 | q3^8 (24) | 11..16 | 11 | the five 5-subsets of {11..16} containing 11 | all |
| 5 | c^5 (25) | 11..16 | none | {11,12,13,14}, {11,12,13,15}, {11,12,14,15,16}, {11,13,14,15,16}, {12,13,14,15,16} | all |
| 6 | q1^31 (31) | 13..20 | 13..19 | {13..19} | all |
| 6 | q2^16, q4^8 (32) | 13..20 | 13..16 | {13..19}, {13..18,20}, {13..17,19,20}, {13..16,18,19,20} | all |
| 6 | q3^11 (33) | 13..20 | none | {13..18}, {13..17,19}, {13..17,20}, and the five 7-subsets omitting one of 13..17 from {13..20} | all |
| 6 | c^6 (36) | 13..20 | none | 18 minimal subsets: {13,14,15,16,17}, {13,14,15,16,18} and sixteen 6-subsets (251 tests, transcript) | all |
| 7 | q1^40, q2^20, q4^10, q5^8 (40) | 15..24 | all ten | {15..24} | all (2665 rows) |
| 7 | q3^14, c^6 (42) | 15..24 | | not computed (local 10-minute cap; each subset test 30-45 s) | |

Every minimal support has full row rank at its weight (every subset that
contains v^(N_v) contains the whole weight component): as for b^3 in the
module note, the certificates carry no variable-specific structure and
there is no cofactor shape to extrapolate. What does recur: at the first
weight above the socle (s+1: q1^(s+1)) essentially all rows are needed
(all but the last, R_(4d-4), at d = 4, 6; all at d = 5, 7), and the
number of rows that can be dropped grows with the weight above s(d)
(the b^3 supports of the module note are the case weight 3(2d-1), d <= 6).

## 6. Socle monomials: the c-richest monomials of weight s(d)

Standard monomials of weight s(d) of S[c]/I_d for the order
wp(1, ..., d-2, d) (weighted degrevlex, c last): linear algebra (M) at
one embedding modulo the 62-bit split prime, compared with Singular's
kbase(std(I)) modulo 30071 at the root w -> +sqrt(3d) (d <= 7 locally,
both roots at d = 7; d = 8 on the cluster, job 21750756). The two agree
at every d where both exist. Exponents are over (q1, ..., q_(d-2), c).

| d | s | HF(s) | standard monomials at weight s | = the HF(s) smallest monomials of weight s in wp order | segment property at lower weights |
|---:|---:|---:|:--|:--|:--|
| 4 | 14 | 2 | q2 c^3, q1^2 c^3 | yes | holds at every weight 8..14 |
| 5 | 21 | 6 | q1 c^4, q3^2 c^3, q1 q2 q3 c^3, q1^3 q3 c^3, q2^3 c^3, q1^2 q2^2 c^3 | yes | holds at 18..21, fails at 13, 15, 16, 17 |
| 6 | 30 | 1 | c^5 | yes | holds at 28..30, fails at 15..27 |
| 7 | 39 | 54 | c^5 times all 5 q-monomials of weight 4, c^4 times all 37 q-monomials of weight 11, c^3 times the 12 smallest of the 141 q-monomials of weight 18 (q3 q5^3, q1 q2 q5^3, q1^3 q5^3, q4^2 q5^2, q1 q3 q4 q5^2, q2^2 q4 q5^2, q1^2 q2 q4 q5^2, q1^4 q4 q5^2, q2 q3^2 q5^2, q1^2 q3^2 q5^2, q1 q2^2 q3 q5^2, q1^3 q2 q3 q5^2) | yes (both embeddings; both roots by kbase) | holds at 39 only, fails at 17..38 |
| 8 | 49 | 468 | Singular kbase mod 30071 at BOTH roots (job 21750756, identical lists) and linear algebra mod the 62-bit prime at both embeddings (job 21750758, identical): q1 c^6; c^5 times all 26 q-monomials of weight 9; c^4 times 161 of the 163 q-monomials of weight 17 (NOT q1^15 q2 c^4, q1^17 c^4); c^3 times 280 of the 612 q-monomials of weight 25 (not the smallest 280: q1^19 q6 c^3, q1^17 q2 q6 c^3, q1^15 q2^2 q6 c^3, q1^13 q2^3 q6 c^3, q1^11 q2^4 q6 c^3, q1^9 q2^5 q6 c^3, q1^16 q3 q6 c^3 are leading monomials; the nine replacing standard monomials are q1 q2^2 q3^2 q4 q5^2 c^3, ..., q1 q2^5 q4 q5^2 c^3; transcripts) | **NO**: the 468 smallest would be 1 + 26 + 163 + 278; the nine largest-but-not-standard monomials are exactly the q1-heaviest ones (q1^a with a >= 15, or q1^(19-2k) q2^k q6) | not computed |

At d = 4..7 the socle basis is "generic" (the socle functionals are in
general position with respect to the wp order, so the standard monomials
are simply the smallest monomials: the highest c-power, then the highest
q_(d-2)-power, ...), and the segment property holds at the top weights
only (the last 7, 4, 3, 1 weights at d = 4, 5, 6, 7), never for the
initial ideal as a whole. At d = 8 it FAILS at the socle weight itself
(P4 and the conjecture C6 below are refuted there, by Singular at both
roots and by the linear algebra at both embeddings modulo the 62-bit
prime, job 21750758, with the same nine monomials): the q1-heavy
monomials q1^17 c^4, q1^15 q2 c^4, q1^(19-2k) q2^k q6 c^3 (k = 0..5) and
q1^16 q3 q6 c^3 are leading monomials of elements of I_8 of weight 49,
while they are outside I_8 (section 4). Since a leading monomial q1^a
(times c^k q6^l) of weight s(8) signals an element of I_8 with a pure
q1-power leading part, this is where the initial ideal in_wp(I_8) first
departs from the "generic" segment shape, at the variable of smallest
weight. The socle basis carries no order-free structure beyond
section 4 (every monomial of weight s has nonzero class).

## 7. The Hilbert function of S[c]/I_d is the Froberg series of a generic sequence

Let HF_d(t) = dim_K (S[c]/I_d)_t. For a sequence of m generic forms of
degrees e_1, ..., e_m in n standard variables, Froberg's conjecture says
that the Hilbert series is the truncation

    | prod_i (1 - z^(e_i)) / prod_j (1 - z^(w_j)) |      (w_j = 1)

at the first coefficient <= 0 (a theorem for n <= 2, for n = 3 by Anick,
for m <= n+1 by Stanley; open in general). The same expression with the
variable weights w_j is the Koszul expectation for weighted generic
forms; it is used here as the DEFINITION of "the generic series", not
as a quoted theorem. For the rows: m = 2d-3 forms of weights
2d, 2d+1, ..., 4d-4 in n = d-1 variables of weights 1, ..., d-2, d. For
d = 4..20 the coefficients turn negative right after the socle weight
(table), so the truncation is finite there; a general-d proof of
finiteness (e.g. that the expression is a polynomial, which needs a
distinct numerator multiple for every variable weight) is not given.

Observation (P5; `froberg_prediction` in the checker): at every weight
computed so far the Hilbert function of S[c]/I_d equals this series,

| d | Froberg socle weight | HF at s | colength | observed (Groebner mod 30071 / own nullities mod the 62-bit prime) |
|---:|---:|---:|---:|:--|
| 4 | 14 | 2 | 66 | equal at all 15 weights (exact HF by counting) |
| 5 | 21 | 6 | 338 | equal at all 22 weights |
| 6 | 30 | 1 | 1709 | equal at all 31 weights |
| 7 | 39 | 54 | 8621 | equal at all 40 weights |
| 8 | 49 | 468 | 43133 | equal at ALL 50 weights 0..49 (Singular GB mod 30071, job 21750756: the full list in section 9; own nullities mod the 62-bit prime at 16..49, jobs 21750753/4); the weight 48 was predicted (P5) as 906 before job 21750754 reached it: 906 |
| 9 | 61 | 1228 | 215702 | equal at the 28 weights 18..45 (job 21750757), of which 42..45 were predicted in P5 before computation; the weights 46..61, s(9) and the colength (jobs 21750757, 21750703) are the open predictions of P5 |
| 10 | 74 | 2648 | 1074496 | not computed |
| 11 | 88 | 2418 | 5339588 | |
| 12 | 102 | 125175 | 26509632 | |
| 13..20 | 118 135 153 172 192 213 235 257 | | | |

(the module note's counting bound g(d) = 14 21 29 38 48 58 70 82 94 107
121 136 151 167 184 is the floor; the Froberg socle weight exceeds it by
0 0 1 1 1 3 4 6 8 11 14 17 21 25 29 for d = 4..18.)

Stepwise form (Singular, `--stepwise`, mod 30071 at BOTH roots, d = 4..7;
the weighted first Hilbert series of every prefix ideal
(R_(2d), ..., R_e), e = 2d..4d-4, expanded to weight s(d)+d): every
prefix has the iterated-truncation Hilbert function, i.e. each row R_e
acts with maximal rank in every weight on S[c]/(R_(2d), ..., R_(e-1)).
So the rows are a "Froberg sequence" step by step, not only in the
final count. In particular the first d-1 rows R_(2d), ..., R_(3d-2) (as
many as variables) form a REGULAR sequence (mod 30071, both roots,
d = 4..7): a complete intersection of colength prod_(e=2d)^(3d-2) e /
(d (d-2)!) = 90, 572, 3640, 23256 for d = 4..7 and socle weight
sum e - sum w = 20, 35, 54, 77, which the remaining d-2 rows cut down to
the colengths 66, 338, 1709, 8621 and socle weights 14, 21, 30, 39 with
maximal rank at every step. A uniform proof of (Frob_d) therefore splits
into (CI_d): the first d-1 rows are a regular sequence, and (MR_d): each
later row has maximal rank on the quotient; both are OPEN for general d.

Exactness. HF_K(t) <= HF_p(t) at every weight (L2), so the series is an
EXACT upper bound of HF_K wherever it was computed mod p; it is an exact
lower bound at d = 4, 5 (counting, rows - cols) and, for every d, the
coefficientwise inequality HF >= |series| is Froberg's lower-bound
theorem in the standard grading (its weighted analogue by the same
Koszul argument is not quoted here as a theorem). The equality
HF_K = series is therefore EXACT at d = 4, 5 and MODULAR (two primes,
both roots at d <= 7) at d = 6..9 in this note.

The colengths 66, 338, 1709, 8621, 43133 of the module note are exactly
the sums of the truncated series. Where the truncation is finite, the
statement

    (Frob_d)  HF_d = the truncated Froberg series

implies V(I_d) = {0} with the explicit socle weight above, and hence
(Res_j) at d = j+1 through the reviewed zero-locus equivalence. (Frob_d)
would follow from maximal rank at every step: for each e in increasing
order, multiplication by R_e on S[c]/(R_(2d), ..., R_(e-1)) has maximal
rank in every weight (a "Froberg sequence"; the iterated truncations
|...|(1 - z^e)| then give the series, and for the row weights they agree
with the single truncation at d = 4..12, checked directly). The rows are
far from generic, being the coefficients of one equation, so this would
be a theorem about these particular rows. In this reading the module
note's observed "rank deficiencies" 1, 2, 5, 9, 17, 28, 46, 71 from
weight 4d+3 on (d = 7) are exactly the counts a generic sequence has
(the trivial Koszul syzygies R_e R_f = R_f R_e and their consequences),
not a special degeneracy of the rows: the computed HF equals the series
at every weight. Nothing here proves (Frob_d) for any d beyond the computed
ones; it is the sharpest form of the conjecture V(I_d) = {0} found so far
and it is falsifiable at every new weight (weight 48 of d = 8 and every
weight >= 42 of d = 9 were predicted before computation, P5).

## 8. Patterns holding at every computed d (conjectures, not proved)

C4 (monomial dichotomy). A monomial m of K[q1, ..., q_(d-2), c] lies in
    I_d iff wt(m) > s(d). Computed: d = 4, 5, 6, 7 EXACT at every weight
    2d..s(d) (both roots; d = 7 by the 26 cluster functionals of job
    21750752), d = 8 modular (weights 16..49), d = 9 modular at 18..45.
    Consequences at those d: N_v(d) = floor(s(d)/wt(v)) + 1 for every
    variable and N_b(d) = floor(s(d)/(2d-1)) + 1; every certificate
    "v^N in I_d" has weight > s(d), i.e. is a spanning statement (C5).
    This says nothing about the initial ideal in(I_d) of a term order,
    which does contain monomials of weight <= s(d) as leading monomials
    (q1^17 c^4 at d = 8, section 6); it excludes only certificates that
    put a monomial itself into I_d below weight s(d) + 1.
C5 (spanning supports). Every inclusion-minimal set of rows whose S-span
    contains v^(N_v) has full row rank at weight N_v wt(v); the cofactors
    of any such certificate are those of an arbitrary element of that
    weight. Computed: d = 4, 5, 6 (all variables), d = 7 (four variables).
C6 (generic socle basis) REFUTED at d = 8. The wp-standard monomials of
    weight s(d) are the HF(s(d)) smallest monomials of that weight at
    d = 4..7 (d = 7 at both embeddings and both roots), but NOT at d = 8
    (Singular kbase mod 30071: two c^4 monomials and several c^3 monomials
    heavy in q1 are leading monomials, section 6). Not order-free in any
    case; C4 is the order-free statement.
C7 (growth). s(d) = 14, 21, 30, 39, 49 at d = 4..8 (the last modular),
    increments 7, 9, 10, 10; with the module note's g(d) = 14, 21, 29, 38,
    48 (exact lower bound) the defect s - g is 0, 0, 1, 1, 1. Hence
    N_(q_1)(d) = s(d) + 1 grows like d^2/log d (module note section 6) and
    N_c(d) = floor(s(d)/d) + 1 = 4, 5, 6, 6, 7 grows without bound: the
    Nullstellensatz exponent of every variable is unbounded in d.

C8 (Froberg, section 7). HF(S[c]/I_d) is the truncated Froberg series
    of a generic sequence of the row weights; in particular s(d) is the
    truncation point (14, 21, 30, 39, 49, 61, 74, 88, 102, ...) and the
    colength its sum. Computed: d = 4..8 at every weight 0..s(d)
    (Groebner mod 30071; d = 8 also mod the 62-bit prime at 16..49), d = 9
    at every weight finished by job 21750757 (section 9), in every case
    after the prediction P5 where the cell was not yet known. Stepwise
    (each prefix ideal of maximal rank) at d = 4..7, both roots. This
    refines the module note's C1
    (s = g + delta) to an exact law and contains the growth statements
    C3 and C7 and the "if" direction of C2 (weight above s(d) implies
    membership); it says nothing about nonmembership below s(d) (C4).

What this means for the terminal claim V(I_d) = {0}. Since every
variable enters I_d exactly at the first weight above the socle, a
uniform certificate "v^N in I_d" is the same problem as the Artinian
property itself (HF(t) = 0 for t > s(d)); no variable, no row subset and
no exponent carries structure below that. A uniform proof must therefore
either (i) show that the rows R_e generate every weight in a window
[s(d)+1, s(d)+d] for some explicit s(d) (with the counting floor g(d) as
the least possible s), which is a rank statement about the module
columns that fails to be "generic" from d = 6 on, or (ii) exhibit the
finite colength by a mechanism that does not go through weights at all
(a triangular structure, a positivity or a valuation argument). The
data exclude nothing of the second kind. The candidate for (i) is
(Frob_d), section 7: the rows behave as a generic sequence, so the
statement to prove is maximal rank of multiplication by each row on the
quotient by the earlier ones, in every weight, for every d.

## 9. Computations, transcripts, cluster jobs

Environment: python-flint 0.9.0 locally (0.8.0 in the acluster `cas`
env), Singular 4.4.1, local cap 600 s per run. Transcripts of the cluster
jobs are committed under `controller-uniform/cas-pipeline/t9-resj/`
(`<job>-<id>.run.txt`, sha256 below); nothing above 2 MB is committed.

Regression (`python3 check_t9_resj_variable_powers.py`, 12 PASS, 40 s):
(a) d = 4, 5: one exact functional per weight 2d..s with full support
(module picture, evaluated on every ring monomial); d = 6: the weights
28 and 30 (the socle functional, 594 monomials, height 17260 bits);
digests in `RECORDED` (seed 1, certificate prime 4611686018427388039);
(b) for every variable, v^(N_v) in I_d by full row rank at weight
N_v wt(v) at both embeddings, v^(N_v - 1) outside by (a); (c) the
standard monomials of weight s(d) equal the HF(s) smallest monomials and
Singular's kbase (recorded in `KBASE`, an independent oracle: Singular's
std/kbase at another prime); (d) the minimal row supports at d = 4, 5;
(e) the Groebner Hilbert functions mod 30071 at d = 4..7 (recorded in
`GB_HF`) and the own nullities at d = 4, 5, 6 at every weight equal the
truncated Froberg series, with socle weights = truncation points.
Options: `--d D --weights A B [--exact]` (monomial-freeness transcript),
`--d D --var V [--N N] [--supports]`, `--d D --froberg` (the prediction
for any d), `--d D --stepwise` (the Singular prefix-ideal oracle).

Cluster transcripts (sha256): `t9-resj-d7cert-21750701.run.txt`
daaaa918..., `t9-resj-d8sing-21750702.run.txt` a9d9988e...,
`t9-vp-d7exact-21750752.run.txt` bf73fd32..., `t9-vp-d8mf-a-21750753.run.txt`
5fb5fd1c..., `t9-vp-d8mf-b-21750754.run.txt` 1da886cf...,
`t9-vp-d8full-21750755.run.txt` 3c6c320a... (partial, job running),
`t9-vp-d8kbase-21750756.run.txt` 10eb7f73..., `t9-vp-d9mf-21750757.run.txt`
b036607c... (partial, job running), `t9-vp-d8socle-21750758.run.txt`
42a27715... (full digests: `sha256sum` of the committed files).

Local transcripts (scratch scripts on top of the checker's functions):

| computation | result | time |
|:--|:--|--:|
| d = 6, exact functionals at every weight 12..30 (ring picture) | full support at every weight; heights 216..17260 bits | 130 s |
| d = 6, least powers, all variables, both embeddings, exact certificates (single free row) at every N < N_v | as in section 3 | 155 s |
| d = 7, monomials in I_7 mod ...073 at weights 14..39 (ring picture, embedding +) | 0 at every weight; HF equal to the Singular list | 11 + 42 s per weight at the top |
| d = 7, segment property at weights 14..39 | holds at 39 only | 66 s |
| d = 7, Singular kbase mod 30071 at both roots | 54 socle monomials, equal at both roots and equal to the linear-algebra list | 9-10 s per root |
| d = 6, minimal supports (q1, q2, q4: 9-29 s; q3: 256 tests, 248 s; c: 251 tests, 406 s) | section 5 | |
| d = 7, minimal supports of q1^40, q2^20, q4^10, q5^8 (11 tests each) | all ten rows necessary | 260-278 s each |
| d = 7, minimal supports of q3^14, c^6 (weight 42) | exceeded the local cap | |
| d = 4..7, Singular stepwise Hilbert series of the prefix ideals, both roots (`--stepwise`) | every prefix = iterated Froberg truncation (section 7) | 0.1, 0.3, 2, 250 s |
| d = 8, Singular kbase socle monomials (job 21750756) against the 468 smallest monomials of weight 49 (15043 in all) | segment property FALSE: c-degree distribution of the basis (3: 280, 4: 161, 5: 26, 6: 1) versus (3: 278, 4: 163, 5: 26, 6: 1) for the smallest | local, 1 s |
| d = 4..12, Froberg series: single truncation = iterated truncation; polynomial of degree sum e - sum w | true at every d | |

Cluster jobs (acluster, sbatch via `submit_cas_job.sh`, 24 h caps, bundle
= the two checkers + `t9_resj_vp_cluster_job.py`, sha256
53d4936e5ea9789d93ceeff57df3d2fe03a5050c922db5b2c97657c31421f81d; the
kbase bundle 7c49d8fdca206ef4c37304d2b2fe85e496c3b7b7e2ca4c3bafdd160848ef3ce9):

| job | command | limits | status at writing |
|:--|:--|:--|:--|
| 21750752 | `monfree --d 7 --weights 14 39 --exact` | 24 h, 48 G | FINISHED (60 min, 5.7 GB): at every weight 14..39, 0 monomials in I_7 mod ...073 and an exact functional with FULL support (heights 279 .. 99644 bits; sha256 per weight in the transcript; weight 39: 1184 s) |
| 21750753 | `monfree --d 8 --weights 16 44` | 24 h, 64 G | FINISHED (12 min, 2.4 GB): 0 monomials in I_8 mod ...081 at every weight 16..44; HF as in the list below |
| 21750754 | `monfree --d 8 --weights 45 49` | 24 h, 96 G | FINISHED (32 min, 7.0 GB): 0 monomials in I_8 at 45..49; HF(48) = 906, HF(49) = 468 (ring picture 15043 x 16146, rank 14575) |
| 21750755 | `full --d 8 --weights 50 57` | 24 h, 96 G | RUNNING at writing (08:35): weights 50, 51, 52, 53 FULL ROW RANK (13686, 14910, 16256, 17662 rows; 512 s .. 1 h each); 54..57 pending. When all eight are full, HF_K(t) = 0 for every t >= 50 EXACTLY (L2), hence s(8) <= 49, V(I_8) = {0} and b^4 in I_8 exactly |
| 21750756 | `Singular -q t9_vp_d8_kbase_p.sing; ... _m.sing` (both roots, p = 30071, prints the socle monomials and the full HF) | 24 h, 16 G | FINISHED (48 min, 0.4 GB; std 1433 s and 1418 s): both roots dim 0, vdim 43133, socle weight 49, identical HF lists (below) and identical 468 socle monomials (section 6) |
| 21750757 | `monfree --d 9 --weights 18 60` | 24 h, 180 G | RUNNING at writing: weights 18..45 done, 0 monomials in I_9 at every one, HF = Froberg series at every one (the weights 42..45 as predicted in P5) |
| 21750758 | `socle --d 8 --weights 49 49` (bundle e3978efdbd4f1417472028be6bd35467f281ca8f36ca0cae33681be6d2295325) | 24 h, 96 G | FINISHED (21 min, 7.1 GB): both embeddings HF 468, 0 monomials in I_8, segment property FALSE with the same nine monomials as Singular (section 6) |
| 21750703 | (module note) Singular GB d = 9 | 96 h, 180 G | running; gives s(9) |

HF of S[c]/I_8 (Singular GB mod 30071 at both roots, identical, weights
0..49; the ring-picture nullities modulo the 62-bit prime at the
embedding + agree at every weight 16..49). It equals the counting value
rows - cols of the module picture up to weight 34 and exceeds it by
1, 2, 5, 9, 17, 28, 47, 72, 112, 164, 241, 339, 477, 654, 891 at weights
35..49 (the module note's g(8) = 48), and it equals the Froberg series
at every weight (section 7):

    d=8, t=0..49: 1 1 2 3 5 7 11 14 21 27 37 47 63 78 101 124 156 188
         232 275 333 390 462 534 624 710 816 917 1037 1150 1282 1400 1537
         1655 1786 1893 2009 2089 2174 2214 2249 2230 2198 2099 1981 1786
         1560 1251 906 468

HF of S[c]/I_9 (ring-picture nullities modulo the 62-bit prime,
embedding +, job 21750757, weights 18..45 at writing; equal to the
Froberg series at every one of them, the weights >= 42 as predicted in
P5; equal to the counting value up to weight 38 and above it by
1, 2, 5, 9, 17, 28, 47 at weights 39..45):

    d=9, t=18..45: 276 337 411 497 597 711 845 994 1165 1357 1572 1809
         2075 2362 2678 3020 3388 3779 4198 4634 5091 5564 6047 6534 7025
         7503 7967 8407
    Froberg prediction for the rest, t = 46..61: 8809 9163 9462 9684 9820
         9858 9775 9560 9200 8672 7963 7064 5949 4613 3044 1228, then <= 0.

## 10. What is NOT shown

- Nothing uniform in d. Every EXACT line is a finite computation at its
  d, valid at both roots by conjugation; V(I_d) = {0} for all d, and
  (Res_j), stay OPEN. C4, C5, C7, C8 are conjectures; C6 is refuted.
- d = 8 and d = 9: the monomial dichotomy is MODULAR only (one 62-bit
  prime at one embedding, weight 49 of d = 8 at both; the exact
  functionals at d = 8 would need Dixon solves of order 3 x 10^4 and were
  not attempted). s(8) = 49 is modular (48 <= s(8) exact by counting;
  <= 49 exact once job 21750755 spans 50..57, four of the eight weights
  done at writing); s(9) is unknown (>= 58 by counting, 61 predicted).
- The Froberg equality HF_K = series (C8) is EXACT at d = 4, 5 and
  MODULAR at d = 6..9 (section 7); the stepwise maximal-rank property is
  MODULAR (30071, both roots, d <= 7). (Frob_d), (CI_d), (MR_d) are
  conjectures for every d, and P5's remaining cells (d = 9, weights
  46..61, s(9) = 61, colength 215702) are open predictions.
- The minimal supports at d = 7 are known for four of the six variables
  and at d = 8 not at all; every known one is a spanning set.
- The socle bases are order-dependent and the segment pattern C6 is
  refuted at d = 8; nothing order-free about the socle is known beyond
  the monomial dichotomy.
- The hypotheses of the module-membership note are inherited unchanged
  (corrected normalized equation, both roots, all strata; nothing about
  the chart implication or JC2). Controls inherited, not rerun.
