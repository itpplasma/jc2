# T9: membership of b^N in the rank-two residual module (13), d = 4..9

**Scope and hypotheses.** Corrected normalized GGV equation (9),(11) of
`h2ii-family-resj-astra-20260914.md`, q monic of degree d = j+1, q'(0) = 0,
q(0) = c = mu3, deg A = 2d, BOTH leading roots, all free coefficients and
all zero strata retained. The objects are exactly those of
`r5-resj-miner-astra-20260914.md`: the descending presentation of
sections 1-3 (rows R_e = [y^(4d-e)]E, 2d <= e <= 4d-4, weights e), the unit
eta_d of section 8, the free rank-two S-module (13) over
S = K[q1..q_(d-2)] and the cubic target (14). The field is
K = Q(w), w^2 = 3d; lambda = (3+2w)/(12-16d) is the leading root and the
two roots are the two embeddings w -> +-sqrt(3d). For d = 4..11 the
polynomial w^2-3d is irreducible, so K is a field and every identity
proved over the abstract field K holds at both roots by conjugation.
Everything here is finite computation at fixed d; nothing is claimed for
the uniform statement (Res_j) or for any d not listed. Reviewer input:
`controller-uniform/reviews/r5-resj-miner-astra-opus.md` (what was
verified: b^3 in I_d at j = 3 exactly, j = 4, 5 modular-minor; the module
presentation; first undecided case j = 6, d = 7).

Checker: `check_t9_resj_module_membership.py` (own implementation; the
miner's files are imported only for the comparison P1; python-flint
0.9.0, exact `fmpq_mpoly` arithmetic; 21 PASS in 25 s). Larger cases are
recorded transcripts (section 7) with hashes; cluster jobs through
`controller-uniform/cas-pipeline/slurm/submit_cas_job.sh` (new sibling of
`submit_msolve.sh`, same conventions). Update 15 September (later the
same day): the cluster jobs 21750701 (d = 7 exact certificate) and
21750702 (d = 8 Groebner basis) have finished and are recorded below;
the d = 7 cells are now EXACT, the d = 8 rows filled (modular); the
least powers of every VARIABLE and the socle monomials are in the
companion note `t9-resj-variable-powers-20260915.md`.

    TERMINAL CLAIM (of the miner, tested here at fixed d): the cubic
      target (14) lies in the S-module (13), i.e. b^3 in I_d, at d = 7,
      and the cofactors have a shape that recurs in d.
    ESTABLISHED: the miner's sections 1-3 and 8 (reviewed r53), reproduced
      here independently at d = 4..7 (P1).
    FIRST GAP: none in the reproduction; the terminal claim is FALSE at
      d = 7 (section 3): b^3 is not in (13), b^4 is.
    FALSIFIER of this note's positive statements: an exact identity
      b^3 = sum (m_e + n_e c) R_e mod phi at d = 7 (excluded modulo three
      primes at both roots; exact certificate: section 7), or a
      weight-t element outside I_d for some t in 40..46 at d = 7.
    FORBIDDEN INFERENCES: modular membership as characteristic-zero
      membership; modular nonmembership as characteristic-zero
      nonmembership (only the exact kernel certificates prove it);
      fixed-d data as a uniform statement.
    CHECK: exact linear algebra at one weight over K (section 2).

## 1. Hypotheses (predictions written before the computation)

P1 My own descending solve of the expanded equation (6) (not the miner's
   H_r recurrence) reproduces the miner's rows, b, eta_d, ell, h, u, v, the
   4d-8 module columns and the cubic target under the root isomorphism
   x = (3d-w)/(6(2d-1)) at d = 4, 5, 6. OUTCOME: TRUE at d = 4, 5, 6, 7.
P2 b^3 in (13) at d = 4, 5, 6 and b^2 not (the miner); b never (weight
   2d-1 is below every generator). OUTCOME: TRUE, all exact here.
P3 b^3 in (13) at j = 6, d = 7. OUTCOME: FALSE. Modulo three primes
   (30071 by Singular/M2 GB at both roots; 4611686018427388073 at both
   embeddings; 4611686018427388039 on the Q-doubled system) the weight-39
   system has rank 2379 < 2433 rows and adjoining b^3 raises it to 2380.
   Exact certificate: section 7 (cluster job 21750701, finished: EXACT).
P4 The cofactors are not unique and the minimal row support is not the
   full row set. OUTCOME: TRUE at d = 4, 5, 6 (section 5), but the
   explanation is the one in section 4: every minimal support already
   spans the whole weight-3(2d-1) component.

## 2. Method: exact linear algebra at one weight, and what lifts

Membership of the weight-T element t = b^N mod phi in the graded
S-module (13) is a K-linear question in weight T: the columns are the
monomial multiples of the 4d-8 generators (weights e and e+d), the rows
are the monomials of weight T (first component) and T-d (second). The
checker builds this sparse K-system from my own rows. Sizes (K-rows x
K-columns):

| d | N=1, T=2d-1 | N=2, T=4d-2 | N=3, T=6d-3 | N=4, T=8d-4 |
|---:|:--|:--|:--|:--|
| 4 | 6 x 0 | 14 x 12 | 20 x 40 | 28 x 68 |
| 5 | 16 x 0 | 58 x 33 | 127 x 204 | 223 x 537 |
| 6 | 33 x 0 | 200 x 76 | 603 x 776 | 1367 x 2968 |
| 7 | 67 x 0 | 591 x 160 | 2433 x 2487 | 6930 x 13212 |
| 8 | 124 x 0 | 1597 x 315 | 8644 x 7099 | 30687 x 50655 |
| 9 | 222 x 0 | 3980 x 592 | 27961 x 18603 | (not built) |

Three exact principles are used, and only these:

(L1) rank_p <= rank_K for the reduction of the K-system modulo a split
prime p at either embedding (a nonzero minor mod p is a nonzero element
of K). Hence "full row rank mod p" proves that the columns span the
whole weight-T component over K, at both roots: EXACT membership of every
weight-T element. This is the miner's own nonzero-minor argument.
(L2) For every weight t, HF_K(t) <= HF_p(t) (same inequality on the
Macaulay matrix of I_d). Hence a Hilbert function that vanishes mod p from
some weight on proves that I_d is (q,c)-primary over K and bounds its
socle weight from above. Full row rank at the d consecutive weights
s+1..s+d proves HF_K(t) = 0 for all t > s (every monomial of weight t > s+d
is a variable of weight <= d times a monomial of weight > s).
(L3) Nonmembership is EXACT only with a certificate: a rational vector y
on the rows of the Q-linear doubling of the K-system with y*M = 0 and
y*t != 0, verified in exact integer arithmetic. The pivot structure is
chosen modulo a 62-bit prime, the vector is solved exactly by flint's
Dixon lifting on the square pivot block, and the verification is exact.
The doubling (a+bw)(z0+z1w) = (az0+3d b z1) + (a z1 + b z0) w keeps both
roots: a Q-functional vanishing on the K-span of the columns vanishes on
the K-span at both embeddings.

Everything else (a mod-p GB, a mod-p normal form, a mod-p rank
deficiency) is labelled MODULAR.

## 3. Results: b^N in (13) at d = 4..8, both roots

| d | N | T | K-system | rank mod p | with b^N | verdict | status | how |
|---:|---:|---:|:--|---:|---:|:--|:--|:--|
| 4 | 1 | 7 | 6 x 0 | 0 | 1 | not in | EXACT | no generator of weight <= 7 |
| 4 | 2 | 14 | 14 x 12 | 12 | 13 | not in | EXACT | kernel certificate, support 25, height 580 bits |
| 4 | 3 | 21 | 20 x 40 | 20 = rows | 20 | in | EXACT | full row rank (L1); explicit cofactors verified in K[q,c] |
| 5 | 1 | 9 | 16 x 0 | 0 | 1 | not in | EXACT | weight |
| 5 | 2 | 18 | 58 x 33 | 33 | 34 | not in | EXACT | kernel certificate, support 67, 1860 bits |
| 5 | 3 | 27 | 127 x 204 | 127 = rows | 127 | in | EXACT | full row rank |
| 6 | 1 | 11 | 33 x 0 | 0 | 1 | not in | EXACT | weight |
| 6 | 2 | 22 | 200 x 76 | 76 | 77 | not in | EXACT | kernel certificate, support 153, 2861 bits |
| 6 | 3 | 33 | 603 x 776 | 603 = rows | 603 | in | EXACT | full row rank |
| 7 | 1 | 13 | 67 x 0 | 0 | 1 | not in | EXACT | weight |
| 7 | 2 | 26 | 591 x 160 | 160 | 161 | not in | EXACT | kernel certificate, support 321, 1964 bits, sha256 5ef52a78... |
| 7 | 3 | 39 | 2433 x 2487 | 2379 | 2380 | **not in** | EXACT: kernel certificate (cluster job 21750701, section 7), support 4759 doubled rows, height 99119 bits, sha256 e6aa40b2dc4f6e7a040fdd52a2c8e2e1a27d97346078b1f2d713859630abfd01; pre-screened modulo 3 primes at both roots | rank deficiency 54 at both embeddings |
| 7 | 4 | 52 | 6930 x 13212 | (not built) | | **in** | EXACT | HF_K(t) = 0 for all t >= 40: full row rank at weights 40..46 (L2), so the whole weight-52 component is in I_7 |
| 8 | 1 | 15 | 124 x 0 | 0 | 1 | not in | EXACT | weight |
| 8 | 2 | 30 | 1597 x 315 | 315 | 316 | not in | EXACT | kernel certificate, support 631, 2285 bits, sha256 2bbe3fe1... |
| 8 | 3 | 45 | 8644 x 7099 | 6858 | 6859 | not in | MODULAR (p = 4611686018427388081, both embeddings; and mod 30071 by the Singular GB, job 21750702) | HF_p(45) = 1786; rows exceed columns by 1545, so HF_K(45) >= 1545 exactly |
| 8 | 4 | 60 | 30687 x 50655 | (not built) | | **in** | MODULAR (Singular GB mod 30071, root +, job 21750702: b^4, b^5, b^6 in, b^3 out); EXACT as soon as the weights 50..57 are spanned (job 21750755 of the companion note: weights 50..53 full, 54..57 running at writing) | s(8) = 49 mod p, 60 > 49 |

Modular ranks use the first prime above 2^62 at which w^2 - 3d splits
(4611686018427388081, ...073, ...039, ...073, ...081 for d = 4..8). One
embedding already suffices for an EXACT spanning statement (a nonzero
minor is a nonzero element of K, hence nonzero at both embeddings); the
regression nevertheless checks the b^3 lines at both, and the d = 7
weights 40..46 were run at the embedding w -> +sqrt(21). The exact
certificates were solved from the pivot structure modulo
4611686018427388039 on the doubled system and verified with exact
integers; their SHA256 digests are recorded in the checker (`RECORDED`).

**Answer to the controller's question (j = 6, d = 7).** No power below
b^4 lies in I_7 or in the module (13): b and b^2 are excluded exactly,
b^3 is excluded EXACTLY by the cluster kernel certificate (job 21750701,
after the pre-screen modulo three independent primes at both roots), and
b^4 lies in I_7 exactly,
at both roots, because I_7 contains every element of weight >= 40. The
least exponent at d = 7 is 4, not 3. The miner's "b^3 belongs" pattern of
j = 3, 4, 5 does not continue.

## 4. Why: I_d is (q,c)-primary and the exponent is set by the socle weight

The mod-p Groebner bases (M2 and Singular, weighted grevlex, prime 30071,
both roots at every d <= 7) give the Hilbert function of S[c]/I_d; by (L2) it
bounds HF_K from above at every weight, and the full-row-rank checks at
the d weights above the socle make the socle weight exact.

| d | dim V(I_d) | colength (mod p) | socle weight s(d) | HF(s) | exact status of s(d) | HF at 2(2d-1) | HF at 3(2d-1) |
|---:|:--|---:|---:|---:|:--|---:|---:|
| 4 | 0 | 66 | 14 | 2 | EXACT (q2^7 not in I_4 by kernel certificate; weights 15..18 full) | 2 | 0 |
| 5 | 0 | 338 | 21 | 6 | EXACT (q3^7 not in I_5; weights 22..26 full) | 25 | 0 |
| 6 | 0 | 1709 | 30 | 1 | EXACT (q3^2 q4^6 not in I_6; weights 31..36 full) | 124 | 0 |
| 7 | 0 | 8621 | 39 | 54 | EXACT (weights 40..46 full; b^3 of weight 39 outside I_7 by the exact certificate of job 21750701) | 431 | 54 |
| 8 | 0 (mod 30071, job 21750702) | 43133 (mod p) | 49 (mod p; >= 48 EXACT by counting; <= 49 EXACT once job 21750755 spans 50..57) | 468 | modular | 1282 (mod p) = the counting value | 1786 (mod p), >= 1545 (counting) |

Hilbert functions mod 30071 (weights 0..s):

    d=4: 1 1 2 2 4 4 6 6 8 7 8 6 6 3 2
    d=5: 1 1 2 3 4 6 8 10 13 16 19 22 25 27 29 30 29 28 25 20 14 6
    d=6: 1 1 2 3 5 6 10 12 17 21 28 33 43 49 60 68 80 87 100 105 115 118 124
         120 121 109 100 80 61 29 1
    d=7: 1 1 2 3 5 7 10 14 19 25 33 42 54 67 83 101 122 145 171 199 230 262
         296 330 365 399 431 460 485 504 516 519 512 493 460 413 349 269 170 54
    d=8: (job 21750702 printed the socle data only: dim 0, vdim 43133, socle
         weight 49, HF(49) = 468, std 1521 s; the full list mod 30071 comes
         from job 21750756 of the companion note, and mod the 62-bit prime
         from jobs 21750753/4, recorded there)

Consequences, all at fixed d:

1. Over K the residual locus V(I_d) is the origin alone for d = 4..7
   (HF_K(t) = 0 for large t), at both roots; at d = 8 modulo 30071 (dim 0,
   colength 43133), exactly once the weights 50..57 are spanned. In particular the terminal
   claim b = 0 on V(I_d) holds trivially at these d, and the only content
   of a certificate "b^N in I_d" is the exponent N.
2. b^N in I_d as soon as N(2d-1) > s(d): d = 4, 5, 6 give N = 3 because
   21 > 14, 27 > 21, 33 > 30; d = 7 gives N = 4 because 39 = s(7) (and b^3,
   of weight exactly 39, is not in I_7 modulo p), 52 > 39.
3. Every certificate "b^3 in I_d" at d <= 6, including the miner's
   square minors and all the minimal supports of section 5, is a
   certificate that the whole weight-3(2d-1) component lies in I_d; none
   uses anything specific to b^3. The cubic target (14) plays no role
   beyond its weight.
4. The mod-p Hilbert function equals max(rows - cols, 0) of the weight-t
   system (the "generic" or maximal-rank value) at every weight for
   d = 4, 5, and deviates upward from weight 27 (d = 6) and 31 (d = 7):
   the rows R_e are not of maximal rank; at d = 7, weight 39, the rank
   is 2379 = 2433 - 54 = 2487 - 108. The socle weight exceeds the last
   weight g(d) with rows > cols by 0, 0, 1, 1 for d = 4, 5, 6, 7.
   (Companion note, section 7: the deviation starts at weight 4d+3 with
   1, 2, 5, 9, 17, 28, ... and is exactly the Koszul-syzygy count of a
   GENERIC sequence of the row weights; the whole Hilbert function
   equals the truncated Froberg series at every computed weight,
   d = 4..9, which predicts s(d) = 14, 21, 30, 39, 49, 61, 74, ... .)

## 5. Cofactors, minimal row supports, and the c^2 coefficient

**Unit eta_d (c^2 coefficient of R_(2d)), exact over K = Q(w), w^2 = 3d.**
All agree with (12) of the miner; the weights of ell, h, u, v are
d, 2d, d-1, 2d-1 as the presentation predicts.

| d | eta_d = a + b w | N(eta_d) | terms of u | terms of v |
|---:|:--|:--|---:|---:|
| 4 | 11/52 - (67/416) w | -887/3328 | 4 | 8 |
| 5 | 338/2057 - (381/2057) w | -59/121 | 8 | 24 |
| 6 | 27/196 - (39/196) w | -3807/5488 | 12 | 54 |
| 7 | 872/7225 - (1502/7225) w | -6452/7225 | 20 | 114 |
| 8 | 631/5800 - (621/2900) w | -10103/9280 | 28 | 220 |
| 9 | 582/5819 - (1273/5819) w | -7461/5819 | 42 | 402 |

**Explicit cofactors at d = 4 (EXACT).** The weight-21 system 20 x 40 has
a 20-dimensional solution space over K. The particular solution with the
non-pivot columns set to zero uses only R_9, R_10 (and c R_9, c R_10):

    b^3 = (m_9 + n_9 c) R_9 + (m_10 + n_10 c) R_10 + w phi,
    wt(m_9,n_9,m_10,n_10) = (12, 8, 11, 7), terms (14, 10, 12, 4),
    coefficients of height up to 1137 bits (denominators 2^a 3^b 13^c ...).

The lifted identity is verified in K[q1,q2,c] by exact division by phi.
Reconstruction of the analogous particular solutions at d = 5, 6 was not
stable within 40 x 62-bit primes (heights above 2500 bits); they were not
pursued because of item 4.3: the cofactors are those of an arbitrary
weight-T element and carry no b-specific structure.

**Minimal row supports (mod p, then exact by full row rank).** Which
subsets of the rows R_e (e > 2d; phi = R_(2d)/eta_d is always present)
already contain b^3 in weight 3(2d-1)? Every minimal subset found has full
row rank at that weight, i.e. contains the whole weight component (EXACT
by L1); no subset without full row rank contains b^3 modulo p.

| d | minimal subsets of {e} (weights of the rows used) |
|---:|:--|
| 4 | {9,10}, {9,11}, {10,11,12} |
| 5 | {11,12,13,14}, {11,12,13,15}, {11,12,13,16}, {11,12,14,15}, {11,12,14,16}, {11,12,15,16}, {11,13,14,15}, {11,13,15,16}, {12,13,14,15}, {12,13,14,16} |
| 6 | {13,14,15,16,17,18}, {13,14,15,16,17,19}, {13,14,15,16,17,20}, and the five 7-subsets omitting one of 13..17 from {13..20} |
| 7 | none: the full set {15..24} does not contain b^3 at weight 39 (section 3) |

The number of rows needed grows (2, 4, 6-7 of the 4, 6, 8 available), and
at d = 7 all 10 are insufficient. There is no "syzygy shape" to compare
across d: the certificate at each d <= 6 is a spanning statement, and the
next weight at which I_7 spans is 40, where b^4 lives.

**Specializations do not shrink the d = 7 obstruction.** Every
zero-specialization q_i -> 0 (single, pairs, triples) and every
weight-preserving substitution tried (q5 -> q1^5, q1 q4, q2 q3, ...,
q4 -> q1^4, q2^2, q1 q3, q3 -> q1 q2, q1^3, q2 -> q1^2, and two-variable
combinations), as well as the q-weight truncations (ideal enlarged by all
monomials of q-weight > 4, 11, 18, 25, 32), give full row rank at weight
39: b^3 lies in every such enlarged ideal modulo p. The 54-dimensional
socle of S[c]/I_7 at weight 39 needs all six variables. This is why the
exact nonmembership certificate is large (support 4759 doubled rows,
heights of order 10^5 bits: the 4758 x 4758 Dixon solve exceeds the
10-minute local cap and runs on the cluster).

## 6. Counting, and the conjectured law for the exponent

Let P(t) be the number of monomials of weight t in q1..q_(d-2) (weights
1..d-2). The weight-t component of S[c]/(phi) has dimension
rows(t) = P(t) + P(t-d) and the module (13) is spanned there by
cols(t) = sum_(e=2d+1)^(4d-4) [P(t-e) + P(t-d-e)] vectors. Hence,
EXACTLY and for every d,

    HF_K(t) >= rows(t) - cols(t),   so   s(d) >= g(d) := max{t : rows(t) > cols(t)}.

| d | g(d) | rows-cols at g | g/(2d-1) | N_gen(d) = floor(g/(2d-1))+1 | s(d) (exact/modular) | least N with b^N in I_d |
|---:|---:|---:|---:|---:|:--|:--|
| 4 | 14 | 2 | 2.00 | 3 | 14 EXACT | 3 EXACT |
| 5 | 21 | 6 | 2.33 | 3 | 21 EXACT | 3 EXACT |
| 6 | 29 | 24 | 2.64 | 3 | 30 EXACT | 3 EXACT |
| 7 | 38 | 99 | 2.92 | 3 | 39 (<= 39 EXACT, = 39 modular) | 4 (b^4 in EXACT; b^3 out modular) |
| 8 | 48 | 256 | 3.20 | 4 | 49 modular (>= 48 EXACT) | 4 modular (b^3 out mod p at both embeddings and mod 30071; b^4 in mod 30071; b^2 out EXACT) |
| 9 | 58 | 2133 | 3.41 | 4 | >= 58 EXACT | >= 4 conjectured |
| 10 | 70 | 1276 | 3.68 | 4 | >= 70 EXACT | |
| 12 | 94 | 111105 | 4.09 | 5 | >= 94 EXACT | |
| 15 | 136 | 5908840 | 4.69 | 5 | >= 136 EXACT | |
| 20 | 218 | 8165724205 | 5.59 | 6 | >= 218 EXACT | |

(g(d) for d = 4..20: 14 21 29 38 48 58 70 82 94 107 121 136 151 167 184
201 218; a crude asymptotic from P(t-e)/P(t) ~ (1-e/t)^(d-3) gives
g(d) ~ 3d(d-3)/log(4d), i.e. g(d)/(2d-1) grows like d/log d.)

Conjectures (labelled, not proved):

C1  s(d) = g(d) + delta(d) with a small delta (0, 0, 1, 1 at d = 4..7);
    in particular s(d)/(2d-1) is unbounded. Only the inequality s >= g is
    proved.
C2  b^N in I_d iff N(2d-1) > s(d). The "if" direction is proved at every
    d where the full-row-rank checks above the socle exist (d = 4..7);
    the "only if" direction is a finite observation at
    (d,N) = (4,2), (5,2), (6,2), (7,2), (7,3), (8,2), (8,3).
C3  (from C2 and s >= g) the least exponent N(d) satisfies
    N(d) >= floor(g(d)/(2d-1)) + 1 -> infinity. A uniform-in-d membership
    b^N in I_d for a FIXED N is impossible by the spanning mechanism for
    every d with g(d) >= N(2d-1) (EXACT counting: the weight-N(2d-1)
    component is then not contained in I_d); whether some other,
    b-specific identity could still put b^N in I_d for such d is exactly
    what the d = 7, N = 3 and d = 8, N = 3 computations exclude modulo p.

Refinement (companion note `t9-resj-variable-powers-20260915.md`,
section 7, conjecture C8): HF(S[c]/I_d) equals, at every computed weight
for d = 4..9, the truncated Froberg series
|prod_(e=2d)^(4d-4)(1-z^e) / ((1-z^d) prod_(r=1)^(d-2)(1-z^r))| of a
generic sequence of the row weights; its truncation point gives s(d)
exactly (14, 21, 30, 39, 49, 61, 74, 88, 102 for d = 4..12, the
colengths 66, 338, 1709, 8621, 43133 as sums), so C1 becomes an exact
conjectural law and delta(d) = 0, 0, 1, 1, 1, 3, 4, 6, 8.

What this means for the miner's programme: the rank-two module (13) is
correct and useful, but its cubic target (14) is not the right object.
The residual ideal at fixed d is a (q,c)-primary ideal whose socle weight
grows faster than 2d-1; the statement that survives in all computed cases
is b in rad(I_d), which at d = 4..7 holds for the trivial reason
V(I_d) = {0}. A uniform argument would have to prove V(I_d) = {0} (or
b in rad(I_d)) for all d, not b^3 in I_d.

## 7. Computations, transcripts, hashes

Environment: python-flint 0.9.0 (local), 0.8.0 (acluster `cas` env),
Macaulay2 1.26.06, Singular 4.4.1, 32 cores, local cap 600 s per run.

Regression (`python3 check_t9_resj_module_membership.py`, 21 PASS, 25 s):
P1 comparison with the miner at d = 4, 5, 6; eta_d, weights at d = 4..8;
at d = 4, 5, 6: b by weight, b^3 by full row rank at both embeddings,
b^2 by exact kernel certificate (SHA256 in `RECORDED`), socle weight s(d)
by an exact non-member monomial of weight s(d) (q2^7, q3^7, q3^2 q4^6)
and full row rank at weights s+1..s+d; the explicit d = 4 cofactors.

Transcripts (`--d D --N N`, and the scratch scripts summarized here):

| computation | result | time |
|:--|:--|--:|
| d = 7, N = 3, ranks at both embeddings mod 4611686018427388073 | 2379 / 2380 of 2433 | 15 s each |
| d = 7, N = 3, doubled system mod ...039 and ...073 | rank 4758, augmented 4759 | 36 s |
| d = 7, N = 3, M2 (root +) and Singular (both roots) GB mod 30071, weighted grevlex | dim 0, vdim 8621, socle 39, HF(39) = 54, b^2, b^3 out, b^4..b^6 in, identical at both roots | 41 s / 9 s per root |
| d = 7, weights 40..46 full row rank (embedding +, mod ...073) | 2665, 2912, 3177, 3459, 3760, 4080, 4420 rows, all full | 10-47 s each |
| d = 7, N = 2 exact certificate | support 321, 1964 bits, sha256 5ef52a78087de891a2aa36d4e8be68e4668a6d60eccd4745f17210e7ac3e462e | 2.5 s |
| d = 8, N = 3, ranks at both embeddings mod ...081 | 6858 / 6859 of 8644 | 110 + 115 s per embedding |
| d = 8, N = 2 exact certificate | support 631, 2285 bits, sha256 2bbe3fe12671e8f6bb14552ad0282dd7d921360899c37c0cc4acf2be69b9cd30 | 9 s |
| d = 8, Singular GB mod 30071 (local) | exceeded the 600 s cap | |
| d = 6, 7 M2 truncated GB over Q(w) (DegreeLimit 33, 39) | exceeded 600 s (d = 4, 5: 0.6 s, 8.4 s, agree with the table) | |
| d = 7, N = 3 exact certificate, local | pivot structure 107 s, Dixon 4758 x 4758 killed at 600 s (a 1000 x 1000 block took 52 s with 133753-bit heights) | |

Cluster jobs (acluster, sbatch via `submit_cas_job.sh`, bundle digests):

| job | bundle sha256 | command | limits | status at writing |
|:--|:--|:--|:--|:--|
| 21750701 | dd0361ba1b6079ef676422c54adfd9ab0beee1aeba87d8b5cfd378ef7deec99e | `python t9_resj_cluster_job.py cert --d 7 --N 3` | 8 h, 48 G, 2 cpus | FINISHED (17 min, 5.3 GB; transcript `controller-uniform/cas-pipeline/t9-resj/t9-resj-d7cert-21750701.run.txt`, the d = 8 one alongside): ranks 2379 / 2380 of 2433 at both embeddings mod ...073; pivot structure 122 s, Dixon 4758 x 4758 567 s, verification 230 s; `CERTIFICATE d=7 N=3: NOT-IN-EXACT, rank 2379, support 4759, height 99119 bits, sha256 e6aa40b2dc4f6e7a040fdd52a2c8e2e1a27d97346078b1f2d713859630abfd01`; vector `~/jc2-scratch/jobs/t9-resj-d7cert-21750701/t9_resj_d7_N3_kernel_vector.json.gz` (134 MB, sha256 c889cfd392aedcf9c267a804a6d834a40ad589d70cf19b3dcb88eb2ef449754b, not committed) |
| 21750702 | c40efddb8f46c7594f46ee77f03396f0e15dd100eb12d387c6ed5ae773221a06 | `Singular -q t9_resj_d8_modp_p.sing` (root +, p = 30071) | 48 h, 96 G | FINISHED (37 min, 0.75 GB; std 1521 s): dim 0, vdim 43133, socle weight 49, HF(49) = 468, b^3 out, b^4, b^5, b^6 in (mod 30071, root 22256) |
| 21750703 | 7eb7229107d93cc04d97d1a2e4b4058066f1b1946e8220205293492d9a50b1b6 | `Singular -q t9_resj_d9_modp_p.sing` (root +, p = 30071) | 96 h, 180 G | RUNNING (started 06:36, 15 September); same outputs at d = 9 |

The scripts exported by `export_m2`, `export_m2_modp`,
`export_singular_modp` are regenerated by the checker; nothing above
2 MB is committed. The Singular script was validated locally at d = 5, 6, 7
(vdim 338, 1709, 8621; socle 21, 30, 39; std in 0, 0, 9 s) before submission.

## 8. What is NOT shown

- Nothing uniform in d. Every EXACT line is a finite computation at its
  d, valid at both roots by conjugation; (Res_j) stays OPEN.
- The exact nonmembership of b^3 at d = 7 is now EXACT (job 21750701);
  at d = 8 the nonmembership of b^3 and the membership of b^4 are
  MODULAR (one 62-bit prime at both embeddings, and 30071 at the root +)
  and must not be quoted as characteristic-zero facts; the membership
  becomes exact with the spanning of the weights 50..57 (companion note,
  job 21750755).
- The socle weight s(7) = 39 is EXACT (upper bound: weights 40..46
  spanned; lower bound: the weight-39 element b^3 is outside I_7 by the
  exact certificate). s(8) = 49 is modular; exactly, 48 <= s(8) (counting)
  and s(8) <= 49 once job 21750755 finishes.
- V(I_8) = {0} is shown modulo 30071 only (dim 0, colength 43133); for
  d >= 9 nothing about V(I_d) is computed (job 21750703 running).
- C1-C3 are conjectures; the asymptotic g(d) ~ 3d(d-3)/log(4d) is a
  heuristic, only the table to d = 20 is computed.
- No cofactor "recurrence in d" exists to be guessed: the d <= 6
  certificates are spanning statements (section 5), and at d = 7 the
  target is not in the module.
- Controls inherited, not rerun: the completion control, finite-row
  family, (32,48) and extreme-row controls, Abhyankar and automorphism
  pairs (review r53). Nothing here touches the chart implication; the
  zero-locus equivalence (Res_j) <=> (C_(j+1)) is used as reviewed.
